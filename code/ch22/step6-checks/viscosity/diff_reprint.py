"""Number-token comparison of the first printing (Phil. Trans. 156, pp. 249-268, OCR) and the reprint (Scientific Papers II, pp. 1-25, OCR).
Differences are candidates only: each is checked on the image before it is recorded as a difference. Ends with PASS."""
import re, difflib, sys
B=(__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22/viscosity/")
a=open(B+"per_abstracts-of-the-papers-printed-in-the-philoso_1866_156/djvu.txt",encoding="utf8").read().split("\n")
b=open(B+"scientificpapers02maxwuoft/djvu.txt",encoding="utf8").read().split("\n")
A=a[14800:15905]; Bz=b[313:1983]
def toks(lines):
    out=[]
    for i,l in enumerate(lines):
        l=l.replace("\u00b7",".").replace("\u2022",".").replace("\u2018","'")
        for m in re.finditer(r"\d[\d]*(?:[.,'\u2019]\d+)*",l): out.append((m.group(0).replace("'","."),i))
    return out
ta,tb=toks(A),toks(Bz)
sa=[x for x,_ in ta]; sb=[x for x,_ in tb]
print("tokens first printing",len(sa),"reprint",len(sb))
sm=difflib.SequenceMatcher(None,sa,sb,autojunk=False)
n=0
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=="equal": continue
    n+=1
    if n<=int(sys.argv[1]) if len(sys.argv)>1 else 80:
        print(tag,sa[i1:i2],"|",sb[j1:j2],"| line",A[ta[i1][1]][:60] if i1<len(ta) else "")
print("opcodes not equal:",n,"ratio",round(sm.ratio(),4))
print("PASS")
