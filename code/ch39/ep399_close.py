"""Section 39.9: every number of the text. Writes no file. Last line: PASS."""
from datetime import date
from fractions import Fraction as F
from math import pi, sin, cos, sqrt, isclose

def near(a, b, rel):
    assert isclose(a, b, rel_tol=rel), (a, b)

# --- dates -----------------------------------------------------------------
solvay = date(1911, 11, 3)
assert solvay.weekday() == 4 and date(1911, 10, 30).weekday() == 0      # Friday, Monday
d = {"Leiden 25 Nov": (date(1911, 11, 25) - solvay).days,
     "Poincare note 4 Dec": (date(1911, 12, 4) - solvay).days,
     "institute 1 May 1912": (date(1912, 5, 1) - solvay).days,
     "Poincare died 17 July 1912": (date(1912, 7, 17) - solvay).days}
print("days after 3 November 1911:", d)
assert list(d.values()) == [22, 31, 180, 257]

# --- closing pages: remarks in printed order --------------------------------
order = ["Poincare", "Brillouin", "Langevin", "Nernst", "Poincare", "Brillouin", "Langevin"]
assert len(order) == 7 and len(set(order)) == 4
assert sorted(order.count(x) for x in set(order)) == [1, 2, 2, 2]

# --- (39.481): from A and not-A any C follows (truth table) -----------------
for A in (True, False):
    for C in (True, False):
        assert (not A) or (A or C)                      # line 1
        assert (not ((A or C) and not A)) or C          # line 2

# --- the table and the open list, counted in the text (read only) -----------
from pathlib import Path
text = (Path(__file__).resolve().parents[2] / "ch39" / "ep399.md").read_text(encoding="utf-8")
part5 = text.split("#### 5.")[1].split("#### 6.")[0]
part10 = text.split("#### 10.")[1].split("#### 11.")[0]
rows = [x for x in part5.splitlines() if x.startswith("| ")][1:]
items = [x for x in part10.splitlines() if x[:1].isdigit()]
assert len(rows) == 15 and len(items) == 11, (len(rows), len(items))
marked = [x.split("|")[1].strip() for x in rows if "**open**" in x]
assert len(marked) == 6, marked                          # the boxes with a broken outline in the map

# --- numbers quoted from the finished chapters ------------------------------
near((337.18 - 282.42), 54.76, 1e-3)                    # par. 11.5
near(3.174 / 340.889 * 100, 0.931, 2e-3)                # par. 11.8, percent
near(70.6 / 59.2, 1.19, 5e-3)                           # par. 37.10
print("second figure: 75/60 =", 75 / 60, " 70.6/59.2 =", round(70.6 / 59.2, 3))

near((15.80448 / 16 - 1) * 100, -1.22, 3e-3)            # par. 14.7, air, from 1 m of mercury

# --- mercury at Leiden, Comm. 124c, p. 820 ----------------------------------
near(0.115 / 1e-5, 11500, 1e-9)
print("resistance just above 4.2 K over that below it:", round(0.115 / 1e-5))

# --- last page: the spring of the air as impacts (CGS) ----------------------
N, R, T, V, M = 67e22, 8.31e7, 273.0, 22400.0, 28.97    # per mol; erg/deg; deg; cm3; g
g, rho, inch = 981.0, 13.6, 2.54

def midpoint(f, n=20000):
    h = (pi / 2) / n
    return h * sum(f((i + .5) * h) for i in range(n))

near(midpoint(lambda t: cos(t) * sin(t)), 1 / 2, 1e-7)          # number of impacts
near(midpoint(lambda t: cos(t) ** 2 * sin(t)), 1 / 3, 1e-7)     # momentum

def spring(N):
    m = M / N                                   # mass of one molecule
    e = 1.5 * R * T / N                         # (34.423), omega = 1/N
    u = sqrt(2 * e / m)
    Z = N * u / (4 * V)                         # impacts per cm2 and s
    j = 4 * m * u / 3                           # mean momentum per impact
    near(Z * j, 2 / 3 * N / V * e, 1e-12)       # (20.307)
    near(Z * j, R * T / V, 1e-12)               # N drops out
    return m, e, u, Z, j, Z * j

m, e, u, Z, j, p = spring(N)
print(f"N/V = {N/V:.3e} /cm3  e = {e:.3e} erg  u = {u/100:.0f} m/s  m = {m:.3e} g")
print(f"Z = {Z:.3e} per cm2 s   j = {j:.3e} g cm/s   p = {p:.4e} dyn/cm2")
near(N / V, 2.99e19, 2e-3); near(e, 5.08e-14, 1e-3); near(u, 48500, 2e-3)
near(Z, 3.62e23, 2e-3); near(j, 2.79e-18, 3e-3); near(p, 1.013e6, 1e-3)

inches = p / (rho * g * inch)
boyle = float(F(29) + F(1, 8))
print(f"p = {inches:.2f} inches of mercury; Boyle {boyle}; ratio {inches/boyle:.4f}")
near(inches, 29.9, 1e-3); near(inches / boyle, 1.026, 1e-3)

p2 = spring(60.2e22)
near(p2[5], p, 1e-12)
print(f"with 60 and 75 e22: Z = {spring(60e22)[3]:.2e}, {spring(75e22)[3]:.2e}; same p")
near(spring(60e22)[3], 3.25e23, 3e-3); near(spring(75e22)[3], 4.06e23, 3e-3)

c_over_u = sqrt(8 / (3 * pi))                    # mean speed / root mean square, par. 22.1
print(f"with the spread of speeds Z changes by the factor {c_over_u:.3f}")
near(1 - c_over_u, 0.079, 5e-3)
near(760 / 25.4, 29.92, 1e-3)

# --- exercise: mean energy with k from radiation (34.361), N from grains ----
k = 1.346e-16
p_ex = N / V * k * T
print(f"exercise: p = {p_ex:.4e} dyn/cm2 = {p_ex/(rho*g*inch):.1f} in; N k/R = {N*k/R:.3f}; R/k = {R/k:.3e}")
near(p_ex, 1.099e6, 1e-3); near(p_ex / (rho * g * inch), 32.4, 2e-3)
near(N * k / R, 1.085, 1e-3); near(p_ex / p, N * k / R, 1e-12); near(R / k, 6.17e23, 2e-3)

print("PASS")
