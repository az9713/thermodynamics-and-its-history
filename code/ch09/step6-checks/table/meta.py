"""Print archive.org metadata and page-number map of an item.  Usage: meta.py ID [pagenum ...]"""
import sys, json, urllib.request
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36'}
def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
ident = sys.argv[1]
m = json.loads(get(f'https://archive.org/metadata/{ident}'))
md = m['metadata']
print('title:', md.get('title'), '| date:', md.get('date'), '| imagecount:', md.get('imagecount'), '| publisher:', md.get('publisher'))
print('files:', [f['name'] for f in m['files'] if f['name'].endswith(('json', 'pdf', 'txt'))][:12])
try:
    d = json.loads(get(f'https://archive.org/download/{ident}/{ident}_page_numbers.json'))
    pages = d['pages']
    print('page_numbers entries:', len(pages))
    want = set(sys.argv[2:])
    for p in pages:
        if str(p.get('pageNumber')) in want:
            print(p)
except Exception as e:
    print('no page_numbers:', e)
print('PASS')
