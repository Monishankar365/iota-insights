"""Offline Chrome + real SQLite tests; no Cloudflare services or synthetic public data."""
import json
import re
import sqlite3
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT = Path(__file__).resolve().parents[1]

def main():
    db = sqlite3.connect(':memory:')
    db.row_factory = sqlite3.Row
    db.executescript((ROOT/'backend/visitor-counter/migrations/0001_counter.sql').read_text())
    def batch(statements):
        with db:
            return [{'results': [dict(row) for row in db.execute(item['sql'], item['args']).fetchall()]} for item in statements]
    with sync_playwright() as p:
        print('Launching Chrome', flush=True)
        browser = p.chromium.launch(channel='chrome', headless=True, timeout=15000)
        print('Chrome ready', flush=True)
        engine = browser.new_page()
        engine.goto('http://127.0.0.1:8000/')
        print('Preview connected', flush=True)
        engine.expose_function('sqlBatch', batch)
        engine.evaluate('''async source => {
          window.worker = await import(URL.createObjectURL(new Blob([source], {type:'text/javascript'})));
          window.env = {ENABLED:'true', ALLOWED_ORIGINS:'http://127.0.0.1:8000', COUNTER_TIMEZONE:'America/Chicago',
            RATE_LIMITER:{limit: async () => ({success:true})},
            DB:{prepare(sql) {return {sql,args:[],bind(...args){this.args=args;return this;},async run(){return (await sqlBatch([this]))[0];}};},batch:items=>sqlBatch(items.map(s=>({sql:s.sql,args:s.args})))}};
          window.callWorker = async ({path='/visit', token='a'.repeat(64), now=Date.now(), origin='http://127.0.0.1:8000', ua='Mozilla/5.0', method, body}) => {
            method ||= path === '/visit' ? 'POST' : 'GET';
            const headers = {'Origin':origin,'User-Agent':ua,'Content-Type':'application/json'};
            const request = {url:'https://counter.example'+path, method, headers:new Headers(headers), body:method==='POST' ? new Blob([body ?? JSON.stringify({token})]).stream() : null};
            const response = await worker.handle(request, env, now);
            return {status:response.status, body:await response.text(), cors:response.headers.get('Access-Control-Allow-Origin')};
          };
        }''', (ROOT/'backend/visitor-counter/worker.js').read_text())
        print('Worker loaded', flush=True)
        def call(**kwargs):
            result=engine.evaluate('args => callWorker(args)',kwargs)
            if result['body']: result['data']=json.loads(result['body'])
            return result
        # 2026-12-31 23:59 Chicago -> 2027-01-01 00:00; browser clock never chooses server year.
        dec=engine.evaluate("Date.parse('2027-01-01T05:59:00Z')")
        jan=dec+60000
        initial = call(path='/counts',now=dec)
        assert initial.get('data',{}).get('startedAt','missing') is None, initial
        assert call(now=dec)['data']['currentCount']==1
        assert call(now=dec+1000)['data']['currentCount']==1
        results=engine.evaluate('now => Promise.all(Array.from({length:8},()=>callWorker({now})))',dec+2000)
        assert all(json.loads(r['body'])['currentCount']==1 for r in results)
        cross=call(now=jan)['data']
        assert (cross['previousYear'],cross['previousCount'],cross['currentYear'],cross['currentCount'])==(2026,1,2027,0)
        assert call(now=jan,token='b'*64)['data']['currentCount']==1
        assert call(now=jan+1800000,token='b'*64)['data']['currentCount']==2
        assert call(now=jan,origin='https://evil.example')['status']==403
        assert call(now=jan,ua='Googlebot')['status']==204
        assert call(now=jan,token='invalid')['status']==400
        assert call(now=jan,body='x'*257)['status']==413
        assert call(now=jan,body='{')['status']==400
        assert call(now=jan,method='GET')['status']==405
        engine.evaluate('env.RATE_LIMITER.limit=async()=>({success:false})')
        assert call(now=jan)['status']==429
        engine.evaluate('env.RATE_LIMITER.limit=async()=>({success:true});env.ENABLED="false"')
        assert call(now=jan)['status']==503
        engine.evaluate('env.ENABLED="true"')
        db.execute('DELETE FROM sessions'); db.commit()
        assert db.execute('SELECT SUM(visits) FROM annual_counts').fetchone()[0]==3
        assert call(path='/counts',now=engine.evaluate("Date.parse('2028-01-01T06:00:00Z')"))['data']['previousCount']==2
        print('Worker tests passed', flush=True)
        # Reset isolated test DB before browser integration.
        db.executescript('DELETE FROM annual_counts; DELETE FROM counter_metadata; DELETE FROM sessions;')
        context=browser.new_context()
        page=context.new_page()
        errors=[]; page.on('pageerror',lambda error: errors.append(str(error)))
        calls=[]
        def route_api(route):
            request=route.request
            payload=json.loads(request.post_data) if request.post_data else {}
            calls.append(request.url)
            result=call(path='/visit' if request.method=='POST' else '/counts',token=payload.get('token','a'*64))
            route.fulfill(status=result['status'],body=result['body'],headers={'Content-Type':'application/json','Access-Control-Allow-Origin':'http://127.0.0.1:8000'})
        context.route('https://counter.example/**',route_api)
        # Inject enabled script only into test responses, never alter the site's disabled config.
        def html(route):
            response=route.fetch()
            body=re.sub(r'<script[^>]*data-counter-endpoint[^>]*></script>', '', response.text()).replace('</head>','<script src="/assets/js/visitor-counter.js" data-counter-endpoint="https://counter.example" data-counter-preview-readonly="false" defer></script></head>')
            route.fulfill(response=response,body=body)
        context.route('http://127.0.0.1:8000/**',lambda route: html(route) if route.request.resource_type=='document' else route.continue_())
        page.goto('http://127.0.0.1:8000/about/')
        page.locator('[data-visitor-counter]').wait_for(state='visible')
        code=page.locator('[data-counter-code]').inner_text()
        assert re.fullmatch(r'A\d{6}C\d{6}G',code),code
        assert code.endswith('0001G'),code
        page.reload();page.locator('[data-visitor-counter]').wait_for(state='visible')
        assert page.locator('[data-counter-code]').inner_text()==code
        for path in ['','research/','publications/','people/','people/sanjana-labiba/']:
            page.goto('http://127.0.0.1:8000/'+path)
            page.wait_for_timeout(150)
            assert page.locator('[data-visitor-counter]').count()==0
        assert db.execute('SELECT SUM(visits) FROM annual_counts').fetchone()[0]==1
        second=context.new_page();second.goto('http://127.0.0.1:8000/about/')
        second.locator('[data-visitor-counter]').wait_for(state='visible')
        assert second.locator('[data-counter-code]').inner_text()==code
        page.goto('http://127.0.0.1:8000/about/');page.locator('[data-visitor-counter]').wait_for(state='visible')
        for width in [320,375,768,1440]:
            page.set_viewport_size({'width':width,'height':900})
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),width
        styles=page.locator('[data-counter-code]').evaluate('e=>{let a=getComputedStyle(e),b=getComputedStyle(document.querySelector(".footer-bottom"));return [a.fontSize===b.fontSize,a.color===b.color,a.fontFamily===b.fontFamily]}')
        assert all(styles)
        # A genuinely expired browser session creates one new count.
        page.evaluate("const s=JSON.parse(localStorage.getItem('iota-visit-session-v1'));s.last=Date.now()-1800001;localStorage.setItem('iota-visit-session-v1',JSON.stringify(s))")
        page.reload();page.locator('[data-visitor-counter]').wait_for(state='visible')
        page.wait_for_function("document.querySelector('[data-counter-code]').textContent.endsWith('0002G')")
        # Privacy preference suppresses recording; existing aggregate totals remain visible.
        previous_calls=len(calls)
        page.add_init_script("Object.defineProperty(navigator,'globalPrivacyControl',{get:()=>true})")
        page.reload();page.wait_for_timeout(200)
        page.locator('[data-visitor-counter]').wait_for(state='visible')
        assert len(calls)>previous_calls
        assert all(url.endswith('/counts') for url in calls[previous_calls:])
        assert db.execute('SELECT SUM(visits) FROM annual_counts').fetchone()[0]==2
        page.close()
        page=context.new_page()
        # Backend unavailable: hide code instead of fake zeros.
        context.unroute('https://counter.example/**')
        context.route('https://counter.example/**',lambda route:route.fulfill(status=503,body='{}',headers={'Access-Control-Allow-Origin':'http://127.0.0.1:8000'}))
        page.goto('http://127.0.0.1:8000/about/');page.wait_for_timeout(300)
        assert page.locator('[data-visitor-counter]').is_hidden()
        assert not errors,errors
        context.close()
        # Real disabled site makes no calls and shows no placeholder.
        disabled=browser.new_page()
        def disabled_html(route):
            response=route.fetch()
            route.fulfill(response=response,body=re.sub(r'<script[^>]*data-counter-endpoint[^>]*></script>', '', response.text()))
        disabled.route('http://127.0.0.1:8000/about/',disabled_html)
        disabled.goto('http://127.0.0.1:8000/about/')
        assert disabled.locator('script[data-counter-endpoint]').count()==0
        assert disabled.locator('[data-visitor-counter]').is_hidden()
        assert disabled.evaluate('localStorage.getItem("iota-visit-session-v1")') is None
        browser.close()
    print('PASS: Worker + SQLite deduplication, concurrency, rollover/history, origin/bot/input/rate/disabled checks; browser navigation/refresh/shared-tab counting, About-only placement, responsive styles, failure hiding and disabled preview.')

if __name__=='__main__': main()
