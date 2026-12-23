"""Helper for task theory (chapter 11): download OCR text and page images from archive.org.
Usage: python -X utf8 -I fetch.py ocr ID | leaf ID N [N...] | meta ID
Files go to the scratch folder (not the project)."""
import sys, os, time, urllib.request, json
S = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/theory')
UA = {'User-Agent': 'Mozilla/5.0 (research client)'}

def get(url, dest, tries=4):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            with open(dest, 'wb') as f:
                f.write(data)
            return len(data)
        except Exception as e:
            print('retry', i, e)
            time.sleep(4 * (i + 1))
    return 0

def main():
    cmd = sys.argv[1]; ident = sys.argv[2]
    if cmd == 'ocr':
        print(get(f'https://archive.org/download/{ident}/{ident}_djvu.txt', f'{S}/{ident}_djvu.txt'))
    elif cmd == 'meta':
        n = get(f'https://archive.org/metadata/{ident}', f'{S}/{ident}_meta.json')
        d = json.load(open(f'{S}/{ident}_meta.json', encoding='utf8'))
        print(n, d.get('metadata', {}).get('title'), d.get('metadata', {}).get('date'), d.get('metadata', {}).get('rights'), d.get('metadata', {}).get('licenseurl'))
        for f in d.get('files', []):
            if f['name'].endswith(('.pdf', '_djvu.txt')):
                print(f['name'], f.get('size'))
    elif cmd == 'leaf':
        w = os.environ.get('W', '1300')
        for n in sys.argv[3:]:
            dest = f'{S}/{ident}_leaf{n}.jpg'
            print(n, get(f'https://archive.org/download/{ident}/page/leaf{n}_w{w}.jpg', dest))
            time.sleep(1)

main()
