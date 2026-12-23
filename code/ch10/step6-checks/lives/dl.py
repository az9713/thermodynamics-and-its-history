"""Download archive.org page images (leaf rule) into the scratch folder.
usage: python -X utf8 -I dl.py ITEM leaf [leaf ...]   (also ITEM A-B for a range)
Prints PASS on the last line when every file is saved."""
import sys, os, urllib.request, time
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/lives/img")
os.makedirs(OUT, exist_ok=True)
item = sys.argv[1]
leaves = []
for a in sys.argv[2:]:
    if "-" in a:
        x, y = a.split("-")
        leaves += list(range(int(x), int(y) + 1))
    else:
        leaves.append(int(a))
ok = True
for n in leaves:
    fn = f"{OUT}/{item}_{n}.jpg"
    if os.path.exists(fn) and os.path.getsize(fn) > 5000:
        continue
    url = f"https://archive.org/download/{item}/page/leaf{n}_w1000.jpg"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            data = urllib.request.urlopen(req, timeout=60).read()
            open(fn, "wb").write(data)
            print("saved", fn, len(data))
            break
        except Exception as e:
            print("retry", n, e)
            time.sleep(4)
    else:
        ok = False
print("PASS" if ok else "FAIL")
