"""Find regex hits in an IA djvu.txt and print the LEAF number (form-feed counted) and the line.
Usage: findpages.py FILE REGEX [context_chars]   (leaf = 1-based count of form feeds + 1)"""
import sys, re
path, rx = sys.argv[1], sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 110
txt = open(path, encoding='utf-8', errors='replace').read()
pages = txt.split('\f')
print('pages in file:', len(pages))
n = 0
for i, pg in enumerate(pages, start=1):
    flat = re.sub(r'\s+', ' ', pg)
    for m in re.finditer(rx, flat):
        a, b = max(0, m.start() - ctx), min(len(flat), m.end() + ctx)
        print(f'leaf~{i}: ...{flat[a:b]}...')
        n += 1
print('hits', n)
print('PASS')
