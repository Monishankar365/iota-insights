"""Optional browser verification: uses installed Chrome; no browser download."""
import functools
import http.server
import json
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright
from scripts.build import ROOT, build


def run():
    results = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome", headless=True)
        for base in ("", "/iota-insights-website"):
            build(preview=True, base=base)
            handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT / '_preview'))
            server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                for width in (320, 375, 768, 1024, 1440):
                    page = browser.new_page(viewport={'width': width, 'height': 1000})
                    errors = []
                    page.on('pageerror', lambda error: errors.append(str(error)))
                    page.on('response', lambda response: errors.append(str(response.status) + ' ' + response.url) if response.status >= 400 else None)
                    page.goto(f'http://127.0.0.1:{server.server_port}{base}/', wait_until='networkidle')
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), f'Overflow at {width}'
                    assert page.locator('.brand img').evaluate('(img) => img.complete && img.naturalWidth > 0')
                    page.keyboard.press('Tab')
                    assert page.locator('.skip-link').evaluate('(el) => el === document.activeElement')
                    page.keyboard.press('Enter')
                    assert page.locator('#main').evaluate('(el) => el === document.activeElement')
                    if width <= 960:
                        page.locator('.mobile-nav summary').focus()
                        page.keyboard.press('Enter')
                        assert page.locator('.mobile-nav').get_attribute('open') is not None
                        assert page.locator('.mobile-nav nav').is_visible()
                    else:
                        assert page.locator('.desktop-nav').is_visible()
                        assert not page.locator('.mobile-nav').is_visible()
                    assert not errors, errors
                    directory = ROOT / 'test-results'
                    directory.mkdir(exist_ok=True)
                    if base == '' and width in (375, 1440):
                        page.screenshot(path=str(directory / f'foundation-{width}.png'), full_page=True)
                    results.append({'base': base or '/', 'width': width, 'passed': True})
                    page.close()
            finally:
                server.shutdown()
                server.server_close()
        browser.close()
    (ROOT / 'test-results/browser.json').write_text(json.dumps(results, indent=2))
    print(f'Passed {len(results)} browser viewport/base-path checks.')


if __name__ == '__main__':
    run()
