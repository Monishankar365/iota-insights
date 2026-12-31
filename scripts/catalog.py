"""Shared catalog validation and presentation. No online lookup or invented records."""
import re
from pathlib import Path
from urllib.parse import quote, urlsplit, unquote

RESEARCH_STATUSES = [
    ('completed', 'Completed research'),
    ('ongoing', 'Ongoing research'),
    ('working-paper', 'Working papers'),
    ('in-press', 'In-press papers'),
]


def citation(record):
    if record.get('citation'):
        return record['citation']
    parts = []
    if record.get('authors'):
        parts.append(', '.join(record['authors']))
    if record.get('year'):
        parts.append(f'({record["year"]}).')
    parts.append(record['title'].rstrip('.') + '.')
    if record.get('journal'):
        journal = record['journal']
        if record.get('volume'):
            journal += ', ' + record['volume']
        if record.get('issue'):
            journal += '(' + record['issue'] + ')'
        if record.get('pages'):
            journal += ', ' + record['pages']
        parts.append(journal.rstrip('.') + '.')
    if record.get('doi'):
        parts.append('https://doi.org/' + record['doi'])
    return ' '.join(parts)


def doi_url(value):
    return 'https://doi.org/' + quote(value, safe='/')


def validate_catalog(data, root):
    category_ids = {c['id'] for c in data['categories']}
    pub_ids = {p['id'] for p in data['publications']}
    for name in ('publications', 'research'):
        for record in data[name]:
            label = f'{name}/{record["id"]}'
            if not isinstance(record.get('published', False), bool):
                raise ValueError(f'{label}: published must be true or false')
            if not record.get('published'):
                continue
            if not isinstance(record.get('title'), str) or not record['title'].strip():
                raise ValueError(f'{label}: title is required')
            areas = record.get('categories')
            if not isinstance(areas, list) or not areas or any(a not in (category_ids | ({'other'} if name == 'publications' else set())) for a in areas):
                raise ValueError(f'{label}: select at least one known category')
            if len(areas) != len(set(areas)):
                raise ValueError(f'{label}: duplicate category')
            for field in ('description', 'abstract', 'journal', 'volume', 'issue', 'pages', 'citation'):
                if record.get(field) is not None and not isinstance(record[field], str):
                    raise ValueError(f'{label}: {field} must be plain text')
            if name == 'publications':
                authors = record.get('authors')
                if not isinstance(authors, list) or not authors or any(not isinstance(a, str) or not a.strip() for a in authors):
                    raise ValueError(f'{label}: authors must be a nonempty list of names')
                year = record.get('year')
                if year is not None and (type(year) is not int or not 1000 <= year <= 9999):
                    raise ValueError(f'{label}: year must be a four-digit integer or null')
            else:
                if record.get('status') not in dict(RESEARCH_STATUSES):
                    raise ValueError(f'{label}: invalid research status')
                if not record.get('description', '').strip():
                    raise ValueError(f'{label}: description is required')
                references = record.get('publication_ids', [])
                if not isinstance(references, list) or any(p not in pub_ids for p in references):
                    raise ValueError(f'{label}: publication_ids must reference existing records')
            if record.get('doi') and (not isinstance(record['doi'], str) or not re.fullmatch(r'10\.\d{4,9}/\S+', record['doi'])):
                raise ValueError(f'{label}: use a DOI identifier, not a URL')
            for field in ('external_url', 'pdf'):
                value = record.get(field)
                if not value:
                    continue
                if not isinstance(value, str):
                    raise ValueError(f'{label}: {field} must be a URL or null')
                parsed = urlsplit(value)
                if parsed.scheme == 'https' and parsed.netloc and not parsed.username:
                    continue
                if field == 'pdf' and value.startswith('/assets/papers/') and value.lower().endswith('.pdf'):
                    path = (root / 'src' / unquote(value).lstrip('/')).resolve()
                    papers = (root / 'src/assets/papers').resolve()
                    if papers not in path.parents or not path.is_file() or path.read_bytes()[:5] != b'%PDF-':
                        raise ValueError(f'{label}: local PDF is missing or invalid')
                else:
                    raise ValueError(f'{label}: use HTTPS links or a local /assets/papers/*.pdf')


def prepare_catalog(data):
    """Filter drafts once so templates and filters cannot accidentally reveal them."""
    data['catalog_publications'] = sorted(
        [dict(p, year=p.get('year')) for p in data['publications'] if p.get('published')],
        key=lambda p: (-(p.get('year') if type(p.get('year')) is int else 0), str(p.get('title', '')).casefold()))
    data['publication_sections'] = [
        dict(id=area['id'], title=area['title'], records=[
            p for p in data['catalog_publications'] if area['id'] in p.get('categories', [])
        ]) for area in data['categories'] + [{'id': 'other', 'title': 'Public Health and Others'}]
    ]
    data['catalog_research'] = [r for r in data['research'] if r.get('published')]
    data['research_statuses'] = RESEARCH_STATUSES
    data['publication_years'] = sorted({p['year'] for p in data['catalog_publications'] if type(p.get('year')) is int}, reverse=True)
    return data
