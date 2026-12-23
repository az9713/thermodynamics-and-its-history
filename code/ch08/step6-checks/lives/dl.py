"""Download helper for the chapter 8 lives task.
Usage: python -X utf8 -I dl.py txt ID  [-> SCRATCH/ID.txt]
       python -X utf8 -I dl.py img ID LEAF [W]  [-> SCRATCH/img/ID_LEAF.jpg]
       python -X utf8 -I dl.py meta ID
Prints PASS on the last line."""
import sys, os, urllib.request, json
S = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch08/lives/')
os.makedirs(S + 'img', exist_ok=True)
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36'}

def get(url):
    r = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(r, timeout=180).read()

def main(a):
    if a[0] == 'meta':
        d = json.loads(get('https://archive.org/metadata/' + a[1]))
        print(json.dumps(d.get('metadata', {}), indent=0)[:1500])
        for f in d.get('files', []):
            if f['name'].endswith(('_djvu.txt', '_page_numbers.json', '.pdf')):
                print(f['name'], f.get('size'))
    elif a[0] == 'txt':
        i = a[1]
        name = a[2] if len(a) > 2 else i + '_djvu.txt'
        b = get('https://archive.org/download/%s/%s' % (i, name))
        open(S + i + '.txt', 'wb').write(b)
        print(i, len(b))
    elif a[0] == 'img':
        i, leaf = a[1], a[2]
        w = a[3] if len(a) > 3 else '1000'
        b = get('https://archive.org/download/%s/page/leaf%s_w%s.jpg' % (i, leaf, w))
        p = S + 'img/%s_%s.jpg' % (i, leaf)
        open(p, 'wb').write(b)
        print(p, len(b))
    elif a[0] == 'url':
        b = get(a[1])
        open(S + a[2], 'wb').write(b)
        print(a[2], len(b))

if __name__ == '__main__':
    main(sys.argv[1:])
    print('PASS')
