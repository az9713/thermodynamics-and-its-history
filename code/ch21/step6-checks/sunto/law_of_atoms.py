"""Check of the law of atoms on the tables of the Sketch (translation of 1910, Alembic Club Reprint No. 18; IMG).
All numbers are copied from the page images (tables T2, T3, T4, T5, T6, T9 of the report); exact fractions.
1. each row: sum of the printed components = printed molecular weight (FLAG if not).
2. for each element: the quantities printed in the rows; the 'printed atom' where the print gives one;
   ratio of each quantity to the atom; FLAG where the ratio is not a whole number.
3. the smallest common unit (gcd) of the printed quantities of each element, against the printed atom.
Prints PASS on the last line (FLAG lines are findings, not failures)."""
from fractions import Fraction as F
from math import gcd
from functools import reduce

def f(s):
    return F(str(s))

# T2 (p. 9, head P. 327): name, printed molecular weight, {element: quantity}
T2 = [
 ("Hydrogen", 2, {"H": 2}), ("Oxygen, ordinary", 32, {"O": 32}), ("Oxygen, electrised", 128, {"O": 128}),
 ("Sulphur below 1000", 192, {"S": 192}), ("Sulphur above 1000 (?)", 64, {"S": 64}), ("Phosphorus", 124, {"P": 124}),
 ("Chlorine", 71, {"Cl": 71}), ("Bromine", 160, {"Br": 160}), ("Iodine", 254, {"I": 254}), ("Nitrogen", 28, {"N": 28}),
 ("Arsenic", 300, {"As": 300}), ("Mercury", 200, {"Hg": 200}),
 ("Hydrochloric Acid", "36.5", {"Cl": "35.5", "H": 1}), ("Hydrobromic Acid", 81, {"Br": 80, "H": 1}),
 ("Hydriodic Acid", 128, {"I": 127, "H": 1}), ("Water", 18, {"O": 16, "H": 2}), ("Ammonia", 17, {"N": 14, "H": 3}),
 ("Arseniuretted Hyd.", 78, {"As": 75, "H": 3}), ("Phosphuretted Hyd.", 35, {"P": 32, "H": 3}),
 ("Calomel", "235.5", {"Cl": "35.5", "Hg": 200}), ("Corrosive Sublimate", 271, {"Cl": 71, "Hg": 200}),
 ("Arsenic Trichloride", "181.5", {"Cl": "106.5", "As": 75}), ("Protochloride of Phosphorus", "138.5", {"Cl": "106.5", "P": 32}),
 ("Perchloride of Iron", 325, {"Cl": 213, "Fe": 112}), ("Protoxide of Nitrogen", 44, {"O": 16, "N": 28}),
 ("Binoxide of Nitrogen", 30, {"O": 16, "N": 14}), ("Carbonic Oxide", 28, {"O": 16, "C": 12}),
 ("Carbonic Acid", 44, {"O": 32, "C": 12}), ("Ethylene", 28, {"H": 4, "C": 24}), ("Propylene", 42, {"H": 6, "C": 36}),
 ("Acetic Acid, hydrated", 60, {"H": 4, "O": 32, "C": 24}), ("Acetic Acid, anhydrous", 102, {"H": 6, "O": 48, "C": 48}),
 ("Alcohol", 46, {"H": 6, "O": 16, "C": 24}), ("Ether", 74, {"H": 10, "O": 16, "C": 48}),
]
# T3 hydrogen (p. 11): one molecule of ... contains n of hydrogen = n x 1
T3 = [("free hydrogen", 2), ("hydrochloric acid", 1), ("hydrobromic acid", 1), ("hydriodic acid", 1), ("hydrocyanic acid", 1),
      ("water", 2), ("sulphuretted hydrogen", 2), ("formic acid", 2), ("ammonia", 3), ("gaseous phosphuretted hydrogen", 3),
      ("acetic acid", 4), ("ethylene", 4), ("alcohol", 6), ("ether", 10)]
T3_printed_mult = [2, 1, 1, 1, 1, 2, 2, 2, 3, 3, 4, 4, 6, 10]
# T4 oxygen (p. 12): quantity, printed multiplier of 16
T4 = [("free oxygen", 32, 2), ("ozone", 128, 8), ("water", 16, 1), ("ether", 16, 1), ("acetic acid", 32, 2)]
# T5 chlorine (p. 12): quantity, printed multiplier of 35.5
T5 = [("free chlorine", 71, 2), ("hydrochloric acid", "35.5", 1), ("corrosive sublimate", 71, 2),
      ("chloride of arsenic", "106.5", 3), ("chloride of tin", 142, 4)]
# T6 (p. 15): carbon compounds: name, molecular weight, {el: q}, formula as printed
T6 = [("Carbonic Oxide", 28, {"C": 12, "O": 16}, "CO"), ("Carbonic Acid", 44, {"C": 12, "O": 32}, "CO2"),
      ("Sulphide of Carbon", 76, {"C": 12, "S": 64}, "CS2"), ("Marsh Gas", 16, {"C": 12, "H": 4}, "CH4"),
      ("Ethylene", 28, {"C": 24, "H": 4}, "C2H4"), ("Propylene", 42, {"C": 36, "H": 6}, "C3H6"),
      ("Ether", 74, {"C": 48, "H": 10, "O": 16}, "C4H10O")]
# T9 (p. 20, head [P, 337): chlorides: name, mol. weight, {el: q}, formula as printed
T9 = [("Free Chlorine", 71, {"Cl": 71}, "Cl2"), ("Hydrochloric Acid", "36.5", {"Cl": "35.5", "H": 1}, "HCl"),
      ("Calomel", "235.5", {"Cl": "35.5", "Hg": 200}, "HgCl"), ("Corrosive Sublimate", 271, {"Cl": 71, "Hg": 200}, "HgCl2"),
      ("Chloride of Ethyl", "64.5", {"Cl": "35.5", "H": 5, "C": 24}, "C2H5Cl"),
      ("Chloride of Acetyl", "78.5", {"Cl": "35.5", "H": 3, "C": 24, "O": 16}, "C2H3OCl"),
      ("Chloride of Ethylene", 99, {"Cl": 71, "H": 4, "C": 24}, "C2H4Cl2"),
      ("Chloride of Arsenic", "181.5", {"Cl": "106.5", "As": 75}, "AsCl3"),
      ("Protochloride of Phosphorus", "138.5", {"Cl": "106.5", "P": 32}, "PCl3"),
      ("Chloride of Boron", "117.5", {"Cl": "106.5", "B": 11}, "BCl3"),
      ("Bichloride of Tin", "259.6", {"Cl": 142, "Sn": "117.6"}, "SnCl4"),
      ("Chloride of Titanium", 198, {"Cl": 142, "Ti": 56}, "TiCl4"),
      ("Chloride of Silicon", 170, {"Cl": 142, "Si": 28}, "SiCl4"),
      ("Chloride of Zirconium", 231, {"Cl": 142, "Zr": 89}, "ZrCl4"),
      ("Chloride of Aluminium", 267, {"Cl": 213, "Al": 54}, "Al2Cl6"),
      ("Perchloride of Iron", 325, {"Cl": 213, "Fe": 112}, "Fe2Cl6"),
      ("Sesquichloride of Chromium", 319, {"Cl": 213, "Cr": 106}, "Cr2Cl6")]
# T7 (p. 16, head [PP. 333-4): atoms and molecules, weights as printed: name, weight, {el: q}, formula as printed
T7 = [("Atom of Hydrogen", 1, {"H": 1}, "H"), ("Molecule of Hydrogen", 2, {"H": 2}, "H2"), ("Atom of Oxygen", 16, {"O": 16}, "O"),
      ("Molecule of ordinary Oxygen", 32, {"O": 32}, "O2"), ("Molecule of electrised Oxygen (Ozone)", 128, {"O": 128}, "O8"),
      ("Atom of Sulphur", 32, {"S": 32}, "S"), ("Molecule of Sulphur above 1000 (Bineau)", 64, {"S": 64}, "S2"),
      ("Molecule of Sulphur below 1000", 192, {"S": 192}, "S6"), ("Water", 18, {"O": 16, "H": 2}, "H2O"),
      ("Sulphuretted Hydrogen", 34, {"S": 32, "H": 2}, "H2S")]
# atoms as the print states them (page): H 1, Cl 35.5, Br 80, I 127 (p. 19); C 12 (p. 14); O 16 (p. 12); S 32 (p. 16);
# Hg 200 (p. 21); others are not stated as a number on the pages read for this table
PRINTED_ATOM = {"H": F(1), "Cl": F("35.5"), "Br": F(80), "I": F(127), "C": F(12), "O": F(16), "S": F(32), "Hg": F(200)}

nflag = 0
def flag(msg):
    global nflag
    nflag += 1
    print("FLAG", msg)

def check_sums(name, rows):
    n = 0
    for r in rows:
        nm, mw, comp = r[0], f(r[1]), r[2]
        s = sum(f(v) for v in comp.values())
        n += 1
        if s != mw:
            flag(f"{name} {nm}: printed {mw}, components sum to {s}, difference {mw - s}")
    print(f"{name}: {n} rows, sums checked")

check_sums("T2", T2)
check_sums("T6", T6)
check_sums("T9", T9)
check_sums("T7", T7)

# T3
for (nm, q), m in zip(T3, T3_printed_mult):
    if F(q) / 1 != m:
        flag(f"T3 {nm}: {q} against printed {m} x 1")
print("T3:", len(T3), "rows; every quantity is an integral multiple of 1 (hydrogen)")
for nm, q, m in T4:
    if f(q) != 16 * m:
        flag(f"T4 {nm}: {q} against {m} x 16")
print("T4:", len(T4), "rows checked against the printed multipliers of 16")
for nm, q, m in T5:
    if f(q) != F("35.5") * m:
        flag(f"T5 {nm}: {q} against {m} x 35.5")
print("T5:", len(T5), "rows checked against the printed multipliers of 35.5")

# per element: quantities over T2, T6, T9 (distinct (table,row) quantities); atom = printed or smallest quantity
quant = {}
for tab, rows in (("T2", T2), ("T6", T6), ("T9", T9), ("T7", T7)):
    for r in rows:
        for el, q in r[2].items():
            quant.setdefault(el, []).append((tab, r[0], f(q)))

def fgcd(vals):
    # gcd of fractions: scale to integers by the lcm of denominators
    den = reduce(lambda a, b: a * b // gcd(a, b), [v.denominator for v in vals], 1)
    ints = [int(v * den) for v in vals]
    return F(reduce(gcd, ints), den)

print()
print("element | printed atom | smallest common unit (gcd of the printed quantities) | rows | ratios not whole")
for el, lst in quant.items():
    vals = [q for _, _, q in lst]
    g = fgcd(vals)
    atom = PRINTED_ATOM.get(el)
    base = atom if atom is not None else min(vals)
    bad = [(t, n, q / base) for t, n, q in lst if (q / base).denominator != 1]
    note = "printed atom" if atom is not None else "no printed atom on the table pages: smallest quantity used (agent)"
    print(f"{el:2s} | {str(atom) if atom else '-':6s} | gcd {str(g):6s} | {len(lst):2d} rows | base {base} ({note})")
    for t, n, r in bad:
        flag(f"{el} in {t} {n}: quantity / base = {float(r):.4f} = {r} not a whole number")
    if atom is not None and g != atom and g % atom != 0:
        flag(f"{el}: gcd {g} is not a multiple of the printed atom {atom}")
    if len(lst) == 1 or len({q for q in vals}) == 1:
        print(f"   NOTE {el}: only one distinct quantity ({vals[0]}) in the tables: the table alone cannot show the atom is smaller")

# the rows: P (phosphorus 124) is the case to show
print()
print("number of rows: T2", len(T2), "T3", len(T3), "T4", len(T4), "T5", len(T5), "T6", len(T6), "T9", len(T9),
      "T7", len(T7), "total", len(T2) + len(T3) + len(T4) + len(T5) + len(T6) + len(T9) + len(T7))
print("FLAGs:", nflag)
assert len(T2) == 34 and len(T9) == 17
print("PASS")
