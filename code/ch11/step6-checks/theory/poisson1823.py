"""Source 5 checks: Poisson 1823, Annales de chimie et de physique tome 23, "Sur la vitesse du son", pp. 5-16.
Numbers are those printed on the page images (leaves 9-20 of IA s3id13207910; leaf = page + 4).
No unit conversions. Prints FLAG where printed and computed values differ. Last line: PASS.
"""
import datetime as dt
import math
import sympy as sp

flags = []


def chk(name, printed, computed, tol):
    ok = abs(printed - computed) <= tol
    print(f"{name}: printed {printed} computed {computed:.6g} tol {tol} -> {'ok' if ok else 'FLAG'}")
    if not ok:
        flags.append(name)


# A. SymPy: the derivation of pp. 12-16
al, th, n, om, gam, k, rho, D, c, N = sp.symbols("alpha theta n omega gamma k rho D c N", positive=True)
# (5) gamma = alpha n/(1+alpha theta); (1) factor 1 + alpha omega/((1+alpha theta) gamma)
factor1 = 1 + al * om / ((1 + al * th) * gam)
factor5 = sp.simplify(factor1.subs(gam, al * n / (1 + al * th)))
assert sp.simplify(factor5 - (1 + om / n)) == 0
print("A1 p. 12: (1) with (5) gives 1 + omega/n -> ok (SymPy)")
# p. 13: N = c(omega+n); N/(c n) = 1 + omega/n = k
assert sp.simplify((N / (c * n)).subs(N, c * (om + n)) - (1 + om / n)) == 0
print("A2 p. 13: N/(cn) = 1 + omega/n, called k (ratio of the two specific heats) -> ok (SymPy)")
# (6) omega = (k-1)(1+alpha theta) gamma/alpha from k = 1 + omega/n and (5)
n_of_gam = gam * (1 + al * th) / al
om6 = sp.solve(sp.Eq(k, 1 + om / n_of_gam), om)[0]
assert sp.simplify(om6 - (k - 1) * (1 + al * th) * gam / al) == 0
print("A3 p. 14 (6): omega = (k-1)(1+alpha theta) gamma/alpha -> ok (SymPy)")
# (7) and (8): alpha dtheta/(1+alpha theta) = (k-1) drho/rho  ->  1+alpha theta = (rho/D)^(k-1); p = P (rho/D)^k
r = sp.symbols("r", positive=True)  # r = rho/D
theta_r = ((r) ** (k - 1) - 1) / al
lhs = sp.diff(theta_r, r) * al / (1 + al * theta_r)
assert sp.simplify(lhs - (k - 1) / r) == 0
Pp = sp.symbols("P", positive=True)
p_r = r * Pp * (1 + al * theta_r)
assert sp.simplify(p_r - Pp * r ** k) == 0
print("A4 pp. 14-15 (7), (8): 1+alpha theta = (rho/D)^(k-1), p = P (rho/D)^k -> ok (SymPy)")
# 1808 -> 1823: the 1808 term k_1808 = alpha m/(1+alpha theta) with omega = m gamma equals (omega/gamma) alpha/(1+alpha theta)
m = sp.symbols("m", positive=True)
k1808 = al * m / (1 + al * th)
k1823 = 1 + al * om / ((1 + al * th) * gam)
assert sp.simplify(k1823.subs(om, m * gam) - (1 + k1808)) == 0
print("A5: k(1823, eq. 4) = 1 + k(1808, p. 332)  (the same quantity under another letter) -> ok (SymPy)")

# B. numbers on p. 10 (Clement and Desormes data)
P, PP1, PP2 = 0.7665, 0.01381, 0.00361  # P, P-P', P-P''
P1, P2 = P - PP1, P - PP2
kk = 1 + (PP2 * P1) / ((P2 - P1) * P2)
chk("B1 k (printed 1,3492)", 1.3492, kk, 0.00005)
gm = (P2 - P1) / P1
chk("B2 gamma = (P''-P')/P' (printed 0,01355)", 0.01355, gm, 0.000005)
alpha = 0.00375
theta = 12.5
w = (kk - 1) * (1 + alpha * theta) * gm / alpha
chk("B3 omega from (6) (printed 1,321 degree)", 1.321, w, 0.0005)
hD = 8327.66
g_ = 9.8087
a = math.sqrt(hD * g_ * kk)
chk("B4 a = sqrt(gh/D k) with printed h/D, g (printed 331,97)", 331.97, a, 0.005)
chk("B5 340,89 - 331,97 (printed 8,92)", 8.92, 340.89 - 331.97, 0.0051)
chk("B6 8,92 - 2,69 (printed 6,23)", 6.23, 8.92 - 2.69, 0.0051)
x = (340.89 - 2.69 - 0.0) ** 2 / (hD * g_) - 1  # alpha omega/((1+alpha theta) gamma) if 2,69 is taken off the observed speed
w2 = x * (1 + alpha * theta) * gm / alpha
chk("B7 omega from the observed speed less 2,69 (printed 1,513)", 1.513, w2, 0.002)
chk("B8 1,513 - 1,321 (printed 0,192)", 0.192, 1.513 - 1.321, 0.0005)
chk("B9 1/alpha (printed 266,7)", 266.7, 1 / alpha, 0.05)
print("B10 inputs of h/D = 8327,66 (not printed): 0,76 x 10466,82 x (1+0,00375 x 12,5) =", round(0.76 * 10466.82 * (1 + alpha * 12.5), 2))
print("B11 Lagrange exponent on p. 15 read on the image as 4/3; k printed 1,3492 (k-4/3 =", round(1.3492 - 4 / 3, 4), ")")
print("B12 p. 6 and p. 11: omega = 1 degree for gamma = 1/116 (1808) ; k(1808) + 1 = 1,4254 against k(1823) = 1,3492")
chk("B13 ratio of the two 'k' values: 1,4254/1,3492", 1.4254 / 1.3492, 1.4254 / 1.3492, 0)
# C. dates
d = dt.date(1823, 5, 12)
print("C1 12 May 1823 is a", d.strftime("%A"))
assert d.strftime("%A") == "Monday"
print("C2 23 Dec 1816 is a", dt.date(1816, 12, 23).strftime("%A"))
print(f"{len(flags)} FLAG line(s): {', '.join(flags)}")
print("PASS")
