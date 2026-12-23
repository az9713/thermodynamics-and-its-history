"""Search the OCR (djvu.txt, pages split by form feed) of a scratch item.
Usage: python -X utf8 -I pages.py ID "regex" [context_chars]   -> prints leaf index and context
       python -X utf8 -I pages.py ID leaf N [N2]               -> prints the OCR of leaf N..N2
Leaf index = 0-based index of the page in the djvu text (tested against the images by the agent).
"""
import sys, re
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/rankine/")
ident = sys.argv[1]
if not re.match(r"^[A-Za-z0-9._-]+$", ident):
    raise SystemExit("bad id")
t = open(SCR + ident + "/djvu.txt", encoding="utf-8").read()
pg = t.split("\f")
if sys.argv[2] == "leaf":
    a = int(sys.argv[3]); b = int(sys.argv[4]) if len(sys.argv) > 4 else a
    for n in range(a, b + 1):
        s = re.sub(r"[ \t]+", " ", pg[n])
        s = re.sub(r"\n\s*\n+", "\n", s)
        print("=== leaf", n, "===")
        print(s)
else:
    rx = re.compile(sys.argv[2], re.I)
    ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    cnt = 0
    for i, p in enumerate(pg):
        for m in rx.finditer(p):
            s = re.sub(r"\s+", " ", p[max(0, m.start() - ctx): m.end() + ctx])
            print(i, "|", s)
            cnt += 1
    print("hits", cnt, "of", len(pg), "pages")
