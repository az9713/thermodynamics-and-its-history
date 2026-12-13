"""ep183_supplement.py: checks of episode 18.3 (the Supplement of Belfast, 3 Sept. 1852, and Rankine's letter of 11 Dec. 1852).
Run: python -X utf8 code/ch18/ep183_supplement.py   (from the book root).  The last line is PASS.
Sections: A dates and day counts; B the Supplement: rows (machine text), means, the table of p. 490 (image);
C the steam-density ratios of p. 491 (image); D the numbers of Rankine's letter (image); E the argument of the test (SymPy).
Evidence marks: IMG = read on the page image; OCR = machine text only; TEST = an input that the print does not give."""
import math
from datetime import date
from fractions import Fraction as F

import sympy as sp

N = 0
FLAGS = []


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAIL: " + label


def near(label, a, b, tol):
    chk("%s: %r vs %r (tol %r)" % (label, a, b, tol), abs(a - b) <= tol)


# ---------------------------------------------------------------- A dates
D = {"engaged": date(1852, 7, 13), "belfast": date(1852, 9, 3), "letter": date(1852, 12, 11), "post": date(1852, 12, 24),
     "dissip": date(1852, 4, 19), "partI": date(1853, 6, 15), "rankine_read": date(1854, 1, 19), "thomson_read": date(1854, 5, 1)}
for k, wd in (("engaged", "Tue"), ("belfast", "Fri"), ("letter", "Sat"), ("post", "Fri"), ("dissip", "Mon"),
              ("partI", "Wed"), ("rankine_read", "Thu"), ("thomson_read", "Mon")):
    chk("A.0 weekday of %s" % k, D[k].strftime("%a") == wd)
for a, b, n in (("engaged", "belfast", 52), ("belfast", "letter", 99), ("letter", "post", 13), ("letter", "rankine_read", 404),
                ("letter", "thomson_read", 506), ("dissip", "belfast", 137), ("belfast", "partI", 285)):
    chk("A.1 %s to %s = %d days" % (a, b, n), (D[b] - D[a]).days == n)

chk("A.2 11 December 1852 to Thursday 15 June 1854 = 551 days", (date(1854, 6, 15) - D["letter"]).days == 551
    and date(1854, 6, 15).strftime("%a") == "Thu")
chk("A.3 13 + 99 = 112 days from Belfast to the postscript", (D["post"] - D["belfast"]).days == 112)

# ---------------------------------------------------------------- B the Supplement
# Rows of the series 7 to 11: (P in atmospheres, D in deg F, printed D/log10 P).  OCR: machine text, rows with clear digits only.
S = {
    "S7": ([(1.9, .3, 1.08), (1.87, .45, 1.65), (1.9, .4, 1.43), (1.9, .5, 1.79), (1.9, .45, 1.61)], 1.51),
    "S8": ([(2.41, .5, 1.31), (2.41, .5, 1.31), (2.41, .5, 1.31), (2.41, .7, 1.83), (2.41, .6, 1.57)], 1.46),
    "S9": ([(2.9, .8, 1.73), (2.9, .8, 1.73), (3.04, .8, 1.66), (2.97, .7, 1.48)], 1.65),
    "S10": ([(4.11, 1.2, 1.95), (4.11, 1.3, 2.12), (4.11, 1.4, 2.28)], 2.12),
    "S11": ([(3.22, 3.5, 6.90), (3.31, 3.5, 6.73), (3.61, 3.8, 6.82), (2.30, 4.0, 11.05), (3.31, 6.1, 11.73), (2.58, 4.7, 11.41),
             (4.78, 5.3, 7.80), (1.9, 4.0, 14.34)], 9.60),
}
for s, (rows, pm) in S.items():
    for P, Dv, pr in rows:
        near("B.1 %s D/log10 P at P=%s" % (s, P), Dv / math.log10(P), pr, 0.02)
    near("B.2 %s mean of the printed column" % s, sum(r[2] for r in rows) / len(rows), pm, 0.011)
near("B.3 log10 of 10 atmospheres is 1, so D/log10 P is D at 10 atmospheres", math.log10(10), 1.0, 0)
s7 = [r[2] for r in S["S7"][0]]
near("B.2a series 7: spread 1.79 - 1.08 = .71", max(s7) - min(s7), .71, 1e-9)
near("B.2b series 7: spread over the printed mean 1.51 = 47 per cent", (max(s7) - min(s7)) / 1.51, .47, .005)
near("B.2c series 7: a step of .05 F over the smallest D of .3 F = 17 per cent", .05 / .3, .17, .005)
chk("B.2d series 11 has 8 rows from 6.73 to 14.34", len(S["S11"][0]) == 8 and min(r[2] for r in S["S11"][0]) == 6.73
    and max(r[2] for r in S["S11"][0]) == 14.34)
# The table of means, p. 490 (IMG): rows are the bath, columns the air passing per second (1.4, 2.8, 5.6, 8.4, 11.2).
T490 = {"41.5": {5.6: 1.81, 8.4: 2.64, 11.2: 2.56}, "64.5": {1.4: 1.51, 2.8: 1.46, 5.6: 1.65, 11.2: 2.12}, "171": {5.6: .98, 8.4: 1.25}}
chk("B.4 the row of 64.5 F is the means of the series 7 to 10", [T490["64.5"][q] for q in (1.4, 2.8, 5.6, 11.2)] == [S[k][1] for k in ("S7", "S8", "S9", "S10")])
chk("B.5 the 9.60 of series 11 is not an entry of the table of p. 490", all(abs(v - 9.60) > 1 for r in T490.values() for v in r.values()))
chk("B.6 the one complete column (air 5.6) has the three entries 1.81, 1.65, .98", (T490["41.5"][5.6], T490["64.5"][5.6], T490["171"][5.6]) == (1.81, 1.65, .98))
near("B.7 .98/1.81 = .54 (171 F against 41.5 F; print: 'about half as much')", .98 / 1.81, .54, .005)
near("B.8 1.65/1.81 (64.5 F against 41.5 F, same column)", 1.65 / 1.81, .912, .0005)
chk("B.9 every entry of the 171 F row is below the entry of the 41.5 F row of the same column", T490["171"][5.6] < T490["41.5"][5.6] and T490["171"][8.4] < T490["41.5"][8.4])
chk("B.10 in each row the last entry is above the first (print: 'general increase ... from left to right')",
    all(list(r.values())[-1] > list(r.values())[0] for r in T490.values()))
chk("B.10a the rows are not monotone: 2.64 then 2.56 at 41.5 F, 1.51 then 1.46 at 64.5 F",
    T490["41.5"][8.4] > T490["41.5"][11.2] and T490["64.5"][1.4] > T490["64.5"][2.8])
# Fahrenheit to Centigrade of the temperatures that the print gives
near("B.11 171 F is 77 C (print: '(77 deg Cent.)')", (171 - 32) / 1.8, 77.2, 0.05)
near("B.12 92 F is about 33 C (print: 'about 33 deg Cent., or 92 deg Fahr.')", (92 - 32) / 1.8, 33.33, 0.01)
near("B.13 41.5 F in C", (41.5 - 32) / 1.8, 5.28, 0.01)
near("B.14 64.5 F in C", (64.5 - 32) / 1.8, 18.06, 0.01)

# ---------------------------------------------------------------- C the steam-density ratios of p. 491 (IMG)
near("C.1 1416/1390 = 1.0187 (print: '1.019')", 1416 / 1390, 1.0187, 0.00005)
chk("C.2 1416/1390 rounds to the printed 1.019", round(1416 / 1390, 3) == 1.019)
near("C.3 1430.6/1390 = 1.0292", 1430.6 / 1390, 1.0292, 0.00005)
near("C.4 1693.5 x 1390/1430.6 = 1645.4 (print: 'must exceed 1/1645')", 1693.5 * 1390 / 1430.6, 1645.4, 0.05)
chk("C.5 1645 is the rounded value of the line above", round(1693.5 * 1390 / 1430.6) == 1645)
near("C.6 1430.6/1416 (the two printed numerators)", 1430.6 / 1416, 1.0103, 0.00005)

# ---------------------------------------------------------------- D the numbers of the letter (IMG)
near("D.1 274.6 C x 1.8 = 494.28 F (print: '274.6 Cent. = 494.28 Fahr.')", 274.6 * 1.8, 494.28, 0.005)
near("D.2 273 C x 1.8 = 491.4 (print: '491 Fahr. or 273 Cent.')", 273 * 1.8, 491.4, 0.05)
E = F("0.003665")
near("D.3 1/E = 272.851", float(1 / E), 272.851, 0.0005)
near("D.4 274.6 - 1/E = 1.749", 274.6 - float(1 / E), 1.749, 0.001)
near("D.5 274.6 - 2 = 272.6 (postscript: 'about 2 deg Centigrade')", 274.6 - 2, 272.6, 1e-9)
near("D.6 274.6 - 2.1 = 272.5 (the 2.1 is read in episode 18.5, in a later paper of Rankine)", 274.6 - 2.1, 272.5, 1e-9)
near("D.7 274.6 - 273 = 1.6 (the 'usual' 273 against the 274.6 of the letter)", 274.6 - 273, 1.6, 1e-9)

# ---------------------------------------------------------------- E the argument of the test (Layer 2)
# Premises: P1 steady flow, no heat to or from the walls, kinetic energy negligible; P2 energy balance per unit mass
# u1 + p1 v1 = u2 + p2 v2 (the work p v done by the gas behind and on the gas ahead; heat and work in one unit);
# P3 Mayer's hypothesis, read as: u depends on T only; P4 Boyle's law and Gay-Lussac's law: p v = R T.
cv, R, T1, T2, a, v1, v2 = sp.symbols("c_v R T_1 T_2 a v_1 v_2", positive=True)
u_ideal = lambda T, v: cv * T
sol = sp.solve(sp.Eq(u_ideal(T1, v1) + R * T1, u_ideal(T2, v2) + R * T2), T2)
chk("E.1 with P1 to P4 the gas leaves at the temperature at which it entered (T2 = T1)", sol == [T1])
# A gas with a cohesion term: u = cv T - a/v, p v = R T (the book's model, TEST: the print gives no such u)
u_coh = lambda T, v: cv * T - a / v
sol2 = sp.solve(sp.Eq(u_coh(T1, v1) + R * T1, u_coh(T2, v2) + R * T2), T2)[0]
chk("E.2 T2 - T1 = a (1/v2 - 1/v1)/(cv + R)", sp.simplify(sol2 - T1 - a * (1 / v2 - 1 / v1) / (cv + R)) == 0)
chk("E.3 for v2 > v1 the change T2 - T1 is a cooling (negative)", (sol2 - T1).subs({a: 1, cv: 1, R: 1, v1: 1, v2: 4}) < 0)
chk("E.4 the cooling is proportional to the difference of the densities 1/v1 - 1/v2", sp.simplify((T1 - sol2) / (1 / v1 - 1 / v2) - a / (cv + R)) == 0)

print("FLAGS:", len(FLAGS))
print("PASS %d checks" % N)
