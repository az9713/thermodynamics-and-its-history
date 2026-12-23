"""Download a named file of an archive.org item to scratch and grep it.
usage: python -X utf8 -I dlgrep.py ID FILE REGEX [CTX_CHARS]   Last line PASS."""
import re, sys, os, urllib.request, urllib.parse
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/lives/")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
i, f, rx = sys.argv[1], sys.argv[2], sys.argv[3]
ctx = int(sys.argv[4]) if len(sys.argv) > 4 else 150
assert re.fullmatch(r"[A-Za-z0-9._-]+", i) and re.fullmatch(r"[A-Za-z0-9._-]+", f)
p = OUT + f
if not os.path.exists(p):
    open(p, "wb").write(urllib.request.urlopen(urllib.request.Request("https://archive.org/download/%s/%s" % (i, f), headers=UA), timeout=600).read())
t = open(p, encoding="utf-8", errors="replace").read()
ms = list(re.finditer(rx, t, re.I))
print(f, len(t), "chars; hits:", len(ms))
last = -10**9
for m in ms:
    if m.start() - last < ctx: continue
    last = m.start()
    print(m.start(), repr(re.sub(r"\s+", " ", t[max(0, m.start() - ctx):m.end() + ctx])))
print("PASS")
