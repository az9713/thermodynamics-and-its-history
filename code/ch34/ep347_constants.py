"""Section 34.7: h and k from Kurlbaum (Wied. Ann. 65, 1898) and lambda_m*T = 2940 (Lummer, Pringsheim).
Computes every number of the text. Ends with PASS."""
from math import pi, exp, log, expm1

ok = True


def chk(name, value, target, tol):
    global ok
    good = abs(value - target) <= tol
    ok &= good
    if not good:
        print(f"FAIL {name}: {value:.7g} (want {target})")


c = 3e10
# --- Kurlbaum, table p. 753: (t bolometer, t body, S in g-cal/cm2 s, sigma*1e12 printed)
rows = [(18.7, 100.1, .01577, 1.299), (18.2, 99.0, .01513, 1.265), (18.1, 99.8, .01551, 1.278),
        (16.7, 99.9, .01572, 1.279), (16.7, 99.8, .01559, 1.271), (17.0, 99.9, .01579, 1.284),
        (16.9, 100.1, .01550, 1.260), (17.2, 99.7, .01566, 1.283)]
sig = []
for tb, ts, S, p in rows:
    s = S / ((ts + 273)**4 - (tb + 273)**4) * 1e12
    sig.append(s)
    if p == 1.284:
        chk("row 6 does not recompute", s, 1.2876, .0001)
    else:
        chk(f"row sigma {p}", s, p, .0014)
mean = sum(r[3] for r in rows) / 8
chk("mean printed sigma", mean, 1.277, .0006)
chk("scatter low %", (min(r[3] for r in rows) / 1.277 - 1) * 100, -1.33, .03)
chk("scatter high %", (max(r[3] for r in rows) / 1.277 - 1) * 100, 1.72, .03)
# run 8 from the apparatus data (E = 4.065 V, w1 29.2, w2 250, w3 230 ohm; bolometer B2)
E, w1, w2, w3 = 4.065, 29.2, 250, 230
J1 = E / (w1 + w2) / 2
J2 = E / (w1 + w2 * w3 / (w2 + w3)) / 2
W = 8.095 * (1 + .0034 * .2)
s = (J2**2 - J1**2) * W * .240 * J2 / J1          # cal/s reaching the strip
a, b, e = 3.533, 3.196, 18.94
r1sq = e**2 + a**2 / 4 + b**2 / 4
Ff = 11.29 * 1.005                                # projected area, "1/2 Proc." larger than f
run8 = s * r1sq / (Ff * (1.993 / 2)**2)
print(f"J1 {J1*1e3:.3f} mA, J2 {J2*1e3:.3f} mA, J2/J1 {J2/J1:.3f}, s {s*1e3:.4f} mcal/s, r1^2 {r1sq:.2f}, run 8 S {run8:.6f}")
chk("run 8", run8, .01566, .00005)
# --- the two emission values
D = 373**4 - 273**4
chk("D/1e10", D / 1e10, 1.38024, 1e-5)
chk("S from p754 sigma", 1.277e-12 * D, .01763, .00001)
chk("watt from 5.32", 5.32e-12 * D, .07343, .00001)
chk("watt from cal/0.240", .01763 / .240, .07346, .00001)
chk("5.32 from 1.277/0.240", 1.277 / .240, 5.32, .002)
chk("factor over 0.0731", 5.32e-12 * D / .0731, 1.0045, .0001)
chk("cal per joule implied", .01763 / .0731, .2412, .0001)
# --- zeta(4)
S10 = sum(n**-4 for n in range(1, 11))
lo, hi = S10 + 1 / (3 * 11**3), S10 + 1 / (3 * 10**3)
print(f"zeta(4): partial {S10:.6f}, bounds {lo:.6f} {hi:.6f}")
z = pi**4 / 90
chk("zeta in bounds", float(lo < z < hi), 1, 0)
chk("zeta", z, 1.082323, 1e-6)
# Parseval: (1/pi) int x^4 = a0^2/2 + sum a_n^2, a0 = 2 pi^2/3, a_n = 4(-1)^n/n^2
chk("parseval", (2 * pi**4 / 5 - (2 * pi**2 / 3)**2 / 2) / 16, z, 1e-12)
# --- root
phi = lambda x: (1 - x / 5) * exp(x)
x = 5.0
for _ in range(40):
    x = 5 * (1 - exp(-x))
chk("root", x, 4.965114, 1e-6)
chk("phi(4)", phi(4), 10.92, .01)
grid = [i / 1000 for i in range(1, 8001)]
chk("sign changes of phi-1", sum((phi(a) - 1) * (phi(b) - 1) < 0 for a, b in zip(grid, grid[1:])), 1, 0)
chk("iteration contraction", 5 * exp(-x), .0349, .0001)
y = 3.0
for _ in range(60):
    y = 3 * (1 - exp(-y))
chk("frequency maximum", y, 2.821439, 1e-6)
chk("ratio of roots", x / y, 1.760, .001)
# --- the chain
def hk(flux, lmt):
    u1 = 4 * flux / (c * D)
    X = u1 * c**3 / (48 * pi * z)
    r = x * lmt / c
    return u1, X, r, X * r**4, X * r**3


u1, X, r, h, k = hk(7.31e5, .294)
chk("u1/1e-15", u1 * 1e15, 7.061, .001)
chk("X/1e15", X / 1e15, 1.1682, .0001)
chk("r/1e-11", r * 1e11, 4.8658, .0001)
chk("h/1e-27", h * 1e27, 6.5485, .00005)
chk("k/1e-16", k * 1e16, 1.3458, .00005)
chk("rounded h", 1.1682e15 * 4.866e-11**4 * 1e27, 6.5495, .0001)
chk("rounded k", 1.1682e15 * 4.866e-11**3 * 1e16, 1.3460, .0001)
chk("R/k rounded k", 8.31e7 / (1.1682e15 * 4.866e-11**3) / 1e23, 6.1741, .0005)
chk("R/k", 8.31e7 / k / 1e23, 6.1747, .0001)
# --- errors against present values
hm, km, sm, lm, cm = 6.62607015e-27, 1.380649e-16, 5.670374e-5, .2897771955, 2.99792458e10
dm = 373.15**4 - 273.15**4
a_s, a_l, a_c = 7.31e5 / (sm * D), .294 / lm, c / cm
chk("flux input %", (a_s - 1) * 100, -6.60, .02)
chk("lambda input %", (a_l - 1) * 100, 1.46, .01)
chk("c input %", (a_c - 1) * 100, .069, .001)
chk("h error %", (h / hm - 1) * 100, -1.17, .006)
chk("k error %", (k / km - 1) * 100, -2.52, .006)
chk("k product", a_s * a_l**3 / a_c, k / km, 2e-5)
chk("h product", a_s * a_l**4 / a_c**2, h / hm, 2e-5)
chk("k, flux only corrected %", (a_l**3 / a_c - 1) * 100, 4.36, .02)
chk("h, flux only corrected %", (a_l**4 / a_c**2 - 1) * 100, 5.81, .02)
chk("k, lambda only corrected %", (a_s / a_c - 1) * 100, -6.67, .02)
chk("modern k from present inputs", hk(sm * D, lm)[4] / km, 1.0000, .0008)
# --- alternatives
_, _, _, h2, k2 = hk(5.32e-5 * D, .294)
chk("k 5.32", k2 * 1e16, 1.3519, .0001)
chk("h 5.32", h2 * 1e27, 6.5779, .0001)
chk("shift %", (k2 / k - 1) * 100, .449, .001)
_, _, _, h5, k5 = hk(5.45e-5 * D, .294)
chk("h 1912", h5 * 1e27, 6.739, .001)
chk("k 1912", k5 * 1e16, 1.3849, .0002)
chk("h 1912 err %", (h5 / hm - 1) * 100, 1.71, .02)
chk("k 1912 err %", (k5 / km - 1) * 100, .31, .02)
_, _, _, hp, kp = hk(7.31e5, .2891)
chk("h Paschen", hp * 1e27, 6.123, .001)
chk("k Paschen", kp * 1e16, 1.2796, .0002)
# --- 1899 to 1900
b99 = .01763 * 419e5 * c**2 / (12 * pi * D) * (14455e-4 / c)**4
chk("b 1899/1e-27", b99 * 1e27, 6.8867, .0002)
f_law = 1 / z
f_flux = 7.31e5 / (.01763 * 419e5)
f_wave = (x * 2940 / 14455)**4
chk("law", f_law, .92394, .00001)
chk("flux", f_flux, .98958, .00001)
chk("wave", f_wave, 1.0400, .0001)
chk("product", f_law * f_flux * f_wave, .95088, .00002)
chk("h/b", h / b99, f_law * f_flux * f_wave, 1e-9)
chk("flux: slip part", .0731 / (.01763 / .240), .99513, .0001)
chk("flux: conversion part", (1 / .240) * 1e7 / 419e5, .99443, .00002)
chk("wave: root part", (x / 5)**4, .9724, .0001)
chk("wave: measurement part", (2940 / 2891)**4, 1.0695, .0001)
chk("14354", x * 2891, 14354, 1)
chk("14597", x * 2940, 14597, 1)
# --- smaller numbers of the text
chk("2940/287", 2940 / 287, 10.244, .001)
chk("angle of the two lines, degrees", 45 - __import__("math").degrees(__import__("math").atan(.75)), 8.13, .01)
chk("k 1% lambda", (1.01**3 - 1) * 100, 3.03, .01)
chk("h 1% lambda", (1.01**4 - 1) * 100, 4.06, .01)
chk("density of 1 K, emission", c * u1 / 4 * D, 7.31e5, 1)
# (34.363): the projected area F, the print's closed form, and a diaphragm that is not a point


def strip_integral(dx=0.0, dy=0.0, n=200):
    """Integral of e^2/(e^2+x^2+y^2)^2 over the strip of B2, seen from (dx, dy) in the diaphragm (midpoint rule)."""
    wx, wy = 3.533 / n, 3.196 / n
    q = 18.94**2
    return wx * wy * sum(q / (q + ((i + .5) * wx - 3.533 / 2 - dx)**2 + ((j + .5) * wy - 3.196 / 2 - dy)**2)**2
                         for i in range(n) for j in range(n))


def phi_print(u, v, q=18.94):
    """The function of p. 750: F = f + phi(a, b) + phi(b, a)."""
    from math import asin, sqrt
    R1sq = q**2 + u**2 / 4 + v**2 / 4
    return (R1sq / sqrt(q**2 + u**2 / 4) * asin(v / (2 * sqrt(R1sq))) - v / 2) * u


f_strip = a * b
F_int = r1sq * strip_integral()
chk("F/f from the integral", F_int / f_strip, 1.0052, .00005)
chk("F/f from the print's formula", (f_strip + phi_print(a, b) + phi_print(b, a)) / F_int, 1.0, 1e-5)
chk("F/f first order", 1 + (a * a + b * b) / (12 * e * e), 1.0053, .00005)
# the diaphragm as a disk of radius 1.993/2 cm: mean over rings of equal area
ring = [(1.993 / 2) * ((i + .5) / 6)**.5 for i in range(6)]
angles = [2 * pi * j / 16 for j in range(16)]
from math import cos, sin
disk = sum(strip_integral(rho * cos(t), rho * sin(t), 40) for rho in ring for t in angles) / (len(ring) * len(angles))
chk("disk against point, percent less", (1 - disk / strip_integral(n=40)) * 100, .27, .005)
chk("disk, leading term r2^2/e^2 percent", (1.993 / 2 / e)**2 * 100, .277, .0005)
# last digits of the text
chk("u1 to three decimals", u1 * 1e15, 7.062, .0005)
chk("u1 cut, as printed", float(int(u1 * 1e18)), 7061, 0)
chk("present emission, watt/cm2", sm * D / 1e7, .07826, .000005)
chk("0.0731 below 5.32 value %", (1 - .0731 / (5.32e-12 * D)) * 100, .45, .005)
chk("0.0731 below calorie value %", (1 - .0731 / (.01763 / .240)) * 100, .49, .005)
chk("h/b from printed b", h / 6.885e-27, .9511, .00005)
chk("(r/a)^4 from printed a", (r / .4818e-10)**4, 1.0403, .00005)
print(f"sigma Planck input {c*u1/4:.4e}; h {h:.6e} k {k:.6e}")
print("PASS" if ok else "FAIL")
