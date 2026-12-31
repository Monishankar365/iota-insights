"""Local People/profile checks; synthetic content stays in temporary directories."""
import functools
import http.server
import json
import shutil
import tempfile
import threading
from pathlib import Path
from unittest.mock import patch
from playwright.sync_api import sync_playwright, expect
from scripts import build as builder
from tests.test_people import populated, assets
from tests.catalog_fixtures import pdf_bytes


def run():
    artifacts=builder.ROOT/'test-results'; artifacts.mkdir(exist_ok=True)
    results=[]
    with sync_playwright() as playwright:
        browser=playwright.chromium.launch(channel='chrome',headless=True)
        for base in ('','/iota-insights-website'):
            builder.build(base=base)
            with tempfile.TemporaryDirectory(prefix='iota-people-') as temp:
                root=Path(temp); site=root/'served'/base.lstrip('/')
                shutil.copytree(builder.ROOT/'_site',site)
                handler=functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(root/'served'))
                server=http.server.ThreadingHTTPServer(('127.0.0.1',0),handler)
                threading.Thread(target=server.serve_forever,daemon=True).start()
                origin=f'http://127.0.0.1:{server.server_port}'+base
                try:
                    page=browser.new_page()
                    page.goto(origin+'/people/')
                    assert page.locator('.person-card').count()==0
                    assert page.locator('.people-empty').count()==2
                    assert not (site/'people/researcher-01').exists()
                    page.close()
                    # Exercise the actual build with a temporary source tree.
                    fixture=root/'fixture'; shutil.copytree(builder.ROOT/'src',fixture/'src')
                    assets(fixture)
                    data=populated(builder.load_data())
                    (fixture/'src/data/people.json').write_text(json.dumps(data['people']))
                    with patch.object(builder,'ROOT',fixture): builder.build(base=base)
                    shutil.copytree(fixture/'_site',site,dirs_exist_ok=True)
                    assert not (site/'people/test-draft').exists()
                    for width in (320,375,768,1024,1440):
                        page=browser.new_page(viewport={'width':width,'height':1000})
                        errors=[]
                        page.on('pageerror',lambda e:errors.append(str(e)))
                        page.on('response',lambda r:errors.append(r.url) if r.status>=400 else None)
                        page.goto(origin+'/people/')
                        assert page.locator('.leadership .person-card').count()==5
                        assert page.locator('.research-team .person-card').count()==10
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                        for portrait in page.locator('.person-card img').all():
                            portrait.scroll_into_view_if_needed()
                            expect(portrait).to_have_js_property('complete', True)
                            assert portrait.evaluate('(i)=>i.naturalWidth>0')
                        page.screenshot(path=str(artifacts/f'people-{width}-{bool(base)}.png'),full_page=True)
                        for i in range(15):
                            card=page.locator('.person-card').nth(i)
                            expect(card.locator('h3 a')).to_have_attribute('href',base+f'/people/test-person-{i}/')
                            card.locator('a').first.click()
                            expect(page.locator('h1')).to_have_text(f'Synthetic person {i}')
                            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                            page.locator('.profile-back a').click()
                        page.locator('.person-card h3 a').first.click()
                        expect(page.locator('a',has_text='Google Scholar')).to_have_attribute('href','https://example.org/scholar')
                        with page.expect_download() as download: page.locator('a[download]').click()
                        assert Path(download.value.path()).read_bytes()==pdf_bytes()
                        page.screenshot(path=str(artifacts/f'profile-{width}-{bool(base)}.png'),full_page=True)
                        assert not errors,errors
                        results.append({'base':base,'width':width,'profiles':15,'passed':True})
                        page.close()
                    page=browser.new_page(java_script_enabled=False,viewport={'width':375,'height':900})
                    page.goto(origin+'/people/')
                    page.locator('.person-card h3 a').first.click()
                    expect(page.locator('h1')).to_have_text('Synthetic person 0')
                    page.close()
                finally:
                    server.shutdown();server.server_close()
        browser.close()
    builder.build()
    (artifacts/'people-browser.json').write_text(json.dumps(results,indent=2))
    print('Passed 10 viewport/base combinations, 150 profile visits, card name/photo links, CV downloads, draft suppression, and no-JavaScript checks.')

if __name__=='__main__': run()
