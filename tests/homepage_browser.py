"""Local homepage checks, including internal links and project-prefix hosting."""
import functools
import http.server
import json
import shutil
import tempfile
import threading
from pathlib import Path
from urllib.parse import urlsplit, unquote
from playwright.sync_api import sync_playwright, expect
from scripts.build import ROOT, build


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def run():
    results = []
    artifacts = ROOT / 'test-results'
    artifacts.mkdir(exist_ok=True)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel='chrome', headless=True)
        for base in ('', '/iota-insights-website'):
            build(base=base)
            with tempfile.TemporaryDirectory(prefix='iota-home-test-') as temp:
                root = Path(temp)
                shutil.copytree(ROOT / '_site', root / base.lstrip('/'), dirs_exist_ok=True)
                server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(QuietHandler, directory=str(root)))
                threading.Thread(target=server.serve_forever, daemon=True).start()
                origin = f'http://127.0.0.1:{server.server_port}'
                try:
                    for width in (320, 375, 768, 1024, 1440):
                        page = browser.new_page(viewport={'width': width, 'height': 1000})
                        errors = []
                        page.on('pageerror', lambda e: errors.append(str(e)))
                        page.on('response', lambda r: errors.append(f'{r.status}: {r.url}') if r.status >= 400 else None)
                        page.goto(origin + base + '/', wait_until='networkidle')
                        # Load lazy images before checking them.
                        page.locator('footer').scroll_into_view_if_needed()
                        page.wait_for_timeout(300)
                        assert page.locator('h1').count() == 1
                        assert page.locator('.hero-box').count() == 3
                        assert page.locator('.poverty-feature').count() == 1
                        assert page.locator('.research-tile').count() == 4
                        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                        for image in page.locator('img').all():
                            image.scroll_into_view_if_needed()
                            image.evaluate('(img) => img.decode()')
                            assert image.evaluate('(img) => img.naturalWidth > 0')
                        for anchor in page.locator('a[href]').all():
                            href = anchor.get_attribute('href')
                            parsed = urlsplit(href)
                            if parsed.scheme:
                                continue
                            if parsed.path:
                                dest = root / unquote(parsed.path).lstrip('/')
                                if parsed.path.endswith('/'):
                                    dest = dest / 'index.html'
                                assert dest.is_file(), href
                            if parsed.fragment:
                                assert page.locator('[id="' + parsed.fragment + '"]').count() == 1, href
                        # Step 12 uses dedicated pages, with anchors retained as an earlier-step fallback.
                        tile_count = page.locator('.research-tile').count()
                        for index in range(tile_count):
                            link = page.locator('.research-tile').nth(index)
                            target = urlsplit(link.get_attribute('href'))
                            title = link.get_attribute('aria-label').removeprefix('Explore ')
                            link.click()
                            if target.fragment:
                                expect(page.locator('#' + target.fragment)).to_have_attribute('open', '')
                            else:
                                expect(page.locator('h1')).to_have_text(title)
                                page.goto(origin + base + '/', wait_until='networkidle')
                        for detail in page.locator('.chart-details').all():
                            detail.locator('summary').click()
                            assert detail.locator('table').is_visible()
                            with page.expect_download() as download:
                                detail.locator('a[download]').click()
                            assert download.value.suggested_filename.endswith('.csv')
                            detail.locator('summary').click()
                        page.goto(origin + base + '/', wait_until='networkidle')
                        page.keyboard.press('Tab')
                        assert page.locator('.skip-link').evaluate('(el) => el === document.activeElement')
                        page.keyboard.press('Enter')
                        assert page.locator('#main').evaluate('(el) => el === document.activeElement')
                        if width <= 960:
                            page.locator('.mobile-nav summary').focus()
                            page.keyboard.press('Enter')
                            assert page.locator('.mobile-nav nav').is_visible()
                            page.locator('.mobile-nav a', has_text='Research').click()
                            page.goto(origin + base + '/', wait_until='networkidle')
                            assert page.locator('.mobile-nav').get_attribute('open') is None
                        page.locator('a', has_text='Privacy policy').click()
                        assert page.locator('h1').inner_text() == 'Privacy policy'
                        page.goto(origin + base + '/', wait_until='networkidle')
                        page.locator('body').click(position={'x': 1, 'y': 1})
                        if not base and width in (375, 1440):
                            page.screenshot(path=str(artifacts / f'homepage-{width}.png'), full_page=True)
                        assert not errors, errors
                        results.append({'base': base or '/', 'width': width, 'passed': True})
                        page.close()
                    # Core content and native details work without JavaScript.
                    page = browser.new_page(java_script_enabled=False, viewport={'width': 375, 'height': 900})
                    page.goto(origin + base + '/')
                    assert page.locator('.poverty-feature').count() == 1
                    page.locator('.research-tile').first.click()
                    expect(page.locator('h1')).to_have_text('Poverty')
                    page.close()
                finally:
                    server.shutdown(); server.server_close()
        browser.close()
    build()
    (artifacts / 'homepage-browser.json').write_text(json.dumps(results, indent=2))
    print(f'Passed {len(results)} homepage viewport/path combinations, plus two no-JavaScript checks.')


if __name__ == '__main__':
    run()
