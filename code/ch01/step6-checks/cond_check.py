# Boyle 1662, Defence, p. 60 (leaf 73): A Table of the Condensation of the Air.
# Printed values transcribed from the page image. '--' means printed with no fraction.
from fractions import Fraction as F
C = F(29) + F(2,16)   # "Added to 29 1/8 makes" (column C, printed vertically)
rows = [  # AA(spaces), A(inches), B, D, E  (as printed)
(48,"12","00","29 2/16","29 2/16"),
(46,"11 1/2","01 7/16","30 9/16","30 6/16"),
(44,"11","02 13/16","31 15/16","31 12/16"),
(42,"10 1/2","04 6/16","33 8/16","33 1/7"),
(40,"10","06 3/16","35 5/16","35"),
(38,"9 1/2","07 14/16","37","36 15/19"),
(36,"9","10 2/16","39 4/16","38 7/8"),
(34,"8 1/2","12 8/16","41 10/16","41 2/17"),
(32,"8","15 1/16","44 3/16","43 11/16"),
(30,"7 1/2","17 15/16","47 1/16","46 3/5"),
(28,"7","21 3/16","50 5/16","50"),
(26,"6 1/2","25 3/16","54 5/16","53 10/13"),
(24,"6","29 11/16","58 13/16","58 2/8"),
(23,"5 3/4","32 3/16","61 5/16","60 18/23"),
(22,"5 1/2","34 15/16","64 1/16","63 6/11"),
(21,"5 1/4","37 15/16","67 1/16","66 4/7"),
(20,"5","41 9/16","70 11/16","70"),
(19,"4 3/4","45","74 2/16","73 11/19"),
(18,"4 1/2","48 12/16","77 14/16","77 2/3"),
(17,"4 1/4","53 11/16","82 12/16","82 4/17"),
(16,"4","58 2/16","87 14/16","87 3/8"),
(15,"3 3/4","63 15/16","93 1/16","93 1/5"),
(14,"3 1/2","71 5/16","100 7/16","99 6/7"),
(13,"3 1/4","78 11/16","107 13/16","107 7/13"),
(12,"3","88 7/16","117 9/16","116 4/8"),
]
def p(s):
    parts=s.split()
    v=F(int(parts[0]))
    if len(parts)>1: v+=F(parts[1])
    return v
def mixed(x):
    w=x.numerator//x.denominator; r=x-w
    return f"{w}" + (f" {r.numerator}/{r.denominator}" if r else "")
print("AA | A | A*4==AA | B | D printed | B+C | D ok | E printed | E=C*48/AA | E ok | D-E | (D-E)/E % | E=C*12/A")
mx=(0,None)
for AA,A,B,D,E in rows:
    a,b,d,e=p(A),p(B),p(D),p(E)
    bc=b+C; ecalc=C*F(48,AA); ecalcA=C*F(12)/a
    res=d-ecalc; rel=float(res/ecalc*100)
    if abs(res)>abs(mx[0]): mx=(res,AA)
    print(f"{AA} | {A} | {a*4==AA} | {B} | {D} | {mixed(bc)} | {bc==d} | {E} | {mixed(ecalc)} ({float(ecalc):.4f}) | {ecalc==e} | {float(res):+.4f} | {rel:+.3f} | {ecalcA==ecalc}")
print("largest |D-E| (computed E):", float(mx[0]), "at AA =", mx[1])
