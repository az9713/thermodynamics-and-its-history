"""Numbers of the problems and solutions of chapter 17 (ch17/chapter17.md, sections Problems, Solutions).
Usage (from ROOT): python code/ch17/problems.py
Every number printed in the solutions comes from this script. Each value is asserted
against the value written in the chapter (rounded as printed). Prints PASS.
"""
import math
import sympy as sp

checks = 0
def chk(name, value, printed, tol):
    global checks
    assert abs(value - printed) <= tol, (name, value, printed)
    checks += 1
    print(f"{name}: {value:.6f} (printed {printed})")

# Problem 1. Mayer's method (17.72) with Rankine's inputs of 1850: k = 1.410 (Dulong reduced), c_p = 0.2669.
R_air = 29.26
for k, cp, printed in [(1.421, 0.267, 369.89), (1.410, 0.2669, 377.02), (1.410, 0.267, 376.88)]:
    chk(f"P1 1/A k={k} cp={cp}", k * R_air / ((k - 1) * cp), printed, 0.005)
k, cp = sp.symbols("k c_p", positive=True)
inv = k * R_air / ((k - 1) * cp)
chk("P1 d(1/A)/dk at 1.421", float(sp.diff(inv, k).subs({k: 1.421, cp: 0.267})), -618.30, 0.005)
chk("P1 relative change", (377.02 - 369.89) / 369.89, 0.0193, 0.00005)

chk("P1 effect of k", 376.88 - 369.89, 6.99, 0.005)
chk("P1 effect of c_p", 377.02 - 376.88, 0.14, 0.005)
chk("P1 first-order change for dk = -0.011", 618.30 * 0.011, 6.80, 0.005)

# Problem 2. (17.131) for t1 = 150, t2 = 40.
for a, printed in [(273, 0.26005), (274.6, 0.25907)]:
    chk(f"P2 W/(JQ1) a={a}", (150 - 40) / (a + 150), printed, 0.000005)
chk("P2 Q2/Q1 a=273", (273 + 40) / (273 + 150), 0.73995, 0.000005)
chk("P2 sum of fractions", 110 / 423 + 313 / 423, 1.0, 1e-12)
chk("P2 W per heat unit, J=423.55", 423.55 * 110 / 423, 110.14, 0.005)

# Problem 3. Two engines in series, 150 -> 100 -> 40 (a = 273).
e1 = 50 / 423; e2 = 60 / 373; frac = 373 / 423
chk("P3 e1", e1, 0.11820, 0.000005)
chk("P3 Q passed on", frac, 0.88180, 0.000005)
chk("P3 e2", e2, 0.16086, 0.000005)
chk("P3 total", e1 + frac * e2, 0.26005, 0.000005)
t1, t2, t3, a = sp.symbols("t1 t2 t3 a")
assert sp.simplify((t1 - t3) / (a + t1) + (a + t3) / (a + t1) * (t3 - t2) / (a + t3) - (t1 - t2) / (a + t1)) == 0
checks += 1

# Problem 4. (17.115) with mu constant over [90, 100] against mu = J/(a+t).
J = 1390.0; mu100 = J / 373
chk("P4 mu(100)", mu100, 3.7265, 0.00005)
theta_c = mu100 * 10 / J
chk("P4 theta const", theta_c, 0.026810, 0.0000005)
chk("P4 W/JQ1 const mu", 1 - math.exp(-theta_c), 0.026453, 0.0000005)
chk("P4 W/JQ1 Joule", 10 / 373, 0.026810, 0.0000005)
chk("P4 ratio", (1 - math.exp(-theta_c)) / (10 / 373), 0.98671, 0.000005)
chk("P4 shortfall in per cent", 100 * (1 - 0.98671), 1.33, 0.005)
# exact: (1/J) * integral of J/(a+t) from 90 to 100 = log(373/363)
chk("P4 theta Joule = log(373/363)", math.log(373 / 363), 0.027176, 0.0000005)
chk("P4 1-exp(-log) = 10/373", 1 - 363 / 373, 0.026810, 0.0000005)

# Problem 5. Proof 4 in numbers: alpha = k/J = 1.05, t1 = 100, t2 = 0, a = 273.
alpha = 1.05; x = 100 / 373
chk("P5 x", x, 0.26810, 0.000005)
right = 1 - (1 - x) ** alpha; foot = x ** alpha
chk("P5 (17.132)", right, 0.27943, 0.000005)
chk("P5 (17.133)", foot, 0.25102, 0.000005)
chk("P5 difference", right - foot, 0.02841, 0.000005)
chk("P5 f(1/2)", 1 - 2 ** (1 - alpha), 0.03406, 0.000005)

# Problem 6. (17.156) at 5 atm with 1/A = 424 (Joule's 772 ft per °F, in kg·m: 423.55 rounded), and the water carried.
atm = 10333.0; sigma = 0.001
for invA, printed in [(421, 16.019), (424, 16.018)]:
    Ex = 0.305 * (152.2 - 100) + sigma * (5 - 1) * atm / invA
    chk(f"P6 E_x 1/A={invA}", Ex, printed, 0.0005)
r100 = 606.5 - 0.695 * 100 - 0.00002 * 100 ** 2 - 0.0000003 * 100 ** 3
chk("P6 r(100)", r100, 536.5, 1e-9)
Ex = 0.305 * 52.2 + sigma * 4 * atm / 421
chk("P6 water fraction", Ex / r100, 0.02986, 0.000005)
Ex10 = 0.305 * (180.3 - 100) + sigma * 9 * atm / 421
chk("P6 E_x 10 atm", Ex10, 24.712, 0.0005)
chk("P6 water fraction 10 atm", Ex10 / r100, 0.04606, 0.000005)

chk("P6 first term 5 atm", 0.305 * 52.2, 15.921, 0.0005)
chk("P6 second term 5 atm", sigma * 4 * atm / 421, 0.098, 0.0005)
def r(t): return 606.5 - 0.695 * t - 0.00002 * t ** 2 - 0.0000003 * t ** 3
chk("P6 r(152.2)", r(152.2), 499.20, 0.005)
chk("P6 r(180.3)", r(180.3), 478.78, 0.005)
chk("P6 bound 5 atm", (0.305 * 52.2 + sigma * 4 * atm / 421) / r(152.2), 0.03209, 0.000005)
chk("P6 bound 10 atm", Ex10 / r(180.3), 0.05162, 0.000005)

# Problem 7. h of (17.70): values and the zero of the printed formula.
def h(t):
    return 0.305 - (606.5 - 0.695 * t - 0.00002 * t ** 2 - 0.0000003 * t ** 3) / (273 + t)
chk("P7 numerator at 200", 606.5 - 139 - 0.8 - 2.4, 464.3, 1e-9)
chk("P7 P(0)", 0.305 * 273 - 606.5, -523.235, 1e-9)
for t, printed in [(0, -1.91661), (100, -1.13334), (200, -0.67661)]:
    chk(f"P7 h({t})", h(t), printed, 0.000005)
T = sp.symbols("t", real=True)
poly = sp.expand(0.305 * (273 + T) - (606.5 - 0.695 * T - 0.00002 * T ** 2 - 0.0000003 * T ** 3))
roots = [float(r) for r in sp.Poly(poly, T).nroots() if abs(sp.im(r)) < 1e-9]
pos = [r for r in roots if r > 0]
assert len(pos) == 1; checks += 1
chk("P7 zero of h", pos[0], 484.44, 0.005)
chk("P7 h at the zero", h(pos[0]), 0.0, 1e-9)
assert all(h(t) < 0 for t in range(0, 231)); checks += 1   # negative on the range of Regnault's data, 0 to 230

print(f"PASS ({checks} checks)")
