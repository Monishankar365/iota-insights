"""Current UI integration checks against the running root preview (no production writes)."""
from playwright.sync_api import sync_playwright


def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='chrome', headless=True)
        context = browser.new_context(viewport={'width': 1440, 'height': 1000})
        context.route('https://iota-visitor-counter.iota-visitor-counter.workers.dev/**', lambda route: route.abort())
        page = context.new_page()
        for path, selector in [('/', '.research-tile'), ('/research/', '.research-category-link'), ('/about/', '.category-card a')]:
            page.goto('http://127.0.0.1:8000' + path)
            links = page.locator('main a[href*="/publications/#area-"]').evaluate_all('(els)=>els.map(e=>e.getAttribute("href"))')
            assert len(links) == 4, (path, links)
            for link in links:
                page.goto('http://127.0.0.1:8000' + link)
                assert page.locator('#' + link.split('#')[1]).count() == 1
        page.goto('http://127.0.0.1:8000/publications/')
        assert page.locator('.publication-area').count() == 5
        search = page.get_by_role('searchbox')
        search.fill('food security')
        assert page.locator('[data-publication]:visible').count() > 0
        search.fill('no-such-paper-xyz')
        assert page.locator('[data-publication]:visible').count() == 0
        assert page.get_by_role('status').inner_text() == 'No matching publications.'
        search.fill('')
        assert page.locator('.publication-area:visible').count() == 5
        page.goto('http://127.0.0.1:8000/people/')
        assert page.locator('.leadership .person-card').count() == 4
        assert page.locator('.research-team .person-card').count() == 7
        assert page.locator('.leadership h3 a').evaluate_all('(els)=>els.every(e=>getComputedStyle(e).textDecorationLine==="none")')
        for href in page.locator('.person-card h3 a').evaluate_all('(els)=>els.map(e=>e.getAttribute("href"))'):
            page.goto('http://127.0.0.1:8000' + href)
            assert page.locator('.prose > p').count() >= 2
            assert page.locator('a[aria-label$="on ORCID"]').count() == 1
        page.set_viewport_size({'width': 375, 'height': 900})
        page.goto('http://127.0.0.1:8000/')
        page.locator('.mobile-nav summary').focus()
        page.keyboard.press('Enter')
        assert page.locator('.mobile-nav').get_attribute('open') is not None
        page.get_by_role('navigation', name='Mobile navigation').get_by_role('link', name='People', exact=True).click()
        assert page.url.endswith('/people/')
        context.close()
        nojs = browser.new_context(java_script_enabled=False)
        page = nojs.new_page()
        page.goto('http://127.0.0.1:8000/publications/')
        assert page.locator('.publication-area').count() == 5
        assert page.locator('[data-publication]').count() >= 18
        assert not page.locator('.publication-search').is_visible()
        nojs.close()
        browser.close()
    print('PASS: category anchors, publication search/reset/no results, 11 profiles, academic links, keyboard mobile navigation, no-JavaScript publications.')


if __name__ == '__main__':
    run()
