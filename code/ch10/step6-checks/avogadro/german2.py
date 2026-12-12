import re
OUT = "~/AppData/Local/Temp/claude/s/ch10/"
d = open(OUT + "avogadro/german_H3c6.txt", encoding="utf-8", errors="replace").read()
print(d[113900:115200])
print("=======")
print(d[115900:117000])
print("=======")
i = d.find("besteht*)")
j = d.find("*)", i + 20)
print(repr(d[21500:22300]))
print("======= note 14")
print(d[118300:118900])
print("======= footnote for 92 in the German notes")
for m in re.finditer(r"92[,-]02|Druckfehler|statt 92", d[100000:]):
    print(100000 + m.start(), repr(d[100000 + m.start() - 200:100000 + m.start() + 200]))
