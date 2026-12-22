"""Section 33.3: radiation pressure and the fourth power. Run: python -X utf8 ep333_pressure.py"""
from math import pi, sin, cos, log


def quad(f, a, b, n=2000):
    """Simpson rule."""
    h = (b - a) / n
    return (f(a) + f(b) + sum((4 if i % 2 else 2) * f(a + i * h) for i in range(1, n))) * h / 3


def d(f, x, h=1e-3):
    return (f(x + h) - f(x - h)) / (2 * h)


# 1. Average over directions, u = 1. Each half: u/6. Sum: u/3.
half = quad(lambda x: cos(x) ** 2 * 2 * pi * sin(x) / (4 * pi), 0, pi / 2)
assert abs(half - 1 / 6) < 1e-10
# Boltzmann p.292: psi cos^2 sin, 0..pi/2
assert abs(quad(lambda x: cos(x) ** 2 * sin(x), 0, pi / 2) - 1 / 3) < 1e-10
# energy check: 1/2 sin dtheta per half integrates to 1/2
assert abs(quad(lambda x: 0.5 * sin(x), 0, pi / 2) - 0.5) < 1e-10
# cube after Kroenig: axis beams, one third each, only one axis presses
assert abs((1 / 3) * 1.0 - 1 / 3) < 1e-15

# 2. Black surface: energy density in front, emission E per area, c = 1
right = 2 * quad(lambda x: 2 * sin(x) * cos(x) / cos(x), 0, pi / 2 - 1e-12)
printed = 2 * quad(lambda x: cos(x) / cos(x), 0, pi / 2 - 1e-12)
assert abs(right - 4) < 1e-6 and abs(printed - pi) < 1e-6
print("4/pi = %.3f" % (4 / pi))
assert round(4 / pi, 2) == 1.27
# emission of isotropic radiation: c u / 4
assert abs(quad(lambda x: cos(x) * 2 * pi * sin(x) / (4 * pi), 0, pi / 2) - 0.25) < 1e-10

# 3. Boltzmann p.38 pressure numbers (0 C to 100 C)
dphi, work, c_cm = 0.0167, 43000.0, 3e10   # cal/(s cm^2), gf cm/cal, cm/s
p_print = pi * dphi * work / (3 * c_cm) * 1000   # mgf/cm^2
p_right = 4 * dphi * work / (3 * c_cm) * 1000
print("p: printed formula %.2e mg, with 4/c %.2e mg (print 0,00002)" % (p_print, p_right))
assert "%.1e" % p_print == "2.5e-05" and "%.1e" % p_right == "3.2e-05"
base = 373 ** 4 - 273 ** 4
r_c = (3273 ** 4 - 273 ** 4) / base      # 3000 read as Celsius
r_k = (3000 ** 4 - 273 ** 4) / base      # 3000 read as absolute
print("factor at 3000: Celsius %.0f, absolute %.0f (print 10000)" % (r_c, r_k))
assert round(r_c, -2) == 8300 and round(r_k, -2) == 5900

# 4. Bartoli p.197-198: p = E 2Q/v
p_bart = 428.0 * 2 * 0.293833 / 2.98e8 * 1e6   # mgf/m^2
print("Bartoli %.3f mg/m2 (print 0,84)" % p_bart)
assert round(p_bart, 2) == 0.84

# 5. Second law for p(T), u(T): T p' - p = u. For u = T^4 EVERY p = T^4/3 + C T solves it.
for C in (-2.0, 0.0, 5.0, 100.0):
    p = lambda t, C=C: t ** 4 / 3 + C * t
    for T in (1.0, 3.0, 10.0):
        assert abs(T * d(p, T) - p(T) - T ** 4) / T ** 4 < 1e-5
# p = u/3 selects C = 0
assert abs((10.0 ** 4 / 3 + 5.0 * 10.0) - 10.0 ** 4 / 3) > 1

# 6. p = w u: exponent (1+w)/w and exactness of dS
for w in (1 / 3, 0.5, 2 / 3, 1.0, 2.0):
    n = (1 + w) / w
    u = lambda t, n=n: t ** n
    for T in (0.7, 1.3, 2.0):
        for V in (1.0, 5.0):
            dS_dT = lambda V_, t=T: V_ * d(u, t, 1e-5) / t
            dS_dV = lambda t, w=w: (1 + w) * u(t) / t
            a, b = d(dS_dT, V, 1e-5), d(dS_dV, T, 1e-5)
            assert abs(a - b) <= 1e-5 * abs(b)
assert abs((1 + 1 / 3) / (1 / 3) - 4) < 1e-12
# the exponent 4 is wrong for w = 1: exactness fails
T = 1.3
assert abs(d(lambda t: t ** 4, T) / T - d(lambda t: 2 * t ** 3, T)) > 1
# entropy (4/3) a T^3 V reproduces dS = (dU + p dV)/T with a = 1
S = lambda T, V: 4 / 3 * T ** 3 * V
T, V = 2.0, 3.0
assert abs(d(lambda t: S(t, V), T) - V * 4 * T ** 3 / T) < 1e-4
assert abs(d(lambda v: S(T, v), V) - (T ** 4 + T ** 4 / 3) / T) < 1e-4

# 7. Conjecture of pp.293-294: u_nu = k(nu) T^4 together with u_nu = nu^3 g(nu/T)
# forces k = K/nu. Check the form, and the divergence of the integral.
g = lambda x: 1 / x ** 4
for nu in (0.5, 3.0):
    for T in (1.0, 7.0):
        assert abs(nu ** 3 * g(nu / T) - T ** 4 / nu) < 1e-9 * T ** 4 / nu
for k in (3, 6):
    val = quad(lambda s: 1.0, -k * log(10), k * log(10), 100)   # int dnu/nu = int ds
    assert abs(val - 2 * k * log(10)) < 1e-9                    # grows without bound

# 8. Modern numbers (exact SI h, k, c)
h, kB, c = 6.62607015e-34, 1.380649e-23, 299792458.0
sigma = 2 * pi ** 5 * kB ** 4 / (15 * h ** 3 * c ** 2)
abar = 4 * sigma / c
u300 = abar * 300.0 ** 4
p300 = u300 / 3
T_atm = (3 * 101325 / abar) ** 0.25
print("abar = %.4e J m^-3 K^-4; u(300) = %.2e J/m^3; p(300) = %.2e Pa; T(1 atm) = %.3e K"
      % (abar, u300, p300, T_atm))
assert "%.3e" % abar == "7.566e-16"
assert "%.1e" % u300 == "6.1e-06" and "%.1e" % p300 == "2.0e-06"
assert "%.2e" % T_atm == "1.42e+05"

# 9. Exercise numbers
print("p(1 atm)/p(300 K) = %.2e" % (101325 / p300))
assert "%.0e" % (101325 / p300) == "5e+10"
assert abs((T_atm / 300) ** 4 - 101325 / p300) / (101325 / p300) < 1e-12
print("PASS")
