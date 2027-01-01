"""Read-only verification of aggregate display with privacy/storage/recording restrictions."""
import json
import re
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]

def run(base):
    if base not in ('http://127.0.0.1:8000', 'https://iotainsights.org'):
        raise ValueError('Expected approved test origin')
    results=[]
    with sync_playwright() as p:
        browser=p.chromium.launch(channel='chrome',headless=True)
        for mode in ('dnt','gpc','blocked-storage','failed-recording'):
            context=browser.new_context(viewport={'width':375,'height':900})
            if mode in ('dnt','gpc'):
                prop,value=('doNotTrack',"'1'") if mode=='dnt' else ('globalPrivacyControl','true')
                context.add_init_script(f"Object.defineProperty(navigator,'{prop}',{{get:()=>{value}}})")
                context.add_init_script("window.storageTouches=0;Object.defineProperty(window,'localStorage',{get(){window.storageTouches++;throw new Error('Privacy storage guard')}})")
            elif mode=='blocked-storage':
                context.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('Storage unavailable')}})")
            calls=[]
            context.on('request',lambda r:calls.append((r.method,r.url)) if '.workers.dev/' in r.url else None)
            # Never add a synthetic production visit, including the recording-failure case.
            context.route('**/visit',lambda r:r.abort())
            if base.startswith('http://127'):
                def html(route):
                    response=route.fetch()
                    route.fulfill(response=response,body=response.text().replace('data-counter-preview-readonly="true"','data-counter-preview-readonly="false"'))
                context.route(base+'/about/',html)
            page=context.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(base+'/about/')
            page.locator('[data-visitor-counter]').wait_for(state='visible',timeout=20000)
            code=page.locator('[data-counter-code]').inner_text()
            assert re.fullmatch(r'A\d{6,}C\d{6,}G',code),code
            assert page.locator('[data-visitor-counter]').evaluate('e=>e.previousElementSibling.matches(".social-icons")')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            if mode in ('dnt','gpc'):
                assert page.evaluate('window.storageTouches')==0
            if mode!='failed-recording':
                assert all(method=='GET' for method,url in calls),calls
            else:
                page.wait_for_timeout(300)
                assert page.locator('[data-visitor-counter]').is_visible()
            assert not errors,errors
            results.append({'mode':mode,'code':code,'visible':True,'production_visit_writes':0})
            if mode in ('dnt','gpc'):
                calls.clear();page.goto(base+'/people/');page.wait_for_timeout(200)
                assert page.locator('[data-visitor-counter]').count()==0
                assert calls==[],calls
            context.close()
        browser.close()
    suffix='live' if base.startswith('https:') else 'local'
    (ROOT/'test-results'/f'counter-independent-{suffix}.json').write_text(json.dumps(results,indent=2))
    print('PASS:',suffix,'DNT/GPC (no storage or visits), blocked storage, failed recording, About-only placement; no production writes')
if __name__=='__main__':run(sys.argv[1])
