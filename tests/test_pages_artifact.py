import tempfile
import unittest
from pathlib import Path
from scripts.verify_pages_artifact import verify


class PagesArtifactTests(unittest.TestCase):
    def test_project_links_and_private_file_rejection(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / '.nojekyll').touch()
            (root / 'index.html').write_text('<h1 id="main">Site</h1><a href="/iota-insights/#main">Home</a>')
            self.assertEqual(verify(root, '/iota-insights')[0], 1)
            with self.assertRaises(ValueError): verify(root, '/wrong-prefix')
            for name in ['.env', 'CNAME', 'secret.json', 'database.sql']:
                (root / name).write_text('private test fixture')
                with self.assertRaises(ValueError): verify(root, '/iota-insights')
                (root / name).unlink()
            (root / 'index.html').write_text('<a href="/iota-insights/#missing">Broken</a>')
            with self.assertRaises(ValueError): verify(root, '/iota-insights')
