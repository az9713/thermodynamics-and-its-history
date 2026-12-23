"""Print every OCR line of the memoir range that looks like a running head (a 3-digit page 355 to 408 with MEMOIRES / SCIENCES / signature) so a hit line can be mapped to a page. Then map the name hits."""
import re
TXT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch07/histoiredelacad80hist.txt")
lines = open(TXT, encoding="utf-8", errors="replace").read().split("\n")
heads = []
for i in range(21860, 24430):
    ln = lines[i]
    m = re.search(r"\b(3[5-9]\d|40\d)\b", ln)
    if m and re.search(r"M[ÉEé]MOIRES|S\s*C\s*I\s*E\s*N|ACAD", ln, re.I):
        heads.append((i + 1, int(m.group(1))))
for h in heads:
    print("head", h)
hits = {"Kirven": [23356, 23461, 23640], "Craford": [23784, 23793, 23796], "de Luc": [22114, 23936], "Berthollet": [23987, 24033], "Schéele": [24239], "Vilke": [22735], "Lavoisier 1777": [23986, 24011], "Colombier": [24481]}
for k, v in hits.items():
    for ln in v:
        # last head before the hit; the printed page after that head is that number if the head is for the page starting before the hit
        prev = [p for (l, p) in heads if l <= ln]
        print(k, ln, "last head page =", prev[-1] if prev else None)
print("PASS")
