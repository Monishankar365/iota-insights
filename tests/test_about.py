import copy
import unittest
from scripts.build import load_data, environment


class AboutTests(unittest.TestCase):
    def setUp(self):
        self.data = load_data()
        self.page = next(p for p in self.data['pages'] if p['url'] == '/about/')
        self.env = environment('/project', [p['url'] for p in self.data['pages']])

    def render(self, data=None):
        return self.env.get_template(self.page['template']).render(**(data or self.data), page=self.page)

    def test_sections_categories_navigation_and_contact(self):
        html = self.render()
        for heading in ('Mission', 'Vision', 'Objectives', 'Research philosophy', 'Interdisciplinary approach'):
            self.assertIn(f'<h2>{heading}</h2>', html)
        for category in self.data['categories']:
            self.assertIn('href="/project' + '/publications/#area-' + category['id'] + '"', html)
        self.assertIn('href="/project/about/" aria-current="page"', html)
        self.assertIn('href="#contact"', html)
        self.assertIn('id="contact"', html)
        self.assertIn('mailto:info@iotainsights.org', html)
        self.assertIn('mailto:collaboration@iotainsights.org', html)
        self.assertIn('mailto:research@iotainsights.org', html)
        self.assertNotIn('Address subject to confirmation.', html)

    def test_confirmed_footer_details_and_escaping(self):
        data = copy.deepcopy(self.data)
        data['site'].update(contact_email='contact@example.org', collaboration_emails=['research@example.org'], location_confirmed=True)
        for social in data['site']['social_links']:
            social['url'] = 'https://example.org/'
        data['about']['mission'] = '<script>test</script>'
        html = self.render(data)
        self.assertIn('href="mailto:contact@example.org"', html)
        self.assertIn('href="mailto:research@example.org"', html)
        self.assertNotIn('email to be confirmed', html)
        self.assertNotIn('Social links to be confirmed', html)
        self.assertNotIn('Address subject to confirmation', html)
        self.assertIn('&lt;script&gt;test&lt;/script&gt;', html)
