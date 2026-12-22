"""Checks of Boltzmann, Annalen 57 (1896) 39-71 (examples of sections 2-15). No network, no packages."""
from math import log

# --- p.54 table, copied from the page image: t, s1, v1*dp/dT, s2, v2*dp/dT, s2-s1
T = """0 -13300 0.34 80600 94600 93900
5 -12500 0.45 79400 90300 91900
10 -11800 0.61 78100 88600 89900
15 -11000 0.81 76000 87000 87900
20 -10200 1.07 75800 85300 86100
25 -9600 1.40 74700 83600 84300
30 -8900 1.82 73600 82000 82600
35 -8200 2.33 72700 80400 80900
40 -7500 2.96 71700 78800 79200
45 -6800 3.72 71000 77300 77800
50 -6100 4.64 70100 75800 76100
55 -5500 5.7 69100 74300 74600
60 -4900 7.0 68300 72900 73200
65 -4300 8.6 67500 71500 71800
70 -3600 10.3 66800 70100 70400
75 -3000 12.4 66100 68800 69100
80 -2400 14.8 65400 67500 67800
85 -1800 17.5 64800 66200 66600
90 -1200 20.8 64100 65200 65300
95 -600 24.3 63500 64000 64100
100 28.4 28.4 62900 62900 62900
110 1200 38.4 61900 61300 61800
120 2200 50 60800 58900 58600
130 3300 65 59900 57000 56600
140 4300 83 59000 55300 54700
150 5300 105 58200 53800 52900
160 6300 131 57500 52200 51200
170 7300 161 56800 50600 49500
180 8200 196 56100 49200 47900"""
rows = [[float(x) for x in l.split()] for l in T.splitlines()]
assert len(rows) == 29
# column 6 = column 4 - column 2, within the rounding to hundreds
off = [(r[0], r[5], r[3] - r[1]) for r in rows if abs(r[5] - (r[3] - r[1])) > 100]
print("rows where col6 != col4-col2 by more than 100:", off)
assert [r[0] for r in off] == [15, 110]
assert abs(77000 - rows[3][1] - rows[3][5]) <= 100        # 15 C: s2 must read about 77000, not 76000
assert 75800 < 77000 < 78100

# gas-law / unit test with standard saturation data (modern values, used only to find the UNITS):
# t: (dp/dT in mmHg/K, v1 in cm3/g, p in mmHg)
ref = {0: (0.333, 1.000, 4.58), 50: (4.61, 1.012, 92.5), 100: (27.2, 1.043, 760.0), 180: (172.0, 1.128, 7520.0)}
MM = 1.3595            # gf/cm2 per mmHg
R = 8.314 / 18.015 * 1000 / 9.80665 * 100   # gf*cm/(g*K)
by_t = {r[0]: r for r in rows}
for t, (slope, v1, p) in ref.items():
    r = by_t[t]
    col3_mm, col3_gf = slope * v1, slope * MM * v1
    col5_gf = slope * MM * R * (t + 273.15) / (p * MM)
    print(t, "col3 printed", r[2], "mmHg units", round(col3_mm, 2), "gf units", round(col3_gf, 1),
          "| col5 printed", r[4], "gf units", round(col5_gf))
    assert abs(r[2] / col3_mm - 1) < 0.05      # column 3 is in mmHg*cm3/g
    assert r[2] / col3_gf < 0.8                # and not in gf*cm/(g*K): factor 1.36
    assert abs(r[4] / col5_gf - 1) < 0.03      # column 5 is in gf*cm/(g*K)

# column 2: s1 = gamma ln T + C with gamma = 1 cal/(g K) = J gf*cm
J = 42730.0   # value that reproduces the row of 0 C; physical value about 42700
dev = []
for r in rows:
    s1 = J * log((r[0] + 273.15) / 373.15) + 28.4
    assert abs(s1 - r[1]) < 130, (r[0], s1, r[1])
    if abs(s1 - r[1]) > 60:
        dev.append((int(r[0]), int(r[1]), round(s1)))
print("column 2 rows off by more than 60 (hundreds rounding allows 50):", dev)
# corrected constant if s1(100) is set equal to v1 dp/dT in gf units
corr = 27.2 * MM * 1.043 - 28.4          # effect on s1 of the unit of column 3
print("shift of column 2 with one unit:", round(corr), " s1(0) ->", round(by_t[0][1] + corr))
assert 9 < corr < 11                     # below the rounding of column 2
# column 4: s2(0)-s2(100) = R ln(p100/p0) - cp ln(373/273), cp(vapour)=0.48 cal
d = R * log(760 / 4.58) - 0.48 * J * log(373.15 / 273.15)
print("s2(0)-s2(100) printed", by_t[0][3] - by_t[100][3], "computed", round(d))
assert abs(d / (by_t[0][3] - by_t[100][3]) - 1) < 0.02

# --- p.43-44: circular orbit, condition v^a r^b = const added to m v dv = jMm dr / r^2
def force_over_mv2_r(a, b):   # (jMm/r^2) / (m v^2 / r)
    return -b / a
assert force_over_mv2_r(1, -1) == 1          # tau = 2 pi r / v constant: correct result
assert force_over_mv2_r(1, 1) == -1          # v r constant: wrong sign
assert force_over_mv2_r(2, 3) == -1.5        # another choice, another result

# --- p.41-42: the "nearer" transformation gives a false equation; test in plane polar coordinates
# T = m (r'^2 + r^2 th'^2)/2; straight-line free motion x = t, y = 1
def state(t):
    r = (t * t + 1) ** 0.5
    rd = t / r
    rdd = 1 / r**3
    thd = -1 / r**2
    thdd = 2 * t / r**4
    return r, rd, rdd, thd, thdd
r, rd, rdd, thd, thdd = state(0.7)
true_r = rdd - r * thd**2                       # Lagrange: must be 0 (no force)
true_th = r * r * thdd + 2 * r * rd * thd
false_r = r * thd**2 + rdd                      # dT/ds + sum d2T/ds'ds' s''
false_th = r * r * thdd
assert abs(true_r) < 1e-12 and abs(true_th) < 1e-12
assert abs(false_r) > 0.1 and abs(false_th) > 0.1
print("free motion: true residuals 0, false residuals", round(false_r, 3), round(false_th, 3))

# --- p.58-59: free expansion of an ideal gas, T constant: T dS = p dv, so dE = T dS - p dv = 0
Rg, temp, v, dv, cv = 1.0, 2.0, 3.0, 1e-6, 1.5
dS = Rg * log((v + dv) / v)
assert abs(temp * dS - Rg * temp / v * dv) < 1e-11
# --- p.52: the analogous conclusion s = dp/dT = R/v is not the entropy cv ln T + R ln v
assert abs((cv * log(temp) + Rg * log(v)) - Rg / v) > 0.1
# --- Ehrenfest 1907, p.313: urn with N balls, D = |P - Q|
from math import comb
from fractions import Fraction as F
N = 100
w = lambda D: comb(N, (N + D) // 2)
for D in (2, 20, 80, 96):
    assert F(w(D), w(D + 2)) == F(N + D + 2, N - D)            # eq. (8)
    pd, pu = F(N + D, 2 * N), F(N - D, 2 * N)                  # eq. (6)
    assert (pd*pd)/(pd*pu) == F(N + D, N - D) and (pu*pu)/(pd*pu) == F(N - D, N + D)   # eq. (7)
assert F(w(96), w(98)) == F(198, 4)
print("PASS")
