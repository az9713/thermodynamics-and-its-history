"""Download page images from archive.org: dl.py ID OUTDIR LEAF[,LEAF|A-B] [WIDTH]"""
import sys, os, urllib.request, time
ident, out, spec = sys.argv[1], sys.argv[2], sys.argv[3]
w = sys.argv[4] if len(sys.argv) > 4 else '2000'
os.makedirs(out, exist_ok=True)
leaves = []
for part in spec.split(','):
    if '-' in part:
        a, b = part.split('-'); leaves += list(range(int(a), int(b) + 1))
    else:
        leaves.append(int(part))
for n in leaves:
    fn = os.path.join(out, f'{ident}_leaf{n}_w{w}.jpg')
    if os.path.exists(fn) and os.path.getsize(fn) > 5000:
        continue
    url = f'https://archive.org/download/{ident}/page/leaf{n}_w{w}.jpg'
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            data = urllib.request.urlopen(req, timeout=60).read()
            open(fn, 'wb').write(data)
            print('ok', n, len(data)); break
        except Exception as e:
            print('retry', n, e); time.sleep(3)
