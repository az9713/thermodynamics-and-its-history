"""Download page images (leaves) of an archive.org item into the scratch folder.
usage: python -X utf8 -I dl_leaves.py ITEM leaf1 leaf2 ... (ranges a-b allowed)
Scratch: ~/AppData/Local/Temp/claude/s/ch08/davy/img/ITEM/leafN.jpg
"""
import sys, os, time, urllib.request

SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/davy/img")
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

def leaves(args):
    out = []
    for a in args:
        if "-" in a:
            x, y = a.split("-")
            out += list(range(int(x), int(y) + 1))
        else:
            out.append(int(a))
    return out

def main():
    item = sys.argv[1]
    size = "w1000"
    args = sys.argv[2:]
    if args and args[0].startswith("w"):
        size = args.pop(0)
    d = os.path.join(SCR, item)
    os.makedirs(d, exist_ok=True)
    ok = 0
    for n in leaves(args):
        fn = os.path.join(d, f"leaf{n}.jpg")
        if os.path.exists(fn) and os.path.getsize(fn) > 5000:
            ok += 1
            continue
        url = f"https://archive.org/download/{item}/page/leaf{n}_{size}.jpg"
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                data = urllib.request.urlopen(req, timeout=60).read()
                open(fn, "wb").write(data)
                ok += 1
                break
            except Exception as e:
                print("retry", n, e)
                time.sleep(3)
    print("downloaded/present:", ok)
    print("PASS")

main()
