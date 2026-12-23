import fitz, re
SCR = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch09/lives/")
d = fitz.open(SCR + "gaylussac1802.pdf")
for i, p in enumerate(d):
    t = p.get_text()
    for m in re.finditer(r"15 ans|quinze ans|citoyen\s+Char|harles", t, re.I):
        print(i, m.group(0), t[max(0, m.start() - 200): m.end() + 400].replace("\n", " "))
        break
print("PASS")
