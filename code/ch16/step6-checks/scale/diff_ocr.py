"""Word diff of the OCR of Thomson 1848 in Phil. Mag. (londonedinburghp33lond) and in Proc. Camb. Phil. Soc. 1 (mathematicalpro03englgoog).
Reads the two OCR files from the scratch folder (pm33.txt, pcps2n.txt). Prints the differing word runs; OCR noise is not a difference of print.
"""
import re, difflib
S = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch16/scale/")
pm = open(S + "pm33.txt", encoding="utf8").read()
pc = open(S + "pcps2n.txt", encoding="utf8").read()
pm = re.sub(r"[ \t]+", " ", pm)
a0 = pm.find("On an Absolute Thermometric Scale founded")
a1 = pm.find("ON A SINGULAR", a0)
A = pm[a0:a1]
# remove running heads and page furniture
A = re.sub(r"\d{3} Cambridge Philosophical Society\.|Cambridge Philosophical Society\. \d{3}|Phil\. ?Mag\.[^\n]*Y\s?2?|y 2|\[ \d+ \]", " ", A)
b0 = pc.find("On an Absolute")
b1 = pc.find("Digitized by Google", pc.find("rather \nless than a pound"))
B = pc[b0:b1]
B = re.sub(r"Digitized by Google|^\s*\d{2}\s*$", " ", B, flags=re.M)
def toks(s):
    s = s.replace("-\n", "").replace("- \n", "")
    return re.findall(r"[A-Za-z0-9\u00c0-\u017f\.,;:'\u2019\*\u2020\u2021\(\)\[\]\-\u2014]+", s)
ta, tb = toks(A), toks(B)
print("words Phil.Mag.", len(ta), "words Proc.", len(tb))
sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
n = 0
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op != "equal":
        n += 1
        print(op, "| PM:", " ".join(ta[max(0,i1-3):i2+2]), "| PROC:", " ".join(tb[max(0,j1-3):j2+2]))
print("differing runs", n)
print("PASS")
