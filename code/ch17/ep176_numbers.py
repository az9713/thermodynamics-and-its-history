"""Episode 17.6: every number that ep176.md prints. Each check asserts; PASS at
the end. Sources of the inputs: Thomson, Trans. RSE XX, art. XV (first printing),
p. 268, 274, 278-279 (REPORT 5.2); Joule, Sci. Papers vol. 1 p. 328; Clausius
(23b.), Annalen 79 p. 510 (as CH17-FRAME.md 2.4 uses it).
"""
from fractions import Fraction
import math

FT = 0.3048          # m per ft
F_TO_C = 1.8         # an interval of 1 deg C = 1.8 deg F
checks = []


def check(name, value, target, tol):
    ok = abs(value - target) <= tol
    checks.append((name, ok))
    print(("OK   " if ok else "FAIL ") + "%-62s %.6f (target %s)" % (name, value, target))


print("1. J (section 29, p. 274)")
j = Fraction(772 * 9 + 2, 9) * Fraction(9, 5)
print("   772 2/9 x 9/5 =", j)
checks.append(("772 2/9 x 9/5 = 1390 exactly", j == 1390))
check("772.69 x 9/5", 772.69 * F_TO_C, 1390.842, 1e-9)
check("772 x 9/5 (Rankine's 772)", 772 * F_TO_C, 1389.6, 1e-9)
check("1390.842 - 1390", 772.69 * F_TO_C - 1390, 0.842, 1e-9)
check("relative difference (1390.842 - 1390)/1390.842, per cent",
      100 * (772.69 * F_TO_C - 1390) / (772.69 * F_TO_C), 0.0605, 0.0001)
check("772.69 - 772 2/9", 772.69 - 772 - 2 / 9, 0.468, 0.0005)
check("J = 1390 ft -> kg.m per heat unit", 1390 * FT, 423.672, 1e-9)
check("1390.842 ft -> kg.m per heat unit", 772.69 * F_TO_C * FT, 423.929, 0.0005)

print("2. Units of heat: 32-33 F against 55-60 F, with (23b.)")


def mean_exact(a, b):  # mean of c = 1 + 0.00004 t + 0.0000009 t^2 over [a, b]
    return 1 + 0.00002 * (a + b) + 0.0000003 * (a * a + a * b + b * b)


u3233 = mean_exact(0.0, 1 / F_TO_C)
u5560 = mean_exact((55 - 32) / F_TO_C, (60 - 32) / F_TO_C)
ratio = u5560 / u3233
check("ratio unit(55-60 F)/unit(32-33 F)", ratio, 1.000737, 5e-7)
check("772.692 reduced to 32-33 F", 772.692 / ratio, 772.123, 0.0005)
check("same x 9/5", 772.692 / ratio * F_TO_C, 1389.82, 0.005)
check("772.69 - 772.12 (Thomson's figure minus the (23b.) reduction)",
      772.69 - 772.692 / ratio, 0.57, 0.005)
check("Joule's 772.692 x 9/5 (unit of 55-60 F)", 772.692 * F_TO_C, 1390.8456, 1e-9)

print("3. Table of section 38 (p. 278): R = exp(-III/1390), W = 1390 (1 - R)")
# S, III, W printed, 1-R printed
t38 = [(1, 4.960, 4.948, .00356), (10, 48.987, 48.1, .0346), (20, 96.656, 93.4, .067),
       (30, 143.06, 136., .098), (40, 188.22, 176., .127), (50, 232.18, 214., .154),
       (60, 274.97, 249., .179), (70, 316.64, 283., .204), (80, 357.27, 315., .227),
       (90, 396.93, 345., .248), (100, 435.69, 374., .269), (110, 473.62, 401., .289),
       (120, 510.77, 427., .308), (130, 547.21, 452., .325), (140, 582.98, 476., .343),
       (150, 618.14, 499., .359), (160, 652.74, 521., .375), (170, 686.80, 542., .390),
       (180, 720.39, 562., .404), (190, 753.50, 582., .418), (200, 786.17, 600., .432),
       (210, 818.45, 619., .445), (220, 850.34, 636., .457), (230, 881.87, 653., .470)]
exceptions = []
for S, III, Wp, omr in t38:
    R = math.exp(-III / 1390)
    Wc = 1390 * (1 - R)
    # agreement to the last printed digit: tolerance = half a unit of the last digit
    dW = {4.948: 0.0005, 48.1: 0.05}.get(Wp, 0.5)
    sW = '%g' % omr
    d1 = 0.5 * 10 ** -(len(sW.split('.')[1]))
    okW = abs(Wc - Wp) <= dW
    ok1 = abs((1 - R) - omr) <= d1
    if not (okW and ok1):
        exceptions.append((S, round(Wc, 3), Wp, round(1 - R, 4), omr))
print("   rows that do not agree to the printed digit:", exceptions)
checks.append(("table 38: exactly the rows S = 1 and S = 220 disagree",
               [e[0] for e in exceptions] == [1, 220]))
check("row S=1: 1390 x .00356 (Thomson's product)", 1390 * .00356, 4.948, 0.0005)
check("row S=1: W computed", 1390 * (1 - math.exp(-4.960 / 1390)), 4.951, 0.0005)
check("row S=220: 1-R computed", 1 - math.exp(-850.34 / 1390), 0.4576, 0.00005)
check("row S=30: 1-R (the .098 of p. 268)", 1 - math.exp(-143.06 / 1390), 0.0978, 0.00005)
check("row S=100: W computed", 1390 * (1 - math.exp(-435.69 / 1390)), 374.02, 0.005)
check("row S=230: W computed", 1390 * (1 - math.exp(-881.87 / 1390)), 652.98, 0.005)

print("4. Supplementary table of section 39 (p. 279)")
sup = [(140, 30, 439.9, 377, .271), (230, 100, 446.2, 382, .275), (300, 0, 1099, 757, .545),
       (400, 0, 1395, 879, .632), (500, 0, 1690, 979, .704), (600, 0, 1980, 1059, .762)]
diffs = []
for S, T, III, Wp, omr in sup:
    Wc = 1390 * (1 - math.exp(-III / 1390))
    diffs.append(round(Wp - Wc, 1))
    print("   %s/%s: W printed %s, computed %.2f, 1-R computed %.4f" % (S, T, Wp, Wc, 1 - math.exp(-III / 1390)))
check("III(140) - III(30) from table 38", 582.98 - 143.06, 439.92, 1e-9)
check("III(230) - III(100) from table 38", 881.87 - 435.69, 446.18, 1e-9)
check("140/30: W computed", 1390 * (1 - math.exp(-439.9 / 1390)), 377.09, 0.005)
check("230/100: W computed", 1390 * (1 - math.exp(-446.2 / 1390)), 381.67, 0.005)
checks.append(("rows 300-600: printed minus computed = -2.6, -1.5, +1.1, +3.5",
               diffs[2:] == [-2.6, -1.5, 1.1, 3.5]))
print("   printed minus computed, rows 300-600:", diffs[2:])
rel = [abs(Wp - 1390 * (1 - math.exp(-III / 1390))) / (1390 * (1 - math.exp(-III / 1390))) * 100
       for (_, _, III, Wp, _) in sup[2:]]
print("   relative differences, per cent:", [round(x, 3) for x in rel])
# REPORT 5.2 prints "at most 0.33 %"; the largest is row 300/0
check("largest relative difference rows 300-600, per cent", max(rel), 0.338, 0.0005)

print("5. Fowey Consols, section 40, and air-engine, section 41")
check("57.5 x 440/377 (per cent)", 57.5 * 440 / 377, 67.1, 0.05)
check(".271 x .67", .271 * .67, 0.1816, 0.00005)
check("1/5.49", 1 / 5.49, 0.1821, 0.00005)
check(".762 x .67 (air-engine, per cent / 100)", .762 * .67, 0.5105, 0.00005)
check("377 ft -> kg.m per heat unit", 377 * FT, 114.91, 0.005)
check("440 ft -> kg.m per heat unit", 440 * FT, 134.11, 0.005)

print("6. The limit of (17.115) and Carnot's duty")
check("JH limit in kg.m for H = 1 unit", 1390 * FT, 423.67, 0.005)

print()
failed = [n for n, ok in checks if not ok]
print("checks:", len(checks), "failed:", len(failed))
assert not failed, failed
print("PASS")
