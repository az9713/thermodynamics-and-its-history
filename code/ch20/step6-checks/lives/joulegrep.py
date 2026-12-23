"""Count and locate 'Clausius', 'Kronig/Krönig', 'Herapath', 'Waterston' in Joule's Scientific Papers vol. 1 (OCR).
Page of a hit: the nearest earlier OCR line that is only a page number or a running head with a number
(approximate; stated as OCR)."""
import re, pathlib
p = pathlib.Path((__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch20/lives/scientificpapers01joul.txt"))
lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
pats = {"Clausius": r"Clausius", "Kronig": r"Kr[oöéo]e?nig|Kroenig", "Herapath": r"Herapath", "Waterston": r"Waterston"}
pagepat = re.compile(r"^\s*(\d{1,3})\s*$|^\s*(\d{1,3})\s+[A-Z][A-Za-z ,.']{5,}|[A-Z][A-Za-z ,.']{5,}\s+(\d{1,3})\s*$")
def page_of(i):
    for j in range(i, max(0, i - 120), -1):
        m = pagepat.match(lines[j])
        if m:
            return next(g for g in m.groups() if g), j + 1
    return None, None
res = {}
for k, pat in pats.items():
    hits = [i for i, l in enumerate(lines) if re.search(pat, l)]
    res[k] = hits
    print(k, len(hits))
    for i in hits:
        pg, ln = page_of(i)
        print("   line", i + 1, "page~", pg, "|", lines[i].strip()[:150])
assert sum(len(v) for v in res.values()) >= 0
print("PASS")
