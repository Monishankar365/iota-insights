"""Verify a published Pages site without generating synthetic production visits.
Usage: python -m tests.deployed_browser https://monishankar365.github.io/iota-insights/
"""
import json
import sys
from pathlib import Path
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright
from scripts.build import load_data, ROOT
from scripts.people import profile_pages


def run(base_url):
    base_url = base_url.rstrip('/')
    parsed = urlsplit(base_url)
    approved = {'https://monishankar365.github.io/iota-insights', 'https://iotainsights.org'}
    if base_url not in approved:
        raise ValueError('Expected an approved deployment URL')
    origin = parsed.scheme + '://' + parsed.netloc
    data = load_data()
    routes = [p['url'] for p in data['pages'] if p['published']] + [p['url'] for p in profile_pages(data)]
    counter = data['visitor_counter']['endpoint'].rstrip('/')
    report = {'url': base_url + '/', 'checks': [], 'counter': {}, 'axe_scans': 0}
    axe_path = Path('/tmp/iota-axe-4.10.3.min.js')
    artifacts = ROOT / 'test-results'; artifacts.mkdir(exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome', headless=True)
        context = browser.new_context(extra_http_headers={'DNT': '1'})
        context.add_init_script("Object.defineProperty(navigator, 'doNotTrack', {get: () => '1'});")
        # Fail closed against unintended counter writes during the automated crawl.
        context.route(counter + '/visit', lambda route: route.abort())
        for width in (375, 1440):
            page = context.new_page()
            page.set_viewport_size({'width': width, 'height': 1000})
            for route in routes:
                errors = []
                def error_handler(error): errors.append(str(error))
                page.on('pageerror', error_handler)
                response = page.goto(base_url + route, wait_until='load', timeout=60000)
                assert response.status == 200, (route, response.status)
                assert page.url.startswith(base_url), ('Unexpected host redirect', page.url)
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (route, width)
                assert page.locator('h1').count() == 1
                for img in page.locator('img').all():
                    img.scroll_into_view_if_needed(); img.evaluate('image => image.decode()')
                assert page.locator('[data-visitor-counter]').count() == (1 if route == '/about/' else 0)
                assert not errors, (route, errors)
                if axe_path.is_file():
                    page.add_script_tag(path=str(axe_path))
                    violations = page.evaluate("async()=> (await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','best-practice']}})).violations")
                    assert not violations, (route, width, [v['id'] for v in violations])
                    report['axe_scans'] += 1
                page.remove_listener('pageerror', error_handler)
                report['checks'].append({'route': route, 'width': width})
            page.goto(base_url + '/publications/')
            page.get_by_role('searchbox').fill('food security')
            assert page.locator('[data-publication]:visible').count() > 0
            page.get_by_role('searchbox').fill('no-match-for-deployment-test')
            assert page.locator('[data-publication]:visible').count() == 0
            page.get_by_role('searchbox').fill('')
            if width == 375:
                page.locator('.mobile-nav summary').focus(); page.keyboard.press('Enter')
                page.get_by_role('navigation', name='Mobile navigation').get_by_role('link', name='People', exact=True).click()
                assert page.url == base_url + '/people/'
            page.close()
            print(f'Verified {len(routes)} live pages at {width}px.', flush=True)
        context.close()
        # Check actual live read-only CORS and POST preflight, not a counted visit.
        api = browser.new_context()
        response = api.request.get(counter + '/counts', headers={'Origin': origin, 'User-Agent': 'Mozilla/5.0'})
        assert response.status == 200 and response.headers.get('access-control-allow-origin') == origin
        counts = response.json()
        preflight = api.request.fetch(counter + '/visit', method='OPTIONS', headers={
            'Origin': origin, 'Access-Control-Request-Method': 'POST', 'Access-Control-Request-Headers': 'content-type'})
        assert preflight.status == 204 and preflight.headers.get('access-control-allow-origin') == origin
        assert 'POST' in preflight.headers.get('access-control-allow-methods', '')
        # Feed the real GET totals into the display path while intercepting writes.
        def readonly_visit(route):
            actual = api.request.get(counter + '/counts', headers={'Origin': origin, 'User-Agent': 'Mozilla/5.0'})
            assert actual.status == 200
            route.fulfill(status=200, content_type='application/json', body=actual.body(), headers={'Access-Control-Allow-Origin': origin})
        api.route(counter + '/visit', readonly_visit)
        page = api.new_page(); page.goto(base_url + '/about/')
        page.locator('[data-visitor-counter]').wait_for(state='visible', timeout=20000)
        code = page.locator('[data-counter-code]').inner_text()
        assert code.startswith('A') and code.endswith('G')
        assert page.locator('[data-visitor-counter]').evaluate('e => e.previousElementSibling.matches(".social-icons")')
        report['counter'] = {'read_only_cors': True, 'post_preflight': True, 'display_code': code,
                             'production_visit_writes': 0, 'previous_year': counts['previousYear'], 'current_year': counts['currentYear']}
        page.screenshot(path=str(artifacts / 'deployed-about.png'), full_page=True)
        api.close(); browser.close()
    (artifacts / 'deployed-site.json').write_text(json.dumps(report, indent=2) + '\n')
    print(f'PASS: {len(report["checks"])} live page checks, images, search, mobile navigation and read-only counter integration.')


if __name__ == '__main__': run(sys.argv[1])
