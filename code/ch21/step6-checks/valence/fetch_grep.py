"""Download one https page (host allow-list) to scratch as NAME.html and count/print context for regexes.
usage: python -X utf8 -I fetch_grep.py URL NAME REGEX [REGEX ...]   Last line PASS"""
import re, sys, urllib.request, urllib.parse
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/valence/")
url, name = sys.argv[1], sys.argv[2]
assert re.fullmatch(r"[A-Za-z0-9._-]+", name)
assert url.startswith("https://") and urllib.parse.urlparse(url).netloc in ("sgipt.org", "zenodo.org", "archive.org")
b = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=120).read()
open(OUT + name + ".html", "wb").write(b)
t = re.sub(r"<[^>]+>", " ", b.decode("utf-8", "replace"))
t = re.sub(r"\s+", " ", t)
print(len(b), "bytes;", len(t), "chars of text")
for rx in sys.argv[3:]:
    ms = list(re.finditer(rx, t, re.I))
    print("==", rx, len(ms))
    for m in ms[:5]:
        print("  ", t[max(0, m.start() - 200):m.end() + 250])
print("PASS")
