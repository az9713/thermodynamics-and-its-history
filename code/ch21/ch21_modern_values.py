# ponytail: modern values for chapter 21, each from one cited table; prints PASS. Run from the book root: python -X utf8 code/ch21/ch21_modern_values.py
# Tables, read 2026-12-14 by this script's author (CH21-FRAME.md Part 4, D18):
# (1) CIAAW, Standard Atomic Weights 2024 (https://ciaaw.org/atomic-weights.htm; the page says the table rests on "Atomic Weights 2021" with revisions of Gd, Lu, Zr in 2024).
#     A single value is the printed value; an interval [a, b] is printed as an interval and is used here as an interval (no conventional value is taken from another table).
# (2) NIST, CODATA: molar gas constant R = 8.314 462 618... J/(mol K) and Avogadro constant N_A = 6.022 140 76e23 /mol, both exact in the SI of 2019 (physics.nist.gov/cuu/Constants).
# (3) The thermochemical calorie 4.184 J and the International Table calorie 4.1868 J are exact by definition. The Sunto does not say which water temperature its unit of heat has.
# What this file computes: (a) the ratio of each weight printed in the Sunto (hydrogen = 1, the half molecule of hydrogen as unit) to the modern table;
# (b) the Dulong-Petit limit 3R per mole of atoms in calories, beside the 37 products of the Sunto (5.987 to 7.237) and the six corrected products;
# (c) the mass of the hydrogen atom in grams beside the Sunto's "millionth of a milligram", which the print gives as a teaching device ("suppose").
# Each is a [comparison by this book]. No modern specific heat is used: the table of CIAAW holds none, and no second table is cited.
from fractions import Fraction as Fr
# (a) modern atomic weights: value or interval (lo, hi)
M = {"H": (1.00784, 1.00811), "C": (12.0096, 12.0116), "N": (14.00643, 14.00728), "O": (15.99903, 15.99977), "Na": 22.98976928, "S": (32.059, 32.076),
     "Cl": (35.446, 35.457), "K": 39.0983, "Fe": 55.845, "Cu": 63.546, "Zn": 65.38, "As": 74.921595, "Br": (79.901, 79.907), "Ag": 107.8682, "Sn": 118.710,
     "I": 126.90447, "Pt": 195.084, "Au": 196.96657, "Hg": 200.592, "Pb": (206.14, 207.94), "Mn": 54.938043, "Ca": 40.078, "Mg": (24.304, 24.307), "Ba": 137.327}
SUNTO = {"H": 1, "C": 12, "N": 14, "O": 16, "Na": 23, "S": 32, "Cl": 35.5, "K": 39, "Fe": 56, "Cu": 63, "Zn": 66, "As": 75, "Br": 80, "Ag": 108, "Sn": 117.6,
         "I": 127, "Pt": 197, "Au": 196.32, "Hg": 200, "Pb": 207, "Mn": 55, "Ca": 40, "Mg": 24, "Ba": 137}
RATIO = {}
for k, w in SUNTO.items():
    m = M[k]
    lo, hi = (m, m) if not isinstance(m, tuple) else m
    mid = (lo + hi) / 2
    inside = lo <= w <= hi
    RATIO[k] = w / mid
    print("%-2s Sunto %-6s modern %-22s ratio Sunto/modern(mid) %.4f%s" % (k, w, m if isinstance(m, tuple) else "%.6g" % m, w / mid, "  (inside the interval)" if inside and lo != hi else ""))
# the weights that differ from the modern value by more than 0.5 per cent
far = sorted(k for k in RATIO if abs(RATIO[k] - 1) > 0.005)
print("Sunto weights more than 0.5 per cent from the modern mid value:", far)
assert far == ["Cu", "H", "Mg", "Pt", "Sn", "Zn"], far                                              # no rescaling: hydrogen 1 is 0.79 per cent below the modern 1.008
assert abs(RATIO["Hg"] - 200 / 200.592) < 1e-12 and abs(RATIO["Hg"] - 0.9970) < 5e-5               # mercury 200: 0.30 per cent below 200.592
assert abs(RATIO["Zn"] - 1.0095) < 5e-5 and abs(RATIO["Pt"] - 1.0098) < 5e-5 and abs(RATIO["Sn"] - 0.9906) < 5e-5 and abs(RATIO["Mg"] - 0.9874) < 5e-5 and abs(RATIO["H"] - 0.9921) < 5e-5
assert abs(RATIO["Au"] - 0.9967) < 5e-5 and abs(RATIO["Cu"] - 0.9914) < 5e-5 and abs(RATIO["As"] - 1.0010) < 5e-5
assert M["Pb"][0] <= 207 <= M["Pb"][1]                                                              # lead 207 is inside the wide CIAAW interval
assert all(abs(RATIO[k] - 1) < 0.013 for k in RATIO)                                                # every printed weight is within 1.3 per cent (largest: Mg 1.26)
# hydrogen = 1 against oxygen = 16: the modern ratio O/H from the interval mid values
oh = ((M["O"][0] + M["O"][1]) / 2) / ((M["H"][0] + M["H"][1]) / 2)
print("modern O/H = %.4f against the Sunto 16" % oh)
assert abs(oh - 15.874) < 5e-3, oh
# (b) the limit 3R
R = 8.314462618
CAL = {"4.184 J (thermochemical)": 4.184, "4.1868 J (International Table)": 4.1868}
D3R = 3 * R
print("3R = %.4f J/(mol K)" % D3R)
assert abs(D3R - 24.9434) < 5e-4
lims = {}
for name, c in CAL.items():
    lims[name] = D3R / c
    print("3R in calories with %s: %.4f cal/(mol K)" % (name, lims[name]))
assert abs(lims["4.184 J (thermochemical)"] - 5.9615) < 5e-4 and abs(lims["4.1868 J (International Table)"] - 5.9575) < 5e-4
L = lims["4.184 J (thermochemical)"]
lo_p, hi_p = 5.98710, 7.23682
print("Sunto products against 3R/4.184: lowest %.4f, highest %.4f" % (lo_p / L, hi_p / L))
assert abs(lo_p / L - 1.0043) < 5e-4 and abs(hi_p / L - 1.2139) < 5e-4
# the change of the limit between the two calories is 0.07 per cent, far below the 1.2087 spread of the products
assert abs(lims["4.184 J (thermochemical)"] / lims["4.1868 J (International Table)"] - 1) < 8e-4
# copper: 63 x 0.09515 = 5.99445 against the printed 6
assert abs(63 * 0.09515 - 5.99445) < 1e-9 and abs(5.99445 / L - 1.0055) < 5e-4
# (c) the mass of a hydrogen atom against "a millionth of a milligram" (1e-6 mg = 1e-9 g)
NA = 6.02214076e23
mid_H = (M["H"][0] + M["H"][1]) / 2
mH = mid_H / NA                    # grams (molar mass in g/mol over N_A)
SUNTO_DEVICE = 1e-6 * 1e-3         # grams
print("modern hydrogen atom: %.4e g; Sunto's device: %.1e g; ratio device/modern = %.3e" % (mH, SUNTO_DEVICE, SUNTO_DEVICE / mH))
assert abs(mH - 1.6738e-24) < 5e-28 and 5.9e14 < SUNTO_DEVICE / mH < 6.1e14
print("PASS")
