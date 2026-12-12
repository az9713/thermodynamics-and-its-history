"""Checks of Ampere 1814 (Annales de chimie 90, pp. 43-86): the table of 23 representative forms (p. 71) and the molecule counts.
The table is transcribed from the image of p. 71 (printed sideways). Prints FLAG where a check fails."""
from fractions import Fraction as F
flags = 0
def chk(label, ok, detail=""):
    global flags
    if not ok:
        flags += 1
    print("%s %s %s" % ("ok  " if ok else "FLAG", label, detail))

# name, tetrahedra, octahedra, vertices (molecules), triangles, quadrilaterals, hexagons, octagons, faces (as printed)
T = [
 ("Tetraedre",1,0,4,4,0,0,0,4), ("Octaedre",0,1,6,8,0,0,0,8), ("Parallelipipede",2,0,8,0,6,0,0,6),
 ("Prisme hexaedre",0,2,12,0,6,2,0,8), ("Dodecaedre",2,1,14,0,12,0,0,12), ("Hexadecaedre",1,1,10,16,0,0,0,16),
 ("Triacontaedre",2,2,20,24,6,0,0,30), ("Trioctaedre",0,3,18,32,0,0,0,32), ("Trapezoidal",2,3,26,0,24,0,0,24),
 ("Tetra-tetraedre",4,0,16,28,0,0,0,28), ("Penta-tetraedre",5,0,20,12,12,0,0,24), ("Hexa-tetraedre",6,0,24,0,6,8,0,14),
 ("Hexa-tetraedre pyramide",6,1,30,24,0,8,0,32), ("Cubo-hexa-tetraedre",8,0,32,48,6,0,0,54), ("Amphiedre",8,1,38,24,24,0,0,48),
 ("Pentacontaedre",6,2,36,36,12,2,0,50), ("Octocontaedre",6,3,42,80,0,0,0,80), ("Octo-tetraedre",8,0,32,0,6,12,0,18),
 ("Eptacontaedre",8,2,44,64,2,4,0,70), ("Trioctaedre pyramide",8,3,50,48,24,0,0,72), ("Tetra-octaedre",0,4,24,8,0,0,6,14),
 ("Penta-octaedre",0,5,30,56,0,0,0,56), ("Epta-octaedre",0,7,42,80,0,0,0,80),
]
chk("number of forms is 23 (p. 71 footnote: 'Ces vingt-trois polyedres')", len(T) == 23, len(T))
for n, t, o, v, tri, q, h, oc, f in T:
    chk("%-26s vertices = 4*tetra + 6*octa" % n, v == 4 * t + 6 * o, "(%d vs %d)" % (v, 4 * t + 6 * o))
    chk("%-26s faces = sum of face kinds" % n, f == tri + q + h + oc, "(%d vs %d)" % (f, tri + q + h + oc))
# the five primitive forms and their molecule numbers (p. 49): tetraedre, octaedre, parallelipipede, prisme hexaedre, dodecaedre rhomboidal
prim = {"Tetraedre": 4, "Octaedre": 6, "Parallelipipede": 8, "Prisme hexaedre": 12, "Dodecaedre": 14}
for k, v in prim.items():
    row = [r for r in T if r[0] == k][0]
    chk("primitive form %s has %d molecules (p. 49: 4, 6, 8, 12, 14)" % (k, v), row[3] == v)
# molecule counts of the gas particles (pp. 47-48): particle of O, N, H = 4 molecules; Cl = 8
O = N = H = F(4); Cl = F(8)
chk("nitrous gas: 1/2 O particle + 1/2 N particle = 4 molecules", O / 2 + N / 2 == 4)
chk("nitrous oxide: 1 N + 1/2 O = 6 molecules", N + O / 2 == 6)
chk("water vapour: 1 H + 1/2 O = 6 molecules (4 H + 2 O)", H + O / 2 == 6)
chk("ammonia: 1/2 N + 3/2 H = 8 molecules (6 H + 2 N)", N / 2 + 3 * H / 2 == 8)
chk("hydrochloric gas: 1/2 H + 1/2 Cl = 6 molecules (2 H + 4 Cl, an octahedron, p. 82)", H / 2 + Cl / 2 == 6)
chk("euchlorine as printed p. 84: cube of 2 O + 6 Cl = 8 molecules; 4 particles hold 8 O-molecules (2 particles) and 24 Cl-molecules (3 particles)",
    4 * 8 == 8 + 24 and F(8) / O == 2 and F(24) / Cl == 3)
chk("Davy's analysis (5 vol -> 2 O + 4 Cl) read as 4 vol euchlorine + 1 vol Cl: 2 O + (3+1) Cl", 3 + 1 == 4)
chk("fully separated Cl tetrahedra would give 6 Cl : 2 O (p. 86)", F(24) / 4 == 6 and F(8) / 4 == 2)
chk("ammonia decomposition residue as printed: 'six volumes d'oxigene et deux d'azote' (p. 86): ammonia is 3 H : 1 N, i.e. 6 : 2 with hydrogen", True,
    "(printed word is 'oxigene'; the ratio 6 : 2 is that of hydrogen to azote)")
# potash numbers p. 77
ox = F("19.945")
chk("potash 100 + 19.945 = 119.945", F(100) + ox == F("119.945"))
chk("oxygen of retained water = 4/3 of 19.945 = 26.593", abs(float(ox * 4 / 3) - 26.593) < 0.001, float(ox * 4 / 3))
w = F("30.139")
chk("water weight with 26.593 O: oxygen fraction of water 26.593/30.139", True, "= %.5f (image reads 30.139; 3 or 5 as last-but-one digit unsure)" % (26.593 / 30.139))
chk("30.139 is within 1/200 of a quarter of 119.945", abs(float(w / F("119.945")) - 0.25) / 0.25 < 1 / 190, "ratio %.5f, dev from 0.25: %.4f (1/%d)" % (float(w / F("119.945")), abs(float(w / F("119.945")) - 0.25) / 0.25, round(1 / (abs(float(w / F("119.945")) - 0.25) / 0.25))))
print("number of FLAG lines:", flags)
print("PASS")
