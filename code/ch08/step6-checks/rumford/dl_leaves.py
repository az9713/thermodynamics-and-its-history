"""Download page images (leaves) from an archive.org item into the scratch folder.
usage: dl_leaves.py ITEM FIRST LAST [width] [prefix]"""
import urllib.request, sys, os, time
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch08/rumford/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-client"}
item, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
w = sys.argv[4] if len(sys.argv) > 4 else "w1400"
prefix = sys.argv[5] if len(sys.argv) > 5 else item[:12]
ok = 0
for n in range(a, b + 1):
    out = f"{S}{prefix}_L{n:04d}.jpg"
    if os.path.exists(out) and os.path.getsize(out) > 20000:
        ok += 1
        continue
    url = f"https://archive.org/download/{item}/page/leaf{n}_{w}.jpg"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            open(out, "wb").write(data)
            ok += 1
            break
        except Exception as e:
            print("ERR", n, attempt, e)
            time.sleep(3)
print("downloaded", ok, "of", b - a + 1)
print("PASS")
