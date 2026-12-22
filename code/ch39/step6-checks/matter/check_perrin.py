# Perrin report, Brussels 1911, pp.153-250: numbers quoted in the matter report.
from math import log, sqrt, pi, gamma, exp
def near(a, b, rel=0.01):
    assert abs(a - b) <= rel * abs(b), (a, b)
R = 83.2e6
near(sqrt(3 * R * 273 / 32) / 100, 461, 0.005)    # cm/s to m/s          # p.158 prints 435 m/s
near(log(7.08) / log(9.56), 0.867, 0.002)          # p.186
near((264 / 331) * (1.1942 - 0.9842) / (1.1942 - 0.9984), 0.856, 0.002)
near(29e13 / 68.2e22, 4.25e-10); near(29e13 / 68.5e22, 4.23e-10); near(29e13 / 67e22, 4.33e-10)
near(29e13 / 4.9e-10, 59.2e22); near(29e13 / 4.65e-10, 62.4e22)
near(R / 68.5e22, 1.215e-16); near(1.007 / 68.5e22, 1.47e-24)
near(sqrt(pi) / 2, 0.886, 0.001)                   # p.203
near(sqrt(363 / 290) * sqrt(0.011 / 0.0032), 2.074, 0.002)   # p.204 prints 2,05
# p.202 ring table
calc = [32, 83, 107, 105, 75, 50, 27, 14, 7]; found = [34, 78, 106, 103, 75, 49, 30, 17, 9]
assert sum(calc) == 500 and sum(found) == 501
# p.209 rotation, sphere radius 6,5 um, 60 s, N 69e22, T 293
def angle(zeta, a=6.5e-4, t=60, N=69e22):
    return sqrt(R * 293 / N * t / (4 * pi * a ** 3 * zeta)) * 180 / pi
near(angle(0.013), 12.4); near(angle(0.0100), 14.2)
# p.210 sugar
near(R * 291 / (0.33 / 86400) / (6 * pi * 0.0105), 3.2e16)
# p.214-215 diffusion: absorbing wall
near((2 / 1) / (pi / 4), 8 / pi, 1e-9)              # Perrin D / exact D
near(69 * 8 / pi, 176, 0.005)
near(R * 311.7 / 69e22 / (6 * pi * 0.52e-4 * 165 * 0.0101), 2.3e-11, 0.02)
near(0.33 / 86400 / 2.3e-11, 1.66e5, 0.01)          # p.215 prints 140000
# p.217, p.220 fluctuations
near(sqrt(2 / (pi * 3e19)), 1.46e-10); near(sqrt(2 / (pi * 6000)), 0.0103)
near(gamma(0.5) / gamma(0.25) * (64 / 9) ** 0.25, 0.798, 0.002)   # printed 1,13
# p.244 helium: N proportional to 1/volume
near(64 * 154 / 158, 62.4, 0.001); near(64 * 154 / 164, 60.1, 0.002)
# p.245 radium
near(226.5 * 3.4e10 / 1.09e-11, 70.6e22)
# p.247-248 black body: r = u C'^3/(8 pi J); u = 4 sigma/c, sigma Kurlbaum 5,32e-5
J = pi ** 4 / 15; u = 4 * 5.32e-5 / 2.998e10
def N(C): return R / (u * C ** 3 / (8 * pi * J))
near(N(1.46), 61.6e22); near(N(1.44), 64e22)
# p.249 table: mean of the 13 entries without the bound
T = [62, 68.3, 68.8, 65, 69, 75, 60, 64, 62.5, 64, 71, 60, 64]
assert len(T) == 13; near(sum(T) / 13, 65.7, 0.001)
# p.206 series V mass ratio
near(750000 / 48, 15600, 0.01)
print("PASS")
