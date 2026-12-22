# Einstein report, Brussels 1911, pp.407-450: numbers quoted in the matter report.
from math import sqrt, pi, exp
def near(a, b, rel=0.01):
    assert abs(a - b) <= rel * abs(b), (a, b)
near(1.5 * 1.985, 2.97, 0.005); near(3 * 1.985, 5.94, 0.005)        # p.407-408
# p.415: Lindemann constant 2,12e12; (Ts, M, V) from Nernst's table p.283; unit 1e12/s
def nu(Ts, M, V, C=2.12): return C * sqrt(Ts / (M * V ** (2 / 3)))
for args, printed in [((600, 206.9, 18.3), 1.4), ((1234, 107.9, 10.3), 3.3), ((692, 65.4, 9.2), 3.3),
                      ((1357, 63.6, 7.1), 5.1), ((930, 27.1, 10.0), 5.8)]:
    assert abs(nu(*args) - printed) <= 0.06, (args, nu(*args), printed)
near(nu(386, 127, 25.7), 1.25)                                      # printed 1,4: not reproduced
near(nu(930, 27.1, 10.0, 2.8), 7.6); near(2.8 / 2.12, 321 / 240, 0.015)
k = 83.2e6 / 6.2e23; h = 6.55e-27
near(h * 27.3e12 / (k * 73), 18.2)                                  # p.420 prints 18,6
# p.422 fluctuation identity for one mode set, any x
for x in (0.1, 1.0, 7.0):
    n, N, T = 2.0, 6.2e23, 100.0; hv = x * k * T
    C = 3 * n * N * k * x * x * exp(x) / (exp(x) - 1) ** 2
    E = 3 * n * N * hv / (exp(x) - 1)
    near(k * C * T * T / E ** 2, hv / E + 1 / (3 * N * n), 1e-9)
# p.427 radiation: hv e^x/(e^x-1)/S = hv/S + c^2/(2 pi v^2 f t dv)
c = 3e10
for x in (0.1, 1.0, 7.0):
    T = 1000.0; v = x * k * T / h; f = t = dv = 1.0
    S = c / 4 * 8 * pi * h * v ** 3 / c ** 3 / (exp(x) - 1) * f * t * dv
    near(h * v / S * exp(x) / (exp(x) - 1), h * v / S + c * c / (2 * pi * v * v * f * t * dv), 1e-9)
# p.415 left column (Cu) times beta = h/k is the single-frequency fit of Nernst p.260
near(4.93e12 * h / k, 240, 0.01)
print("PASS")
