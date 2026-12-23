import re
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read()
seg = g[392011:445000]
for m in re.finditer(r"\((\d)\)\s+[A-ZÈÀa-zè]", seg):
    p = 392011 + m.start()
    ctx = g[p:p + 500].replace("\n", " ")
    if re.match(r"\(\d\)\s+(Con|Ques|Nel|Qui|Il |La |L'|Per|Si |Sec|Tut|Cio|Dal|Gay|Davy|Dalton|Av|Vedi|Not|Annot|In )", ctx):
        print(p, ctx[:480])
        print()
