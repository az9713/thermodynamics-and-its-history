"""Recompute the p. 108 table of Arago and Dulong 1830 (Ann. chim. phys. 43).
Rows read from IA image s3id13208120 leaf 112 (rotated, cropped, checked by eye).
The constants in the footnotes have 3 to 4 digits, so a recomputed value can differ
from the print by about 0.1 degree. FLAG = difference above 0.2 degree."""
import math

# n, f in m Hg (0 C), f in atm (printed), t obs, Tredgold (1), Roche (2), Coriolis (3), adopted (4)
ROWS = [
    (1, 1.62916, 2.14, 123.7, 123.54, 123.58, 123.45, 122.97),
    (3, 2.1816, 2.8705, 133.3, 133.54, 133.43, 133.34, 132.9),
    (5, 3.4759, 4.5735, 149.7, 150.39, 150.23, 150.3, 149.77),
    (8, 4.9383, 6.4977, 163.4, 164.06, 163.9, 164.1, 163.47),
    (9, 5.6054, 7.3755, 168.5, 169.07, 169.09, 169.3, 168.7),
    (15, 8.840, 11.632, 188.5, 188.44, 188.63, 189.02, 188.6),
    (21, 13.061, 17.185, 206.8, 206.15, 207.04, 207.43, 207.2),
    (22, 13.137, 17.285, 207.4, 206.3, 206.94, 207.68, 207.5),
    (25, 14.0634, 18.504, 210.5, 209.55, 210.3, 211.06, 210.8),
    (28, 16.3816, 21.555, 218.4, 216.29, 218.01, 218.66, 218.5),
    (30, 18.1894, 23.934, 224.15, 222.09, 233.4, 224.0, 224.02),
]


def chk(label, printed, calc, tol=0.2):
    bad = abs(printed - calc) > tol
    print(("FLAG " if bad else "ok   ") + f"{label}: printed {printed} calc {calc:.3f} diff {printed - calc:+.3f}")
    return bad


def tred(f):  # (1) t = 85 f^(1/6) - 75, t from 0 C, f in cm Hg
    return 85 * (f * 100) ** (1 / 6) - 75


def roche(f, m=0.1644):  # (2) t = 11 x/(m - 0.03 x), x = log f - log 760, f in mm Hg, t above 100 C
    x = math.log10(f * 1000) - math.log10(760)
    return 100 + 11 * x / (m - 0.03 * x)


def coriolis(a):  # (3) t = (2.878 a^(1/5.355) - 1)/0.01878, t from 0 C, a in atm
    return (2.878 * a ** (1 / 5.355) - 1) / 0.01878


def adopted(a):  # (4) a = (1 + 0.7153 t)^5, t above 100 C in units of 100 C
    return 100 + 100 * (a ** 0.2 - 1) / 0.7153


nflag = 0
for n, fm, atm, to, t1, t2, t3, t4 in ROWS:
    c = fm / 0.76
    if abs(atm - c) > 0.006:
        print(f"FLAG n{n}: printed atm {atm} recomputed {c:.5f}")
        nflag += 1
    nflag += chk(f"n{n} Tredgold(1)", t1, tred(fm))
    nflag += chk(f"n{n} Roche(2)", t2, roche(fm))
    nflag += chk(f"n{n} Coriolis(3)", t3, coriolis(atm))
    nflag += chk(f"n{n} adopted(4)", t4, adopted(atm))

print("observed minus adopted(4). Text p. 109: largest difference 0,4, almost all others 0,1.")
mx = 0
for n, fm, atm, to, t1, t2, t3, t4 in ROWS:
    d = to - t4
    mx = max(mx, abs(d))
    print(f"  n{n}: {d:+.2f}")
if mx > 0.4 + 1e-9:
    print(f"FLAG text says largest 0,4; table max {mx:.2f} (n1)")
    nflag += 1
print("FLAGS", nflag)
print("PASS" if nflag == 0 else "DONE with FLAGs")
