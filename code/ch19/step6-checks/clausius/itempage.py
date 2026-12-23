"""itempage.py: read the item page (HTML) of an archive.org item and print every line that holds a rights word. Task clausius, chapter 19.
Usage: python -X utf8 -I itempage.py ID [ID ...]   (ID: letters, digits, dot, hyphen, underscore). Prints PASS last when every page answered.
The page is saved under the scratch folder; the metadata record (fetch.py meta) holds the same fields as the page, the page also holds the site's fixed text."""
import re, sys, os, urllib.request

ROOT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/clausius/itempages")
os.makedirs(ROOT, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) history-book-research"}
WORDS = re.compile(r"(rights|licen[sc]e|public domain|non-?commercial|copyright|terms of use|Wiley|usage|reuse)", re.I)
for ident in sys.argv[1:]:
    assert re.match(r"^[A-Za-z0-9._-]+$", ident), ident
    with urllib.request.urlopen(urllib.request.Request("https://archive.org/details/" + ident, headers=UA), timeout=90) as r:
        html = r.read().decode("utf-8", "replace")
    open(os.path.join(ROOT, ident + ".html"), "w", encoding="utf-8").write(html)
    text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S)
    text = re.sub(r"<[^>]+>", "\n", text)
    lines = [re.sub(r"\s+", " ", l).strip() for l in text.split("\n")]
    hits = [l for l in lines if l and WORDS.search(l)]
    print("== %s: %d characters; %d lines with a rights word" % (ident, len(html), len(hits)))
    for l in hits[:25]:
        print("   ", l[:220])
print("PASS")
