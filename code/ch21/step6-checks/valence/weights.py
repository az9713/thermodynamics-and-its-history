"""Weights as printed, by print and element; plus arithmetic checks of the formulae that the prints give. Prints PASS last.
A cell is the number as printed with its page and label (IMG = read on the page image; OCR = machine text only), or '-' when the print gives no number
(read pages only; Couper's and Kekule's 1857/1858 papers have no table of weights).
usage: python -X utf8 -I weights.py"""
ELEM = ["H", "C", "O", "N", "S", "Cl", "Hg", "Ag", "Na", "K"]
T = {
 "Couper CR t.46 (1858)":      {"C": "12 (p. 1157, IMG)", "O": "8 (p. 1157, IMG)"},
 "Couper Annales t.53 (1858)": {"C": "12 (p. 483, IMG; 'avec Gerhardt')", "O": "'equivalent' undoubled, no number (p. 483, IMG)", "S": "'equivalents generalement admis', no number (p. 483-484)"},
 "Kekule Annalen 104 (1857)":  {"C": "12 (p. 133 note, IMG; 'C = 12 aequivalent 4 At. H')", "O": "struck O, no number; water written OH2 (p. 133, IMG)"},
 "Kekule Annalen 106 (1858)":  {"C": "struck C, no number (pp. 153-155, IMG)", "O": "struck O, no number (pp. 154-155, IMG)"},
 "Kekule Lehrbuch 1 (1861)":   {"H": "1 (p. 100, IMG)", "C": "12 (p. 35 and p. 100, IMG; 'C = 6 wenn H = 1' called old)", "O": "16 (p. 35, p. 100, IMG; 'O = 2 O (alt)')",
                                "N": "14 (p. 100, IMG)", "S": "32 (p. 35, p. 100, IMG)", "Cl": "35.5 (p. 100, IMG)", "Hg": "200 (footnotes of later chapters, OCR only; not in the p. 100 table)",
                                "Ag": "108 (p. 100, IMG)", "Na": "23 (p. 100, IMG)", "K": "39.2 (p. 100, IMG)"},
}
for k, row in T.items():
    print("== " + k)
    for e in ELEM:
        print("   %-2s %s" % (e, row.get(e, "-")))

# Which scale: decided by the print's own numbers or formulae
scale = {
 "Couper CR t.46 (1858)":      "C = 12 with O = 8 (printed): CO2 and CO4 written as the equivalents 28 and 44; the 'equivalent' scale for O",
 "Couper Annales t.53 (1858)": "C = 12 'avec Gerhardt' but O not doubled ('impossible de doubler l'equivalent de l'oxygene'): a mixed scale, by the print's own words",
 "Kekule Annalen 104 (1857)":  "C = 12, struck O with OH2 for water: Gerhardt's scale (O = 16)",
 "Kekule Annalen 106 (1858)":  "struck C, struck O, H2O type: Gerhardt's scale by the signs; no number printed",
 "Kekule Lehrbuch 1 (1861)":   "Gerhardt's scale (O = 16, C = 12), stated and tabulated (p. 100)",
}
print("== scale")
for k, v in scale.items():
    print("%-28s %s" % (k, v))

# arithmetic checks (the print's numbers; no claim about any compound beyond the print's own formula)
H, C, O, S = 1, 12, 16, 32
assert C + 2 * 8 == 28 and C + 4 * 8 == 44           # Couper CR: CO2/CO4 with C = 12, O = 8 -> 28 and 44 (the oxide of carbon and carbonic acid as equivalents)
assert C + 2 * O == 44                                # Kekule/Lehrbuch: C(Theta)2 with O = 16 -> 44, same carbonic acid on Gerhardt's scale
# Kekule 1858 p. 153: sum of the 'chemische Einheiten' bound to one carbon atom = 4, for each listed example (units: H, Cl = 1; O, S = 2; N = 3)
unit = {"H": 1, "Cl": 1, "O": 2, "S": 2, "N": 3, "C": 4}
ex = {"CH4": {"H": 4}, "CCl4": {"Cl": 4}, "CH3Cl": {"H": 3, "Cl": 1}, "CHCl3": {"H": 1, "Cl": 3}, "COCl2": {"O": 1, "Cl": 2},
      "CO2": {"O": 2}, "CS2": {"S": 2}, "CNH": {"N": 1, "H": 1}}
for f, comp in ex.items():
    # for CO2 and CS2 each oxygen/sulphur (2 units) is bound by 2 units of the carbon atom: 2 + 2 = 4 units of carbon used by 2 atoms of 2 units -> sum of units = 4
    assert sum(unit[a] * n for a, n in comp.items()) == 4, f
# Kekule 1858 p. 154-155 and Lehrbuch p. 163: n carbon atoms in the simplest 'Aneinanderlagerung' hold n(4-2)+2 = 2n+2 units
for n, shown in [(1, None), (2, 6), (3, 8), (4, 10), (5, 12)]:
    f = n * (4 - 2) + 2
    assert f == 2 * n + 2
    if shown is not None:
        assert f == shown, (n, f, shown)               # 6 (p. 154), 8 and 10 (Lehrbuch p. 163), 12 (p. 155 and p. 163)
# Wurtz/Kekule-type check: saturated hydrocarbon C(n)H(2n+2) with C = 12, H = 1 for n = 2 and 5
assert 2 * C + 6 * H == 30 and 5 * C + 12 * H == 72
print("PASS")
