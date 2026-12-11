# Boyle 1662, Defence, p. 64 (leaf 77): A Table of the Rarefaction of the Air.
# C = 29 3/4 ("Subtracted from 29 3/4 leaves"). D = C - B. E = C / A (reciprocal proportion, A=1 at start).
# None = digit not resolved on the scan image.
from fractions import Fraction as F
C = F(119,4)
rows = [ # A, B printed, D printed, E printed   (strings; None if unresolved)
("1","0","29 3/4","29 3/4"),
("1 1/2",None,None,None),
("2","15 3/8","14 3/8","14 7/8"),
("3",None,"9 4/8","9 11/12"),
("4","22 5/8","7 1/8","7 7/16"),
("5","24 1/8","5 5/8","5 19/20"),
("6","24 7/8","4 7/8","4 23/24"),
("7","25 4/8","4 2/8","4 1/4"),
("8","26","3 6/8","3 23/32"),
("9","26 3/8","3 3/8","3 11/36"),
("10","26 6/8","3",None),
("12","27 1/8","2 5/8",None),
("14",None,None,"2 1/8"),
("16",None,"2",None),
("18","27 7/8","1 7/8",None),
("20","28","1 6/8",None),
("24","28 2/8","1 4/8",None),
("28","28 3/8","1 3/8","1 1/16"),
("32","28 4/8","1 2/8","0 119/128"),
]
def p(s):
    if s is None: return None
    v=F(0)
    for t in s.split(): v+=F(t)
    return v
def mixed(x):
    w=x.numerator//x.denominator; r=x-w
    return f"{w}"+(f" {r.numerator}/{r.denominator}" if r else "")
print("A | B | D printed | C-B | D ok | E printed | C/A | E ok | D-E | (D-E)/E %")
for A,B,D,E in rows:
    a,b,d,e=p(A),p(B),p(D),p(E)
    ec=C/a
    cb = C-b if b is not None else None
    dd = d if d is not None else cb
    res = dd-ec if dd is not None else None
    print(f"{A} | {B} | {D} | {mixed(cb) if cb is not None else '-'} | {(cb==d) if (cb is not None and d is not None) else '-'} | {E} | {mixed(ec)} ({float(ec):.4f}) | {(ec==e) if e is not None else '-'} | {f'{float(res):+.4f}' if res is not None else '-'} | {f'{float(res/ec*100):+.2f}' if res is not None else '-'}")
