"""Turn djvu.xml of a scratch item into pages.txt (one page per leaf, split by form feed)."""
import sys, re
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch19/rankine/")
ident = sys.argv[1]
if not re.match(r"^[A-Za-z0-9._-]+$", ident):
    raise SystemExit("bad id")
s = open(SCR + ident + "/djvu.xml", encoding="utf-8").read()
objs = s.split("<OBJECT ")[1:]
out = []
for o in objs:
    lines = []
    for ln in o.split("<LINE>")[1:]:
        ln = ln.split("</LINE>")[0]
        words = re.findall(r">([^<]*)</WORD>", ln)
        lines.append(" ".join(w.strip() for w in words))
    out.append("\n".join(lines))
open(SCR + ident + "/djvu.txt", "w", encoding="utf-8").write("\f".join(out))
print(len(out), "pages")
print("PASS")
