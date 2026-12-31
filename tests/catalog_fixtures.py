"""Synthetic test-only records. Never add these to src/data or the real build."""
import copy
from scripts.catalog import prepare_catalog


def fixture_data(data):
    data = copy.deepcopy(data)
    data['publications'] = [
        {'id': 'test-alpha', 'published': True, 'title': 'Synthetic Alpha — test only',
         'authors': ['Fixture Author A'], 'year': 2024, 'journal': 'Test Journal',
         'volume': '2', 'issue': '1', 'pages': '10–20',
         'abstract': 'Synthetic resilience abstract for automated testing only.',
         'categories': ['poverty', 'inequality'], 'doi': '10.0000/test-alpha',
         'external_url': 'https://example.org/test-alpha', 'pdf': '/assets/papers/test-only.pdf'},
        {'id': 'test-beta', 'published': True, 'title': 'Synthetic Beta — test only',
         'authors': ['Fixture Author B'], 'year': 2020, 'categories': ['climate-sustainability']},
        {'id': 'test-gamma', 'published': True, 'title': 'Synthetic Gamma — test only',
         'authors': ['Fixture Author C'], 'year': None, 'categories': ['hunger-food-security'],
         'citation': 'Explicit synthetic citation, used only in tests.'},
        {'id': 'test-draft', 'published': False, 'title': 'DRAFT MUST NOT APPEAR',
         'categories': ['poverty'], 'year': 2099},
    ]
    data['research'] = [dict(id='test-' + status, title='Synthetic ' + status,
                             description='Test-only research description.', categories=['poverty'],
                             status=status, published=True, publication_ids=['test-alpha', 'test-draft'])
                        for status in ['completed', 'ongoing', 'working-paper', 'in-press']]
    data['research'].append({'id': 'test-research-draft', 'published': False, 'title': 'DRAFT MUST NOT APPEAR'})
    return prepare_catalog(data)


def pdf_bytes():
    # Minimal valid one-page PDF for local download testing, not a publication.
    stream = b'BT /F1 12 Tf 50 750 Td (Synthetic test fixture only) Tj ET'
    objects = [b'<< /Type /Catalog /Pages 2 0 R >>',
               b'<< /Type /Pages /Kids [3 0 R] /Count 1 >>',
               b'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>',
               b'<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>',
               b'<< /Length ' + str(len(stream)).encode() + b' >>\nstream\n' + stream + b'\nendstream']
    result = b'%PDF-1.4\n'
    offsets = [0]
    for number, obj in enumerate(objects, 1):
        offsets.append(len(result))
        result += str(number).encode() + b' 0 obj\n' + obj + b'\nendobj\n'
    start = len(result)
    result += b'xref\n0 6\n0000000000 65535 f \n'
    for offset in offsets[1:]:
        result += f'{offset:010d} 00000 n \n'.encode()
    return result + b'trailer\n<< /Size 6 /Root 1 0 R >>\nstartxref\n' + str(start).encode() + b'\n%%EOF\n'
