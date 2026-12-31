import copy
import unittest
from scripts.build import environment, load_data, normalize_base, site_url, validate


class FoundationTests(unittest.TestCase):
    def setUp(self):
        self.data = load_data()
        self.env = environment("/iota-insights-website", ["/", "/research/poverty/"])
        self.context = dict(self.data, page={"title": "Test", "url": "/"})

    def test_templates_compile_and_preview_renders(self):
        for name in self.env.list_templates():
            self.env.get_template(name)
        result = self.env.get_template("preview.html").render(**self.context)
        self.assertIn('/iota-insights-website/assets/css/site.css', result)
        self.assertNotIn('href="/people/"', result)

    def test_url_prefix_and_unsafe_urls(self):
        self.assertEqual(site_url('/people/a/', '/project'), '/project/people/a/')
        self.assertEqual(site_url('https://example.org/', '/project'), 'https://example.org/')
        self.assertEqual(normalize_base('/project/'), '/project')
        for value in ['javascript:alert(1)', '//example.org', '/../private', 'relative/path']:
            with self.assertRaises(ValueError):
                site_url(value)
        with self.assertRaises(ValueError):
            normalize_base('../bad')

    def test_text_escaped_and_optional_publication_links_hidden(self):
        module = self.env.get_template('components.html').make_module(self.context)
        result = str(module.publication({'title': '<script>alert(1)</script>'}))
        self.assertIn('&lt;script&gt;', result)
        self.assertNotIn('<a ', result)

    def test_draft_cards_hidden(self):
        module = self.env.get_template('components.html').make_module(self.context)
        self.assertEqual(str(module.person_card({'published': False})).strip(), '')

    def test_profile_optional_fields_and_publications(self):
        # Synthetic fixture, used only in tests; never written to site data or public output.
        person = {'id': 'fixture', 'published': True, 'name': 'Test fixture',
                  'photo': '/assets/images/logo.png', 'designation': 'Test role', 'interests': ['Test']}
        context = dict(self.context, page={'title': 'Test', 'url': '/', 'person': person})
        html = self.env.get_template('layouts/profile.html').render(**context)
        self.assertNotIn('Google Scholar', html)
        self.assertNotIn('Download CV', html)
        self.assertIn('Test fixture', html)

    def test_validation_rejects_incomplete_live_records_and_bad_categories(self):
        data = copy.deepcopy(self.data)
        data['people'] = [{'id': 'fixture', 'published': True}]
        with self.assertRaises(ValueError):
            validate(data)
        data['people'] = []
        data['publications'] = [{'id': 'fixture', 'categories': ['unknown']}]
        with self.assertRaises(ValueError):
            validate(data)

    def test_routes_are_unique_and_cannot_escape_output(self):
        data = copy.deepcopy(self.data)
        for routes in [['/../'], ['/research/', '/research/']]:
            data['pages'] = [{'url': route} for route in routes]
            with self.assertRaises(ValueError):
                validate(data)

    def test_text_color_contrast(self):
        def luminance(color):
            values = [int(color[i:i+2], 16) / 255 for i in (0, 2, 4)]
            values = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in values]
            return sum(a*b for a, b in zip(values, [.2126, .7152, .0722]))
        for foreground, background in [('062b4f', 'ffffff'), ('172b3a', 'ffffff'),
                                      ('526472', 'ffffff'), ('06736e', 'ffffff'), ('06736e', 'f3f6f7'),
                                      ('6dd4c7', '062b4f'), ('172b3a', 'f3f6f7')]:
            a, b = sorted([luminance(foreground), luminance(background)])
            self.assertGreaterEqual((b + .05) / (a + .05), 4.5)


if __name__ == '__main__':
    unittest.main()
