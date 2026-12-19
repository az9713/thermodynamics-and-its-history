"""ch25 S6b task "table": Mendeleev's table of 1869, as printed in the German abstract
(Zeitschrift fuer Chemie 12 = N.F. 5, 1869, pp. 405-406; item bub_gb_tRI0AAAAIAAJ, leaves 411-412).
Every number was copied from the page image (IMG), with a comma as decimal sign in print.
A difference between a printed number and a computed number is a FLAG, not a failure.
Run: python -X utf8 -I table1869.py
"""
from fractions import Fraction as F

def w(s):
    return F(s.replace(",", "."))

# --- German abstract, p. 405: 19 printed lines, 6 column slots (0..5). None = empty slot.
# cell = (symbols, weight string, question marks: 'lead' = "?" before symbol, 'trail' = "?" after number)
G = [
 {3: ("Ti", "50"), 4: ("Zr", "90"), 5: ("?", "180", "lead")},
 {3: ("V", "51"), 4: ("Nb", "94"), 5: ("Ta", "182")},
 {3: ("Cr", "52"), 4: ("Mo", "96"), 5: ("W", "186")},
 {3: ("Mn", "55"), 4: ("Rh", "104,4"), 5: ("Pt", "197,4")},
 {3: ("Fe", "56"), 4: ("Ru", "104,4"), 5: ("Ir", "198")},
 {3: ("Ni=Co", "59"), 4: ("Pd", "106,6"), 5: ("Os", "199")},
 {0: ("H", "1"), 3: ("Cu", "63,4"), 4: ("Ag", "108"), 5: ("Hg", "200")},
 {1: ("Be", "9,4"), 2: ("Mg", "24"), 3: ("Zn", "65,2"), 4: ("Cd", "112")},
 {1: ("B", "11"), 2: ("Al", "27,4"), 3: ("?", "68", "lead"), 4: ("Ur", "116"), 5: ("Au", "197", "trail")},
 {1: ("C", "12"), 2: ("Si", "28"), 3: ("?", "70", "lead"), 4: ("Sn", "118")},
 {1: ("N", "14"), 2: ("P", "31"), 3: ("As", "75"), 4: ("Sb", "122"), 5: ("Bi", "210", "trail")},
 {1: ("O", "16"), 2: ("S", "32"), 3: ("Se", "79,4"), 4: ("Te", "128", "trail")},
 {1: ("F", "19"), 2: ("Cl", "35,5"), 3: ("Br", "80"), 4: ("J", "127")},
 {0: ("Li", "7"), 1: ("Na", "23"), 2: ("K", "39"), 3: ("Rb", "85,4"), 4: ("Cs", "133"), 5: ("Tl", "204")},
 {2: ("Ca", "40"), 3: ("Sr", "87,6"), 4: ("Ba", "137"), 5: ("Pb", "207")},
 {2: ("?", "45", "lead"), 3: ("Ce", "92")},
 {2: ("?Er", "56", "lead"), 3: ("La", "94")},
 {2: ("?Yt", "60", "lead"), 3: ("Di", "95")},
 {2: ("?In", "75,6", "lead"), 3: ("Th", "118", "trail")},
]

cells = []  # (row, col, sym, weight Fraction, qmark)
for r, line in enumerate(G):
    for c, t in line.items():
        cells.append((r, c, t[0], w(t[1]), t[2] if len(t) > 2 else ""))

def col(c):
    return [x for x in cells if x[1] == c]

def row(r):
    return [x for x in cells if x[0] == r]

print("== German table: cells =", len(cells), "(6 column slots, 19 lines)")
print("cells per column:", [len(col(c)) for c in range(6)])
assert len(cells) == 66
unnamed = [x for x in cells if x[2] == "?"]
named_cells = [x for x in cells if x[2] != "?"]
symbols = sum(len(x[2].split("=")) for x in named_cells)  # Ni=Co counts twice
print("cells with symbol:", len(named_cells), "| cells with bare '?':", len(unnamed),
      "| symbols incl. Ni and Co separately:", symbols)
assert (len(named_cells), len(unnamed), symbols) == (62, 4, 63)
trail = [x[2] for x in cells if x[4] == "trail"]
lead = [x[2] + "=" + str(float(x[3])) for x in cells if x[4] == "lead"]
print("'?' after the number:", trail, "| '?' before the symbol:", lead)
assert sorted(trail) == ["Au", "Bi", "Te", "Th"] and len(lead) == 7
print("FLAG: the task names '63' as the usual figure; it equals the count of SYMBOLS incl. Ni and Co (63), not the count of cells (66);"
      " 62 cells carry a symbol; 3 of the 63 symbols are '?Er','?Yt','?In' (hypothetical).")

# --- rows: weights ascend left to right (non-strict)
for r in range(len(G)):
    ws = [x[3] for x in sorted(row(r), key=lambda t: t[1])]
    assert ws == sorted(ws), ("row out of order", r, ws)
print("rows: all 19 printed lines ascend left to right (Rh=Ru 104,4 is a tie within a column, not a row).")

# --- columns: weights ascend downward, except the named exceptions
exc_allowed = {("Te", "J"), ("Hg", "Au"), ("Bi", "Tl")}
found = set()
for c in range(6):
    cc = sorted(col(c), key=lambda t: t[0])
    for a, b in zip(cc, cc[1:]):
        if b[3] < a[3]:
            found.add((a[2], b[2]))
            print(f"  EXCEPTION col {c}: {a[2]}={float(a[3])} printed above {b[2]}={float(b[3])}")
assert found == exc_allowed, found
print("column exceptions found:", sorted(found), "(the abstract names only Te in its conclusion 7)")
rhru = [x for x in cells if x[2] in ("Rh", "Ru")]
assert rhru[0][3] == rhru[1][3] == w("104,4")
print("tie: Rh = Ru = 104,4 (same column, consecutive)")

# --- the abstract's conclusions, recomputed with exact fractions
def wt(sym):
    return [x[3] for x in cells if x[2] == sym][0]

print("\n== Conclusion 2: analogues with equal weights or equal increments")
print(" Pt, Ir, Os =", [str(wt(s)) for s in ("Pt", "Ir", "Os")],
      "differences", [str(wt("Ir") - wt("Pt")), str(wt("Os") - wt("Ir"))])
print(" K, Rb, Cs  =", [str(wt(s)) for s in ("K", "Rb", "Cs")],
      "differences", [str(wt("Rb") - wt("K")), str(wt("Cs") - wt("Rb"))])
d1, d2 = wt("Rb") - wt("K"), wt("Cs") - wt("Rb")
assert (d1, d2) == (F("46.4"), F("47.6")) and d2 - d1 == F("1.2")
print(" FLAG: K-Rb-Cs increments 46.4 and 47.6 differ by 1.2 (ratio %.4f): equal only to about 2.6 percent" % float(d2 / d1))
for name, seq in [("Li Na K", ("Li", "Na", "K")), ("F Cl Br J", ("F", "Cl", "Br", "J")),
                  ("Mg Ca Sr Ba", ("Mg", "Ca", "Sr", "Ba")), ("O S Se Te", ("O", "S", "Se", "Te"))]:
    ws = [wt(s) for s in seq]
    print(" ", name, [str(x) for x in ws], "differences", [str(b - a) for a, b in zip(ws, ws[1:])])
assert wt("Na") - wt("Li") == 16 and wt("K") - wt("Na") == 16

print("\n== Conclusion 3: order Li Be B C N O F")
seq = ("Li", "Be", "B", "C", "N", "O", "F")
ws = [wt(s) for s in seq]
print(" weights", [str(x) for x in ws], "differences", [str(b - a) for a, b in zip(ws, ws[1:])])
assert [str(b - a) for a, b in zip(ws, ws[1:])] == ["2.4", "1.6", "1", "2", "2", "3"] or \
       [float(b - a) for a, b in zip(ws, ws[1:])] == [2.4, 1.6, 1.0, 2.0, 2.0, 3.0]
print(" valency order in print: Li 1, Be 2, B 3, C 4, N 3/5, O 2, F 1 (agent: standard values, not in the abstract)")

print("\n== Conclusion 5: S and Te, Cl and J (differences)")
print(" Te - S =", wt("Te") - wt("S"), "| J - Cl =", wt("J") - wt("Cl"))
assert wt("Te") - wt("S") == 96 and wt("J") - wt("Cl") == F("91.5")

print("\n== Conclusion 6: unknown elements, weights 65-75 (a gap, no dash, in print)")
gap = [(x[2], str(x[3])) for x in cells if x[2] == "?" and 65 <= x[3] <= 75]
print(" bare '?' cells with weight in 65..75:", gap)
assert gap == [("?", "68"), ("?", "70")]
print(" neighbours: Zn =", wt("Zn"), " As =", wt("As"), " ?In =", wt("?In"), "(75,6, outside 65..75)")
assert wt("Zn") == F("65.2") and wt("As") == 75
# the two '?' cells stand in the rows of Al and Si (row index of Al/Si)
rows_al = [x[0] for x in cells if x[2] == "Al"][0]
rows_si = [x[0] for x in cells if x[2] == "Si"][0]
assert [x[0] for x in cells if x[3] == 68][0] == rows_al and [x[0] for x in cells if x[3] == 70][0] == rows_si
print(" ?68 stands in the Al line, ?70 in the Si line: matches 'Analoge des Si und Al'")

print("\n== Conclusion 7: Te 128 -> 123-126")
neigh = (wt("Sb") + wt("J")) / 2
print(" column neighbours Sb =", wt("Sb"), " J =", wt("J"), " mean =", neigh,
      " | row neighbour Se =", wt("Se"), "| Te in table =", wt("Te"))
assert neigh == F("124.5") and F(123) <= neigh <= F(126)
print(" 124.5 lies in 123..126; 128 exceeds J = 127 by", wt("Te") - wt("J"))
print(" FLAG: the abstract gives the interval 123-126 and no derivation. The mean 124.5 is the agent's check, not a statement of the print.")

print("\n== Conclusion 8: analogy (print: 'Bo (?)' and 'Bo'; Russian first print: Ur, B, Al)")
ur = [x for x in cells if x[2] == "Ur"][0]
print(" Ur =", ur[3], " stands in line", ur[0] + 1, "with B and Al (lines of B, Al):",
      [x[2] for x in row(ur[0])])
assert [x[2] for x in row(ur[0])][:3] == ["B", "Al", "?"] or "B" in [x[2] for x in row(ur[0])]
print(" FLAG: German print reads 'Bo (?)' for uranium and 'Bo' for boron; Seubert 1895 footnote says it must read 'Ur'.")

# --- Russian first print, p. 70 table (IMG): differences from the German abstract
print("\n== Russian p. 70 (JRKhO 1 (1869), PDF index = page + 10): differences from the German print")
ru_diff = {
    "Pd": "Pl = 106,6 (Russian print symbol Pl)",
    "Bi": "Bi = 210 without '?' (German and Commons sheet: Bi=210?)",
    "J": "I = 127 (Latin I; German J)",
}
for k, v in ru_diff.items():
    print(" ", k, "->", v)
print(" p. 67 first attempt: Li=7; Be=9,4; B=1[damaged]; C=12; N=14; O=16; F=19. / Na=23; Mg=24; Al=27,4; Si=28; P=31; S=32; Cl=35,3 / K=39; Cd=40; --; Ti=50; V=51; --")
assert w("35,3") != wt("Cl")
print(" FLAG: p. 67 prints Cl = 35,3; the p. 70 table and the German abstract print 35,5 (difference", wt("Cl") - w("35,3"), ")")
print(" FLAG: p. 67 prints 'Cd = 40' where Ca = 40 is expected (copied as printed).")
print(" p. 67: Ag=108; Cd=112; Ur=116; Sn=118; Sb=122; Te=128; J=127 (Te printed before J, as in the table)")
assert wt("Ag") == 108 and wt("Cd") == 112 and wt("Ur") == 116 and wt("Sn") == 118
assert wt("Sb") == 122 and wt("Te") == 128 and wt("J") == 127

# second tabular attempt on p. 70 (IMG): rows of symbols, bottom line = printed numbers
second = {
 "Li Na K Cu Rb Ag Cs - Tl": "7 23(or 28) 39(or 89) 63,4 85,4 108 133 . 204",
 "Be Mg Ca Zn Sr Cd Ba - Pb": "",
 "B Al - - - Ur - - Bi?": "",
 "C Si Ti - Zr Sn - - -": "",
 "N P V As Nb Sb - Ta -": "",
 "O S - Se - Te - W -": "",
 "F Cl - Br - J - - -": "19 35,5 58 80 190 127 160 190 220",
}
bottom = [19, F("35.5"), 58, 80, 190, 127, 160, 190, 220]
print(" second attempt bottom line as printed:", [str(x) for x in bottom])
assert w("1,5") == F(3, 2)
print(" FLAG: '190' is printed under the Zr/Nb column, where the first table has Zr=90, Nb=94, and printed again under W (W=186 in the table).")
print(" FLAG: in the scan the digits 3 and 8 are hard to tell apart (Na 23 / 28, K 39 / 89); read 23 and 39, not confirmed.")

# exact sums as a spot check of the 'Fraction' arithmetic
assert sum(x[3] for x in col(1)) == F("9.4") + 11 + 12 + 14 + 16 + 19 + 23
tot = sum(x[3] for x in cells)
print("\nsum of all printed weights (exact):", tot, "=", float(tot))
print("PASS")
