"""Download IA page images: python -X utf8 -I dl.py ITEM leaf [leaf ...]  (saves to the scratch folder).
Not a check script: a helper. Prints the saved paths."""
import sys, os, urllib.request, time
S = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch10/volumes/img')
os.makedirs(S, exist_ok=True)
item = sys.argv[1]
size = 'w1300'
for a in sys.argv[2:]:
    if a.startswith('--size='):
        size = a.split('=', 1)[1]
        continue
for a in sys.argv[2:]:
    if a.startswith('--'):
        continue
    n = int(a)
    out = f'{S}/{item}_{n:04d}.jpg'
    if os.path.exists(out) and os.path.getsize(out) > 5000:
        print(out); continue
    url = f'https://archive.org/download/{item}/page/leaf{n}_{size}.jpg'
    for k in range(4):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            data = urllib.request.urlopen(req, timeout=60).read()
            open(out, 'wb').write(data)
            print(out, len(data)); break
        except Exception as e:
            print('retry', n, e); time.sleep(3)
