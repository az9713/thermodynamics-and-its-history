"""Section 34.8: from k to the molecules and the elementary charge. Computes every number of the text.
Ends with PASS."""
from math import pi, exp, log, expm1

ok = True


def chk(name, value, target, tol):
    global ok
    good = abs(value - target) <= tol
    ok &= good
    if not good:
        print(f"FAIL {name}: {value:.7g} (want {target})")


c = 3e10
R = 8.31e7
D = 373**4 - 273**4
x = 5.0
for _ in range(40):
    x = 5 * (1 - exp(-x))


def hk(flux, lmt):
    X = 4 * flux * c**2 / (D * 48 * pi * pi**4 / 90)
    r = x * lmt / c
    return X * r**4, X * r**3


h, k = hk(7.31e5, .294)
chk("k/1e-16", k * 1e16, 1.34582, .00001)
w = k / R
chk("omega/1e-24", w * 1e24, 1.6195, .0001)
chk("1/omega /1e23", 1 / w / 1e23, 6.1747, .0001)
chk("from printed k", R / 1.346e-16 / 1e23, 6.1739, .0001)
chk("from printed omega", 1 / 1.62e-24 / 1e23, 6.1728, .0001)
chk("m_H/1e-24", 1.01 * w * 1e24, 1.636, .001)
n0 = 1013200 / (R * 273 * w)
chk("n0/1e19", n0 / 1e19, 2.758, .001)
al = 1.5 * k
chk("alpha/1e-16", al * 1e16, 2.019, .001)
gi = 4.69e-10 / w
chk("gram ion esu/1e14", gi / 1e14, 2.896, .001)
chk("gram ion emu", gi / c, 9653, 1)
e = 9654 * c * w
chk("e with 9654", e * 1e10, 4.690, .001)
# present values
NA, eC, cm, km, Rm = 6.02214076e23, 1.602176634e-19, 2.99792458e10, 1.380649e-16, 8.314462618e7
em = eC * cm / 10
chk("e modern esu/1e-10", em * 1e10, 4.8032, .0001)
n0m = 101325 / (km * 1e-7 * 273.15) / 1e6
chk("n0 modern/1e19", n0m / 1e19, 2.6868, .0001)
alm = 1.5 * km
for name, v, m, t in (("mole", 6.175e23, NA, 2.54), ("charge", 4.69e-10, em, -2.36),
                      ("n0", 2.76e19, n0m, 2.73), ("alpha", 2.02e-16, alm, -2.46)):
    chk("error % " + name, (v / m - 1) * 100, t, .02)
# propagation
chk("lambda +1% on 1/omega", (1.01**-3 - 1) * 100, -2.94, .01)
chk("flux +1% on 1/omega", (1 / 1.01 - 1) * 100, -.99, .01)
chk("estimate %", 3 + 3 * .65, 4.95, .01)
# Kurlbaum 1912
_, k5 = hk(5.45e-5 * D, .294)
chk("1912 1/omega", R / k5 / 1e23, 6.000, .001)
chk("1912 e", 4.690 * k5 / k, 4.826, .001)
chk("1912 1/omega err %", (R / k5 / NA - 1) * 100, -.36, .02)
chk("1912 e err %", (e * k5 / k / em - 1) * 100, .48, .02)
# comparisons
chk("Meyer per g", 640e18 * 1000 / 1e23, 6.40, 1e-9)
chk("Meyer per g-molecule /1e24", 6.40e23 * 2.016 / 1e24, 1.290, .001)
chk("over Planck", 6.40e23 * 2.016 / (1 / w), 2.09, .005)
chk("over present", 6.40e23 * 2.016 / NA, 2.14, .005)
chk("Meyer per g over Planck per mole %", (6.40e23 / 6.175e23 - 1) * 100, 3.6, .1)
chk("air: 46000e18 x 29 /1e24", 46000e18 * 29 / 1e24, 1.33, .005)
p_over_T = 1013200 / 273
chk("gas law n alpha /1e3", 1.5 * p_over_T / 1e3, 5.567, .001)
chk("Planck product/1e3", 2.76e19 * 2.02e-16 / 1e3, 5.575, .001)
chk("Drude product/1e3", 2.1e19 * 2.65e-16 / 1e3, 5.565, .001)
chk("Drude alpha from e=6e-10 /1e-16", 4.42e-7 * 6e-10 * 1e16, 2.65, .003)
chk("Planck alpha/e /1e-7", al / 4.69e-10 * 1e7, 4.305, .001)
chk("3R/2 gi", 1.5 * R / gi / 1e-7, 4.305, .001)
chk("alpha/e modern", alm / em * 1e7, 4.312, .001)
chk("Drude ratio over Planck %", (4.42e-7 / (al / 4.69e-10) - 1) * 100, 2.7, .1)
chk("Planck alpha/e, two decimals", al / 4.69e-10 * 1e7, 4.30, .005)
chk("3R/2 gi with 9654, two decimals", 1.5 * R / (9654 * c) / 1e-7, 4.30, .005)
chk("below Drude %", (1 - 4.30e-7 / 4.42e-7) * 100, 2.7, .05)
chk("unrounded below Drude %", (1 - al / 4.69e-10 / 4.42e-7) * 100, 2.6, .05)
# alpha/e does not depend on k
for kk in (1e-16, 3e-16):
    chk("alpha/e independent of k", 1.5 * kk / (gi * kk / R), 1.5 * R / gi, 1e-20)
E_R = 1.29e-10 * 1e20
chk("Richarz E /1e10", E_R / 1e10, 1.29, 1e-9)
chk("electrolysis: E from 9653 emu, 22414 cm3", 9653 * c / 22414 / 1e10, 1.292, .001)
chk("Richarz with Planck n0 /1e-10", E_R / n0 * 1e10, 4.68, .01)
chk("Thomson over Planck", 6.5 / 4.69, 1.386, .001)
chk("Thomson over present %", (6.5e-10 / em - 1) * 100, 35, .5)
chk("H range", 8.0 / 5.5, 1.45, .01)
# exercise 8
_, k4 = hk(5.32e-5 * D, .2898)
chk("ex k/1e-16", k4 * 1e16, 1.2948, .0001)
chk("ex 1/omega", R / k4 / 1e23, 6.418, .001)
chk("ex err k %", (k4 / km - 1) * 100, -6.22, .02)
chk("ex err mole %", (R / k4 / NA - 1) * 100, 6.57, .02)
chk("ex sigma err %", (5.32e-5 / 5.670374e-5 - 1) * 100, -6.18, .02)
for name, v, ref, t in (("Meyer above", 1.29e24, 6.175e23, 109), ("Drude n0", 2.1e19, 2.76e19, -24), ("Drude alpha", 2.65e-16, 2.02e-16, 31),
                        ("Richarz", 1.29e-10, 4.69e-10, -72), ("Thomson", 6.5e-10, 4.69e-10, 39)):
    chk("distance % " + name, (v / ref - 1) * 100, t, .7)
chk("Planck alpha/e below Drude %", (al / 4.69e-10 / 4.42e-7 - 1) * 100, -2.6, .05)
chk("ex X/1e15", 4 * 5.32e-5 * c**2 / (48 * pi * pi**4 / 90) / 1e15, 1.1735, .0001)
chk("ex r/1e-11", x * .2898 / c * 1e11, 4.7963, .0001)
chk("ex u1/1e-15", 4 * 5.32e-5 / c * 1e15, 7.093, .001)
chk("Meyer N per cm3 /1e18", 18400 / 3e-16 / 1e18, 61, .5)
chk("Meyer N over Planck n0", 61e18 / 2.76e19, 2.2, .02)
# the two-system maximum: N resonators of one frequency and n gas molecules with total energy E
nu, N, n, T = 2e13, 1e20, 3e19, 1500.0
eps = h * nu
Er0 = N * eps / expm1(eps / (k * T))
E = Er0 + 1.5 * n * (w * R) * T
F = lambda Er: N * ((1 + Er / N / eps) * log(1 + Er / N / eps) - Er / N / eps * log(Er / N / eps)) + 1.5 * n * log(E - Er)
lo, hi = E * 1e-9, E * (1 - 1e-9)
for _ in range(200):
    m = (lo + hi) / 2
    slope = log(1 + N * eps / m) / eps - 1.5 * n / (E - m)
    lo, hi = (m, hi) if slope > 0 else (lo, m)
chk("maximum at Er0", lo / Er0, 1.0, 1e-9)
for f in (.99, 1.01):
    chk("maximum is a maximum", float(F(lo * f) < F(lo)), 1, 0)
chk("temperature of the split", (E - lo) / (1.5 * n * k), T, 1e-3)
print(f"1/omega {1/w:.5e}  n0 {n0:.4e}  alpha {al:.4e}  gram ion {gi:.5e}  e(9654) {e:.4e}  F at max {F(lo):.4e}")
print("PASS" if ok else "FAIL")
