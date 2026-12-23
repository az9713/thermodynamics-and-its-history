"""Find article headings (III, IV), short upper-case or italic title lines, and key words in the OCR of the memoir after p. 378 (lines 22980 to 24425)."""
import re
TXT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch07/histoiredelacad80hist.txt")
lines = open(TXT, encoding="utf-8", errors="replace").read().split("\n")
rx = re.compile(r"ARTI|Arti|\bIII\b|\bIV\b|[Cc]onséquences|[Cc]onféquences|[Rr]efpiration|[Rr]espiration|[Aa]rticle|chaleur animale|de la chaleur & de")
cur = None
head_re = re.compile(r"(ACAD|SCIENCES|Sciences|S\s*C\s*I\s*E\s*N)")
num_re = re.compile(r"\b(3[5-9]\d|40\d)\b")
for i in range(22980, 24425):
    ln = lines[i]
    if head_re.search(ln) and num_re.search(ln):
        cur = int(num_re.search(ln).group(1))
    if rx.search(ln):
        print(i + 1, "p~", cur, "|", ln.strip()[:110])
print("PASS")
