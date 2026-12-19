"""ch25 S6b task "predict": Mendeleev 1871 paper (Annalen Suppl. VIII, pp. 133-229).
Tables I and II as read on the Seubert 1895 reprint images (K68 pp. 54 and 56; IMG, reprint), the
neighbour rule with exact fractions, and printed prediction (1871) against printed finding.
Run: python -X utf8 -I predict1871.py   (last line must be PASS)
A difference between a printed number and a computed number is a FLAG; it is reported, not a failure.
"""
from fractions import Fraction as F

def Fr(s):  # decimal string with comma or point -> exact Fraction
    return F(str(s).replace(",", "."))

flags = []
def flag(msg):
    flags.append(msg); print("FLAG:", msg)

# ---- Table II (K68 p. 56): rows 1..12, groups I..VII, then group VIII. None = gap with no number.
# value = (symbol, weight); '?' marks as printed.
T2 = {
 1: {"I": ("H", "1")},
 2: {"I": ("Li", "7"), "II": ("Be", "9,4"), "III": ("B", "11"), "IV": ("C", "12"), "V": ("N", "14"), "VI": ("O", "16"), "VII": ("F", "19")},
 3: {"I": ("Na", "23"), "II": ("Mg", "24"), "III": ("Al", "27,3"), "IV": ("Si", "28"), "V": ("P", "31"), "VI": ("S", "32"), "VII": ("Cl", "35,5")},
 4: {"I": ("K", "39"), "II": ("Ca", "40"), "III": ("-", "44"), "IV": ("Ti", "48"), "V": ("V", "51"), "VI": ("Cr", "52"), "VII": ("Mn", "55"),
     "VIII": [("Fe", "56"), ("Co", "59"), ("Ni", "59"), ("Cu", "63")]},
 5: {"I": ("Cu", "63"), "II": ("Zn", "65"), "III": ("-", "68"), "IV": ("-", "72"), "V": ("As", "75"), "VI": ("Se", "78"), "VII": ("Br", "80")},
 6: {"I": ("Rb", "85"), "II": ("Sr", "87"), "III": ("?Yt", "88"), "IV": ("Zr", "90"), "V": ("Nb", "94"), "VI": ("Mo", "96"), "VII": ("-", "100"),
     "VIII": [("Ru", "104"), ("Rh", "104"), ("Pd", "106"), ("Ag", "108")]},
 7: {"I": ("Ag", "108"), "II": ("Cd", "112"), "III": ("In", "113"), "IV": ("Sn", "118"), "V": ("Sb", "122"), "VI": ("Te", "125"), "VII": ("J", "127")},
 8: {"I": ("Cs", "133"), "II": ("Ba", "137"), "III": ("?Di", "138"), "IV": ("?Ce", "140")},
 9: {},
 10: {"III": ("?Er", "178"), "IV": ("?La", "180"), "V": ("Ta", "182"), "VI": ("W", "184"),
      "VIII": [("Os", "195"), ("Ir", "197"), ("Pt", "198"), ("Au", "199")]},
 11: {"I": ("Au", "199"), "II": ("Hg", "200"), "III": ("Tl", "204"), "IV": ("Pb", "207"), "V": ("Bi", "208")},
 12: {"IV": ("Th", "231"), "VI": ("U", "240")},
}
ORDER = ["I", "II", "III", "IV", "V", "VI", "VII"]

# Assert 1: along each row the weights do not decrease from group I to VII; group VIII follows.
n_cells = 0
for r, row in T2.items():
    seq = [Fr(row[g][1]) for g in ORDER if g in row]
    n_cells += len(seq)
    assert seq == sorted(seq), ("row order broken", r, seq)
    if "VIII" in row:
        v8 = [Fr(w) for _, w in row["VIII"]]
        assert v8 == sorted(v8), ("group VIII order broken", r, v8)
        assert min(v8) >= max(seq) - 5, ("group VIII not next to group VII", r)  # Fe 56 after Mn 55 etc.
# Assert 2: down each group the weights increase with the row number. Exceptions are named.
for g in ORDER:
    col = [(r, row[g][0], Fr(row[g][1])) for r, row in T2.items() if g in row]
    ws = [w for _, _, w in col]
    # Cu 63 appears in row 4 (group VIII) and row 5 (group I); Ag in rows 6 and 7; Au in rows 10 and 11: repeats are listed
    # once as the row of a group VIII member and once as the first member of group I of the next double row.
    assert ws == sorted(ws), ("group order broken", g, col)
print("Table II: rows", len(T2), "cells with a weight in groups I-VII:", n_cells, "- row order and group order hold.")

# Exceptions printed in the 1871 table (named, not hidden):
#  Co = Ni = 59 (equal), Ru = Rh = 104 (equal): the print gives equal numbers for neighbours in group VIII.
assert Fr("59") == Fr("59") and Fr("104") == Fr("104")
#  Te = 125 against J = 127 and Sb = 122: order holds, but Te comes before J although Te is the heavier chemical analogue of Se.
#  Di = 138 stands in row 8 before Ce = 140 and after Ba = 137 (order holds).
#  Cu 63, Ag 108, Au 199 appear twice (group I of the next row and group VIII of the row before).

# ---- Table I (K68 p. 54), same numbers; Te is "125?" there and "125" in Table II.
T1_Te = ("Te", "125?"); T2_Te = ("Te", "125")
flag("Te is printed 125? in Table I (K68 p. 54) and 125 in Table II (K68 p. 56); the note on p. 55 says 125? and not 128.")
# Table I has "?Yt=88?" and "?La=180?" with question marks on the weight; Table II has "?Yt 88" with the symbol mark only.

# ---- Neighbour rule: the print states 'Mitte' / 'Mittelstelle' in words (p. 200); it gives no arithmetic.
# Everything below is the agent's step: the arithmetic mean of the two neighbours, exact.
w = {k: Fr(v) for k, v in [("Zn", "65"), ("As", "75"), ("Al", "27,3"), ("In", "113"), ("Si", "28"), ("Sn", "118"),
                          ("Ca", "40"), ("Ti", "48"), ("Ea", "68"), ("Es", "72"), ("Mg", "24"), ("Eb", "44")]}
def mean(a, b): return (w[a] + w[b]) / 2
rules = [
 ("Eb row: (Ca+Ti)/2", mean("Ca", "Ti"), w["Eb"]),
 ("Ea row: (Zn+As)/2", mean("Zn", "As"), w["Ea"]),
 ("Ea column: (Al+In)/2", mean("Al", "In"), w["Ea"]),
 ("Ea: (Zn+Es)/2 with Es = 72 (print: 'Mitte zwischen Zn und Es')", mean("Zn", "Es"), w["Ea"]),
 ("Es: (Ea+As)/2 with Ea = 68 (print: 'Mittelstelle zwischen Ea und As')", mean("Ea", "As"), w["Es"]),
 ("Es column: (Si+Sn)/2", mean("Si", "Sn"), w["Es"]),
]
for name, m, printed in rules:
    d = m - printed
    print(f"{name} = {m} ({float(m):.4f}); printed {printed}; mean minus printed = {d} ({float(d):+.4f})")
assert mean("Ca", "Ti") == 44
assert mean("Zn", "As") == 70 and mean("Al", "In") == F(7015, 100) and mean("Zn", "Es") == F(137, 2)
assert mean("Ea", "As") == F(143, 2) and mean("Si", "Sn") == 73
flag("neighbour means for Ea: 70 (row) and 70.15 (column) against the printed 68; the printed number is not the mean of Zn/As or Al/In.")
flag("neighbour means for Es: 71.5 (Ea,As) and 73 (Si,Sn) against the printed 72; 72 lies between them.")
# Eb: the mean of Ca/Ti is exactly 44, the printed value.

# ---- Volume and density arithmetic printed in the paper, tested (agent's step; Cl = 35,5; O = 16).
Cl, O = Fr("35,5"), Fr(16)
def chk(label, computed, printed, tol):
    diff = computed - Fr(printed)
    ok = abs(diff) <= Fr(tol)
    print(f"{label}: computed {float(computed):.4f}, printed {printed}, diff {float(diff):+.4f}", "" if ok else "  <-- outside print rounding")
    return ok
if not chk("Ea density = 68 / volume 11.5", w["Ea"] / Fr("11,5"), "6,0", "0.05"):
    flag("Ea: 68/11.5 = 5.91; the German print (p. 200) says 6,0 and the French note of 1875 says 5,9. The French number is the computed one.")
chk("Ea volume = mean of Zn 9 and As 14", (Fr(9) + Fr(14)) / 2, "11,5", "0")
if not chk("Es volume = mean of Si 11 and Sn 16", (Fr(11) + Fr(16)) / 2, "13", "0.25"):
    flag("Es volume: mean of Si 11 and Sn 16 is 13.5; the print says 13.")
chk("Es density = 72 / 13", w["Es"] / 13, "5,5", "0.05")
chk("Eb2O3 density = (2*44+3*16) / 39", (2 * w["Eb"] + 3 * O) / 39, "3,5", "0.05")
if not chk("EbCl3 density = (44+3*35.5) / 78", (w["Eb"] + 3 * Cl) / 78, "2,0", "0.05"):
    flag("EbCl3: (44+106.5)/78 = 1.93; the print says 2,0.")
chk("Eb density = 44 / 15", w["Eb"] / 15, "3,0", "0.1")
chk("EsO2 density = (72+32) / 22", (w["Es"] + 2 * O) / 22, "4,7", "0.05")
chk("EsCl4 density = (72+4*35.5) / 113", (w["Es"] + 4 * Cl) / 113, "1,9", "0.05")
ea_cl = (2 * 0 + w["Ea"]) / (w["Ea"] + 3 * Cl)
print("EaCl3 per cent metal:", float(ea_cl * 100), "(French note 1875: 39 and 61 per cent)")
assert round(float(ea_cl * 100)) == 39 and round(100 - float(ea_cl * 100)) == 61

# Eb: chloride volume by the mean of CaCl2 49 and TiCl4 109; equivalent 44/3
mv = (Fr(49) + Fr(109)) / 2
print("EbCl3 volume: mean of 49 and 109 =", mv, "; printed 78")
flag("EbCl3 volume: the mean of CaCl2 49 and TiCl4 109 is 79; the print says 78.")
assert mv == 79 and w["Eb"] / 3 == F(44, 3) and 12 < F(44, 3) < 20

# ---- printed prediction (1871) / printed finding: exact differences and ratios.
# (test, quantity, unit, predicted, source of prediction, found, source of finding)
P_DE = "1871 print (K68 pp. 92-96, IMG)"
rows = [
 ("Ga/Ea", "atomic weight", "-", "68", P_DE, None, "not found in CR 81-83 OCR searched"),
 ("Ga/Ea", "density of metal, German 1871", "g/cm3 (water = 1)", "6,0", P_DE, "4,7", "Lecoq, CR 82, 1 May 1876, p. 1037 (IMG)"),
 ("Ga/Ea", "density of metal, German 1871", "g/cm3", "6,0", P_DE, "5,935", "Lecoq, CR 83, 18 Sep 1876, p. 613 (IMG)"),
 ("Ga/Ea", "density of metal, French 1875", "g/cm3", "5,9", "Mendeleev, CR 81, 22 Nov 1875, p. 970 (IMG)", "4,7", "CR 82 p. 1037"),
 ("Ga/Ea", "density of metal, French 1875", "g/cm3", "5,9", "CR 81 p. 970", "5,935", "CR 83 p. 613"),
 ("Ga/Ea", "density of metal, French 1875", "g/cm3", "5,9", "CR 81 p. 970", "5,956", "CR 83 p. 613 (second sample, 24.45 C)"),
 ("Sc/Eb", "atomic weight", "-", "44", P_DE, "45", "Cleve, CR 89, 18 Aug 1879, p. 420-421 (p. 421 IMG)"),
 ("Sc/Eb", "density of oxide", "g/cm3", "3,5", P_DE, "3,8", "Cleve, CR 89 p. 422 (IMG)"),
 ("Ge/Es", "atomic weight", "-", "72", P_DE, "72,32", "Winkler, J. prakt. Chem. [2] 34 p. 224 (IMG)"),
 ("Ge/Es", "density of metal", "g/cm3", "5,5", P_DE, "5,469", "Winkler p. 201 (IMG)"),
 ("Ge/Es", "density of oxide", "g/cm3", "4,7", P_DE, "4,703", "Winkler p. 212 (IMG)"),
 ("Ge/Es", "boiling point of chloride", "deg C", "100", P_DE, "86", "Winkler p. 224 (IMG)"),
 ("Ge/Es", "density of chloride", "g/cm3", "1,9", P_DE, "1,887", "Winkler p. 224 (IMG), at 18.0 C, prediction at 0 C"),
 ("Ge/Es", "volume of chloride", "cm3/mol", "113", P_DE, "113,3", "Winkler p. 224 (IMG)"),
]
print("\ntest | quantity | predicted | found | found - predicted | found / predicted")
for t, q, u, p, ps, f, fs in rows:
    if f is None:
        print(f"{t} | {q} | {p} | not found ({fs})"); continue
    P, Fd = Fr(p), Fr(f)
    d, ratio = Fd - P, Fd / P
    print(f"{t} | {q} | {p} | {f} | {d} = {float(d):+.4f} | {ratio} = {float(ratio):.5f}")
# spot asserts on exact arithmetic
assert Fr("4,7") - Fr("6,0") == F(-13, 10) and Fr("4,7") / Fr("6,0") == F(47, 60)
assert Fr("5,935") - Fr("5,9") == F(7, 200) and Fr("5,935") - Fr("6,0") == F(-13, 200)
assert Fr("45") - Fr("44") == 1 and Fr("3,8") - Fr("3,5") == F(3, 10)
assert Fr("72,32") - Fr("72") == F(8, 25) and Fr("5,469") - Fr("5,5") == F(-31, 1000)
assert Fr("4,703") - Fr("4,7") == F(3, 1000) and Fr("86") - Fr("100") == -14
# Gallium melting points printed on CR 83 p. 612 (IMG): six samples and the printed mean
mp = [Fr(x) for x in ("30,14", "30,16", "30,14", "30,15", "30,16", "30,16")]
m = sum(mp) / 6
print("gallium melting points, mean of six:", m, float(m), "printed mean 30,15 (IMG); OCR read 30,19")
assert round(float(m), 2) == 30.15
flag("the OCR of CR 83 p. 612 gives the mean melting point 30,19; the image gives 30,15; the six values give 30.15.")
# gallium density mean on CR 83 p. 613: (5,90 + 5,97)/2
assert (Fr("5,90") + Fr("5,97")) / 2 == Fr("5,935")
# germanium volume of the metal and of the oxide (agent's step, from Winkler's own numbers)
print("Ge atomic volume = 72.32 / 5.469 =", float(Fr("72,32") / Fr("5,469")), "(Mendeleev: annähernd 13)")
print("GeO2 volume = (72.32 + 31.92) / 4.703 =", float((Fr("72,32") + Fr("31,92")) / Fr("4,703")), "(Mendeleev: ungefähr 22)")
# changed weights, 1871 Table against the 1875 note (CR 81 p. 970, IMG): differences are FLAGS
changed = [("In", "113", "113"), ("U", "240", "240"), ("Ce", "138", "138"), ("Th", "231", "232"), ("Yt", "88", "90"), ("Er", "178", "171")]
for sym, w71, w75 in changed:
    if w71 != w75:
        flag(f"{sym}: 1871 Table II prints {w71}; the 1875 French note prints {w75}.")
print(f"\n{len(flags)} FLAGS")
print("PASS")
