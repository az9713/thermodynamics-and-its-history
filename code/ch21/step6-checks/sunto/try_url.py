"""Fetch URLs (http/https only) to the scratch folder; print status, size, first bytes.
usage: python -X utf8 -I try_url.py OUTNAME URL"""
import sys, re, urllib.request
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/")
name, url = sys.argv[1], sys.argv[2]
assert re.fullmatch(r"[A-Za-z0-9._-]+", name)
assert url.startswith("https://")
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)", "Accept-Language": "en"})
try:
    r = urllib.request.urlopen(req, timeout=90)
    d = r.read()
    open(SCR + name, "wb").write(d)
    print("OK", r.status, r.headers.get("Content-Type"), len(d), d[:200])
except Exception as e:
    print("FAIL", e)
