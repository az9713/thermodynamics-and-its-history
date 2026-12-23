"""List the running head (Italian page marks) of each English page of b21687158 (p = idx - 7). usage: python -X utf8 -I heads.py"""
import fitz, re
d = fitz.open((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch21/sunto/b21687158/b21687158.pdf"))
for i in range(8, 63):
    t = re.sub(r"\s+", " ", d[i].get_text())[:140]
    m = re.search(r"\[?\s*[Pp][Pp]?[.,]\s*\d{3}(?:\s*-\s*\d{1,3})?\s*\]?", t)
    print(i - 7, "|", m.group(0) if m else "-", "|", t[:60])
