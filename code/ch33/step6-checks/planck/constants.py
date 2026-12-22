"""Recompute Planck, Sitzungsber. Berlin 1899, pp. 478-480 (communication 5, sections 25-26).
Inputs are the printed ones. Prints PASS only if every check holds."""
from math import pi, sqrt

c = 3.00e10          # cm/s, p. 480
f = 6.685e-8         # cm^3/(g s^2), p. 480
J = 419e5            # erg per gr. cal, p. 478 ("419*10^5")
S = 0.01763          # gr. cal / (cm^2 s), Kurlbaum S100 - S0, p. 478
T4 = 373**4 - 273**4
ac = 1.4455          # cm degC, from Paschen 14455 mu degC, p. 479

a = ac / c
ratio = S * J * c**2 / (12 * pi * T4)      # b / a^4, eq. (57)
b = ratio * a**4
print("a      =", a, "printed 0.4818e-10")
print("b/a^4  =", ratio, "printed 1.278e15")
print("b      =", b, "printed 6.885e-27")
print("b from printed 1.278e15:", 1.278e15 * a**4, "; with printed a:", 1.278e15 * 0.4818e-10**4)
assert abs(a / 0.4818e-10 - 1) < 2e-4
assert abs(ratio / 1.278e15 - 1) < 1e-3
assert abs(b / 6.885e-27 - 1) < 1e-3

# natural units: c = f = b = a = 1, p. 480
bp = 6.885e-27
ap = 0.4818e-10
units = {
    "length": (sqrt(bp * f / c**3), 4.13e-33),
    "mass": (sqrt(bp * c / f), 5.56e-5),
    "time": (sqrt(bp * f / c**5), 1.38e-43),
    "temperature": (ap * sqrt(c**5 / (bp * f)), 3.50e32),
}
for k, (v, p) in units.items():
    print(k, v, "printed", p, "ratio", v / p)
    assert abs(v / p - 1) < 3e-3

# Entropy (41) gives Wien: 1/theta = dS/dU with S = -(U/(a nu)) ln(U/(e b nu))
# => U = b nu exp(-a nu/theta); K_nu = nu^2 U / c^2, total over both polarisations 2K
# integral_0^inf 2 nu^3 b/c^2 exp(-a nu/theta) dnu = 12 b theta^4/(c^2 a^4)
th = 1000.0
h = 40 * th / ap / 200000
s = sum(2 * bp * (i * h)**3 / c**2 * 2.718281828459045**(-ap * i * h / th) for i in range(1, 200000)) * h
assert abs(s / (12 * bp * th**4 / (c**2 * ap**4)) - 1) < 1e-6

# modern comparison (modern, not from the source): CODATA h, k
H, KB, G = 6.62607015e-34 * 1e7, 1.380649e-23 * 1e7, 6.67430e-8
print("modern h/k =", H / KB, "b/h =", bp / H, "a/(h/k) =", ap / (H / KB))
print("Stefan constant implied by Kurlbaum (erg cm^-2 s^-1 K^-4):", S * J / T4,
      "modern 5.6704e-5", S * J / T4 / 5.670374e-5)
print("PASS")
