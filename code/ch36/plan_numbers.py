"""Numbers and proof checks of CH36-PLAN.md. Prints them; writes no file. Ends with PASS."""
from math import comb, exp, expm1, isclose, log, pi, sqrt
import sympy as sp
from mpmath import mp, quad as mquad, cos as mcos, inf as minf

R, c = 8.31e7, 3e10                 # Planck's prints (Chapter 34)
beta, F = 4.866e-11, 9.6e3          # Einstein 1905, pp. 136 and 146
h, k = 6.55e-27, 1.346e-16          # (34.361)


def show(name, value, target=None, rel=5e-3):
    print(f"{name}: {value:.5g}")
    if target is not None:
        assert isclose(value, target, rel_tol=rel), (name, value, target)


print("36.1")
show("N from alpha 6.10e-57", beta / 6.10e-57 * 8 * pi * R / c**3, 6.17e23)
show("N from printed alpha 6.10e-56", beta / 6.10e-56 * 8 * pi * R / c**3, 6.17e22)
show("8 pi h/c^3", 8 * pi * h / c**3, 6.10e-57)
show("mass of H atom, 1/N", 1 / 6.17e23, 1.62e-24)
a_rad = 48 * pi * k**4 / (c * h)**3 * (pi**4 / 90)
cut = 8 * pi * k * 300 / (3 * (0.5e-4)**3)
show("classical energy at 300 up to 0.5 micron, erg/cm^3", cut)
show("measured-law energy at 300 (all waves)", a_rad * 300**4)
show("ratio", cut / (a_rad * 300**4))

print("36.2")


def modes(r):
    r2, n3, n2 = r * r, 0, 0
    for i in range(1, r + 1):
        for j in range(1, r + 1):
            rest = r2 - i * i - j * j
            if rest < 0:
                break
            n2 += 1
            n3 += int(sqrt(rest))
    return 2 * n3 + 3 * n2            # two polarizations inside, one on each face


for r in (10, 50, 200):
    n, main = modes(r), pi * r**3 / 3
    print(f"R={r}: modes {n}, pi R^3/3 {main:.1f}, ratio {n / main:.5f}")
    assert main - sqrt(3) * pi * r * r <= n <= main + 3 * pi * r * r / 4
show("Rayleigh's N per cm^3 = 8 x Planck's 2.76e19", 8 * 2.76e19, 2.2e20, 1e-2)

print("36.3")
show("Jeans, ether/matter 4 pi/(243e7)", 4 * pi / 243e7, 5.17e-9)
show("Jeans's R from 4e19 molecules", 1.013e6 / (273 * 4e19), 9.28e-17)
mp.dps = 20
for wt in (0.5, 3):                  # pulse F0/(1+t^2/tau^2): Fourier integral pi F0 tau exp(-omega tau)
    val = 2 * mp.quadosc(lambda t: mcos(wt * t) / (1 + t * t), [0, minf], omega=wt)
    assert isclose(float(val), pi * exp(-wt), rel_tol=1e-8)
wt = 2 * pi * c / 0.5e-4 * 1e-13
show("omega tau at 0.5 micron, 1e-13 s", wt, 377)
show("log10 of exp(-2 omega tau)", -2 * wt / log(10))

print("36.4")
show("quanta in 1 erg at 0.5 micron", 1 / (h * c / 0.5e-4))
show("half volume, n=10", 0.5**10)
for nb in (0.01, 0.1, 1, 10):
    show(f"ln(1+n)/n at n={nb}", log(1 + nb) / nb)
show("mean quantum, Planck's formula, in kT", 3 * (pi**4 / 90) / 1.2020569, 2.701)
M, n, v0 = sp.symbols("M n v0", positive=True)      # entropy at fixed number of quanta n, M ~ volume
S = M * ((1 + n / M) * sp.log(1 + n / M) - n / M * sp.log(n / M))
assert sp.simplify(sp.diff(S, M) * M - M * sp.log(1 + n / M)) == 0

print("36.5")
show("Pi for P'=0, nu=1.03e15, volt", R * beta * 1.03e15 / F * 1e-8, 4.34)
show("wavelength of 1.03e15, micron", c / 1.03e15 * 1e4)
show("slope, volt second", R * beta / F * 1e-8, 4.21e-15)
show("slope, modern h/e", 6.62607015e-34 / 1.602176634e-19, 4.136e-15)
show("ionization, 1.9e-5 cm, erg", R * beta * c / 1.9e-5, 6.385e12)
show("the same in volt", R * beta * c / 1.9e-5 / F * 1e-8)
show("10 volt, erg", 10e8 * F, 9.6e12)
show("ratio", 9.6 / 6.385)
q = R * beta * c / 0.5e-4 / F * 1e-8
show("one quantum at 0.5 micron, volt", q)
show("300 volt in such quanta", 300 / q)
show("range of intensity, carbon arc", 2.76 / 0.041)
show("Pt column of Table XVIII", 0 + 0.155 + 0.65 + 0.21, 1.015)

print("36.6")
assert comb(3 + 4 - 1, 4) == 15
for x in (0.1, 1, 5):
    print(f"x={x}: U/kT {x / expm1(x):.4f}, share of resonators with energy 0 {1 - exp(-x):.4f}")
show("frequency step for 1 volt", 1 / 4.2e-15)

print("36.7")
show("1700/300", 1700 / 300, 5.67)
show("(15/0.5)^4", (15 / 0.5)**4, 810000)
show("silver at 15 C against black body at 1200 C", (1473 / 288) * 10, 51.1)

print("36.8")
nu, T, H, K, C, E, V, d = sp.symbols("nu T h k c E V d", positive=True)
Z = 8 * sp.pi * nu**2 * d * V / C**3
S1 = K / (H * nu) * sp.log(1 + Z * H * nu / E)       # 1/T as a function of E
var = -K / sp.diff(S1, E)
two = H * nu * E + C**3 * E**2 / (8 * sp.pi * nu**2 * d * V)
assert sp.simplify(var - two) == 0
ET = Z * H * nu / (sp.exp(H * nu / (K * T)) - 1)
assert sp.simplify((K * T**2 * sp.diff(ET, T) - two.subs(E, ET))) == 0
Ew = Z * H * nu * sp.exp(-H * nu / (K * T))           # Wien: first term only
assert sp.simplify(K * T**2 * sp.diff(Ew, T) - H * nu * Ew) == 0
Ej = Z * K * T                                        # equipartition: second term only
assert sp.simplify(K * T**2 * sp.diff(Ej, T) - Ej**2 / Z) == 0
x = beta * (c / 0.5e-4) / 1700
show("h nu/kT at 0.5 micron, 1700", x, 17.17)
show("first term/second term", expm1(x), 2.87e7)
show("equal terms at h nu/kT", log(2))
m = 8 * pi * 0.01 * 1e-3 / (0.5e-4)**3
show("modes in 1 mm^3, band 1 per cent", m)
nq = m / expm1(x)
show("quanta in them", nq)
show("relative root mean square, first term", 1 / sqrt(nq))
show("relative root mean square, second term", 1 / sqrt(m))

print("36.9")
rho = 8 * sp.pi * H * nu**3 / C**3 / (sp.exp(H * nu / (K * T)) - 1)
f, tau = sp.symbols("f tau", positive=True)
fr = sp.Rational(3, 2) / C * (rho - nu / 3 * sp.diff(rho, nu)) * d * f
mom = (H * rho * nu + C**3 * rho**2 / (8 * sp.pi * nu**2)) * d * f * tau / C
assert sp.simplify(2 * fr * K * T * tau - mom) == 0
nb = rho * C**3 / (8 * sp.pi * H * nu**3)
th = sp.symbols("theta")
angle = 2 * sp.pi * sp.integrate(sp.cos(th)**3 * sp.sin(th), (th, 0, sp.pi / 2))
direct = 2 * (2 * nu**2 / C**2) * f * tau * d * (2 * H * nu / C)**2 * nb * (nb + 1) * angle
assert sp.simplify(direct - mom) == 0
show("momentum of one quantum at 0.5 micron, g cm/s", h / 0.5e-4)
show("length of 1e5 waves of 0.5 micron, cm", 1e5 * 0.5e-4)
print("exercises")
assert modes(3) == 26
show("5: stopping potential at 0.29 micron, P = 2 V", R * beta * c / 0.29e-4 / F * 1e-8 - 2, 2.36)
show("8: wavelength of equal terms at 1700, micron", beta * c / (1700 * log(2)) * 1e4, 12.39)
print("PASS")
