"""Validate the only directory allowed to be published by the Pages workflow."""
import argparse
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ALLOWED = {'.html', '.xml', '.css', '.js', '.svg', '.png', '.jpg', '.jpeg', '.webp', '.ico', '.csv', '.txt', '.woff', '.woff2', '.pdf'}
SECRET_PATTERNS = [rb'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
                   rb'AKIA[0-9A-Z]{16}', rb'gh[pousr]_[A-Za-z0-9]{30,}',
                   rb'sk-[A-Za-z0-9_-]{30,}']


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            if attrs['id'] in self.ids:
                raise ValueError('Duplicate HTML id')
            self.ids.add(attrs['id'])
        for name in ('href', 'src', 'poster'):
            if attrs.get(name): self.links.append(attrs[name])
        if attrs.get('srcset'):
            self.links.extend(item.strip().split()[0] for item in attrs['srcset'].split(','))


def verify(root, base=''):
    root = root.resolve()
    base = '/' + base.strip('/') if base.strip('/') else ''
    if not (root / 'index.html').is_file() or not (root / '.nojekyll').is_file():
        raise ValueError('Missing index.html or .nojekyll')
    pages = {}
    files = []
    for path in root.rglob('*'):
        if path.is_symlink(): raise ValueError('Symlinks are not publishable')
        if not path.is_file(): continue
        relative = path.relative_to(root)
        if path.name != '.nojekyll' and (any(part.startswith('.') for part in relative.parts) or path.suffix.lower() not in ALLOWED):
            raise ValueError(f'Unexpected public file: {relative}')
        data = path.read_bytes()
        if any(re.search(pattern, data) for pattern in SECRET_PATTERNS):
            raise ValueError(f'Potential credential in {relative}; value withheld')
        if path.suffix == '.html':
            text = data.decode()
            if any(marker in text for marker in ('DRAFT MUST NOT APPEAR', 'Synthetic person', 'test-only.pdf')):
                raise ValueError(f'Test content in {relative}')
            page = Page(); page.feed(text); pages[path] = page
        files.append(path)
    for path, page in pages.items():
        for href in page.links:
            url = urlsplit(href)
            if url.scheme or url.netloc: continue
            route = unquote(url.path)
            if not route:
                target = path
            else:
                if not route.startswith(base + '/'):
                    raise ValueError(f'Wrong hosting prefix in {path.relative_to(root)}: {href}')
                target = (root / route[len(base):].lstrip('/')).resolve()
                if root not in target.parents and target != root:
                    raise ValueError('Link escapes public output')
                if target.is_dir(): target /= 'index.html'
            if not target.is_file():
                raise ValueError(f'Missing internal target: {href}')
            if url.fragment and target.suffix == '.html' and unquote(url.fragment) not in pages[target].ids:
                raise ValueError(f'Missing internal anchor: {href}')
    return len(pages), len(files), sum(path.stat().st_size for path in files)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--directory', default='_site')
    parser.add_argument('--base-path', default='')
    args = parser.parse_args()
    pages, files, size = verify(Path(args.directory), args.base_path)
    print(f'Public artifact verified: {pages} pages, {files} files, {size:,} bytes; base={args.base_path or "/"}')
