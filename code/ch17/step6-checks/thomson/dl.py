import sys, urllib.request, os, time
ident, outdir, suffix = sys.argv[1], sys.argv[2], sys.argv[3]
leaves = []
for a in sys.argv[4:]:
    if '-' in a:
        s,e = a.split('-'); leaves += list(range(int(s), int(e)+1))
    else: leaves.append(int(a))
os.makedirs(outdir, exist_ok=True)
for n in leaves:
    out = os.path.join(outdir, f'leaf{n}{suffix}.jpg')
    if os.path.exists(out) and os.path.getsize(out) > 20000: continue
    url = f'https://archive.org/download/{ident}/page/leaf{n}{suffix}.jpg'
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent':'Mozilla/5.0'})
            data = urllib.request.urlopen(req, timeout=90).read()
            open(out,'wb').write(data); print(n, len(data)); break
        except Exception as ex:
            print(n, 'ERR', ex); time.sleep(3)
