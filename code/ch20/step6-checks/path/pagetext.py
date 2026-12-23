"""Split the djvu.xml of an archive.org item into one text per leaf, with a regex search by leaf.
Usage: python -X utf8 -I pagetext.py ID REGEX [FIRSTLEAF LASTLEAF]   prints leaf, printed page (from page_numbers) and matching lines
       python -X utf8 -I pagetext.py ID --leaf N                    prints the OCR text of leaf N
Ids validated. PASS last."""
import re, sys, json, xml.etree.ElementTree as ET
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/path/")
ID = sys.argv[1]
assert re.fullmatch(r"[A-Za-z0-9._-]+", ID), ID
def pages():
    out = []
    for ev, el in ET.iterparse(f"{SCR}{ID}_djvu.xml", events=("end",)):
        if el.tag == "OBJECT":
            lines = []
            for ln in el.iter("LINE"):
                lines.append(" ".join((w.text or "") for w in ln.iter("WORD")))
            out.append(lines)
            el.clear()
    return out
P = pages()
try:
    pn = {p["leafNum"]: p["pageNumber"] for p in json.load(open(f"{SCR}{ID}_pn.json", encoding="utf8"))["pages"]}
except Exception:
    pn = {}
if sys.argv[2] == "--leaf":
    n = int(sys.argv[3]); print("\n".join(P[n]))
else:
    pat = re.compile(sys.argv[2], re.I)
    a = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    b = int(sys.argv[4]) if len(sys.argv) > 4 else len(P) - 1
    for n in range(a, min(b, len(P) - 1) + 1):
        hits = [l for l in P[n] if pat.search(l)]
        if hits:
            print(f"leaf {n} p.{pn.get(n,'?')}: " + " | ".join(h.strip() for h in hits))
print("leaves:", len(P))
print("PASS")
