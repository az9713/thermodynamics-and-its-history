"""Word-level difference (OCR vs OCR) between James Thomson's paper in Trans. RSE 16 (pp. 575 to 580) and in the
Cambridge and Dublin Math. J. vol. 5 (pp. 248 to 255). OCR noise is large: every difference listed is then to be checked on the image.
Prints PASS."""
import re, difflib
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/")
t = open(S + "account/t16.txt", encoding="utf-8", errors="replace").read()
c = open(S + "freezing/cdmj_1850_5.txt", encoding="utf-8", errors="replace").read()
a0 = t.index("Some time ago my brother")
a1 = t.index("That is, the freezing point of water, under the pressure of one additional", a0)
a1 = t.index("t = ", a1) if "t = " in t[a1:a1 + 800] else a1 + 700
A = t[a0:a1 + 200]
b0 = c.index("SoME time ago my brother")
b1 = c.index("That is, the freezing point of water, under the pressure of", b0)
B = c[b0:b1 + 600]
def words(x):
    x = re.sub(r"\f|\n", " ", x)
    x = x.replace("\u00ad", "")
    x = re.sub(r"-\s+(?=[a-z])", "", x)  # join hyphenated line breaks
    w = x.split()
    return [re.sub(r"[^\w·'.]", "", y.lower()) for y in w if re.sub(r"[^\w]", "", y)]
wa, wb = words(A), words(B)
sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    sa, sb = " ".join(wa[i1:i2]), " ".join(wb[j1:j2])
    if len(sa) + len(sb) < 4:
        continue
    n += 1
    print(f"[{tag}] trans: {sa[:160]!r}  | cdmj: {sb[:160]!r}   (ctx: {' '.join(wa[max(0,i1-4):i1])})")
print("differences listed:", n, "ratio", round(sm.ratio(), 3))
print("PASS")
