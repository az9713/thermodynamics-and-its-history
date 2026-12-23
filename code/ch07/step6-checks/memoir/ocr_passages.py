"""List headings and later-added passages in the OCR of the memoir (lines 21860 to 24425): ARTICLE headings, 'depuis', 'dernier', years, 'nous avons', 'ci-dessus'."""
import re
TXT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch07/histoiredelacad80hist.txt")
lines = open(TXT, encoding="utf-8", errors="replace").read().split("\n")
A, B = 21860, 24425
head_re = re.compile(r"(ACAD|SCIENCES|Sciences|S\s*C\s*I\s*E\s*N)")
num_re = re.compile(r"\b(3[5-9]\d|40\d)\b")
cur = None
pats = [r"ARTICLE", r"\b[Dd]epuis\b", r"\b178[0-4]\b", r"derni[èe]r", r"\bavons? observ[ée] depuis", r"\(\w\)\s", r"page \d+", r"[Pp]lanche", r"\bMém\.", r"[Mm]émoire"]
rx = re.compile("|".join(pats))
for i in range(A, B):
    ln = lines[i]
    if head_re.search(ln) and num_re.search(ln):
        cur = int(num_re.search(ln).group(1))
    if rx.search(ln):
        print(i + 1, "p~", cur, "|", ln.strip()[:120])
print("PASS")
