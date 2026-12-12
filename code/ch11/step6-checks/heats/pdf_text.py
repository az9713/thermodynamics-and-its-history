"""Print the text layer of PDF pages. Usage: pdf_text.py FILE first last (0-based indexes, inclusive); optional 4th arg: output file."""
import sys, fitz
f, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
d = fitz.open(f)
out = []
for i in range(a, b + 1):
    out.append(f"\n=====[index {i}]=====\n" + d[i].get_text())
s = "".join(out)
if len(sys.argv) > 4:
    open(sys.argv[4], "w", encoding="utf8").write(s)
    print("written", len(s))
else:
    print(s)
