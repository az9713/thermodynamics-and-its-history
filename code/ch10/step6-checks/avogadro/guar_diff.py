import re, difflib, unicodedata
OUT = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch10/")
g = open(OUT + "s6a/dbc.wroc.pl.003875_djvu.txt", encoding="utf-8", errors="replace").read(); g = g[g.find("Mémoire intéressant", 344000) + 20:391909]
ia = open(OUT + "avogadro/ia_MxgT.txt", encoding="utf-8", errors="replace").read()
i0 = ia.find("Mémoire intéressant") + 20
i1 = ia.find("Berthollet sur \nles combinaisons")
print("IA essay span", i0, i1)
a = ia[i0:i1 + 120]
def norm(s):
    s = unicodedata.normalize("NFC", s)
    s = re.sub(r"[ \t]*\n[ \t]*", " ", s)
    s = re.sub(r"-\s+(?=[a-zéèêàâîôûç])", "", s)   # hyphenated line breaks
    s = s.replace("’", "'").replace("ſ", "s")
    return s
A = norm(a).split(); B = norm(g).split()
def strip(w):
    return re.sub(r"[^\w,]", "", w.lower())
As = [strip(w) for w in A]; Bs = [strip(w) for w in B]
sm = difflib.SequenceMatcher(None, As, Bs, autojunk=False)
n = 0
for tag, i1_, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    x = " ".join(A[i1_:i2]); y = " ".join(B[j1:j2])
    if len(x) > 60 or len(y) > 60:
        continue   # page heads, notes, OCR junk
    if re.search(r"\d", x + y) or True:
        n += 1
        if n <= 140:
            ctx = " ".join(A[max(0, i1_ - 3):i1_])
            print(f"{tag:8s} IA[{x}] vs GUAR[{y}]   ...{ctx}")
print("total differences", n)
print("PASS")
