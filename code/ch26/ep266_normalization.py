"""Every computed number of section 26.6 (normalization of the gas constant)."""
from datetime import date, timedelta
from math import log, pi


def near(x, y, tol):
    assert abs(x - y) <= tol, (x, y, tol)


# Calendar: Old Style + 12 days in the 19th century; weekdays (Monday = 0).
def calendar():
    for d, wd in [((1873, 10, 11), 5), ((1874, 2, 5), 3), ((1874, 4, 15), 2),
                  ((1874, 4, 16), 3), ((1874, 8, 19), 2), ((1874, 8, 26), 2),
                  ((1874, 10, 15), 3), ((1875, 2, 18), 3), ((1877, 3, 22), 3),
                  ((1877, 4, 5), 3)]:
        assert date(*d).weekday() == wd, d
    off = timedelta(12)
    assert date(1874, 9, 12) + off == date(1874, 9, 24)
    assert date(1874, 9, 17) + off == date(1874, 9, 29)
    assert date(1874, 10, 15) - date(1874, 8, 26) == timedelta(50)  # seven weeks


MMHG_M = 13595.1 * 9.80665  # Pa per metre of mercury
G0 = 9.80665


def constants():
    near(MMHG_M, 133322, 0.5)
    near(1e6 / 16000, 62.5, 1e-9)
    r1874 = 62 * MMHG_M * 1e-3 / 1e3
    near(r1874, 8.266, 5e-4)
    near(0.5 * MMHG_M * 1e-6, 0.067, 5e-4)
    r1877 = 845 * G0 / 1e3
    near(r1877, 8.287, 5e-4)
    near(MMHG_M / 16000, 8.333, 5e-4)


# Table of section 20: A, M (mg per litre), C0, printed K0. P = 0.76 m, V = 1 l, T = 0.
ROWS = {"H2": (2, 89.578, 273.15, 16098), "N2": (28, 1256.2, 272.5, 16085),
        "O2": (32, 1429.8, 272.5, 16020), "CO": (28, 1251.7, 272.6, 16032),
        "CO2": (44, 1977.4, 269.5, 15939), "air": (28.836, 1293.2, 272.5, 16079)}
COLS = {"H2": (8.282, 8.282), "N2": (8.289, 8.269), "O2": (8.322, 8.302),
        "CO": (8.316, 8.299), "CO2": (8.365, 8.253), "air": (8.292, 8.272)}


def table():
    r1, r2 = {}, {}
    for g, (A, M, C0, K0) in ROWS.items():
        near(M * C0 / (A * 0.76), K0, 3)
        r1[g] = MMHG_M / K0
        r2[g] = r1[g] * C0 / 273.15
        near(r1[g], COLS[g][0], 5e-4)
        near(r2[g], COLS[g][1], 5e-4)
    near(ROWS["H2"][1] * 273.15 / 1.52, 16097.52, 5e-3)
    lo = 89.5775 * 273.145 / 1.52
    hi = 89.5785 * 273.155 / 1.52
    near(lo, 16097.1, 0.05)
    near(hi, 16097.9, 0.05)
    near((hi - lo) / 2, 0.4, 0.05)
    near(MMHG_M / 16098, 8.28, 5e-3)
    near(MMHG_M / 15939, 8.36, 5e-3)
    near(sum(r[3] for r in ROWS.values()) / 6, 16042, 0.5)
    assert max(r1, key=r1.get) == "CO2" and min(r2, key=r2.get) == "CO2"
    near(0.209 * 32 + 0.791 * 28, 28.836, 1e-9)


def logarithm():
    # Taylor coefficients of -2 log(1-x), x = 8e - 17e^2 + c e^3.
    def coeffs(c):
        x = [0, 8, -17, c]

        def mul(a, b):
            return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(4)]
        x2 = mul(x, x)
        x3 = mul(x2, x)
        return [2 * x[n] + x2[n] + 2 * x3[n] / 3 for n in range(4)]
    for c in (0, 5):
        k = coeffs(c)
        assert k[1] == 16 and k[2] == 30
        near(k[3], 208 / 3 + 2 * c, 1e-9)
    return coeffs


def Z_maxwell(e):
    return 1 - 2 * log(1 - 8 * e + 17 * e * e)


def hard_spheres():
    coeffs = logarithm()
    # Argument 1 - 8e + 17e^2 + c e^3 means x = 8e - 17e^2 - c e^3.
    near(coeffs(-1)[3], 208 / 3 - 2, 1e-9)
    near(16 / log(10), 6.95, 5e-3)
    for e, m, b, v in [(0.01, 1.163, 1.042, 1.041), (0.05, 1.885, 1.250, 1.225),
                       (0.10, 2.989, 1.667, 1.500)]:
        near(Z_maxwell(e), m, 6e-4)
        near(1 / (1 - 4 * e), b, 6e-4)
        near(1 + 4 * e + 10 * e * e, v, 6e-4)
    near(5 / 8 * 16, 10, 1e-12)
    for e in (0.0, 0.1, 4 / 17, 0.5, 1.0):
        near(17 * (e - 4 / 17) ** 2 + 1 / 17, 1 - 8 * e + 17 * e * e, 1e-12)
    top = 1 + 2 * log(17)
    near(top, 6.666, 5e-4)
    # The pressure is proportional to e * Z_maxwell(e); its greatest value lies at 0.260.
    p = [i / 1e4 * Z_maxwell(i / 1e4) for i in range(5001)]
    i = max(range(3500), key=p.__getitem__)
    near(i / 1e4, 0.260, 5e-4)
    assert p[3000] < p[2800] < p[i]
    near(Z_maxwell(4 / 17), top, 1e-12)
    assert max(Z_maxwell(i / 1000) for i in range(1001)) <= top + 1e-12
    d, V, N = 1.0, 1e6, 100
    near(2 * pi * N * d ** 3 / 3, 4 * N * pi * d ** 3 / 6, 1e-9)
    near(V * (1 - 1 / Z_maxwell(N * pi / 6 / V)) / (N * pi / 6), 16, 0.02)


def mixture():
    w = {32: 0.209 * 32, 28: 0.791 * 28}
    m = sum(w.values())
    near(1 / sum(mi / m / A for A, mi in w.items()), 28.836, 1e-9)


def andrews():
    x = 3 / 7.05
    near(x, 0.4255, 5e-5)
    assert (3 / 7.02 - x) / x < 0.01  # the two analyses
    for theta, d in [(0.00926, 46), (0.00495, 86), (0.00404, 105),
                     (0.00332, 128), (0.00272, 156)]:
        near(x / theta, d, 0.5)
    sat = 17000 / 220.3
    near(sat, 77.2, 0.05)
    near(x / 0.00272 / sat, 2.0, 0.05)
    near(x / sat, 0.00551, 5e-6)
    near(30.9 - 2.2, 29, 0.5)
    for a, b, mean in [(68.7, 113.2, 90.9), (77.6, 107.8, 92.7), (91.6, 103.2, 97.4)]:
        near((a + b) / 2, mean, 0.051)
    near(100 / 4.43, 22.5, 0.1)
    near(3.43 / 4.43, 0.774, 5e-4)
    near(3.43 / 4.43 * 91.6, 70.9, 0.05)


if __name__ == "__main__":
    calendar()
    constants()
    table()
    hard_spheres()
    mixture()
    andrews()
    print("PASS")
