import copy
import tempfile
import unittest
from pathlib import Path
from scripts.build import load_data, environment, validate
from scripts.catalog import citation, prepare_catalog, validate_catalog
from tests.catalog_fixtures import fixture_data, pdf_bytes


class CatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = fixture_data(load_data())
        self.temp = tempfile.TemporaryDirectory(prefix='iota-catalog-unit-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.pdf = self.root / 'src/assets/papers/test-only.pdf'
        self.pdf.parent.mkdir(parents=True)
        self.pdf.write_bytes(pdf_bytes())
        self.env = environment('/project', [p['url'] for p in self.data['pages']])

    def test_valid_records_and_pdf(self):
        validate_catalog(self.data, self.root)

    def test_all_four_research_statuses_render_and_drafts_stay_hidden(self):
        category = self.data['categories'][0]
        page = {'url': category['url'], 'category': category, 'title': category['title']}
        html = self.env.get_template('layouts/research-category.html').render(**self.data, page=page)
        for label in ['Completed research', 'Ongoing research', 'Working papers', 'In-press papers']:
            self.assertIn(label, html)
        self.assertNotIn('DRAFT MUST NOT APPEAR', html)
        self.assertNotIn('#publication-test-draft', html)
        self.assertIn('/project/publications/#publication-test-alpha', html)

    def test_empty_status_sections_and_unavailable_links_hidden(self):
        data = prepare_catalog(dict(self.data, research=[], publications=[]))
        category = data['categories'][0]
        page = {'url': category['url'], 'category': category, 'title': category['title']}
        html = self.env.get_template('layouts/research-category.html').render(**data, page=page)
        self.assertIn('No research entries listed yet', html)
        self.assertNotIn('class="research-entry"', html)
        self.assertNotIn('class="research-status"', html)
        module = self.env.get_template('components.html').make_module(dict(self.data, page=page))
        html = str(module.publication(self.data['publications'][1], True))
        self.assertNotIn('<a ', html)

    def test_publication_metadata_citation_links_and_draft_suppression(self):
        page = {'url': '/publications/', 'title': 'Publications'}
        html = self.env.get_template('layouts/publications.html').render(**self.data, page=page)
        self.assertIn('Synthetic resilience', html)
        self.assertIn('<cite>Test Journal</cite>, 2(1), 10–20.', html)
        self.assertIn('https://doi.org/10.0000/test-alpha', html)
        self.assertIn('/project/assets/papers/test-only.pdf', html)
        self.assertIn('https://example.org/test-alpha', html)
        self.assertIn('Explicit synthetic citation', html)
        self.assertNotIn('DRAFT MUST NOT APPEAR', html)
        self.assertNotIn('2099', html)

    def test_invalid_metadata_is_rejected(self):
        for field, value in [('authors', []), ('categories', []), ('year', '2020'),
                             ('doi', 'https://doi.org/10.1234/no'), ('external_url', 'javascript:alert(1)'),
                             ('pdf', '/assets/papers/missing.pdf'), ('published', 'true')]:
            data = copy.deepcopy(self.data)
            data['publications'][0][field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                validate_catalog(data, self.root)

    def test_invalid_status_and_unknown_publication_references_rejected(self):
        for field, value in [('status', 'invented'), ('publication_ids', ['missing'])]:
            data = copy.deepcopy(self.data)
            data['research'][0][field] = value
            with self.assertRaises(ValueError):
                validate_catalog(data, self.root)

    def test_synthetic_fixtures_never_enter_real_content(self):
        data = load_data()
        for record in data['research'] + data['publications']:
            self.assertFalse(record['id'].startswith('test-'))
            self.assertNotIn('— test only', record.get('title', ''))


if __name__ == '__main__':
    unittest.main()
