"""Collapse the doubled spaces of the OCR of the translation b21687158 into tr_norm.txt (scratch); prints line count and the lines
that carry a page head marker."""
import re
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/heats/")
t = open(SCR + "tr.txt", encoding="utf-8", errors="replace").read()
lines = [re.sub(r"[ \t]+", " ", l).strip() for l in t.splitlines()]
open(SCR + "tr_norm.txt", "w", encoding="utf-8", newline="\n").write("\n".join(lines))
n = 0
for i, l in enumerate(lines, 1):
    if re.search(r"\b[pP]{1,2}\. ?3\d\d|\[?pp?\.? ?3\d\d", l):
        print(i, l); n += 1
print("lines", len(lines), "heads", n)
print("PASS")
