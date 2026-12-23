"""Helper for the sound task (chapter 11 step 6b): download from archive.org with a browser User-Agent.
Usage:  python -X utf8 -I ia.py meta ID
        python -X utf8 -I ia.py txt ID [outname]
        python -X utf8 -I ia.py leaf ID N [W]   -> SCR/ID_leafN.jpg
        python -X utf8 -I ia.py file ID FILENAME
"""
import sys, os, time, urllib.request, json
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/sound')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'}

def get(url, path=None, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            if path:
                with open(path, 'wb') as f:
                    f.write(data)
            return data
        except Exception as e:
            print('retry', i, url, e, file=sys.stderr)
            time.sleep(4 + 4 * i)
    raise SystemExit('failed ' + url)

def leaf(id_, n, w=1000):
    p = f'{SCR}/{id_}_leaf{n}.jpg'
    if os.path.exists(p) and os.path.getsize(p) > 5000:
        return p
    get(f'https://archive.org/download/{id_}/page/leaf{n}_w{w}.jpg', p)
    return p

if __name__ == '__main__':
    os.makedirs(SCR, exist_ok=True)
    cmd = sys.argv[1]
    if cmd == 'meta':
        d = json.loads(get(f'https://archive.org/metadata/{sys.argv[2]}'))
        md = d.get('metadata', {})
        print({k: md.get(k) for k in ('title', 'date', 'year', 'creator', 'rights', 'licenseurl', 'possible-copyright-status', 'imagecount', 'description')})
        for f in d.get('files', []):
            if f['name'].endswith(('.pdf', '_djvu.txt', '.zip')):
                print(f['name'], f.get('size'))
    elif cmd == 'txt':
        id_ = sys.argv[2]
        name = sys.argv[3] if len(sys.argv) > 3 else f'{id_}_djvu.txt'
        get(f'https://archive.org/download/{id_}/{name}', f'{SCR}/{name}')
        print('saved', os.path.getsize(f'{SCR}/{name}'))
    elif cmd == 'leaf':
        w = int(sys.argv[4]) if len(sys.argv) > 4 else 1000
        print(leaf(sys.argv[2], int(sys.argv[3]), w))
    elif cmd == 'file':
        get(f'https://archive.org/download/{sys.argv[2]}/{sys.argv[3]}', f'{SCR}/{sys.argv[3]}')
        print('saved', os.path.getsize(f'{SCR}/{sys.argv[3]}'))
