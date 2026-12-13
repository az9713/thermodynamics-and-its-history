"""code/ch16/ep162_numbers.py: every number of episode 16.2 that is not a printed number of a source.
Run from the book root:  python -X utf8 -I code/ch16/ep162_numbers.py     (prints PASS and the number of checks on the last line)

Sections (the text cites them as <!-- code: code/ch16/ep162_numbers.py §n -->):
  A  the Note of p. 317: 79 x 135.7, the foot-pounds, the horse-power minute, the pound of ice per minute
  B  the units: the mass cancels (kilogramme of water and metre-kilogramme to pound of ice and metre-pound), the factor 3.2808
  C  the test of 135.7 with Table I and II of the Account of 1849 (data: step6-checks/account/table1.csv and table2.csv)
  D  the abstract of 2 January 1849 (Proc. RSE 2 pp. 203 to 204): the printed sums, the example 328.6, the comparison with the Account
  E  the age of the numbers: days between the documents
Labels: PRINT = a number printed in a source; BOOK = computed here from printed inputs.
"""
import csv
import datetime as dt
import os
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ACC = os.path.join(HERE, "step6-checks", "account")
N = 0


def check(label, cond):
    global N
    N += 1
    if not cond:
        print("FAIL:", label)
        raise SystemExit(1)


def near(a, b, tol):
    return abs(a - b) <= tol


def pct(a, b):
    """a against b in per cent of b"""
    return (a / b - 1) * 100


FT = 3.2808          # the book's factor, feet per metre (not printed in 1848)
FT_EXACT = 1 / 0.3048

# ------------------------------------------------------------------ A
print("== A. the Note of p. 317")
w79 = 79 * 135.7
check("A1 79 x 135.7 = 10 720.3", near(w79, 10720.3, 1e-9))
print("10700 against 10720.3: %.4f per cent" % pct(10700, w79))
check("A2 the print 10,700 is 0.19 per cent below 10 720.3", round(pct(10700, w79), 2) == -0.19)
ft = 10700 * FT
check("A3 10,700 x 3.2808 = 35 104.6", near(ft, 35104.56, 0.01))
print("10700 x 3.2808 = %.3f ; with the exact foot %.3f ; 35100 against it %.4f per cent" % (ft, 10700 * FT_EXACT, pct(35100, ft)))
check("A4 with the exact foot 10 700 / 0.3048 = 35 104.99", near(10700 * FT_EXACT, 35104.99, 0.01))
check("A5 the print 35,100 is 0.013 per cent below 35 104.6", round(pct(35100, ft), 3) == -0.013)
check("A6 33 000 / 35 100 = 0.940 pound of ice per minute", round(33000 / 35100, 3) == 0.940)
check("A7 35 100 / 33 000 = 1.064", round(35100 / 33000, 3) == 1.064)
check("A8 10 720.3 x 3.2808 = 35 171.2 (if the unrounded product were converted)", near(w79 * FT, 35171.2, 0.1))
print("10720.3 x 3.2808 = %.2f ; 33000 / that = %.4f ; the print 35100 against it %.3f per cent" % (w79 * FT, 33000 / (w79 * FT), pct(35100, w79 * FT)))
check("A9 the same 'rather less than a pound' from the unrounded 35 171.2: 0.938", round(33000 / (w79 * FT), 3) == 0.938)
print("1 - 33000/35100 = %.4f" % (1 - 33000 / 35100))
check("A11 6.0 per cent less than a pound (5.98)", round((1 - 33000 / 35100) * 100, 2) == 5.98)

# ------------------------------------------------------------------ B
print("== B. the units")
# A kilogramme of water warmed one degree is the unit of heat of the first table; the effect of that unit falling through 100 degrees is X kilogramme-metres.
# The same heat is 2.2046 pounds of water warmed one degree; in the unit "pound of water, one degree" the effect is X / 2.2046 kilogramme-metres = X metre-pounds (1 kg-force = 2.2046 pound-force).
LB = F(1, 1)  # symbolic: the ratio kilogrammes per pound cancels
kg_per_lb = 0.45359237
lb_per_kg = 1 / kg_per_lb
X = 135.7
effect_unit_lb = X * kg_per_lb            # kilogramme-metres for a pound-degree of water
effect_in_metre_pounds = effect_unit_lb * lb_per_kg  # convert the kilogramme-force to pound-force
check("B1 a pound-degree of water is 0.4536 of a kilogramme-degree: the effect is 135.7 x 0.4536 kilogramme-metres", near(effect_unit_lb, 61.55, 0.01))
check("B2 in metre-pounds (pound-force) the same effect is 135.7 again: the mass cancels", near(effect_in_metre_pounds, X, 1e-9))
print("pound of water, one degree: %.3f kilogramme-metres = %.3f metre-pounds" % (effect_unit_lb, effect_in_metre_pounds))
# the heat that melts one kilogramme of ice is 79 units; the effect for one kilogramme of ice melted is 79 x 135.7 kilogramme-metres; per pound of ice 79 x 135.7 metre-pounds
check("B3 79 units of a kilogramme-degree melt a kilogramme of ice: 79 x 135.7 kilogramme-metres", near(79 * X, 10720.3, 1e-9))
check("B4 per pound of ice: 79 pound-degree units, each 135.7 metre-pounds: 79 x 135.7 metre-pounds", near(79 * effect_in_metre_pounds, 10720.3, 1e-9))
check("B5 foot-pounds: 1 metre-pound = 3.2808 foot-pounds", near(1 * FT, 3.2808, 1e-12))

# ------------------------------------------------------------------ C
print("== C. the test of 135.7 with the Account of 1849")
T1 = {int(r["n"]): F(r["mu"]) for r in csv.DictReader(open(os.path.join(ACC, "table1.csv")))}
T2 = {int(r["n"]): F(r["value"]) for r in csv.DictReader(open(os.path.join(ACC, "table2.csv")))}
II100 = float(T2[100])
check("C1 II(100) = 435.695", T2[100] == F("435.695"))
t_m = II100 / FT
print("II(100)/3.2808 = %.4f ; against 135.7: %.3f per cent" % (t_m, pct(t_m, 135.7)))
check("C2 435.695 / 3.2808 = 132.80", round(t_m, 2) == 132.80)
check("C3 132.80 is 2.14 per cent below 135.7 (2.1)", round(pct(t_m, 135.7), 2) == -2.14)
check("C4 with the exact foot 435.695 x 0.3048 = 132.80", round(II100 * 0.3048, 2) == 132.80)
check("C5 79 x 132.80 = 10 491", round(79 * t_m) == 10491)
print("79 x %.4f = %.2f ; against 10700: %.3f per cent ; 135.7 / 132.80 = %.4f" % (t_m, 79 * t_m, pct(79 * t_m, 10700), 135.7 / t_m))
check("C6 10 491 is 1.95 per cent below 10 700", round(pct(79 * t_m, 10700), 2) == -1.95)
check("C7 135.7 is 2.18 per cent above 132.80", round(pct(135.7, t_m), 2) == 2.18)
check("C8 135.7 x 3.2808 = 445.2 (foot-pounds, the print's number in the unit of the Account)", round(135.7 * FT, 1) == 445.2)
check("C9 445.2 is 2.18 per cent above 435.695", round(pct(135.7 * FT, II100), 2) == 2.18)
# the other tests named: the sum of 100 mid-degree values 132.95 and the variant 132.58 are the book's earlier tests in the units of 1848; they are not repeated here
check("C10 w = 135.7 / 100 = 1.357 metre-kilogramme per degree of the scale", near(135.7 / 100, 1.357, 1e-12))
check("C11 w of the Account 4.35695 / 3.2808 = 1.3280", round(4.35695 / FT, 4) == 1.3280)
check("C12 row 1 in metres 4.960 / 3.2808 = 1.5118", round(4.960 / FT, 4) == 1.5118)
print("row 1 in metres: %.4f ; row 231 3.134 in metres: %.4f" % (4.960 / FT, 3.134 / FT))
check("C13 row 231 in metres 3.134 / 3.2808 = 0.9553", round(3.134 / FT, 4) == 0.9553)

# ------------------------------------------------------------------ D
print("== D. the abstract of 2 January 1849 (Proc. RSE 2, p. 203)")
rows = [1, 20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 230]
means = [5.12, 4.85, 4.57, 4.31, 4.09, 3.90, 3.73, 3.60, 3.48, 3.37, 3.30, 3.23, 3.19]
sums = [99.8, 94.2, 88.8, 83.9, 79.7, 76.2, 73.3, 70.7, 68.5, 66.7, 65.2]
check("D1 13 mean values and 11 sums are printed", len(means) == 13 and len(sums) == 11)
s100 = round(sum(sums[:5]), 1)
check("D2 the five sums of the first hundred degrees add to 446.4", s100 == 446.4)
print("446.4 / 3.2808 = %.3f ; against 135.7: %.3f per cent ; 446.4 against 435.695: %.3f per cent" % (s100 / FT, pct(s100 / FT, 135.7), pct(s100, II100)))
check("D3 446.4 / 3.2808 = 136.06", round(s100 / FT, 2) == 136.06)
check("D4 136.06 is 0.27 per cent above 135.7", round(pct(s100 / FT, 135.7), 2) == 0.27)
check("D5 446.4 is 2.46 per cent above II(100) = 435.695", round(pct(s100, II100), 2) == 2.46)
check("D6 the example of p. 204 (40 to 120): 88.8 + 83.9 + 79.7 + 76.2 = 328.6", round(sum(sums[2:6]), 1) == 328.6)
ex_acc = float(T2[120] - T2[40])
print("II(120) - II(40) = %.3f ; abstract 328.6 against it: %.3f per cent" % (ex_acc, pct(328.6, ex_acc)))
check("D7 the Account gives II(120) - II(40) = 322.547", round(ex_acc, 3) == 322.547)
check("D8 328.6 is 1.88 per cent above 322.547 (the Account)", round(pct(328.6, ex_acc), 2) == 1.88)
# group sums of 20 rows from Table I against the abstract
acc_sums = [float(sum(T1[i] for i in range(20 * k + 1, 20 * k + 21))) for k in range(11)]
print("sums of 20 rows from Table I:", [round(s, 1) for s in acc_sums])
ratios = [a / b for a, b in zip(sums, acc_sums)]
print("abstract / Table I:", [round(r, 4) for r in ratios])
check("D9 the abstract's sums are above the sums of Table I in every group", all(a > b for a, b in zip(sums, acc_sums)))
mean_ratio = [m / float(T1[r]) for m, r in zip(means, rows)]
print("mean values: abstract / Table I at the rows", rows, [round(x, 4) for x in mean_ratio])
check("D11 row 1: 5.12 against 4.960 is 3.23 per cent above", round(pct(5.12, 4.960), 2) == 3.23)
check("D12 row 100: 3.90 against 3.837 is 1.64 per cent above", round(pct(3.90, float(T1[100])), 2) == 1.64)
print("row 230 of Table I:", T1[230], " abstract 3.19 : %.3f per cent" % pct(3.19, float(T1[230])))

# ------------------------------------------------------------------ E
print("== E. days")
d = lambda a, b: (dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days
check("E1 5 June 1848 to 2 January 1849 is 211 days", d("1848-06-05", "1849-01-02") == 211)
check("E2 5 June 1848 to 30 November 1878 is 11 135 days", d("1848-06-05", "1878-11-30") == 11135)
check("E3 2 January 1849 is a Tuesday", dt.date(1849, 1, 2).weekday() == 1)

print("checks: %d" % N)
print("PASS")
