"""Download from archive.org to the scratch folder: OCR text and page images of any item.
Usage: python -X utf8 -I fetch_ia2.py ID text            -> SCR/ID_djvu.txt
       python -X utf8 -I fetch_ia2.py ID leaf A B [W]   -> SCR/ID_leafN_wW.jpg for N = A..B
Scratch folder: ~/AppData/Local/Temp/claude/s/ch09/vapours/ (the project folder gets no downloads).
"""
import sys, urllib.request
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch09/vapours/')

def get(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req, timeout=120) as r:
        return r.read()

if __name__ == '__main__':
    ID, cmd = sys.argv[1], sys.argv[2]
    if cmd == 'text':
        b = get('https://archive.org/download/%s/%s_djvu.txt' % (ID, ID))
        open(SCR + ID + '_djvu.txt', 'wb').write(b)
        print('text bytes', len(b))
    else:
        a, b = int(sys.argv[3]), int(sys.argv[4]); w = int(sys.argv[5]) if len(sys.argv) > 5 else 1300
        for n in range(a, b + 1):
            u = 'https://archive.org/download/%s/page/leaf%d_w%d.jpg' % (ID, n, w)
            data = get(u)
            open(SCR + '%s_leaf%d_w%d.jpg' % (ID[:12], n, w), 'wb').write(data)
            print('leaf', n, len(data))
    print('PASS')
