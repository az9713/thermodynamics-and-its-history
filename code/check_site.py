"""Validate the Pages artifact, including search targets and local assets."""
from collections import Counter
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path('_site').resolve()


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids = Counter()
        self.links = []
        self.dark = False
        self.feed(file.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            self.ids[values['id']] += 1
        if tag == 'meta' and values.get('name') == 'color-scheme':
            self.dark = 'dark' in values.get('content', '')
        for attr in ['href','src','action']:
            if attr in values:
                self.links.append(values[attr])


pages = {path: Page(path) for path in root.rglob('*.html')}
for path, page in pages.items():
    if not page.dark:
        raise ValueError(f'No dark mode in {path}')
    duplicates = [key for key, count in page.ids.items() if count != 1]
    if duplicates:
        raise ValueError(f'Duplicate IDs in {path}: {duplicates[:4]}')
    for link in page.links:
        url = urlsplit(link)
        if url.scheme in ['https','http','mailto']:
            continue
        target = (path.parent / unquote(url.path)).resolve() if url.path else path
        if target.is_dir():
            target /= 'index.html'
        if url.scheme or not target.is_relative_to(root) or not target.is_file():
            raise ValueError(f'Missing or unsafe local link in {path}: {link}')
        if url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
            raise ValueError(f'Unresolved anchor in {path}: {link}')

count = 0
for n in range(1,40):
    page = pages[root / f'ch{n:02}/chapter{n:02}.html']
    rows = json.loads((root / f'reader/index-{n}.json').read_text())
    if not rows or any(anchor not in page.ids or not label or not text for anchor,label,text in rows):
        raise ValueError(f'Search target missing in Chapter {n}')
    count += len(rows)
print(f'Validated {len(pages)} pages and {count:,} indexed passages')
