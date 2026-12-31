"""Full-site integration, axe accessibility, reflow and local loading audit.
Usage: python -m tests.site_audit /tmp/axe.min.js
"""
import functools
import http.server
import json
import shutil
import sys
import tempfile
import threading
from pathlib import Path
from urllib.parse import urlsplit, unquote
from playwright.sync_api import sync_playwright
from scripts.build import ROOT, build, load_data
from scripts.people import profile_pages
from tests.about_browser import QuietHandler


def run(axe_path):
    results=[]; violations=[]; performance=[]
    artifacts=ROOT/'test-results';artifacts.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser=p.chromium.launch(channel='chrome',headless=True)
        for base in ('','/iota-insights-website'):
            build(base=base)
            with tempfile.TemporaryDirectory(prefix='iota-audit-') as temp:
                served=Path(temp);shutil.copytree(ROOT/'_site',served/base.lstrip('/'),dirs_exist_ok=True)
                server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(QuietHandler,directory=str(served)))
                threading.Thread(target=server.serve_forever,daemon=True).start()
                origin=f'http://127.0.0.1:{server.server_port}'
                try:
                    for width in (320,375,768,1024,1440):
                        for route in [r['url'] for r in load_data()['pages'] if r['published']] + [r['url'] for r in profile_pages(load_data())]:
                            page=browser.new_page(viewport={'width':width,'height':1000})
                            page.route('https://iota-visitor-counter.iota-visitor-counter.workers.dev/**', lambda route: route.abort())
                            errors=[]
                            page.on('pageerror',lambda e:errors.append(str(e)))
                            page.on('response',lambda r:errors.append(f'{r.status} {r.url}') if r.status>=400 else None)
                            page.goto(origin+base+route)
                            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(route,width)
                            assert page.locator('h1').count()==1
                            assert page.locator('main').count()==1
                            assert page.locator('html').get_attribute('lang')=='en'
                            ids=page.locator('[id]').evaluate_all('(els)=>els.map(e=>e.id)');assert len(ids)==len(set(ids))
                            for img in page.locator('img').all():
                                assert img.get_attribute('alt') is not None
                                img.scroll_into_view_if_needed();img.evaluate('(i)=>i.decode()')
                            for el in page.locator('[href], img[src], script[src]').all():
                                value=el.get_attribute('href') or el.get_attribute('src');url=urlsplit(value)
                                if url.scheme:continue
                                path=served/unquote(url.path).lstrip('/') if url.path else served/(base+route).lstrip('/')
                                if path.is_dir():path=path/'index.html'
                                assert path.is_file(),(route,value)
                                if url.fragment:assert f'id="{unquote(url.fragment)}"' in path.read_text(),(route,value)
                            if width in (375,1440):
                                page.add_script_tag(path=axe_path)
                                audit=page.evaluate("async()=>await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','best-practice']}})")
                                violations.extend([dict(route=route,width=width,base=base,**v) for v in audit['violations']])
                            if width==1440 and not base:
                                page.screenshot(path=str(artifacts/('audit-'+(route.strip('/').replace('/','-') or 'home')+'.png')),full_page=True)
                            page.evaluate("document.documentElement.style.fontSize='200%'")
                            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),('text zoom',route,width)
                            assert not errors,errors
                            results.append(dict(route=route,width=width,base=base));page.close()
                    if not base:
                        for route in ('/','/about/'):
                            context=browser.new_context(viewport={'width':375,'height':900})
                            page=context.new_page();cdp=context.new_cdp_session(page)
                            cdp.send('Network.enable');cdp.send('Network.setCacheDisabled',{'cacheDisabled':True})
                            cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':150,'downloadThroughput':200000,'uploadThroughput':100000})
                            cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
                            page.add_init_script("window.auditLCP=0;window.auditCLS=0;new PerformanceObserver(l=>{for(const e of l.getEntries())window.auditLCP=e.startTime}).observe({type:'largest-contentful-paint',buffered:true});new PerformanceObserver(l=>{for(const e of l.getEntries())if(!e.hadRecentInput)window.auditCLS+=e.value}).observe({type:'layout-shift',buffered:true});")
                            page.goto(origin+route,wait_until='networkidle');page.wait_for_timeout(1000)
                            metrics=page.evaluate("({lcp_ms:window.auditLCP,cls:window.auditCLS,dom_ms:performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd,bytes:performance.getEntriesByType('resource').reduce((n,r)=>n+r.transferSize,0)})")
                            performance.append(dict(route=route,**metrics));context.close()
                finally:server.shutdown();server.server_close()
        browser.close()
    build()
    (artifacts/'site-audit.json').write_text(json.dumps(dict(checks=results,axe_violations=violations,performance=performance),indent=2))
    print(json.dumps(dict(page_checks=len(results),axe_violations=len(violations),performance=performance),indent=2))
    assert not violations,'Accessibility violations: see test-results/site-audit.json'

if __name__=='__main__':run(sys.argv[1])
