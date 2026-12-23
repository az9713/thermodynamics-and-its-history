"""Count names/words in the text layer of a scratch PDF, per page, and print matching lines.
usage: python -X utf8 -I pdf_count.py NAME REGEX [REGEX ...]  -> for each regex: total hits and page list; then the lines (max 12)
Last line PASS"""
import re, sys, fitz
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/valence/")
name = sys.argv[1]
assert re.fullmatch(r"[A-Za-z0-9._-]+", name)
d = fitz.open(OUT + name + ".pdf")
txt = [p.get_text() for p in d]
for rx in sys.argv[2:]:
    r = re.compile(rx, re.I)
    hits = [(i + 1, l.strip()) for i, t in enumerate(txt) for l in t.splitlines() if r.search(l)]
    pages = sorted(set(h[0] for h in hits))
    print("==", rx, "| lines:", len(hits), "| pdf pages:", pages)
    for h in hits[:12]:
        print("   p%d: %s" % h)
print("PASS")
