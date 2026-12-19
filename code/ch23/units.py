# ponytail: checks for the frame of chapter 23 (W1a). Run from the book root: python -X utf8 code/ch23/units.py ; prints PASS.
# Sections: 0 units and scales; 1 dates, weekdays, day counts; 2 the relations of Loschmidt 1865 (algebra, relative speeds);
# 3 Loschmidt 1865 numbers; 4 Stoney 1868; 5 Thomson 1870; 6 Loschmidt 1870; 7 Maxwell 1873; 8 the five numbers; 9 page and leaf rules.
# A printed value that does not follow from the printed inputs is asserted as a FLAG with its two numbers (never corrected).
import math
from datetime import date
from fractions import Fraction as F
import sympy as sp

def near(a, b, rel):
    return abs(a - b) <= rel * abs(b)

# ---------------------------------------------------------------- 0 units and scales
TM = 1e-10          # 1 tenth-metre in m (Maxwell)
MU_MM = 1e-6        # 1 Millionstel Millimeter in mm (Loschmidt); = 1e-9 m = 1 ninth-metre (Stoney)
EIGHTH = 1e-8       # 1 eighth-metre in m (Stoney)
INCH_MM = 25.4
assert near(INCH_MM / 447000 / MU_MM, 56.8, 1e-3)              # Maxwell Part I: 1/447000 inch = 56.8 Millionstel mm
# German long scale: Billion = 1e12, Trillion = 1e18
assert 866e12 == 8.66e14
KB = 1.380649e-23   # J/K, exact since 2019 (SI)
P0, T0 = 101325.0, 273.15
n0 = P0 / (KB * T0)                                            # Loschmidt constant, per m^3 (SEC; Wikipedia "Loschmidt constant" read 2026-12-19: 2.686 780 111e25)
assert near(n0, 2.686780111e25, 1e-8)
N_MODERN_CM3 = n0 * 1e-6
assert near(N_MODERN_CM3, 2.68678e19, 1e-5)
# modern diameter from the ICAO table of chapter 22 (15 C, 101 325 Pa, mean path 6.6317e-8 m), SEC
T15 = 288.15
n15 = P0 / (KB * T15)
LAM15 = 6.6317e-8
s_modern = math.sqrt(1 / (math.sqrt(2) * math.pi * n15 * LAM15))
assert near(s_modern, 3.7e-10, 0.02)                          # 3.7 tenth-metres; for comparison with Maxwell's 5.8 to 9.3
print("n0 = %.6e per m3 = %.5e per cm3; s_modern(air, 15 C) = %.3e m = %.2f tenth-metres" % (n0, N_MODERN_CM3, s_modern, s_modern / TM))

# ---------------------------------------------------------------- 1 dates, weekdays, day counts
def wd(d): return ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][d.weekday()]
D = {
 "birth":     (date(1821, 3, 15), "Thu"), "loschmidt": (date(1865, 10, 12), "Thu"), "stefan": (date(1865, 11, 3), "Fri"),
 "bakerian":  (date(1866, 2, 8), "Thu"),  "read66":    (date(1866, 5, 31), "Thu"),  "addition": (date(1866, 12, 17), "Mon"),
 "knight":    (date(1866, 11, 10), "Sat"), "stoney":    (date(1868, 7, 14), "Tue"),  "diff1": (date(1870, 3, 10), "Thu"),
 "thomson":   (date(1870, 3, 31), "Thu"), "diff2":     (date(1870, 5, 12), "Thu"),  "diff2c": (date(1870, 7, 21), "Thu"),
 "campbell":  (date(1872, 10, 19), "Sat"), "nature8":   (date(1873, 8, 14), "Thu"),  "erratum": (date(1873, 8, 21), "Thu"),
 "bradford":  (date(1873, 9, 17), "Wed"), "discourse": (date(1873, 9, 22), "Mon"),  "nature8b": (date(1873, 9, 25), "Thu"),
 "maxdies":   (date(1879, 11, 5), "Wed"), "death":     (date(1895, 7, 8), "Mon"),   "speech1": (date(1895, 10, 29), "Tue"),
 "stefan_sp": (date(1895, 12, 8), "Sun"), "munich":     (date(1899, 9, 22), "Fri"),  "speech2": (date(1899, 11, 5), "Sun"),
 "karlsruhe": (date(1860, 9, 3), "Mon"),
}
for k, (d, w) in D.items():
    assert wd(d) == w, (k, wd(d), w)
def days(a, b): return (D[b][0] - D[a][0]).days
COUNTS = [("loschmidt", "read66", 231), ("addition", "loschmidt", -431), ("loschmidt", "stoney", 1006), ("loschmidt", "diff1", 1610),
          ("loschmidt", "nature8", 2863), ("loschmidt", "discourse", 2902), ("stoney", "diff1", 604), ("stoney", "thomson", 625),
          ("diff1", "thomson", 21), ("thomson", "diff2", 42), ("diff2", "diff2c", 70), ("thomson", "nature8", 1232), ("campbell", "nature8", 299),
          ("nature8", "erratum", 7), ("nature8", "bradford", 34), ("bradford", "discourse", 5), ("nature8", "nature8b", 42),
          ("discourse", "nature8b", 3), ("death", "speech1", 113), ("speech1", "stefan_sp", 40), ("munich", "speech2", 44),
          ("loschmidt", "stefan", 22), ("bakerian", "read66", 112), ("read66", "knight", 163)]
for a, b, n in COUNTS:
    assert days(a, b) == n, (a, b, days(a, b), n)
# the bakerian row of the plan is 97 days from 3 Nov 1865 to 8 Feb 1866
assert (D["bakerian"][0] - D["stefan"][0]).days == 97
# age of Loschmidt on 12 Oct 1865: 44 years and 211 days
b = D["birth"][0]; a44 = date(1865, 3, 15)
assert (D["loschmidt"][0] - a44).days == 211
# age at death: 74 years and 115 days
assert (D["death"][0] - date(1895, 3, 15)).days == 115

# ---------------------------------------------------------------- 2 the relations of Loschmidt 1865 (algebra)
N, l, s, eps, v, th, x = sp.symbols("N l s epsilon v theta x", positive=True)
# 2a: mean relative speed of two particles with one speed v and all directions equally likely: (4/3) v
rel = sp.integrate(v * sp.sqrt(2 - 2 * sp.cos(th)) * sp.sin(th) / 2, (th, 0, sp.pi))
assert sp.simplify(rel - sp.Rational(4, 3) * v) == 0
# 2b: law of speeds: the components of the relative velocity are differences of independent Gaussians of variance sigma^2, so of variance 2 sigma^2:
#     the relative speed has Maxwell's law with modulus sqrt2 larger: the mean relative speed is sqrt2 times the mean speed
sig = sp.symbols("sigma", positive=True)
c = sp.symbols("c", positive=True)
mean_speed = lambda S: sp.integrate(c * 4 * sp.pi * c**2 * (1 / (2 * sp.pi * S**2))**sp.Rational(3, 2) * sp.exp(-c**2 / (2 * S**2)), (c, 0, sp.oo))
m1 = sp.simplify(mean_speed(sig)); m2 = sp.simplify(mean_speed(sp.sqrt(2) * sig))
assert sp.simplify(m1 - 2 * sp.sqrt(2) * sig / sp.sqrt(sp.pi)) == 0         # mean speed = sqrt(8/pi) sigma = 2 alpha/sqrt(pi) with alpha = sqrt2 sigma
assert sp.simplify(m2 / m1 - sp.sqrt(2)) == 0
# 2c: the paths: Clausius (one speed) l = 3/(4 pi N s^2); Maxwell l = 1/(sqrt2 pi N s^2); ratio 3 sqrt2/4
l_cl = 3 / (4 * sp.pi * N * s**2); l_mx = 1 / (sp.sqrt(2) * sp.pi * N * s**2)
assert sp.simplify(l_cl / l_mx - 3 * sp.sqrt(2) / 4) == 0
assert near(3 * math.sqrt(2) / 4, 1.0607, 1e-4)
# 2d: eps = N pi s^3/6; s = 8 eps l (Clausius's relation, p. 397-398) and s = 6 sqrt2 eps l (Maxwell's relation, 1873)
eps_cl = sp.simplify(sp.solve(sp.Eq(l, l_cl), N)[0] * sp.pi * s**3 / 6)
assert sp.simplify(s / (eps_cl * l) - 8) == 0
eps_mx = sp.simplify(sp.solve(sp.Eq(l, l_mx), N)[0] * sp.pi * s**3 / 6)
assert sp.simplify(s / (eps_mx * l) - 6 * sp.sqrt(2)) == 0
assert near(6 * math.sqrt(2), 8.485, 1e-4) and near(6 * math.sqrt(2) / 8, 1.0607, 1e-4)
# 2e: the print's 1/N = (16/3) pi l s^2 / 4 on p. 397 (the volume per molecule): from 1 = (4/3) N pi l s^2
assert sp.simplify(1 / sp.solve(sp.Eq(1, sp.Rational(4, 3) * N * sp.pi * l * s**2), N)[0] - sp.Rational(4, 3) * sp.pi * l * s**2) == 0
# 2f: packing: closest packing of equal spheres pi/sqrt(18) = 0.7405; cubic cell pi/6 = 0.5236; the print's ratio 1 : 1.17 is not the first (1.35)
assert near(1 / (math.pi / math.sqrt(18)), 1.3505, 1e-3) and near(6 / math.pi, 1.9099, 1e-3)

# ---------------------------------------------------------------- 3 Loschmidt 1865 numbers
eps_air = F(1, 770) / F(3, 2)
assert eps_air == F(1, 1155) and near(float(eps_air), 0.000866, 1e-3)
s_paper = 8 * 0.000866 * 0.000140                              # mm
assert near(s_paper, 9.699e-7, 1e-4)                           # print 0.000000969 (the print cuts the last digit; computed 0.000000970 when rounded)
s140 = float(8 * eps_air * 140); s170 = float(8 * eps_air * 170)
assert near(s140, 0.9697, 1e-3) and near(s170, 1.1775, 1e-3)    # Millionstel mm; print 0.969 and 1.17
assert near(1.224 * 1.17, 1.43, 5e-3)
# the abstract's number per volume
N_abs_mm3 = 1e18 * float(eps_air)
assert near(N_abs_mm3, 866e12, 2e-3)                           # 8.658e14 (cube cell of side 1 Millionstel mm, condensed 1155 times): reconstruction by this book
N_from_rel = lambda L, S: 3 / (4 * math.pi * L * S**2)         # per mm^3, from 1 = (4/3) N pi l s^2
Na = N_from_rel(170e-6, 1.17e-6); Np = N_from_rel(140e-6, 0.969e-6)
assert near(Na, 1.03e15, 0.01) and near(Np, 1.82e15, 0.01)
assert near(1e18 * float(eps_air), 8.66e14, 2e-3)
assert 2.0 < Np / N_abs_mm3 < 2.2 and 1.1 < Na / N_abs_mm3 < 1.2      # the three numbers 0.87, 1.03 and 1.82 x 10^15 per mm3 differ by a factor 2.1
sphere_cell = 6 * float(eps_air) / (math.pi * (1e-6)**3)       # per mm3 with s = 1e-6 mm, sphere cell
assert near(sphere_cell / N_abs_mm3, 6 / math.pi, 1e-9)
# Nobert's lines: 1/4000 mm = 250 diameters; 400^3 = 64e6 (the 400 is not 250 * 2^(1/3) = 314.98: FLAG)
assert F(1, 4000) / F(1, 10**6) == 250 and 400**3 == 64_000_000
assert near(250 * 2 ** (1 / 3), 314.98, 1e-4)
# the diameter against the wave-length of red light 7e-4 mm: 700
assert round(7e-4 / 1e-6) == 700
# N in N2O 65.45 (print) against 28/44 = 63.64
assert near(28 / 44 * 100, 63.64, 1e-3) and abs(65.45 - 63.64) > 1
assert near(1 / (0.77 / 1.16 + 0.23 / 1.4545), 1.2167, 1e-3)    # air density from the print's inputs; print 1.224
# Maxwell's path in the paper (Meyer) against Maxwell Part I
assert near(0.000140 / (INCH_MM / 447000), 2.46, 5e-3)

# ---------------------------------------------------------------- 4 Stoney 1868
mean_l = (((5.7 + 10.6) / 2) + 6.5) / 2
assert near(mean_l, 7.3, 5e-3)                                  # footnote p. 138: mean of the two methods (viscosity pair, diffusion)
d_st = 7.3 * EIGHTH / 60
N_st_mm3_calc = 1 / (d_st * 1e3) ** 3
assert near(d_st, 1.2167e-9, 1e-3) and near(N_st_mm3_calc, 5.55e17, 0.01)
assert 1e18 / N_st_mm3_calc > 1.7                               # print "something like a unit-eighteen" is 1.8 times the number from d = l/60 with l = 7.3
v_cl = 485 * math.sqrt(288 / 273)
assert near(v_cl, 498.2, 1e-3)                                  # Clausius velocity of air at 15 C, m/s (p. 137, as read)

# ---------------------------------------------------------------- 5 Thomson 1870
force = 2e-10 / (1e-5) ** 2                                      # g weight, plates of 1 cm2 at 1e-5 cm
assert near(force, 2.0, 1e-9)
work = 100000 * force * 1e-5
per_g = work / 8
assert near(per_g, 0.25, 1e-9) and near(per_g / 4030, 1 / 16120, 1e-3)
deg_1e8 = per_g / 4030 * 1e6
assert near(deg_1e8, 62.03, 2e-3)
assert near(deg_1e8 * 16, 992.5, 1e-3) and near(deg_1e8 * 16 / 10, 99.25, 1e-3)   # print "990 times ... 10 cent.": FLAG
assert near(16.0 * 1.5, 24, 1e-9) and 24 * 1e4 == 240000
heat_film = 240000 * 1000 * 1e-4 / 42400 * 2000
assert near(heat_film, 1132, 1e-3)                              # print 1,130
assert near(50000 * (1 / 5000e6), 1e-5, 1e-9)
assert near(1e-5 / (40000 / 8), 1 / 5e8, 1e-9)
N_th = 25e6 / (4 / 3 * math.pi * 1e-5 ** 3)
assert near(N_th, 5.97e21, 1e-3)                                # print 6 x 10^21
assert near(500 * N_th, 2.98e24, 2e-3) and near(16000 * N_th, 9.55e25, 2e-3)
assert near((500 * N_th) ** (-1 / 3), 6.95e-9, 2e-3) and near((16000 * N_th) ** (-1 / 3), 2.19e-9, 2e-3)

# ---------------------------------------------------------------- 6 Loschmidt 1870
H = 0.975
c1 = H**2 / math.pi**2 * math.log(10); c2 = H**2 / math.pi**2 * math.log(8 / math.pi**2)
assert near(c1, 0.2217814, 1e-3) and near(abs(c2), 0.02022862, 2e-3)
# series for the mixture in the two halves: D/S = (8/pi^2)(e^-x + e^-9x/9 + ...), x = pi^2 k t / H^2 (footnote p. 370)
def kt_exact(r):
    f = lambda y: 8 / math.pi**2 * (math.exp(-y) + math.exp(-9 * y) / 9 + math.exp(-25 * y) / 25) - r
    lo, hi = 1e-6, 20.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo * H**2 / math.pi**2
def kt_print(r): return 0.2217814 * math.log10(1 / r) - 0.02022862 + 0.05743 * r**8
for r_ in (0.3, 0.45, 0.6):     # the range of the printed D/S values (0.37 to 0.6); at 0.75 the print's formula departs by 1.6e-3 (outside the data)
    assert abs(kt_exact(r_) - kt_print(r_)) < 1e-4
# Table I, first analysis of experiment I-1: q_up = 0.28099, q_low = 0.71783, t = 1 h, printed k = 0.059510
k1 = kt_print((0.71783 - 0.28099) / (0.71783 + 0.28099)) / 1
assert near(k1, 0.059510, 5e-3)
assert near(0.0595 * 1e4 / 3600, 0.1653, 1e-3)                  # m2/h to cm2/s
assert near(290.8 / 253.0, 1.14941, 1e-5) and abs(290.8 / 252.0 - 1.14941) > 1e-3   # T0 = 253 used, 252.0 printed

# ---------------------------------------------------------------- 7 Maxwell 1873
delta = {"H": 1.739, "O": 2.283, "CO": 2.461, "CO2": 2.775}
V = 185900.0
l_print = {"H": 965, "O": 500, "CO": 482, "CO2": 430}
l_calc = {g: math.sqrt(12) / (math.sqrt(math.pi) * V * (0.6 * delta[g]) ** 2) / 1e-8 for g in delta}   # cm to tenth-metres (1e-8 cm each)
for g in ("H", "CO"):
    assert near(l_calc[g], l_print[g], 2e-3), (g, l_calc[g])
assert near(l_calc["O"], 560.3, 2e-3) and near(l_calc["CO2"], 379.2, 2e-3)   # FLAG: print 500 and 430
s_print = {"H": 5.8, "O": 7.6, "CO": 8.3, "CO2": 9.3}
N_pr = 19e18
N_from_print_H = 1 / (math.sqrt(2) * math.pi * (5.8 * 1e-8) ** 2 * (965 * 1e-8))
assert near(N_from_print_H, 6.9e18, 0.01) and near(N_pr / N_from_print_H, 2.74, 5e-3)       # FLAG
assert near(N_pr ** (-1 / 3) / 1e-8, 37.47, 1e-3)
assert near(4861 / 482, 10.09, 1e-3)
eps_O = 7.6 / (6 * math.sqrt(2) * 500)
rho0 = 8.99e-5                                                  # modern, not printed (comparison only)
assert near(6 * math.sqrt(2) * rho0 * 2.7 * 560.3, 1.0, 0.2)    # b = 2.7 gives s(O) = 1.0 tenth-metres, not 7.6 (FLAG), with l = 560 or 500
assert near(8.954e-5 / 4.6e-24, 19.5e18, 0.02)
calcD = {("H", "O"): 0.7086, ("H", "CO"): 0.6519, ("H", "CO2"): 0.5575, ("O", "CO"): 0.1807, ("O", "CO2"): 0.1427, ("CO", "CO2"): 0.1386}
w = {"H": 1, "O": 16, "CO": 14, "CO2": 22}
for (a, b2), pr in calcD.items():
    sg = (delta[a] + delta[b2]) / 2
    assert near(math.sqrt(1 / w[a] + 1 / w[b2]) / (0.6 * sg) ** 2, pr, 2e-3), (a, b2)
# eq. (6) against (1) with (5): 5, 26 and 4 per cent for H-O, H-CO2, O-CO2
dev = {}
for a, b2 in (("H", "O"), ("H", "CO2"), ("O", "CO2")):
    d1, d2 = delta[a], delta[b2]
    r1 = math.sqrt(1 / w[a] + 1 / w[b2]) / (((d1 + d2) / 2) ** 2)
    r6 = 0.5 * (math.sqrt(2 / w[a]) / d1**2 + math.sqrt(2 / w[b2]) / d2**2)
    dev[(a, b2)] = r6 / r1 - 1
assert abs(dev[("H", "O")]) > 0.03 and abs(dev[("H", "CO2")]) > 0.2
# Table of Molecular Data: v_rms = 1859/sqrt(w); mass 46 w twenty-fifth grammes
assert near(1859 / math.sqrt(16), 465, 2e-3) and 46 * 16 == 736

# ---------------------------------------------------------------- 8 the five numbers (per cm3) and the ratios
n_abs = 866e12 * 1e3                                             # per cm3: 8.66e17
n_st, n_th, n_mx, n_bz = 1e21, 6e21, 19e18, 100e18
assert near(n_st / n_abs, 1155, 2e-3) and 21 < n_mx / n_abs < 23 and near(n_st / n_mx, 52.6, 2e-3) and near(n_th / n_mx, 316, 2e-3)
assert 115 < n_bz / n_abs < 116 and near(n_bz / N_MODERN_CM3, 3.72, 5e-3)
print("ratios: Stoney/abstract %.0f, Maxwell/abstract %.1f, Stoney/Maxwell %.1f, Thomson/Maxwell %.0f, Boltzmann/abstract %.1f, Boltzmann/modern %.2f, modern/abstract %.1f, modern/Maxwell %.2f, Stoney/modern %.2f" %
      (n_st / n_abs, n_mx / n_abs, n_st / n_mx, n_th / n_mx, n_bz / n_abs, n_bz / N_MODERN_CM3, N_MODERN_CM3 / n_abs, N_MODERN_CM3 / n_mx, n_st / N_MODERN_CM3))
assert near(N_MODERN_CM3 / n_abs, 31.0, 5e-3) and near(N_MODERN_CM3 / n_mx, 1.414, 5e-3) and near(n_st / N_MODERN_CM3, 37.2, 5e-3)
assert n_mx < N_MODERN_CM3 < n_st

# ---------------------------------------------------------------- 8b comparisons with the modern values (SEC; [comparison by this book])
l_L = 140e-6 * 1e-3                                             # m
assert near(l_L / TM, 1400, 1e-9) and near(l_L / LAM15, 2.11, 5e-3)       # Loschmidt's path 1400 tenth-metres against 663 (ICAO, 15 C)
assert near(s140 * 1e-9 / s_modern, 2.66, 5e-3)                  # 0.9697 Millionstel mm = 9.7 tenth-metres against 3.65
assert near(1.82e18 / N_MODERN_CM3, 0.0677, 5e-3) and near(n_abs / N_MODERN_CM3, 0.0322, 5e-3)
assert near(19e18 / N_MODERN_CM3, 0.707, 2e-3) and near(5.8 / (s_modern / TM), 1.59, 5e-3) and near(9.3 / (s_modern / TM), 2.55, 5e-3)
assert near(6e21 / N_MODERN_CM3, 223.3, 2e-3) and near(1e21 / N_MODERN_CM3 / 37.2, 1, 5e-3) and near(0.2 / (s_modern / TM), 0.055, 2e-2)
# Fourier series of the step in the tube (Loschmidt 1870, footnote p. 370): D/S = (8/pi^2) sum over odd n of e^{-n^2 x}/n^2, x = pi^2 k t / H^2
Xs = sp.symbols("X", positive=True); n_ = sp.symbols("n", positive=True, integer=True)
cn = 2 / (n_ * sp.pi) * sp.sin(n_ * sp.pi / 2)                   # cosine coefficient of the step (1 on the left half) on (0, H) with H = 1
half = sp.integrate(sp.cos(n_ * sp.pi * x), (x, 0, sp.Rational(1, 2)))
assert sp.simplify(half - sp.sin(n_ * sp.pi / 2) / (n_ * sp.pi)) == 0
# amount left minus amount right of the middle = sum c_n * 2 * half_n; divided by the total 1/2:
term = sp.simplify(2 * cn * half / sp.Rational(1, 2))
assert sp.simplify(term.subs(n_, 1) - 8 / sp.pi**2) == 0 and sp.simplify(term.subs(n_, 3) - 8 / (9 * sp.pi**2)) == 0 and sp.simplify(term.subs(n_, 5) - 8 / (25 * sp.pi**2)) == 0
assert abs(sum(8 / (math.pi**2 * m**2) for m in range(1, 200001, 2)) - 1) < 1e-5     # at t = 0: D/S = 1

# ---------------------------------------------------------------- 9 page and leaf rules (archive.org leaf = page + offset; tested in step 6)
LEAF = {"populreschrifte00boltgoog": 10, "lifeofjamesclerk00campuoft": 40, "bub_gb_F_saAAAAYAAJ": -10, "anzeigerderkaise21865kais": 20,
        "sbaww_61_2_0367-0380": -367, "theoryheat00maxwgoog": 16, "scientificpapers02maxwuoft": 24, "bsb10535933 (canvas)": 36}
assert 163 + LEAF["anzeigerderkaise21865kais"] == 183 and 100 + LEAF["populreschrifte00boltgoog"] == 110 and 294 + LEAF["theoryheat00maxwgoog"] == 310
assert 383 + LEAF["lifeofjamesclerk00campuoft"] == 423 and 395 + LEAF["bsb10535933 (canvas)"] == 431 and 408 + LEAF["bsb10535933 (canvas)"] == 444
assert 243 + LEAF["populreschrifte00boltgoog"] == 253 and 258 + LEAF["bub_gb_F_saAAAAYAAJ"] == 248

print("PASS")
