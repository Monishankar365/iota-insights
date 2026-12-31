import csv
import hashlib
import json
import unittest
from pathlib import Path
from scripts.build import ROOT, environment, load_data
from scripts.prepare_charts import world_series, temperature_series, svg
from scripts.poverty_chart import poverty_svg


class HomepageTests(unittest.TestCase):
    def setUp(self):
        self.data = load_data()
        self.page = next(p for p in self.data['pages'] if p['url'] == '/')

    def test_every_chart_value_matches_source_snapshot(self):
        expected = {
            'poverty': world_series('poverty.csv', 'Share of population in poverty ($3 a day)', 2024),
            'poverty-historical': world_series('poverty-historical-share.csv', 'Cost of Basic Needs - Share of population in poverty (Estimated)', 2018),
            'inequality': world_series('inequality.csv', 'Gini coefficient (before tax)', 2024),
            'temperature': temperature_series(),
        }
        for chart in self.data['charts']:
            self.assertEqual(chart['points'], expected[chart['id']])
            file = ROOT / chart['csv'].replace('/assets/', 'src/assets/', 1)
            with file.open() as handle:
                values = [{'year': int(r['year']), 'value': float(r['value'])} for r in csv.DictReader(handle)]
            self.assertEqual(values, expected[chart['id']])
            self.assertEqual((ROOT / chart['image'].replace('/assets/', 'src/assets/', 1)).read_text(), svg(chart))

    def test_frozen_raw_files_match_recorded_hashes(self):
        for name, digest in json.loads((ROOT / 'data/source-checksums.json').read_text()).items():
            self.assertEqual(hashlib.sha256((ROOT / 'data/sources' / name).read_bytes()).hexdigest(), digest)

    def test_series_specific_definitions_and_coverage(self):
        charts = {c['id']: c for c in self.data['charts']}
        self.assertEqual(len(charts['poverty']['points']), 35)
        self.assertEqual((ROOT / 'src/assets/data/poverty-mobile.svg').read_text(), poverty_svg(charts['poverty'], compact=True))
        self.assertEqual(len(charts['inequality']['points']), 56)
        self.assertEqual(len(charts['temperature']['points']), 146)
        self.assertEqual(charts['poverty']['points'][-1]['year'], 2024)
        self.assertEqual(charts['temperature']['points'][-1]['year'], 2025)
        self.assertIn('1951–1980', charts['temperature']['note'])
        self.assertIn('2021', charts['poverty']['note'])
        self.assertIn('not an average', charts['inequality']['note'])
        self.assertIn('stroke-dasharray', svg(charts['inequality']))

    def test_home_structure_and_optional_hero_links(self):
        env = environment('/iota-insights-website', ['/', '/privacy/'])
        html = env.get_template('home.html').render(**self.data, page=self.page)
        self.assertEqual(html.count('class="hero-box"'), 3)
        self.assertEqual(html.count('class="research-tile"'), 4)
        self.assertEqual(html.count('class="poverty-feature"'), 1)
        self.assertNotIn('/assets/data/inequality.svg', html)
        self.assertNotIn('/assets/data/temperature.svg', html)
        self.assertIn('43.4%', html)
        self.assertIn('10.1%', html)
        self.assertIn('not one continuous comparison', html)
        self.assertEqual(len(self.data['charts'][1]['points']), 199)
        self.assertIn('/iota-insights-website/publications/#area-poverty', html)
        self.assertNotIn('In the News', html)
        self.assertNotIn('>Updates<', html)
        self.data['home']['hero_boxes'][0]['url'] = None
        html = env.get_template('home.html').render(**self.data, page=self.page)
        self.assertEqual(html.count('<a class="hero-box"'), 2)
        self.assertEqual(html.count('<div class="hero-box"'), 1)


if __name__ == '__main__':
    unittest.main()
