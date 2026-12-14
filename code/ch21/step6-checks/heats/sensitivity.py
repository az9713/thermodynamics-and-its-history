"""Sensitivity of the heat products to the atomic weight: AGENT'S TABLE, NOT A CLAIM ABOUT THE PAST.
It is the arithmetic of the print's own argument (Sunto p. 338: "avendo i Chimici fatto Hg = 100, essendo H = 1"; p. 347: "fecero
l'atomo dello zinco Zn = 33, cioe meta di quello adottato da me"; p. 348: Regnault "divider per 2 quelli del potassio, sodio ed
argento, lasciando intatti gli altri, o viceversa, moltiplicare quest'ultimi per due, lasciando intatti quelli del potassio,
del sodio, dell'argento e dell'idrogeno"). The specific heats are the print's (heats_data.py). usage: python -X utf8 -I sensitivity.py"""
from fractions import Fraction as F
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from heats_data import *

def fl(x, d=4):
    return ("%." + str(d) + "f") % float(x)

els = {}
for rows in (H4, H6):
    for (lab, p, c, pc, n, pa) in rows:
        if c is not None:
            els[lab.replace(" solid", "")] = (F(p), F(c))
els["Au"] = (F(GOLD[1]), F(GOLD[2]))
print("== A. The print's weights (Cannizzaro's) and the product p x c")
for k, (p, c) in els.items():
    print("  %-3s p=%-7s c=%-9s p x c=%s" % (k, fl(p, 1), fl(c, 6), fl(p * c)))
print("== B. The 'second scale' of the print's own sentences: the weights of the metals other than K, Na, Ag halved (Hg = 100 is printed on p. 338, Zn = 33 on p. 347; the halving of the others is the 'viceversa' sentence of p. 348); K, Na, Ag as printed")
others = ["Hg", "Cu", "Zn", "Pb", "Fe", "Mn", "Sn", "Pt", "Au"]
for k in others:
    p, c = els[k]
    print("  %-3s p/2=%-7s p/2 x c=%s   (ratio to p x c = %s)" % (k, fl(p / 2, 2), fl(p / 2 * c), fl((p / 2 * c) / (p * c), 3)))
for k in ("K", "Na", "Ag"):
    p, c = els[k]
    print("  %-3s p=%-7s p x c=%s (unchanged)" % (k, fl(p, 1), fl(p * c)))
assert F("100") * F("0.03241") == F("3.241") and F("200") * F("0.03241") == F("6.482")
print("  Hg = 100: 100 x 0.03241 = 3.241 against 6.482 for Hg = 200 and 6.7456, 6.87324 for Br, I (the print's own comparison on p. 339)")
assert F("33") * F("0.09555") == F("3.15315")
print("  Zn = 33: 33 x 0.09555 = 3.15315 against 6.3063 for Zn = 66")
print("== C. The 'first scale': K, Na, Ag doubled (the weights that Regnault's 'divider per 2' removes), the others as printed")
for k in ("K", "Na", "Ag"):
    p, c = els[k]
    print("  %-3s 2p=%-7s 2p x c=%s" % (k, fl(2 * p, 1), fl(2 * p * c)))
print("== D. Mercury compounds with Hg = 100 (agent's sums: HgCl 135.5, HgI 227, HgCl2 171, HgI2 354) and the atoms of the print's formulae")
for lab, p, c, pc, n, pa in H2:
    hg = F(p) - F(100)  # remainder of the halogen in the print's weight
    p100 = F(100) + hg
    # weight of the molecule on the scale Hg = 100: halogen part = p - 200
    p100 = (F(p) - 200) + 100
    print("  %-6s p(Hg=200)=%-6s p(Hg=100)=%-6s per atom with Hg=100, n=%d: %s ; with the print's p and n: %s" % (
        lab, fl(F(p), 1), fl(p100, 1), n, fl(p100 * F(c) / n), fl(F(p) * F(c) / n)))
print("== E. The print's remark (p. 348) that the heats alone cannot decide between MCl and M2Cl2: doubling p and n leaves (p x c)/n unchanged")
for lab, p, c, pc, n, pa in H2[:2] + H5[:3]:
    one = F(p) * F(c) / n
    two = (2 * F(p)) * F(c) / (2 * n)
    assert one == two
    print("  %-5s (p x c)/n = %s ; for the doubled molecule (2p x c)/(2n) = %s" % (lab, fl(one, 6), fl(two, 6)))
print("  So the product per atom is blind to M versus M2 (p. 348 'la sola cosa che si puo dire'); only a weight of the molecule from a vapour density decides.")
print("PASS")
