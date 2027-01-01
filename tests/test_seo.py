import json
import unittest
from pathlib import Path
from html.parser import HTMLParser
from xml.etree import ElementTree as ET
from scripts.build import build, load_data, environment
from scripts.seo import metadata

class Head(HTMLParser):
    def __init__(self):
        super().__init__(); self.canonical=[]; self.metadata={}; self.json_text=''; self.in_json=False; self.title=''; self.in_title=False
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='link' and a.get('rel')=='canonical': self.canonical.append(a['href'])
        if tag=='meta': self.metadata[a.get('name',a.get('property'))]=a.get('content')
        if tag=='script' and a.get('type')=='application/ld+json': self.in_json=True
        if tag=='title': self.in_title=True
    def handle_endtag(self,tag):
        if tag=='script': self.in_json=False
        if tag=='title': self.in_title=False
    def handle_data(self,data):
        if self.in_json:self.json_text+=data
        if self.in_title:self.title+=data

class SeoTests(unittest.TestCase):
    def test_discovery_and_metadata(self):
        root=build(); titles=set(); canonicals=set()
        for file in root.rglob('*.html'):
            h=Head();h.feed(file.read_text())
            self.assertEqual(len(h.canonical),1)
            self.assertTrue(h.canonical[0].startswith('https://iotainsights.org/'))
            self.assertNotIn(h.title,titles);titles.add(h.title);canonicals.add(h.canonical[0])
            self.assertTrue(h.metadata['description'])
            self.assertEqual(h.metadata['og:url'],h.canonical[0])
            self.assertEqual(json.loads(h.json_text)['@graph'][-1]['url'],h.canonical[0])
        sitemap={e.text for e in ET.parse(root/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
        self.assertEqual(sitemap,canonicals)
        self.assertIn('Sitemap: https://iotainsights.org/sitemap.xml',(root/'robots.txt').read_text())
        self.assertNotIn('lastmod',(root/'sitemap.xml').read_text())
    def test_json_script_escaping(self):
        data=load_data();page=dict(data['pages'][0]);page['description']='</script><script>alert(1)</script>'
        html=environment().get_template(page['template']).render(**data,page=page)
        self.assertNotIn('<script>alert(1)</script>',html)
        h=Head();h.feed(html);self.assertEqual(json.loads(h.json_text)['@graph'][-1]['description'],page['description'])
    def test_preview_excluded(self):
        root=build(preview=True)
        h=Head();h.feed((root/'index.html').read_text())
        self.assertEqual(h.metadata['robots'],'noindex, nofollow')
        self.assertEqual(h.canonical,[])
        self.assertFalse((root/'sitemap.xml').exists())
        self.assertIn('Disallow: /',(root/'robots.txt').read_text())
