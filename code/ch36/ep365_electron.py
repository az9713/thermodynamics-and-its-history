"""Numbers of section 36.5. Writes no file. Last line PASS."""
from math import sqrt
h, k, c_m, e = 6.62607015e-34, 1.380649e-23, 299792458.0, 1.602176634e-19
# constants as printed by Einstein 1905 (c.g.s.); E is the print's charge per gram-equivalent
R, c, E, beta = 8.31e7, 3e10, 9.6e3, 4.866e-11

def volts(nu, P=0.0):               # Pi*1e-8 = (R beta nu - P')/E in volts
    return R * beta * nu / E * 1e-8 - P

v = volts(1.03e15)
assert round(v, 2) == 4.34                       # printed: 4,3 Volt
assert round(c / 1.03e15 * 1e4, 3) == 0.291      # micrometres
slope = R * beta / E * 1e-8                      # V s
assert abs(slope / 4.21e-15 - 1) < 2e-3
assert abs((h / e) / 4.135667e-15 - 1) < 1e-5
assert round(slope / (h / e), 3) == 1.018
nu_air = c / 1.9e-5
W = R * beta * nu_air                            # erg per gram-equivalent
assert round(W / 1e12, 1) == 6.4
assert round(W / E * 1e-8, 2) == 6.65
assert round(E * 10e8 / 1e12, 1) == 9.6          # 10 volts
assert round(E * 10e8 / W, 2) == 1.50
assert round(2.76 / 0.041) == 67                 # Lenard Table X, carbon arc

def zero(x0, y0, x1, y1):
    return x0 + (x1 - x0) * y0 / (y0 - y1)
assert round(zero(-1.10, 0.000189, -1.20, -0.00138), 2) == -1.11   # Table VIII
assert round(zero(-0.825, 0.00172, -0.91, -0.000136), 2) == -0.90  # Table IX
C = [0.000, 0.049, 0.67, 0.28]; Pt = [0.000, 0.155, 0.65, 0.21]; Al = [0.004, 0.151, 0.49, 0.35]
assert [round(sum(x), 3) for x in (C, Pt, Al)] == [0.999, 1.015, 0.995]

def lenard_volts(speed, eps_over_mu=1e7):        # speed = sqrt(2e8 P eps/mu)
    return speed ** 2 / (2e8 * eps_over_mu)
assert round(lenard_volts(8e7), 1) == 3.2        # printed: 3 Volt = 8e7 cm/s
assert round(lenard_volts(12e7), 1) == 7.2
assert round(lenard_volts(4e7), 1) == 0.8
assert round(lenard_volts(8e7)) == 3

# figure: two lines, same slope, different intercept
for nu in (0.8e15, 1.2e15):
    assert abs((volts(nu, 1.0) - volts(nu, 2.0)) - 1.0) < 1e-12
# exercise: 0.29 micrometres, P = 2 V
nu = c / 2.9e-5
assert round(nu / 1e15, 4) == 1.0345
assert round(volts(nu), 2) == 4.36
assert round(volts(nu, 2.0), 2) == 2.36
nu0 = 2.0 / slope
assert round(nu0 / 1e14, 2) == 4.75
assert round(c / nu0 * 1e4, 3) == 0.632
# doubling intensity: electrons per second = alpha L / (h nu)
assert abs((h * c_m / 0.29e-6) / e - 4.275) < 2e-3
assert round(1e-3 / (h * c_m / 0.29e-6) / 1e15, 2) == 1.46   # quanta per second in 1 mW
# comparison with the three figures: zero points near 1 V, "2 Volt", "3 Volt" (aluminum, p. 170)
assert [round(v / 1), round(v / 2), round(v / 3, 1)] == [4, 2, 1.4]
# alpha read at -2.5 and +2.5 volts: -U(-2.5) = alpha Y(+2.5) - Y(-2.5), from (36.242), is at most alpha
for al in (0.00463, 0.00609, 0.3):
    for y_hi in (0.7, 0.99, 1.0):
        for y_lo in (0.0, 0.001):
            u_lo = y_lo - al * y_hi
            assert -u_lo <= al * (1 + 1e-12)
            assert abs(-u_lo - al) < 1e-15 or y_hi < 1 or y_lo > 0
# (36.247): for r tau << 1 the two-quantum rate r (1 - exp(-r tau)) is close to r^2 tau
from math import expm1
for rt in (1e-2, 1e-4):
    assert abs(-expm1(-rt) / rt - 1) < rt
print("PASS")
