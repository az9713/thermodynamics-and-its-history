"""Count names in the OCR of one paper. Usage: python -X utf8 -I names.py ID START_LINE END_LINE NAME [NAME ...]
(line numbers as in find.py). Case-insensitive; prints the count and the first 3 hit lines. PASS last."""
import re, sys
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/forerunners/")
ID = sys.argv[1]
assert re.fullmatch(r"[A-Za-z0-9._-]+", ID), ID
a, b = int(sys.argv[2]), int(sys.argv[3])
L = open(f"{SCR}{ID}_djvu.txt", encoding="utf8", errors="replace").read().splitlines()[a - 1:b]
for nm in sys.argv[4:]:
    pat = re.compile(nm, re.I)
    hits = [(a + i, s.strip()[:120]) for i, s in enumerate(L) if pat.search(s)]
    print(f"{nm!r}: {len(hits)}", hits[:3])
print("PASS")
