"""Section 30.1: every number of the text. Run: python -X utf8 ep301_active.py"""
from math import log, sqrt

F = 96485.33          # C/mol
SIGMA_HG = 1.063e6    # S/m, mercury at 0 C (the unit of the international ohm); assumption of this book

def close(a, b, tol):
    assert abs(a - b) <= tol, (a, b, tol)

# ---- tags (30.1)-(30.3): check on a chosen electrolyte
c, alpha, nup, num, zp, zm, up, um = 100.0, 0.6, 1, 2, 2, 1, 5.5e-8, 7.9e-8
assert nup * zp == num * zm
cp, cm = alpha * nup * c, alpha * num * c
E = 100.0                                   # V/m
current_density = F * (zp * cp * up * E + zm * cm * um * E)
kappa = F * (zp * up * cp + zm * um * cm)
close(current_density / E, kappa, 1e-9)
tp = zp * up * cp / (zp * up * cp + zm * um * cm)
tm = zm * um * cm / (zp * up * cp + zm * um * cm)
close(tp + tm, 1, 1e-12)
close(kappa / c, alpha * F * (nup * zp * up + num * zm * um), 1e-12)
close(tp, up / (up + um), 1e-12)            # neutrality makes z c cancel

# ---- Hittorf 1853, p. 202-203, silver nitrate, silver electrodes
AG, AGCL = 107.87, 143.32
runs = {"VII": (0.2470, 0.1300, None), "VIII": (0.1888, 0.0992, (0.4515, 0.3197)),
        "IX": (0.0863, 0.0452, (0.1916, 0.1316))}
for name, (dep, loss, agcl) in runs.items():
    carried = dep - loss
    print(f"Hittorf {name}: carried {carried:.4f} g = {100*carried/dep:.1f} %, anion {100*loss/dep:.1f} %")
    if agcl:
        close((agcl[0] - agcl[1]) * AG / AGCL, loss, 1e-4)
close(100 * (0.2470 - 0.1300) / 0.2470, 47.4, 0.05)
close(100 * (0.1888 - 0.0992) / 0.1888, 47.4, 0.1)
close(100 * (0.0863 - 0.0452) / 0.0863, 47.6, 0.05)
five = [47.5, 47.3, 47.4, 47.4, 47.6]
close(sum(five) / 5, 47.44, 1e-9)
print("t_minus from the mean", round(100 - 47.44, 2))

# ---- Arrhenius part 1, Tab. A, CaCl2 (p. 31) and Tab. B (p. 35)
R = [276, 1423, 8240, 35800, 105200]
u_ = [5.75, 6.40, 5.07, 4.42]        # ratios of dilutions
m_ = [5.19, 5.97, 4.93, 4.36]        # ratios of resistances, as printed
tabB = [1.92, 1.95, 1.98, 1.99]
for i, (u, m, b) in enumerate(zip(u_, m_, tabB)):
    x = m ** (log(2) / log(u))
    raw = R[i + 1] / R[i]
    # water resistance that gives the printed ratio (temperature reduction ignored)
    y = (m / R[i + 1] - 1 / R[i]) / (m - 1)
    print(f"CaCl2 step {i+1}: x={x:.3f} (Tab. B {b}), raw ratio {raw:.2f}, "
          f"molar conductivity x{2/x:.3f}, water R ~ {1/y:,.0f} ohm")
    close(x, b, 0.0043)
    close(log(log(x)), log(log(m)) - log(log(u)) + log(log(2)), 1e-9)  # formula (5)
pu = pm = 1.0
for u, m in zip(u_, m_):
    pu *= u; pm *= m
print(f"dilution x{pu:.1f}, resistance x{pm:.1f}, molar conductivity x{pu/pm:.4f}")
# last solution: share of the conductance that belongs to water of 2.2e5 ohm
W = 2.2e5
print("water share at last dilution", round(105200 / W, 3))
assert 0.45 < 105200 / W < 0.50
print("p.25 water terms 0.5 and 0.04 ->", 10000 / 0.5, 10000 / 0.04, "ohm")

# probable error 1 % of a resistance (p. 16), independent errors (premise)
for u in (5.75, 4.42):
    dm = sqrt(2) * 0.01
    dx = (log(2) / log(u)) * dm
    print(f"u={u}: relative error of x {100*dx:.2f} %")
lw, l0 = 10000 / 105200, 10000 / W
d_l = 0.01 * lw / (lw - l0)
dm = sqrt(d_l ** 2 + (0.01 * (10000/35800) / (10000/35800 - l0)) ** 2)
dx = log(2) / log(4.42) * dm
print(f"last step with water subtraction: l error {100*d_l:.1f} %, x error {100*dx:.1f} % -> {1.99*dx:.3f}")

# ---- ammonia (p. 32)
for u, m in ((7.54, 2.50), (12.78, 3.05)):
    print("NH3 x =", round(m ** (log(2) / log(u)), 3))
print("sqrt2 =", round(sqrt(2), 3))
# dilution law at small alpha: alpha ~ sqrt(v), l ~ alpha/v, so x = 2/sqrt2
close(2 / sqrt(2), sqrt(2), 1e-12)

# ---- lambda values of part 2, pp. 14-16 (one equivalent per litre)
lam = dict(HCl=284e-7, HNO3=296e-7, H2SO4=192e-7, H3PO4=20e-7, acetic=1.26e-7, water=0.000013e-7,
           KCl=911e-8, NaCl=698e-8, LiCl=590e-8, KI=976e-8, NaI=729e-8, LiI=648e-8, NH3=0.84e-7, KOH=172e-7)
def si(x):               # S m^2/mol, per equivalent
    return x * SIGMA_HG / 1000.0
print("KCl in SI", f"{si(lam['KCl']):.3e}", "=", round(si(lam['KCl']) * 1e4, 1), "S cm2/mol")
print("HCl/KCl", round(lam['HCl'] / lam['KCl'], 2), " HCl/acetic", round(lam['HCl'] / lam['acetic']),
      " KOH/NH3", round(lam['KOH'] / lam['NH3']))
for a, b in (("KCl", "NaCl"), ("KI", "NaI")):
    print(a, "-", b, round((lam[a] - lam[b]) * 1e8))
dCl, dI = 911 - 698, 976 - 729
print("K-Na differ by", round(100 * (dI - dCl) / dCl), "% ; K-Li", 911 - 590, 976 - 648,
      "; I-Cl for K, Na, Li", 976 - 911, 729 - 698, 648 - 590)

# ---- Kohlrausch speed quoted on p. 31 of part 2: 1/20 mm/s, 1 V across 1 mm
u_ion = (1 / 20 * 1e-3) / (1.0 / 1e-3)
Lam = F * 2 * u_ion
print(f"u = {u_ion:.1e} m2/(V s); F*2u = {Lam:.2e} S m2/mol; lambda(KCl) = {si(lam['KCl']):.2e}")
assert abs(Lam / si(lam['KCl']) - 1) < 0.02

# ---- ratios of lambda as ratios of alpha: needs equal mobility sums
uH, anions = 35e-8, (4e-8, 8e-8)       # chosen values, size of modern ones
sums = [uH + a for a in anions]
print("H+anion sums", sums, "spread %.1f %%" % (100 * (sums[1] / sums[0] - 1)))

# counter-example: mobilities change between two dilutions
a1, a2, s1, s2 = 0.50, 0.60, 14e-8, 12e-8
ratio_L = (a1 * s1) / (a2 * s2)
print("ratio of molar conductivities", round(ratio_L, 3), "ratio of alpha", round(a1 / a2, 3))
assert ratio_L > 0.95 > a1 / a2

# ---- mass action: (1-xi)(n-xi) ad = (p+xi)(q+xi) bg
def solve(n, p, q, K):
    lo, hi = 0.0, min(1.0, n)
    f = lambda s: (p + s) * (q + s) - K * (1 - s) * (n - s)
    assert f(lo) < 0 < f(hi)
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return mid
xi = solve(1, 0, 0, 1.0); close(xi, 0.5, 1e-9)

# ---- exercise 1 (chosen mobilities)
u1, u2, c_, d, A, I = 4.0e-8, 6.0e-8, 10.0, 0.10, 1.0e-4, None
kap = F * c_ * (u1 + u2)
Res = d / (kap * A)
V = 10.0
I = V / Res
t1 = u1 / (u1 + u2)
Q = I * 3600
print(f"ex: kappa={kap:.4f} S/m  Lambda={kap/c_:.3e}  R={Res:.0f} ohm  I={1000*I:.3f} mA  t+={t1:.2f}")
print(f"ex: speeds {u1*V/d:.1e} {u2*V/d:.1e} m/s; 1 h: Q={Q:.3f} C, Q/F={Q/F*1000:.4f} mmol, "
      f"cathode loses {(1-t1)*Q/F*1000:.4f} mmol, anode {t1*Q/F*1000:.4f} mmol")
# numbers quoted in the text
close(824.7, pu, 0.05); close(666.0, pm, 0.05); close(pu / pm, 1.24, 0.005)
close(100 * (2 / 2.50 ** (log(2) / log(7.54)) - 1), 46, 0.5)
close(100 * (2 / 3.05 ** (log(2) / log(12.78)) - 1), 48, 0.5)
for u, m in ((7.54, 2.50), (12.78, 3.05)):
    below = 100 * (1 - m ** (log(2) / log(u)) / sqrt(2))
    assert 3 <= below < 4.5, below
    print("below sqrt2 by %.1f %%" % below)
for (d_, l_), want in zip(((0.2470, 0.1300), (0.1888, 0.0992), (0.0863, 0.0452)), (47.37, 47.46, 47.62)):
    close(100 * (d_ - l_) / d_, want, 0.005)
print("Hittorf water correction %.2f %%" % (100 * 0.0005 / 0.6698))
dev = 100 * (si(lam['KCl']) / Lam - 1)
close(dev, 0.4, 0.05); print("lambda vs speed differ %.2f %%" % dev)
# one Lambda does not fix alpha: two different pairs (alpha, mobility sum) give the same Lambda
assert abs(0.5 * 14e-8 - 0.7 * 10e-8) < 1e-20
# a 10 % spread of the sums cannot reverse a ratio of 10 or more in lambda
assert 10 / 1.103 > 1
# common ion lowers the split fraction: K = 1.8e-5, c = 0.1 (chosen), 0.1 of the common ion added
K_, c0 = 1.8e-5, 0.1
alone = (-K_ + sqrt(K_**2 + 4 * K_ * c0)) / (2 * c0)
b_ = 0.1 + K_
added = (-b_ + sqrt(b_**2 + 4 * K_ * c0)) / (2 * c0)
print(f"split alone {alone:.4f}, with common ion {added:.2e}")
assert added < alone
print("PASS")
