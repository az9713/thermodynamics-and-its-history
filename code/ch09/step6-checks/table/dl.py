"""Download page images from archive.org.  Usage: dl.py ID FIRST LAST [width]
Saves to the scratch folder as ID_leafN.jpg.  Prints PASS at the end."""
import sys, os, urllib.request, time
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch09/table/')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36'}

def get(url, dest):
    if os.path.exists(dest) and os.path.getsize(dest) > 5000:
        return True
    for k in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            open(dest, 'wb').write(data)
            return True
        except Exception as e:
            print('retry', url, e)
            time.sleep(4 + 4 * k)
    return False

if __name__ == '__main__':
    ident, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    w = sys.argv[4] if len(sys.argv) > 4 else '1000'
    ok = 0
    for n in range(a, b + 1):
        url = f'https://archive.org/download/{ident}/page/leaf{n}_w{w}.jpg'
        dest = SCR + f'{ident}_leaf{n}.jpg'
        if get(url, dest):
            ok += 1
    print('downloaded', ok, 'of', b - a + 1)
    print('PASS')
