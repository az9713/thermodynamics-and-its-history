"""fp_vs_reprint.py: word-level diff of the OCR of the first printing (BHL scan, file = page + 29, pp. 49-88) against the OCR of the reprint
(file = page + 11, pp. 26-78). Prints the differing word runs with the reprint page and the first-printing page. OCR noise is filtered by a similarity cut.
Last line PASS. The output is a list of candidates: each one is checked on the image before it is called a difference."""
import re, difflib, sys
R = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/scientificpapers02maxwuoft/leaf%03d.txt")
F = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/philosophicaltra1571roya/leaf%03d.txt")
def words(path_fmt, first, last, off):
    out = []
    for p in range(first, last + 1):
        t = open(path_fmt % (p + off), encoding="utf-8").read()
        for w in re.findall(r"[A-Za-z]{3,}", t):
            out.append((w.lower(), p))
    return out
fp = words(F, 50, 88, 29)      # skip the head page 49 and its running line
rp = words(R, 27, 78, 11)
a = [w for w, _ in fp]; b = [w for w, _ in rp]
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        continue
    x = " ".join(a[i1:i2]); y = " ".join(b[j1:j2])
    if len(x) < 2 and len(y) < 2:
        continue
    if x and y and difflib.SequenceMatcher(None, x, y).ratio() > 0.8:
        continue
    if tag == "delete" and len(a[i1:i2]) < 2 and not any(k.isalpha() and len(k) > 3 for k in a[i1:i2]):
        continue
    n += 1
    ctx = " ".join(a[max(0, i1 - 4):i1])
    print("FP p.%d | RP p.%d | %s | FP: %r | RP: %r" % (fp[min(i1, len(fp)-1)][1], rp[min(j1, len(rp)-1)][1], tag, x[:110], y[:110]))
print("candidates:", n)
print("PASS")

