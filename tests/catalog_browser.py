"""Research/Publications browser checks. Synthetic records exist only in temp output."""
import functools
import http.server
import json
import shutil
import tempfile
import threading
from pathlib import Path
from urllib.parse import urlsplit, unquote
from playwright.sync_api import sync_playwright, expect
from scripts.build import ROOT, build, load_data, environment
from scripts.catalog import validate_catalog
from tests.catalog_fixtures import fixture_data, pdf_bytes


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def run():
    results = []
    artifacts = ROOT / 'test-results'
    artifacts.mkdir(exist_ok=True)
    data = load_data()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel='chrome', headless=True)
        for base in ('', '/iota-insights-website'):
            build(base=base)
            with tempfile.TemporaryDirectory(prefix='iota-catalog-browser-') as temp:
                root = Path(temp)
                site = root / base.lstrip('/')
                shutil.copytree(ROOT / '_site', site, dirs_exist_ok=True)
                server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(QuietHandler, directory=str(root)))
                threading.Thread(target=server.serve_forever, daemon=True).start()
                origin = f'http://127.0.0.1:{server.server_port}'
                try:
                    for width in (320, 375, 768, 1024, 1440):
                        page = browser.new_page(viewport={'width': width, 'height': 1000})
                        errors = []
                        page.on('pageerror', lambda e: errors.append(str(e)))
                        page.on('response', lambda r: errors.append(f'{r.status}: {r.url}') if r.status >= 400 else None)
                        for route in ['/research/', '/publications/'] + [c['url'] for c in data['categories']]:
                            page.goto(origin + base + route, wait_until='networkidle')
                            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (route, width)
                            assert page.locator('h1').count() == 1
                            assert page.locator('.research-entry, [data-publication]').count() == 0
                            for anchor in page.locator('a[href]').all():
                                parsed = urlsplit(anchor.get_attribute('href'))
                                if parsed.scheme or not parsed.path:
                                    continue
                                path = root / unquote(parsed.path).lstrip('/')
                                if parsed.path.endswith('/'):
                                    path /= 'index.html'
                                assert path.is_file(), str(path)
                            if route == '/research/':
                                assert page.locator('.category-card a').count() == 4
                                assert page.locator('.category-card img').count() == 0
                            if route == '/publications/':
                                assert page.locator('.publication-filters').is_visible()
                                page.locator('#publication-area').select_option('poverty')
                                expect(page.locator('[data-result-count]')).to_contain_text('0 publications · Poverty')
                                page.locator('button[type=reset]').click()
                                expect(page.locator('#publication-area')).to_have_value('')
                            if not base and width in (375, 1440) and route in ['/research/', '/publications/', '/research/poverty/']:
                                filename = route.strip('/').replace('/', '-')
                                page.screenshot(path=str(artifacts / f'{filename}-{width}.png'), full_page=True)
                        page.goto(origin + base + '/')
                        page.locator('.research-tile').first.click()
                        expect(page.locator('h1')).to_have_text('Poverty')
                        page.locator('a', has_text='Publications in this area').click()
                        expect(page.locator('#publication-area')).to_have_value('poverty')
                        assert not errors, errors
                        results.append({'base': base or '/', 'width': width, 'six_pages': 'passed'})
                        page.close()

                    # Exercise populated records without changing any real content or _site file.
                    fixtures = fixture_data(data)
                    fixture_pdf = root / 'src/assets/papers/test-only.pdf'
                    fixture_pdf.parent.mkdir(parents=True)
                    fixture_pdf.write_bytes(pdf_bytes())
                    validate_catalog(fixtures, root)
                    destination = site / 'assets/papers/test-only.pdf'
                    destination.parent.mkdir(parents=True)
                    destination.write_bytes(pdf_bytes())
                    env = environment(base, [p['url'] for p in fixtures['pages']])
                    pub_page = next(p for p in fixtures['pages'] if p['url'] == '/publications/')
                    (site / 'publications/index.html').write_text(env.get_template(pub_page['template']).render(**fixtures, page=pub_page))
                    category = fixtures['categories'][0]
                    research_page = dict(url=category['url'], title=category['title'], category=category)
                    (site / 'research/poverty/index.html').write_text(env.get_template('layouts/research-category.html').render(**fixtures, page=research_page))
                    page = browser.new_page(viewport={'width': 375, 'height': 1000})
                    page.goto(origin + base + '/publications/?area=poverty')
                    expect(page.locator('[data-publication]:visible')).to_have_count(1)
                    expect(page.locator('#publication-area')).to_have_value('poverty')
                    page.locator('button[type=reset]').click()
                    expect(page.locator('[data-publication]:visible')).to_have_count(3)
                    for area in ['poverty', 'inequality', 'hunger-food-security', 'climate-sustainability']:
                        page.locator('#publication-area').select_option(area)
                        expect(page.locator('[data-publication]:visible')).to_have_count(1)
                    page.locator('button[type=reset]').click()
                    page.locator('#publication-search').fill('fixture author b')
                    expect(page.locator('[data-publication]:visible')).to_have_count(1)
                    expect(page.locator('[data-publication]:visible h3')).to_contain_text('Beta')
                    page.locator('#publication-search').fill('resilience')
                    expect(page.locator('[data-publication]:visible h3')).to_contain_text('Alpha')
                    page.locator('#publication-year').select_option('2020')
                    expect(page.locator('[data-filter-empty]')).to_be_visible()
                    page.locator('button[type=reset]').click()
                    expect(page.locator('[data-publication]:visible')).to_have_count(3)
                    page.locator('#publication-sort').select_option('oldest')
                    expect(page.locator('[data-publication]:visible h3').first).to_contain_text('Beta')
                    page.locator('#publication-sort').select_option('title')
                    expect(page.locator('[data-publication]:visible h3').first).to_contain_text('Alpha')
                    page.locator('#publication-year').select_option('undated')
                    expect(page.locator('[data-publication]:visible h3')).to_contain_text('Gamma')
                    page.reload()
                    expect(page.locator('#publication-year')).to_have_value('undated')
                    page.locator('button[type=reset]').click()
                    article = page.locator('#publication-test-alpha')
                    article.locator('summary', has_text='Abstract').click()
                    expect(article).to_contain_text('resilience')
                    article.locator('summary', has_text='Citation').click()
                    expect(article.locator('.citation-text')).to_contain_text('Test Journal, 2(1), 10–20.')
                    expect(article.locator('a', has_text='DOI:')).to_have_attribute('href', 'https://doi.org/10.0000/test-alpha')
                    with page.expect_download() as download:
                        article.locator('a[download]').click()
                    assert download.value.suggested_filename == 'test-only.pdf'
                    assert Path(download.value.path()).read_bytes() == pdf_bytes()
                    assert 'DRAFT MUST NOT APPEAR' not in page.content()
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
                    page.goto(origin + base + '/research/poverty/')
                    assert page.locator('.research-status').count() == 4
                    assert page.locator('.research-entry').count() == 4
                    page.locator('.related-publications a').first.click()
                    expect(page.locator('#publication-test-alpha')).to_be_in_viewport()
                    page.close()
                    nojs = browser.new_page(java_script_enabled=False)
                    nojs.goto(origin + base + '/publications/')
                    assert nojs.locator('[data-publication]:visible').count() == 3
                    assert not nojs.locator('form').is_visible()
                    nojs.locator('#publication-test-alpha summary', has_text='Abstract').click()
                    expect(nojs.locator('#publication-test-alpha details').first).to_have_attribute('open', '')
                    nojs.close()
                finally:
                    server.shutdown(); server.server_close()
        browser.close()
    build()
    (artifacts / 'catalog-browser.json').write_text(json.dumps(results, indent=2))
    print('Passed 60 real-page viewport/path checks, populated-catalog interactions at both bases, and no-JavaScript checks. Synthetic files removed with temporary directories.')


if __name__ == '__main__':
    run()
