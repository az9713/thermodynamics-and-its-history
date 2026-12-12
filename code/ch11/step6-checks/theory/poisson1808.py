"""Source 4 checks: Poisson 1808 (Journal de l'Ecole polytechnique, 14e cahier, pp. 319-392).
Numbers are those printed on the page images (leaves 359-363 of IA journaldelcolep00fragoog).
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


# A. SymPy: the linearisation printed on p. 363
g, h, D, c, th, w, gam, m = sp.symbols("g h D c theta omega gamma m", positive=True)
# p. 363: pressure at density D(1+gamma), temperature theta+omega
p = g * h * (1 + gam) * (1 + (th + w) * c) / (1 + th * c)
p_lin = sp.series(p.subs(w, m * gam), gam, 0, 2).removeO()
k_sym = sp.simplify(sp.diff(p_lin / (g * h), gam) - 1)
print("A1 k(m) =", k_sym)
assert sp.simplify(k_sym - c * m / (1 + th * c)) == 0
print("A1: printed k = (0,00375).m/(1+(0,00375).theta) -> ok (SymPy)")
# p. 360: a^2 = (gh/D)(1+k); speed relative to temperature n: sqrt(gh/D) * sqrt(1+n c) * sqrt(1+k')
k = sp.symbols("k", positive=True)
a2 = g * h / D * (1 + k)
assert sp.simplify(sp.sqrt(a2) - sp.sqrt(g * h / D) * sp.sqrt(1 + k)) == 0
print("A2: a = sqrt(gh/D) sqrt(1+k) -> ok (SymPy)")

# B. numbers (pp. 360-363)
c_ = 0.00375
g_, h_, rho = 9.7979, 0.76, 10475.68  # p. 361 g = 9m,7979 ; h = 0m,76 ; ratio 10475,68 (p. 362)
v0 = math.sqrt(g_ * h_ * rho)
chk("B1 sqrt(gh/D) with printed g, h, ratio (printed 279,395)", 279.395, v0, 0.01)
v6 = v0 * math.sqrt(1 + 6 * c_)
chk("B2 value at 6 degrees from computed v0 (printed 282,42)", 282.42, v6, 0.01)
v6_from_printed = 279.395 * math.sqrt(1 + 6 * c_)
print(f"B2b from the printed 279,395 the value at 6 degrees would be {v6_from_printed:.4f} (printed 282,42)")
kk = (337.18 / 282.42) ** 2 - 1
chk("B3 k from 282,42 and 337,18 (printed 0,4254)", 0.4254, kk, 0.00005)
mm = 0.4254 * (1 + c_ * 6) / c_
chk("B4 m for theta=6, k=0,4254 (printed 115,99)", 115.99, mm, 0.005)
print(f"B5 1/m = 1/{mm:.2f}; printed 1/116 and (116 degrees).gamma")
chk("B6 ratio 337,18/282,42 - 1 ('surpasse d un cinquieme' = 0,2)", 0.2, 337.18 / 282.42 - 1, 0.006)
r30 = math.sqrt(1 + 30 * c_) - 1
chk("B7 sqrt(1+30*0,00375)-1 (printed 1/16 = 0,0625)", 1 / 16, r30, 0.001)
print(f"B7b computed 1/{1 / r30:.2f}")
chk("B8 Gay-Lussac coefficient: text of p. 360 prints 0,09375, formulas print 0,00375", 0.09375, 0.00375, 0.0)
# C. same numbers as Biot 1816 (read in Part 3)
print("C1 Biot 1816: 282,42; 337,18; K = 0,4254; a = 115,99; omega = 1/116 -> same digits as Poisson 1808 (pp. 362-363)")
print("C2 Biot 1816 Newton value 279,29 (density ratio 10463, g 9,8088); Poisson 1808 ratio 10475,68, g 9,7979")
print("C3 (1+k) =", round(1 + 0.4254, 4), "; sqrt =", round(math.sqrt(1.4254), 4))
# D. dates
d = dt.date(1807, 8, 17)
print("D1 17 August 1807 is a", d.strftime("%A"))
assert d.strftime("%A") == "Monday"
print("D2 Biot Traite 1816 cites the 14e cahier; Poisson read 17 Aug 1807; cahier year 1808 from IA metadata (title page not in the scan)")
print(f"{len(flags)} FLAG line(s): {', '.join(flags)}")
print("PASS")
