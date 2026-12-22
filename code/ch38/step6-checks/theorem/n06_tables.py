"""Recompute the tables of Nernst, Goett. Nachr. 1906 (values copied from the page images). Writes no file."""
from math import log10

L = log10


def solve(f, lo=100.0, hi=6000.0):
    flo = f(lo)
    for _ in range(200):
        mid = (lo + hi) / 2
        if (f(mid) > 0) == (flo > 0):
            lo, flo = mid, f(mid)
        else:
            hi = mid
    return mid


print("-- p.14 table 3 (fluorobenzene), pi=44.6")
for T, p, v, v0, a, b in [(367.3, 1.316, 22.00, .103, .0786, .0796), (435.0, 6.580, 4.634, .115, .0684, .0700),
                          (473.6, 13.16, 2.265, .125, .0593, .0579), (519.7, 26.32, 1.009, .145, .0438, .0337),
                          (550.0, 39.5, .516, .179, .0242, .0094)]:
    a2, b2 = p * (v - v0) / T, .0821 * (1 - p / 44.6)
    print(T, round(a2, 4), a, round(b2, 4), b)
    assert abs(a2 - a) < .00025 and abs(b2 - b) < .00025

print("-- p.16 ammonia")
R = 1.985
term = 5265 * 6580 / (R * 273**2) * 4.21 / 113
eT = (3.5 + 20.2 - term) / 2
eT_plus = (3.5 + 20.2 + term) / 2
lam0 = 5265 / (1 - 4.21 / 113) - 3.5 * 273 + 7.6 * 273
C = 6580 / (4.571 * 273) - 1.75 * L(273) + 7.6 / 4.571 + L(4.21)
print("term", round(term, 2), "eps*T1", round(eT, 2), "with the printed + sign", round(eT_plus, 2),
      "lam0", round(lam0), "C", round(C, 3))
assert abs(term - 8.7) < .05 and abs(eT - 7.5) < .05 and abs(C - 3.28) < .02
for p, T, ber in [(4.2, 273, 5260), (8.5, 293, 4820), (15.5, 313, 4270), (25.8, 333, 3590), (48.3, 363, 2390)]:
    v = (6580 + 3.5 * T - .02785 * T * T) * (1 - p / 113)
    print(" lambda", T, round(v), ber)
    assert abs(v - ber) < 25

print("-- p.19 table 5: lambda'/T0 and 8.5 log T0")
for n, T0, lp, q, g in [("H2", 20.4, 213, 10.4, 11.1), ("N2", 77.5, 1386, 17.9, 16.1), ("Ar", 87, 1418, 16.3, 16.5),
                        ("O2", 90.6, 1660, 18.3, 16.7), ("HCl", 190, 3500, 18.4, 19.4), ("H2S", 213, 4580, 21.5, 19.8),
                        ("CS2", 319, 6490, 20.4, 21.2), ("ether", 307, 6440, 21.0, 21.3), ("benzene", 353, 7490, 21.2, 21.7),
                        ("PrAc", 375, 8310, 22.2, 21.8), ("aniline", 457, 10540, 23.1, 22.6)]:
    print(" ", n, round(lp / T0, 2), q, round(8.5 * L(T0), 2), g)
    assert abs(lp / T0 - q) < .12 and abs(8.5 * L(T0) - g) < .2

print("-- p.20 table 6: C from (27a); n = atoms")
t6 = [("SO2", 273, 1.53, 6000, 20.3, 3, 3.42), ("CS2", 273, .168, 6766, 17.9, 3, 3.26), ("CHCl3", 313, .487, 7490, 28.3, 5, 4.07),
      ("ether", 273, .244, 6919, 39.1, 15, 3.56), ("benzene", 293, .099, 8142, 32.2, 12, 3.12),
      ("alcohol", 303, .103, 10100, 28.5, 9, 4.48), ("water", 273, .0060, 10670, 18.0, 3, 4.26)]
for n, T, p, l, c0, na, pr in t6 + [("benzene solid", 273, .0322, 10550, 24.6, 12, 3.22),
                                      ("water solid", 273, .0060, 12110, 9.0, 3, 3.44), ("I2 solid", 374, .065, 13940, 13.7, 2, 4.04)]:
    C = (l / T + c0 - 1.5 * na - 3.5) / 4.571 + L(p) - 1.75 * L(T)
    print(" ", n, round(C, 3), pr, round(C - pr, 3))
    bad = {"CS2": -.71, "CHCl3": .27, "benzene solid": .16}  # rows that do not reproduce
    assert abs((C - pr) - bad.get(n, 0)) < .04
print("-- p.20 table 7")
for n, T, p, l, dl, l0, pr in [("O2", 78, .24, 1740, 6.7, 1826, 2.20), ("N2", 68, .26, 1470, 7.7, 1572, 2.37)]:
    eT = (l0 - l + 3.5 * T) / T  # (20) solved for eps*T with the printed lambda_0
    C = l0 / (4.571 * T) - 1.75 * L(T) + eT / 4.571 + L(p)
    no_term = (3.5 + dl) / 2     # (26) without the p/pi term; pi is not printed
    print(" ", n, "eps*T from lam0", round(eT, 2), "eps*T without p/pi term", no_term, "C", round(C, 3), pr)
    assert abs(C - pr) < .02 and 0 < no_term - eT < 1

print("-- p.24 water")
beta_33 = (2 * 6.9 + 6.9 - 2 * 8.02 - 3.5) / (2 * 450)
print(" beta from (33)", round(beta_33, 5), "printed 0.0006; Q'(373) printed", round(114600 + 3.5 * 373 + .0006 * 373**2))
assert abs(beta_33 - .00129) < 2e-5
for x, pr in [(.000189, 1473), (.00181, 1760)]:
    a = solve(lambda T: -25050 / T + 1.75 * L(T) + .00013 * T + .1 - 3 * L(x))
    b = solve(lambda T: -(116000 - 3.5 * 373 - beta_33 * 373**2) / 4.571 / T + 1.75 * L(T) + beta_33 / 4.571 * T + .1 - 3 * L(x))
    print("  x", x, "T printed formula", round(a), pr, "| T with beta 0.0013", round(b))
    assert abs(a - pr) < 4

print("-- p.25 CO2")
b = (3 * 6.9 - 2 * 10.05 - 3 * 3.5 + 2 * 3.5) / (2 * 473)
print(" beta", round(b, 5))
for x, pr in [(.0000419, 1369), (.00029, 1552)]:
    T = solve(lambda T: -29600 / T + 1.75 * L(T) - .00066 * T + 3.9 - 3 * L(x))
    print("  x", x, "T", round(T), pr)
    assert abs(T - pr) < 4

print("-- p.25 room temperature log10(100x)")
w = (-25050 / 290 + 1.75 * L(290) + .00013 * 290 + .1) / 3 + 2
c = (-29600 / 290 + 1.75 * L(290) - .00066 * 290 + 3.9) / 3 + 2
print(" H2O", round(w, 2), "-25.31 ; CO2", round(c, 2), "-29.35")

print("-- p.26 NO: x in percent")


def T_no(x, SC):
    return solve(lambda T: -9450 / T + .00008 * T + SC - L(x * x / ((79.2 - x / 2) * (20.5 - x / 2))))


for x, pr in [(.37, 1624), (1.0, 1898)]:
    print(" x%", x, "printed", pr, "with SumC=2.0:", round(T_no(x, 2.0)), "with SumC=1.6:", round(T_no(x, 1.6)))
    assert abs(T_no(x, 1.6) - pr) < 12 and abs(T_no(x, 2.0) - pr) > 60
print(" x=1%, SumC=1.0:", round(T_no(1.0, 1.0)), "printed 2162")
assert abs(T_no(1.0, 1.0) - 2162) < 8

print("-- p.27 HCl")
e = .0601 * (L(750 / .52) + 4813 / 303 + .4)
print(" emf", round(e, 4), "printed 1.168")
assert abs(e - 1.168) < .004

print("-- p.28 ammonia")


def f(T, x):
    return -2625 / T + 1.75 * L(T) + 1.3 - L(.325 / x)


T = solve(lambda T: f(T, 1.2e-4))
print(" K' constant sqrt(.75^3*.25) =", round((.75**3 * .25)**.5, 4), "; T(x=1.2e-4) =", round(T, 1), "printed 893")
print(" x at 893 K =", f"{.325 / 10**(-2625 / 893 + 1.75 * L(893) + 1.3):.3e}")
assert abs(T - 871) < 3

print("-- p.30 Forcrand rows Q/T")
rows = [(11000, 332, 33.13), (10290, 315, 32.66), (11580, 341, 33.96), (15560, 483, 32.22), (11600, 367, 31.61), (11150, 363, 30.72)]
for q, T, pr in rows:
    print(" ", q, T, round(q / T, 2), pr)
    assert abs(q / T - pr) < .02
print(" mean Q/T", round(sum(r[2] for r in rows) / 6, 2), "mean T", round(sum(r[1] for r in rows) / 6, 1), "(printed 32.33, 358)")

print("-- p.31")
for T, pr in [(290, 33.2), (358, 32.9)]:
    v = 3.5 * 290 / T - .009 * 290**2 / T + (1.75 * L(T) - .002 * T + 3.3) * 4.571
    print(" printed formula at", T, round(v, 2), pr)
for T, pr in [(100, 29.7), (300, 33.6), (500, 35.3), (1000, 37.7)]:
    v = 4.571 * (1.75 * L(T) + 3.0)
    print(" Q'/T", T, round(v, 2), pr)
    assert abs(v - pr) < .15

print("-- p.32")
Ta = solve(lambda T: -2396 / T + 1.75 * L(T) - .0014 * T + 3.15 - L(.661 / 2))
Tb = solve(lambda T: -11400 / 4.57 / T + 1.75 * L(T) + 3.15 - L(.661 / 2))
Tc = solve(lambda T: -42500 / 4.57 / T + 1.75 * L(T) + 3.2)
print(" NH4SH", round(Ta, 1), "(318)", round(Tb, 1), "(312); CaCO3", round(Tc, 1), "(1091)")
Td = solve(lambda T: -12830 / 4.57 / T + 1.75 * L(T) + 3.7 - L(.00842))
print(" Na2HPO4 hydrate", round(Td, 1), "(279)")

print("-- p.34")
print(" 3*(11610/T-0.8) - (3740/T+3.5logT+3.5) ->", 3 * 11610 - 3740, "/T - 3.5 log T -", 3 * .8 + 3.5)
print("PASS")
