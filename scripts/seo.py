"""Search metadata from published content; no inferred credentials or dates."""
from xml.etree import ElementTree as ET

ORIGIN = 'https://iotainsights.org'


def metadata(page, data):
    site = data['site']
    canonical = ORIGIN + page['url']
    title = page.get('seo_title') or (page['title'] + ' | Iota Insights')
    description = page.get('description') or site['description']
    organization = {'@type': 'Organization', '@id': ORIGIN + '/#organization',
                    'name': 'Iota Insights', 'url': ORIGIN + '/',
                    'logo': ORIGIN + site['logo'], 'description': site['description'],
                    'sameAs': [s['url'] for s in site['social_links'] if s.get('url')]}
    website = {'@type': 'WebSite', '@id': ORIGIN + '/#website', 'url': ORIGIN + '/',
               'name': 'Iota Insights', 'publisher': {'@id': organization['@id']}}
    webpage = {'@type': 'WebPage', '@id': canonical + '#webpage', 'url': canonical,
               'name': title, 'description': description, 'inLanguage': 'en',
               'isPartOf': {'@id': website['@id']}}
    image = ORIGIN + site['logo']
    if page.get('person'):
        person = page['person']
        entity = {'@type': 'Person', '@id': canonical + '#person', 'name': person['name'],
                  'url': canonical, 'jobTitle': person['designation'],
                  'description': ' '.join(person.get('about', [])),
                  'sameAs': [person[k] for k in ('orcid', 'google_scholar', 'scopus', 'web_of_science', 'linkedin', 'website') if person.get(k)]}
        if person.get('photo'):
            image = ORIGIN + person['photo']; entity['image'] = image
        webpage.update({'@type': 'ProfilePage', 'mainEntity': entity})
    elif page['url'] == '/about/':
        webpage.update({'@type': 'AboutPage', 'mainEntity': {'@id': organization['@id']}})
    elif page['url'] in ('/research/', '/publications/', '/people/'):
        webpage['@type'] = 'CollectionPage'
    return {'title': title, 'description': description, 'canonical': canonical, 'image': image,
            'structured_data': {'@context': 'https://schema.org', '@graph': [organization, website, webpage]}}


def discovery_files(target, pages, preview=False):
    if preview:
        (target / 'robots.txt').write_text('User-agent: *\nDisallow: /\n')
        return
    ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')
    ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
    root = ET.Element(ns + 'urlset')
    for page in pages:
        entry = ET.SubElement(root, ns + 'url')
        ET.SubElement(entry, ns + 'loc').text = ORIGIN + page['url']
    ET.ElementTree(root).write(target / 'sitemap.xml', encoding='utf-8', xml_declaration=True)
    (target / 'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: ' + ORIGIN + '/sitemap.xml\n')
