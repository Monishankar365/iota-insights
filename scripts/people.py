"""Validate real researcher content and derive static profile routes."""
from urllib.parse import urlsplit


def profile_pages(data):
    return [dict(url=f"/people/{p['id']}/", template='layouts/profile.html',
                 title=p['name'], description=f"{p['name']} — {p['designation']}",
                 published=True, person_id=p['id'], person=p)
            for p in data['people'] if p.get('published') is True]


def validate_people(data, root):
    counts = {'leadership': 0, 'team': 0}
    publications = {p['id'] for p in data['publications']}
    routes = {p['url'] for p in data['pages']}
    for person in data['people']:
        if not isinstance(person.get('published'), bool):
            raise ValueError('People: published must be true or false')
        if not person['published']:
            continue
        group = person.get('group')
        if group not in counts:
            raise ValueError('People: group must be leadership or team')
        counts[group] += 1
        required = ('name', 'designation') if group == 'leadership' and person.get('photo_pending') is True else ('name', 'designation', 'photo')
        for key in required:
            if not isinstance(person.get(key), str) or not person[key].strip():
                raise ValueError(f'People: missing {key}')
        for key in ('interests', 'about', 'selected_publications'):
            values = person.get(key, [])
            if not isinstance(values, list) or any(not isinstance(v, str) or not v.strip() for v in values):
                raise ValueError(f'People: invalid {key}')
        if not set(person.get('selected_publications', [])).issubset(publications):
            raise ValueError('People: unknown selected publication')
        if person.get('affiliation') is not None and not isinstance(person['affiliation'], str):
            raise ValueError('People: affiliation must be text')
        for section in person.get('additional_sections', []):
            if not isinstance(section, dict) or any(not isinstance(section.get(k), str) or not section[k].strip() for k in ('title', 'text')):
                raise ValueError('People: additional sections require title and text')
        for key in ('photo', 'photo_card', 'cv', 'google_scholar', 'orcid', 'scopus', 'web_of_science', 'linkedin', 'website'):
            value = person.get(key)
            if not value:
                continue
            if not isinstance(value, str):
                raise ValueError(f'People: invalid {key} URL')
            parsed = urlsplit(value)
            if parsed.scheme == 'https' and parsed.netloc and not parsed.username:
                continue
            folder = 'images' if key in ('photo', 'photo_card') else 'cv'
            prefix = f'/assets/{folder}/'
            if key not in ('photo', 'photo_card', 'cv') or not value.startswith(prefix) or parsed.query or parsed.fragment:
                raise ValueError(f'People: {key} needs HTTPS or an appropriate local asset')
            asset = (root / 'src' / value.lstrip('/')).resolve()
            allowed = (root / 'src/assets' / folder).resolve()
            if allowed not in asset.parents or not asset.is_file():
                raise ValueError(f'People: missing or unsafe {key} asset')
            if key == 'cv' and (asset.suffix.lower() != '.pdf' or not asset.read_bytes().startswith(b'%PDF-')):
                raise ValueError('People: CV must be a PDF')
        if f"/people/{person['id']}/" in routes:
            raise ValueError('People: profile routes are automatic; remove duplicate manifest entry')
    if counts['leadership'] > 5 or counts['team'] > 10:
        raise ValueError('People: maximum 5 leadership and 10 team members')
