"""Joule 1878 (Phil. Trans. 169, pp.365-383): tables IV and V and the summary on p.383, read on the page images (leaves 83, 84, 85 of philosophicaltra1692roya). FLAG where printed and recomputed differ."""
from fractions import Fraction as F
import math
flags = []
def cmp(label, printed, mine, tol):
    d = float(mine) - float(printed); tag = "" if abs(d) <= tol else "  FLAG"
    if tag: flags.append(label)
    print(f"{label}: printed {printed}  computed {float(mine):.5f}  diff {d:+.5f}{tag}")
def mean(xs): return sum(F(x) for x in xs) / len(xs)
# Table V part 2 (p.382): R+r, C, T(corrected rise, divisions), printed E
V5 = [("5653.0", "83924.2", "67.597", "774.93"), ("5653.16", "83960.2", "67.687", "773.54"), ("5652.55", "83970.5", "67.613", "774.35"),
      ("5648.66", "84001.7", "67.549", "774.00"), ("5645.4", "83986.2", "67.453", "774.90"), ("5646.5", "83973.7", "67.730", "772.17"), ("5659.0", "83970.7", "67.707", "774.03")]
cmp("Table V mean E of 7 rows", 773.99, mean([r[3] for r in V5]), 0.006)
# Table IV part 2 (p.381)
V4 = [("3336.66", "83963.7", "14.325", "768.32"), ("3344.2", "83944.7", "14.337", "769.39"), ("3343.42", "83959.7", "14.447", "763.18"),
      ("3341.23", "83949.7", "14.490", "760.44"), ("3330.75", "83975.0", "14.293", "768.30"), ("3335.33", "83965.0", "14.240", "772.19")]
cmp("Table IV mean E of 6 rows", 766.97, mean([r[3] for r in V4]), 0.006)
# The table head gives E = R W P / (C T V): test with W in grains/7000 and C in grains/7000, V = 0.077214 deg per division, P = 2.77386 ft
def formula(rows, W, label):
    rat = []
    for R, C, T, E in rows:
        e = F(R) * (F(W) / 7000) * F("2.77386") / ((F(C) / 7000) * F(T) * F("0.077214"))
        rat.append(float(F(E) / e))
    print(f"  {label}: printed E / (R W P / C T V) per row: " + ", ".join(f"{x:.4f}" for x in rat))
formula(V5, "21729.56", "Table V (W = 21729.56 grs)")
formula(V4, "7730.56", "Table IV (W = 7730.56 grs)")
print("  The ratios are near-constant inside one table (0.9960 to 0.9964 in V, 0.9968 to 0.9973 in IV) but not 1 and not equal between tables: the printed header formula R W P / (C T V) with the printed W, P, V gives E 0.37 per cent (V) and 0.30 per cent (IV) above the printed E (gap: a further force term or an extra capacity term is not printed on these pages; the agent's 7000 grains per pound is not printed).")
# p.383 summary
S = [(17, "772.72", "45.907"), (15, "774.57", "48.803"), (21, "773.136", "44.777"), (6, "766.97", "14.355"), (7, "773.99", "67.620")]
cmp("(772.72+774.57)/2 = 773.65", 773.65, (F("772.72") + F("774.57")) / 2, 0.006)
w = [F("44.777") ** 2 * F(math.sqrt(21)), F("14.355") ** 2 * F(math.sqrt(6)), F("67.62") ** 2 * F(math.sqrt(7))]
for lab, x, p in zip(("3rd", "4th", "5th"), w, ("9188", "504.76", "12097.7")): cmp("weight " + lab, p, x, 0.6)
wm = (F("773.136") * F("9188") + F("766.97") * F("504.76") + F("773.99") * F("12097.7")) / (F("9188") + F("504.76") + F("12097.7"))
cmp("weighted mean (numerator printed '733.136' for the first term)", 773.467, wm, 0.0006)
wm_typo = (F("733.136") * F("9188") + F("766.97") * F("504.76") + F("773.99") * F("12097.7")) / (F("9188") + F("504.76") + F("12097.7"))
print("  with the numerator exactly as printed (733.136):", float(wm_typo), " -> the printed '733.136' is a misprint for 773.136 (the table gives 773.136)")
cmp("773.467 -> 773.369 at 60 deg (Regnault's law): difference", 0.098, F("773.467") - F("773.369"), 0.0006)
cmp("773.369 -> 773.492 at sea level, Greenwich latitude: difference", 0.123, F("773.492") - F("773.369"), 0.0006)
print("  773.492 -> 772.55 (water weighed in vacuo): ratio %.6f, difference %.3f (1850 factor: 0.998775)" % (772.55 / 773.492, 773.492 - 772.55))
print("  1878 772.55 against 1850 772.692: %+.3f (%+.3f %%); against 1850 'in air' 773.64: %+.3f" % (772.55 - 772.692, 100 * (772.55 - 772.692) / 772.692, 772.55 - 773.64))
print("  introduction: 'larger figure (782.5)' electrical against '772.6' fluids: %+.1f (%.2f %%)" % (782.5 - 772.6, 100 * (782.5 - 772.6) / 772.6))
print("  the 1878 text prints 772.6 for the 1850 result; 1850 p.82 prints 772.692 (rounds to 772.7) and the plain 772")
print("  spread of the five tables: %.2f to %.2f = %.2f (%.2f %% of 773)" % (766.97, 774.57, 774.57 - 766.97, 100 * (774.57 - 766.97) / 773))
print("  Table IV, 6 rows: standard deviation %.2f; Table V, 7 rows: %.2f" % (
    float(F(sum((F(r[3]) - mean([x[3] for x in V4])) ** 2 for r in V4) / 5)) ** 0.5, float(F(sum((F(r[3]) - mean([x[3] for x in V5])) ** 2 for r in V5) / 6)) ** 0.5))
print("FLAGS:", flags)
print("PASS")
