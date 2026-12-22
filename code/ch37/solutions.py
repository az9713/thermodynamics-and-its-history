"""Recomputes the numbers of the ten Chapter 37 worked solutions (ch37/END-MATTER.md).

Where a second route exists (quadrature, enumeration, exact arithmetic) the closed form is checked
against it. Standard library only. Writes no file. Ends with PASS.
"""

import math
from itertools import product


def near(value, printed):
    """Compare with a number as the solution prints it: tolerance of half a unit of its last digit."""
    mantissa, _, power = printed.partition("e")
    digits = len(mantissa.split(".")[1]) if "." in mantissa else 0
    tol = 0.5 * 10 ** (int(power or 0) - digits)
    assert abs(value - float(printed)) <= tol * (1 + 1e-9), (value, printed)


def problem1():
    # sphere with slip: force = integral of sigma.n = -(3 eta/a)(U.n) n over the sphere
    eta = a = u = 1.0
    n = 2000
    force = 0.0
    for i in range(n):
        theta = (i + 0.5) * math.pi / n
        force += -(3 * eta / a) * u * math.cos(theta) ** 2 * 2 * math.pi * a * a * math.sin(theta) * math.pi / n
    assert math.isclose(force, -4 * math.pi * eta * a * u, rel_tol=1e-5)
    # the four terms of the bracket, components along U and along (U.n)n
    along_u = [-0.5, 1.0, -0.5]
    along_n = [-0.5, -2.0, 0.5]
    assert sum(along_u) == 0 and sum(along_n) == -2


def problem2():
    # exact variance for the example steps s (xi_i + c xi_{i-1}) / sqrt(1 + c^2), by enumeration
    c, nu = 0.5, 6
    total = 0.0
    for xi in product((-1, 1), repeat=nu + 1):
        total += sum((xi[i + 1] + c * xi[i]) / math.sqrt(1 + c * c) for i in range(nu)) ** 2
    q = c / (1 + c * c)
    assert math.isclose(total / 2 ** (nu + 1), nu * (1 + 2 * q) - 2 * q)
    # q = theta/(1+theta^2) for theta from -1 to 1 rises from -1/2 to 1/2
    qs = [t / 100 / (1 + (t / 100) ** 2) for t in range(-100, 101)]
    assert qs[0] == -0.5 and qs[-1] == 0.5 and all(u < v for u, v in zip(qs, qs[1:]))


def problem3():
    rt = 8.31e7 * 282.5
    near(rt, "2.348e10")
    d = 0.384 / 86400
    near(d, "4.444e-6")
    near(6 * math.pi * 0.0135 * d, "1.131e-6")
    y = rt / (6 * math.pi * 0.0135 * d)
    near(y, "2.0757e16")  # Solution 37.3 carries five digits
    for c, x_print, a_print, n_print in ((1, "200", "9.8e-8", "2.11e23"), (2.5, "80", "6.2e-8", "3.34e23")):
        x = 3 * 342 * 0.0245 / (4 * math.pi * c * 0.01)
        near(x, x_print)
        near(math.sqrt(x / y), a_print)
        near(math.sqrt(y ** 3 / x), n_print)
        near(math.sqrt(2.0757e16 ** 3 / int(x_print)), n_print)  # from the printed numbers
        near(math.sqrt(int(x_print) / 2.0757e16), a_print)
    near(math.sqrt(2.5), "1.58")


def problem4():
    k, t_abs, res, t = 1.381e-23, 290.0, 1e6, 1.0
    square = 2 * k * t_abs * t / res
    near(square, "8.0e-27")
    near(math.sqrt(square), "8.9e-14")
    near(math.sqrt(square) / 1.602e-19, "5.6e5")


def problem5():
    # exact mean square by the double sum of p^|i-j| against the closed form
    p, n = math.cos(0.3), 400
    double = sum(p ** abs(i - j) for i in range(n) for j in range(n))
    closed = n * (1 + p) / (1 - p) - 2 * p * (1 - p ** n) / (1 - p) ** 2
    assert math.isclose(double, closed, rel_tol=1e-10)
    assert math.isclose(2 / (9 / 32), 64 / 9) and math.isclose((64 / 9) / 3, 64 / 27)


def fit(xs, ys):
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return slope, my - slope * mx


def problem6():
    h, counts = [5, 35, 65, 95], [100, 47, 22.6, 12]
    slope, _ = fit(h, [math.log(c) for c in counts])
    near(slope, "-0.023643")
    near(slope, "-0.02364")
    near(-1e4 * slope, "236.4")
    logs = [math.log(c) for c in counts]
    for value, printed in zip(logs, ("4.605", "3.850", "3.118", "2.485")):
        near(value, printed)
    near(sum(logs) / 4, "3.515")
    near(sum((x - 50) * (y - sum(logs) / 4) for x, y in zip(h, logs)), "-106.39")
    assert sum((x - 50) ** 2 for x in h) == 4500
    volume = 4 * math.pi / 3 * 2.12e-5 ** 3
    near(volume, "3.991e-14")
    n_a = 8.32e7 * 293 * -slope * 1e4 / (volume * 0.2067 * 981)
    near(n_a, "7.12e23")
    near(n_a / 1.01 ** 3, "6.91e23")
    near(100 * (1 - 1 / 1.01 ** 3), "2.9")


def problem7():
    near(math.sqrt(30), "5.48")
    relax = 2 * 0.52e-4 ** 2 * 1.063 / (9 * 0.010)
    near(relax, "6.4e-8")
    near(math.sqrt(30 / relax), "2e4")
    near(0.52e-4 ** 2 * 1.0 / 0.010, "3e-7")  # liquid round the grain, a^2 rho_l / eta
    near(50 / 50.5, "0.990")
    near(50 / 52, "0.962")


def problem8():
    counts = [4, 3, 5, 4, 3, 4, 2, 3, 3, 4]
    mean = sum(counts) / 10
    observed = sum((k - mean) ** 2 for k in counts)
    assert sum(counts) == 35 and mean == 3.5 and math.isclose(observed, 6.5)
    assert 9 * mean == 31.5 and 8 * 0.25 + 2 * 2.25 == observed
    near(31.5 / 6.5, "4.8")
    p = [mean ** k * math.exp(-mean) / math.factorial(k) for k in range(6)]
    for value, printed in zip(p, ("0.0302", "0.1057", "0.1850", "0.2158", "0.1888", "0.1322")):
        near(value, printed)
    inside = sum(p[2:6])
    near(inside, "0.722")
    near(1 - inside, "0.278")
    near(inside ** 10, "0.038")

    # multinomial chance of a sum of squares of 6.5 or less: 35 particles in ten equal minutes.
    # Sum of squared departures = sum k^2 - 122.5, so sum k^2 <= 129.
    table = {(0, 0): 1.0}  # (particles used, sum of squares) -> sum of prod 1/k!
    for _ in range(10):
        new = {}
        for (used, squares), weight in table.items():
            for k in range(36 - used):
                key = (used + k, squares + k * k)
                if key[1] <= 129:
                    new[key] = new.get(key, 0.0) + weight / math.factorial(k)
        table = new
    chance = sum(w for (used, _), w in table.items() if used == 35) * math.factorial(35) / 10 ** 35
    near(chance, "0.0096")


def problem9():
    content = [0, 0.24, 0.33, 0.53, 0.66, 1.05, 2.11]
    visc = [0.01016, 0.01023, 0.01025, 0.01029, 0.01033, 0.01044, 0.01074]
    phi = [c / 100 for c in content]
    rel = [v / 0.01016 - 1 for v in visc]
    near(sum(x * y for x, y in zip(phi, rel)) / sum(x * x for x in phi), "2.67")
    slope, start = fit(phi, visc)
    near(start, "0.010156")
    near(slope, "0.02744")
    near(slope / start, "2.70")
    for kappa, units in ((2.7, "1.5"), (2.5, "4.4"), (1.0, "37")):
        near(max(abs(v - 0.01016 * (1 + kappa * x)) for x, v in zip(phi, visc)) / 1e-5, units)


def solve(e1, e2, x1=0.0980, x2=0.0245):
    y1, y2 = e1 ** (2 / 3), e2 ** (2 / 3)
    qa = (y1 - y2) / (x1 - x2)
    q = y2 - x2 * qa
    return y1, y2, qa, q, q ** 1.5, qa / q


def problem10():
    y1, y2, qa, q, e, a = solve(5.490, 5.050)
    near(y1, "3.1121")
    near(y2, "2.9435")
    near(y1 - y2, "0.1686")
    near(0.0980 - 0.0245, "0.0735")
    near(qa, "2.294")
    near(q, "2.887")
    near(e, "4.906")
    near(a, "0.794")
    e_new, a_new = solve(5.490, 5.050 * 1.003)[4:]
    near(e_new, "4.926")
    near(a_new, "0.765")
    near(100 * (e_new / e - 1), "0.4")
    near(100 * (1 - a_new / a), "4")
    near(100 * (1.005 ** 1.5 - 1), "0.75")


if __name__ == "__main__":
    for number in range(1, 11):
        globals()[f"problem{number}"]()
        print(f"problem 37.{number}: ok")
    print("PASS")
