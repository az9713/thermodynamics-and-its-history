"""Numbers of section 38.6 (the electric calorimeter, 1909 to March 1910). Writes no file."""
import math
from datetime import date


def near(value, printed, tol, label):
    assert abs(value - printed) <= tol, (label, value, printed)
    print(f"{label:58s} {value:12.6g}   printed/text {printed}")


# Dates
print("days, Eucken received to Nernst lecture:", (date(1910, 2, 17) - date(1909, 7, 28)).days)
assert (date(1910, 2, 17) - date(1909, 7, 28)).days == 204
assert (date(1910, 3, 16) - date(1910, 2, 17)).days == 27

# The lead run, II pp. 266-267
I, IV, tau = 0.1510, 0.0066, 240
volts = [1.555, 1.56, 1.575, 1.585, 1.595, 1.60, 1.61, 1.61]
V = sum(volts) / len(volts)
near(V, 1.586, 0.0006, "mean voltage, V")
E = (I - IV) * 1.586 * 0.2388 * tau
near(E, 13.13, 0.005, "energy, cal")
near(0.15 / 11, 0.0136, 0.0001, "0.15/11 as printed")
near(E * 0.15 / 11, 0.179, 0.001, "lead-wire term with 0.3 ohm, cal")
near(E - E * 0.15 / 11, 12.95, 0.005, "corrected energy with that term, cal")
near(E * 0.12 / 11, 0.143, 0.001, "lead-wire term with 0.24 ohm (print of 1911), cal")
M_blocks = 396.3 / 206.9
near(M_blocks, 1.916, 0.0007, "gram-atoms of the block")
near((1.916 / M_blocks - 1) * 100, 0.03, 0.005, "printed 1,916 above 396.3/206.9, percent")
near((207.1 / 206.9 - 1) * 100, 0.1, 0.005, "207.1 above 206.9, percent")
near((12.99 / 1.195 - 0.13) / (396.3 / 207.1), 5.61, 0.008, "atomic heat with the weight 207.1")
near((12.95 / 1.195 - 0.13) / M_blocks, 5.59, 0.006, "atomic heat with 12.95 cal")
dR = 11.260 - 10.853
near(dR, 0.407, 1e-9, "rise of resistance, ohm")
near(dR / 1.195, 0.3406, 0.0001, "ohm per degree used")
WC = 12.99 / 1.195
near(WC, 10.87, 0.003, "heat capacity of block, cal/deg")
near((WC - 0.13) / M_blocks, 5.61, 0.006, "atomic heat of lead at -212")
near(0.13 / WC * 100, 1.2, 0.05, "vessel and wire, percent of total")
near(WC / (WC - 0.13), 1.012, 0.001, "relative change of C per relative change of rise")
near(10.853 / 82.23, 0.132, 0.0005, "resistance ratio at the run")
near((11.325 - 11.260) / (dR / 1.195), 0.19, 0.002, "wire above block one minute after, deg")

# Third lead block, row -191; other rows follow
near(10.71 / M_blocks, 5.59, 0.003, "row -191: WC_korr / gram-atoms (printed 5,66)")
for wck, mw in [(10.87, 5.67), (10.98, 5.73), (10.90, 5.70), (10.84, 5.67), (10.82, 5.65), (10.74, 5.61)]:
    assert abs(wck / M_blocks - mw) < 0.012, (wck, mw)

# The salt run, II pp. 267-268: extrapolation to mid-heating
Esalt = 18.1 * 0.0778 * 180 * 0.2388
near(Esalt, 60.55, 0.03, "salt run energy, cal")
a = (231.80 - 231.92) / 10
b = (235.21 - 235.32) / 7.5
near(a, -0.012, 1e-9, "drift before, ohm/min")
near(b, -0.0147, 0.0001, "drift after, ohm/min")
near(231.80 - 2.5 * 0.01, 231.78, 0.006, "resistance before, carried to 12.5 min")
near(235.38 - 231.78, 3.60, 1e-9, "effect, ohm")
near(3.60 / 2.727, 1.320, 0.001, "ohm per degree, salt run")
near(60.55 / 2.727, 22.20, 0.005, "salt run WC")
near(18.81 / 0.1752, 107.4, 0.05, "molar heat of the salt")
near((22.20 - 18.81) / 22.20 * 100, 15.3, 0.05, "vessel share in the salt run, percent")
kt = (a - b) / 3.60 * 3
near(kt, 0.0022, 0.0001, "k*tau of the salt run")
near(kt ** 2 / 12, 4.1e-7, 0.3e-7, "relative error (k tau)^2/12")
corr = (abs(a) + abs(b)) * 3 / 2
near(corr, 0.040, 0.0005, "leak correction over the 3 minutes of heating, ohm")
near(corr / 3.60 * 100, 1.1, 0.02, "the same, percent of the effect")


# Check the extrapolation statement: dtheta/dt = p + a - k*theta
def error(k, t, p=1.0, a0=-0.01):
    th = lambda s: (p + a0) / k * -math.expm1(-k * s)
    rise = th(t)
    b0 = a0 - k * rise
    extrap = rise - t * (a0 + b0) / 2
    true = p * t
    return (extrap - true) / true


for x in (0.3, 0.1, 0.01):
    r = error(x / 3.0, 3.0)
    g = -math.expm1(-x) * (1 + x / 2) / x - 1      # exact value of the relative error over (1 + a/p)
    print(f"  k tau = {x}: relative error {r:.3e}")
    assert abs(r - g * 0.99) < 1e-9
    assert -x ** 2 / 12 <= g <= 0
# Mean against true heat
lead = lambda t: 6.31 + 0.2 * t / 100 - 0.55 * t * t / 1e5
for t, p in [(-80, 6.11), (-190, 5.73), (-210, 5.65)]:
    near(lead(t), p, 0.006, f"lead formula at {t}")
near(lead(-273), 5.35, 0.006, "lead formula carried to -273")
mean = sum(lead(-117 + 77 * (i + 0.5) / 100000) for i in range(100000)) / 100000
near(mean - lead(-78.5), -0.0027, 0.0001, "lead: mean -40..-117 minus midpoint")
near(-1.1e-5 * 77 ** 2 / 24, -0.0027, 0.0001, "lemma C'' dT^2/24")
near(0.0027 / lead(-78.5) * 100, 0.044, 0.003, "percent")
near(1.1e-5 * 1.195 ** 2 / 24, 6.5e-7, 0.2e-7, "lemma, lead run step")
ag = {-80: 5.75, -90: 5.70, -100: 5.65, -110: 5.59, -120: 5.52, -130: 5.45, -140: 5.35,
      -150: 5.24, -160: 5.10, -170: 4.93, -180: 4.71, -190: 4.40, -200: 4.05, -210: 3.70}
keys = [k for k in sorted(ag) if -190 <= k <= -80]
mag = (sum(ag[k] for k in keys) - (ag[keys[0]] + ag[keys[-1]]) / 2) / (len(keys) - 1)
mid = (ag[-130] + ag[-140]) / 2
near(mag, 5.30, 0.005, "silver: mean -80..-190 (trapezoid)")
near(mid, 5.40, 0.001, "silver: value at -135")
near((mid / mag - 1) * 100, 1.9, 0.05, "silver: value at -135 above the mean, percent")
near((mag / ag[-190] - 1) * 100, 20.5, 0.3, "silver: mean above value at -190, percent")
d2 = (ag[-180] - 2 * ag[-190] + ag[-200]) / 100
near(abs(d2) * 1.2 ** 2 / 24, 2.4e-5, 0.1e-5, "silver: lemma for a 1.2 degree step at -190")

# Results of February 1910
near(3.70 / 6.00 * 100, 62, 0.4, "silver at -210, percent of value at 0")
near(5.65 / 6.31 * 100, 90, 0.5, "lead at -210, percent of value at 0")
near((4.40 - 4.31) / 4.31 * 100, 2.1, 0.02, "silver -190, two printed values, percent")
near((4.43 - 4.29) / 4.29 * 100, 3.3, 0.05, "silver single runs -187..-189, percent")


# Tests of the theorem: U - A = sum b_n T^(n+1)/n for dU/dT = sum b_n T^n
def UmA(terms, T=273):
    return sum(c * T ** (n + 1) / n for n, c in terms)


t1 = [(1, 0.005), (10, 0.5e-4 / 1e20)]
t2 = [(1, -0.0098), (4, -0.052 / 1e8)]
t4 = [(1, -0.004), (2, 0.3e-4)]
near(UmA(t1), 405, 1.5, "test 1: U - A at 273")
near(-UmA(t2), 928, 1.0, "test 2: A - U at 273")
near(UmA(t4), 8, 1.0, "test 4: U - A at 273")
dUdT = lambda terms, T: sum(c * T ** n for n, c in terms)
for T, p in [(138, 0.69), (234, 1.42)]:
    near(dUdT(t1, T), p, 0.006, f"test 1 formula at {T}")
near(dUdT(t1, 258), 1.94, 0.005, "test 1 formula at 258 (printed 1,80)")
for T, p in [(83, -0.83), (198, -2.74), (235, -3.90)]:
    near(dUdT(t2, T), p, 0.012, f"test 2 formula at {T}")
for T, p in [(88, -0.12), (235, 0.72)]:
    near(dUdT(t4, T), p, 0.006, f"test 4 formula at {T}")
near(6332 - 1440, 4892, 0, "test 1: U for ice")
near(4892 - 405, 4487, 0, "test 1: A calculated")
Aobs = 1.985 * (273 + 90.5) * math.log(536 / 4.6)
near(Aobs, 3433, 1.0, "test 1: A at 90.5 C from vapor pressure")
near(3433 + 90.5 * 9, 4247, 0.6, "test 1: A observed at 273")
near(928 - 442, 486, 0, "test 2: A calculated")
near(473 + 22.5 * 2.0, 518, 0, "test 2: A observed")
near(1100 - 6 * 17 - 1440, -442, 0, "test 2: U")
near(3133 - 18 * 7.2 - 1440, 1563, 0.5, "test 4: U")
near((1525 + 1467) / 2, 1496, 0, "test 4: A observed")
near(1563 - 8, 1555, 0, "test 4: A calculated")
for obs, calc, pct, a1 in [(4247, 4487, 5.7, -0.88), (518, 486, 6.2, 0.12), (1496, 1555, 3.9, -0.22)]:
    near(abs(obs - calc) / obs * 100, pct, 0.06, "difference, percent of observed")
    near((obs - calc) / 273, a1, 0.006, "linear term that would close it, cal/deg")

# Exercise: the same run with the two printed rises
for rise, printed in [(1.195, 5.61), (1.219, 5.50)]:
    near(((13.13 - 0.14) / rise - 0.13) / M_blocks, printed, 0.007, f"lead with rise {rise}")
near((1.219 / 1.195 - 1) * 100, 2.0, 0.02, "rise of 1911 above rise of 1910, percent")
near(dR / 1.219, 0.334, 0.0005, "ohm per degree, 1911")
print("PASS")
