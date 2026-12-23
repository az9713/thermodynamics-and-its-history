"""Word diff of the OCR of Thomson 1848 in Phil. Mag. 33 (first printing) and in Math. and Phys. Papers vol. 1 (1882) Art. XXXIX, pp. 100-106.
Both OCR files are in the scratch folder. Footnotes are kept in place by the OCR; differences of spelling and the notes of 1881 are listed.
"""
import re, difflib
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/scale/")
pm = re.sub(r"[ \t]+", " ", open(S + "pm33.txt", encoding="utf8").read())
kv = re.sub(r"[ \t]+", " ", open(S + "kelv_mathematicalphys01kelv.txt", encoding="utf8").read())
a0 = pm.find("On an Absolute Thermometric Scale founded"); a1 = pm.find("ON A SINGULAR", a0)
A = pm[a0:a1]
b0 = kv.find("Art. XXXIX. On an Absolute Thermometric Scale founded", 150000); b1 = kv.find("Art. XL. Notes", b0)
B = kv[b0:b1]
def clean(s):
    s = re.sub(r"\n\s*\d{2,3}\s*\n", " ", s)
    s = s.replace("¬\n", "").replace("-\n", "").replace("- \n", "")
    s = re.sub(r"ON AN ABSOLUTE TH\w+ SCALE\.?|\[?XXXIX\.\]?|Cambridge Philosophical Society\.? ?\d*|\d{3} Cambridge Philosophical Society\.", " ", s)
    s = s.replace("œ", "oe").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    return s
def toks(s):
    s = clean(s).lower()
    return re.findall(r"[a-z0-9\u00c0-\u017f]+", s)
ta, tb = toks(A), toks(B)
print("words Phil.Mag.", len(ta), "words reprint", len(tb))
sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
n = 0
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != "equal":
        n += 1
        print(op, "| PM:", " ".join(ta[max(0, i1-3):i2+2])[:200], "| REPRINT:", " ".join(tb[max(0, j1-3):j2+2])[:200])
print("differing runs", n)
print("PASS")
