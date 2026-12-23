import urllib.request, sys, os, time
S = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch12/atoms/')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
def get(url, out):
    if os.path.exists(out) and os.path.getsize(out) > 5000:
        return
    for i in range(4):
        try:
            r = urllib.request.Request(url, headers=UA)
            d = urllib.request.urlopen(r, timeout=60).read()
            open(out, 'wb').write(d)
            return
        except Exception as e:
            print('retry', url, e)
            time.sleep(3 + 3 * i)
ID = sys.argv[1]
a, b = int(sys.argv[2]), int(sys.argv[3])
tag = sys.argv[4]
for leaf in range(a, b + 1):
    get(f'https://archive.org/download/{ID}/page/leaf{leaf}_w1300.jpg', S + f'{tag}_leaf{leaf}.jpg')
print('done')
