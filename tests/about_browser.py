"""About and common footer checks on loopback-only static builds."""
import functools
import http.server
import json
import shutil
import tempfile
import threading
from pathlib import Path
from urllib.parse import urlsplit, unquote
from playwright.sync_api import sync_playwright, expect
from scripts.build import ROOT, build, load_data


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args): pass


def run():
    artifacts = ROOT / 'test-results'; artifacts.mkdir(exist_ok=True)
    results = []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome', headless=True)
        for base in ('', '/iota-insights-website'):
            build(base=base)
            with tempfile.TemporaryDirectory(prefix='iota-about-') as temp:
                root = Path(temp)
                shutil.copytree(ROOT / '_site', root / base.lstrip('/'), dirs_exist_ok=True)
                server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(QuietHandler, directory=str(root)))
                threading.Thread(target=server.serve_forever, daemon=True).start()
                origin = f'http://127.0.0.1:{server.server_port}'
                try:
                    for width in (320, 375, 768, 1024, 1440):
                        page = browser.new_page(viewport={'width':width, 'height':1000})
                        errors=[]
                        page.on('pageerror', lambda e: errors.append(str(e)))
                        page.on('response', lambda r: errors.append(r.url) if r.status >= 400 else None)
                        page.goto(origin + base + '/about/')
                        assert page.locator('h1').count() == 1
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                        assert page.locator('.category-card').count() == 4
                        for a in page.locator('a[href]').all():
                            url = urlsplit(a.get_attribute('href'))
                            if url.scheme: continue
                            path = root / unquote(url.path).lstrip('/') if url.path else root / base.lstrip('/') / 'about'
                            if path.is_dir(): path = path / 'index.html'
                            assert path.exists(), str(path)
                            if url.fragment:
                                assert f'id="{url.fragment}"' in path.read_text()
                        page.locator('a.button[href="#contact"]').click()
                        expect(page.locator('#contact')).to_be_in_viewport()
                        assert page.locator('a[href^="mailto:"]').count() == 3
                        page.screenshot(path=str(artifacts / f'about-{width}-{bool(base)}.png'), full_page=True)
                        if width < 960:
                            menu=page.locator('.mobile-nav summary');menu.focus();page.keyboard.press('Enter')
                            page.locator('.mobile-nav a',has_text='Home').click()
                            page.locator('.mobile-nav summary').click()
                            page.locator('.mobile-nav a',has_text='About').click()
                        else:
                            page.locator('header a',has_text='Home').first.click()
                            page.locator('header a',has_text='About').first.click()
                        expect(page).to_have_url(origin + base + '/about/')
                        for category in load_data()['categories']:
                            page.locator('.category-card a',has_text=category['title']).click()
                            expect(page).to_have_url(origin + base + category['url'])
                            page.go_back()
                        assert not errors, errors
                        results.append({'width':width,'base':base,'passed':True});page.close()
                    page=browser.new_page(java_script_enabled=False,viewport={'width':375,'height':900})
                    for route in [r['url'] for r in load_data()['pages'] if r['published']]:
                        page.goto(origin + base + route)
                        assert page.locator('#contact').count()==1
                        assert page.locator('footer').inner_text().count('For research ideas, methods, data and academic collaboration.')==1
                    page.goto(origin + base + '/about/')
                    page.locator('a[href="#contact"]').click()
                    expect(page.locator('#contact')).to_be_in_viewport();page.close()
                finally:
                    server.shutdown();server.server_close()
        browser.close()
    build()
    (artifacts/'about-browser.json').write_text(json.dumps(results,indent=2))
    print('Passed 10 About viewport/base combinations, navigation/category/contact links, and shared footer checks on all 10 pages at both bases without JavaScript.')

if __name__=='__main__': run()
