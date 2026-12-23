import re
p = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/philosophicaltra1571roya/leaf%03d.txt")
pat = re.compile(r"ten million|10,000,000|10 000 000|copper|Peclet|Rankine", re.I)
n = 0
for page in range(49, 89):
    for i, ln in enumerate(open(p % (page + 29), encoding="utf-8").read().split("\n"), 1):
        if pat.search(ln):
            n += 1
            print("p.%d l%d: %s" % (page, i, ln.strip()[:110]))
print("hits:", n)
print("PASS")
