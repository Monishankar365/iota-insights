"""People behavior with explicitly synthetic, isolated fixtures."""
import copy
import tempfile
import unittest
import json
import shutil
from unittest.mock import patch
from pathlib import Path
from scripts import build as builder
from scripts.build import load_data, environment, validate
from scripts.people import profile_pages, validate_people
from tests.catalog_fixtures import pdf_bytes


def populated(data):
    data = copy.deepcopy(data)
    data['people'] = [dict(id=f'test-person-{i}', published=True,
        group='leadership' if i < 5 else 'team', name=f'Synthetic person {i}',
        designation='Test role only', photo='/assets/images/test.svg',
        interests=['Synthetic interest'], about=['Test biography only.'],
        affiliation='Test affiliation', cv='/assets/cv/test.pdf',
        google_scholar='https://example.org/scholar', orcid='https://example.org/orcid',
        linkedin='https://example.org/linkedin', website='https://example.org/website',
        additional_sections=[{'title':'Test section','text':'Test detail.'}]) for i in range(15)]
    data['people'].append({'id':'test-draft','published':False})
    return data


def assets(root):
    for folder in ('images', 'cv'):
        (root / 'src/assets' / folder).mkdir(parents=True, exist_ok=True)
    (root / 'src/assets/images/test.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" width="600" height="750"><rect width="600" height="750" fill="#526472"/><text x="30" y="200" fill="white">TEST ONLY</text></svg>')
    (root / 'src/assets/cv/test.pdf').write_bytes(pdf_bytes())


class PeopleTests(unittest.TestCase):
    def test_unpublishing_removes_generated_profile(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shutil.copytree(builder.ROOT / 'src', root / 'src')
            assets(root)
            people = populated(load_data())['people'][:1]
            source = root / 'src/data/people.json'
            source.write_text(json.dumps(people))
            with patch.object(builder, 'ROOT', root):
                builder.build()
                profile = root / '_site/people/test-person-0/index.html'
                self.assertTrue(profile.is_file())
                people[0]['published'] = False
                source.write_text(json.dumps(people))
                builder.build()
                self.assertFalse(profile.exists())

    def test_supplied_team_and_unused_drafts(self):
        data=load_data()
        self.assertGreaterEqual(len(data['people']),9)
        self.assertTrue(all(p['name'] for p in data['people']))
        self.assertEqual([p['title'] for p in profile_pages(data)], ['Monishankar Sarkar', 'Subrata Paul', 'Joydeb Garai', 'Fahmida Akter Oni', 'Sanjana Labiba', 'Israt Jahan Shammu', 'Zannatul Ferdous Zerin', 'Sohanur Rahman', 'Fariha Tashnim Oishy', 'Afsana Rahman', 'Rodmila Zaman'])
        self.assertNotIn('sajia-tonny', [p['id'] for p in data['people']])
        validate(data)

    def test_leadership_portrait_pending(self):
        data=load_data()
        leader=next(p for p in data['people'] if p['id']=='monishankar-sarkar')
        self.assertFalse(leader['photo_pending'])
        self.assertTrue(leader['photo'])
        leader['photo_pending']=True
        leader['photo']=None
        validate_people(data,builder.ROOT)
        env=environment('',[p['url'] for p in profile_pages(data)])
        page=next(p for p in profile_pages(data) if p['person_id']==leader['id'])
        html=env.get_template('layouts/profile.html').render(**data,page=page)
        self.assertIn('profile-layout-text',html)
        self.assertNotIn('class="profile-photo"',html)
        self.assertIn(leader['about'][0],html)
        bad=copy.deepcopy(data)
        next(p for p in bad['people'] if p['id']==leader['id'])['photo_pending']=False
        with self.assertRaises(ValueError): validate_people(bad,builder.ROOT)

    def test_capacity_assets_and_fields(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); assets(root); data=populated(load_data())
            validate_people(data,root)
            for key,value in [('group','unknown'),('name',' '),('interests','invalid'),('cv','/assets/cv/missing.pdf'),('website','javascript:alert(1)'),('selected_publications',['missing']),('photo','/assets/images/../../secret')]:
                bad=copy.deepcopy(data); bad['people'][0][key]=value
                with self.assertRaises(ValueError, msg=key): validate_people(bad,root)
            for group in ('leadership','team'):
                bad=copy.deepcopy(data); p=copy.deepcopy(bad['people'][0]);p.update(id='extra',group=group);bad['people'].append(p)
                with self.assertRaises(ValueError): validate_people(bad,root)

    def test_profiles_cards_and_optional_content(self):
        data=populated(load_data()); pages=profile_pages(data)
        self.assertEqual(len(pages),15)
        env=environment('/project',['/people/']+[p['url'] for p in pages])
        page=next(p for p in data['pages'] if p['url']=='/people/')
        html=env.get_template(page['template']).render(**data,page=page)
        self.assertEqual(html.count('class="person-card"'),15)
        self.assertEqual(html.count('href="/project/people/test-person-0/"'),2)
        self.assertNotIn('test-draft',html)
        person=pages[0]['person']; person['name']='<script>unsafe</script>'
        html=env.get_template('layouts/profile.html').render(**data,page=pages[0])
        for text in ['Test biography','Test affiliation','Google Scholar','ORCID','LinkedIn','Personal website','Download CV','Test detail','&lt;script&gt;']:
            self.assertIn(text,html)
        person['selected_publications']=['draft-paper']
        data['publications']=[dict(id='draft-paper',published=False)]
        for key in ('google_scholar','orcid','linkedin','website','cv','about','additional_sections'):
            person.pop(key,None)
        html=env.get_template('layouts/profile.html').render(**data,page=pages[0])
        for text in ['Google Scholar','Download CV','Selected publications','<h2>About</h2>']:
            self.assertNotIn(text,html)
        data['publications']=[dict(id='draft-paper',published=True,title='Synthetic selected publication')]
        html=env.get_template('layouts/profile.html').render(**data,page=pages[0])
        self.assertIn('Synthetic selected publication',html)

if __name__=='__main__': unittest.main()
