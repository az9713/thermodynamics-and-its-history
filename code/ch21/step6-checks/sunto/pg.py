"""Print the text layer of PDF pages of b21687158. usage: python -X utf8 -I pg.py FIRST [LAST]"""
import sys, fitz, re
d = fitz.open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/b21687158/b21687158.pdf"))
a = int(sys.argv[1]); b = int(sys.argv[2]) if len(sys.argv) > 2 else a
for i in range(a, b + 1):
    print(f"=== pdf idx {i} (printed English page {i-7}) ===")
    t = d[i].get_text()
    print(re.sub(r"[ \t]+", " ", t))
