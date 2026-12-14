"""Fetch the wikitext of a Wikipedia page (en or de) and print the lines that match a regex (SEC use: extract, not the page image).
usage: python -X utf8 -I wp.py LANG TITLE REGEX [MAXLINES]   Last line PASS."""
import re, sys, urllib.request, urllib.parse
lang, title, rx = sys.argv[1], sys.argv[2], sys.argv[3]
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 12
assert lang in ("en", "de", "it", "fr")
u = "https://%s.wikipedia.org/w/index.php?action=raw&title=%s" % (lang, urllib.parse.quote(title.replace(" ", "_")))
t = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (history-book research; contact via repo)"}), timeout=60).read().decode("utf-8")
print(lang, title, len(t), "chars")
n = 0
for ln in re.split(r"\n+", t):
    if re.search(rx, ln, re.I):
        n += 1
        if n <= mx: print(" -", re.sub(r"\[\[([^\]|]*\|)?([^\]]*)\]\]", r"\2", re.sub(r"<ref[^>]*>.*?</ref>|<ref[^>]*/>", "", ln))[:420])
print("matching lines:", n)
print("PASS")

