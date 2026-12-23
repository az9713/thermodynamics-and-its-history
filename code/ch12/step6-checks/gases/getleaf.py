"""Download leaf images. Usage: getleaf.py ID first last [width]"""
import sys, os, urllib.request, time
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch12/gases/img/")
os.makedirs(S, exist_ok=True)
ident = sys.argv[1]; a = int(sys.argv[2]); b = int(sys.argv[3]); w = sys.argv[4] if len(sys.argv) > 4 else "1300"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-reader"}
for n in range(a, b + 1):
    dest = f"{S}{ident}_{n:04d}_w{w}.jpg"
    if os.path.exists(dest) and os.path.getsize(dest) > 5000:
        continue
    url = f"https://archive.org/download/{ident}/page/leaf{n}_w{w}.jpg"
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=120) as r:
                data = r.read()
            open(dest, "wb").write(data)
            print("ok", dest, len(data))
            break
        except Exception as e:
            print("retry", n, e); time.sleep(3 + attempt * 3)
