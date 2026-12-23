import re, sys
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch15/joule/")
u = open(S + "philosophicaltra1692roya_djvu.txt", encoding="utf-8").read()
pat = sys.argv[1] if len(sys.argv) > 1 else r"MECHANICAL\s+EQUIVALENT|Mechanical\s+Equivalent|JOULE"
for m in re.finditer(pat, u):
    print(m.start(), re.sub(r"\s+", " ", u[max(0, m.start() - 60):m.start() + 100]))
