"""Recomputes the numbers of the eight Chapter 31 worked solutions.

Closed forms are checked against a second route where one exists. Standard library only. Ends with PASS.
"""

from fractions import Fraction as Q
from math import comb, exp, factorial, log, pi, sqrt

R = 8.314462618  # J/(mol K)


def near(value, printed):
    """Compare with a number as the solution prints it: half a unit of its last digit."""
    digits = len(printed.split(".")[1]) if "." in printed else 0
    assert abs(value - float(printed)) <= 0.5 * 10 ** -digits * (1 + 1e-9), (value, printed)


def problem1():
    c1, c2, t1, t2 = 200, 100, 500, 200

    def ds(q):
        return c1 * log(1 - q / (c1 * t1)) + c2 * log(1 + q / (c2 * t2))

    best = c1 * c2 * (t1 - t2) / (c1 + c2)
    near(best, "20000")
    near((c1 * t1 + c2 * t2) / (c1 + c2), "400")
    near(ds(best), "24.69")
    assert ds(best) > ds(best - 1) and ds(best) > ds(best + 1)
    x = (9 - sqrt(21)) / 10
    near(x, "0.4417")
    q0 = x * c1 * t1
    near(q0, "44174")
    assert abs(ds(q0)) < 1e-9
    near(t1 - q0 / c1, "279.1")
    near(t2 + q0 / c2, "641.7")
    other = (9 + sqrt(21)) / 10
    assert other > 1


def problem2():
    v, v1 = (3, 0, 0), (-1, 0, 0)
    e = (0.5, sqrt(3) / 2, 0)
    g = [a - b for a, b in zip(v, v1)]
    ge = sum(a * b for a, b in zip(g, e))
    assert abs(ge - 2) < 1e-12 and abs(ge / sqrt(sum(a * a for a in g)) - 0.5) < 1e-12
    w = [a - ge * b for a, b in zip(v, e)]
    w1 = [a + ge * b for a, b in zip(v1, e)]
    for got, want in zip(w + w1, (2, -sqrt(3), 0, 0, sqrt(3), 0)):
        assert abs(got - want) < 1e-12
    square = lambda u: sum(a * a for a in u)
    assert abs(square(v) + square(v1) - 10) < 1e-12 and abs(square(w) + square(w1) - 10) < 1e-12
    before = square(v) ** 2 + square(v1) ** 2
    after = square(w) ** 2 + square(w1) ** 2
    assert abs(before - 82) < 1e-9 and abs(after - 58) < 1e-9
    near(exp(0.1 * (before - after)), "11.02")


def problem3():
    n, v = 100, 10
    mean = 2 * n - 6 * v * Q(1, 3) + 6 * v * Q(1, 6)
    assert mean == 2 * n - v == 190
    y = (Q(mean, n) - 1) ** 2
    assert y == Q(81, 100)
    ratio = (y - 1) / Q(6 * v, n)
    assert ratio == Q(-1, 3) + Q(v, 6 * n)
    near(float(ratio), "-0.3167")
    var = Q(8 * v * (n - v), 6 * n - 1) + Q(5 * v, 6)
    # second route: hypergeometric part (ones that stay) plus binomial part (new throws)
    total, ones, kept = 6 * n, 2 * n, 6 * n - 6 * v
    p = Q(ones, total)
    hyper = kept * p * (1 - p) * Q(total - kept, total - 1)
    assert var == hyper + 6 * v * Q(1, 6) * Q(5, 6)
    near(float(var), "20.35")
    near(float(ratio + var / (6 * v * n)), "-0.3133")


def problem4():
    k, start = 1.0, [0.55, 0.25, 0.15, 0.05]
    d0 = start[2] * start[3] - start[0] * start[1]
    near(d0, "-0.1300")
    h = lambda ns: sum(x * log(x) for x in ns)
    near(h(start), "-1.1097")
    n = sum(start)
    shift = d0 * (1 - exp(-k * n * 3)) / n
    closed = [start[0] + shift, start[1] + shift, start[2] - shift, start[3] - shift]
    for value, printed in zip(closed, ("0.4265", "0.1265", "0.2735", "0.1735")):
        near(value, printed)
    near(h(closed), "-1.2835")
    # second route: Runge-Kutta integration

    def rate(ns):
        d = ns[2] * ns[3] - ns[0] * ns[1]
        return [k * d, k * d, -k * d, -k * d]

    ns, dt = list(start), 0.001
    for _ in range(3000):
        a = rate(ns)
        b = rate([x + dt * y / 2 for x, y in zip(ns, a)])
        c = rate([x + dt * y / 2 for x, y in zip(ns, b)])
        e = rate([x + dt * y for x, y in zip(ns, c)])
        ns = [x + dt * (p + 2 * q + 2 * r + s) / 6 for x, p, q, r, s in zip(ns, a, b, c, e)]
    assert max(abs(x - y) for x, y in zip(ns, closed)) < 1e-9
    # steady state formula
    p, q = start[0] - start[1], start[2] - start[3]
    s = n / 2 + (p * p - q * q) / (2 * n)
    assert abs((s + p) / 2 * (s - p) / 2 - (n - s + q) / 2 * (n - s - q) / 2) < 1e-12


def problem5():
    t1, t2, r = 273.15, 373.15, 2
    work = R * (t2 - t1) * log(r)
    near(work, "576.3")
    carnot = R * t2 * log(r)
    near(carnot, "2150.5")
    near(work / carnot, "0.268")
    assert abs(work / carnot - (1 - t1 / t2)) < 1e-12
    drawn = carnot + 1.5 * R * (t2 - t1)
    near(drawn, "3397.7")
    near(work / drawn, "0.170")


def problem6():
    for x in (0.5, 0.01, 1e-6):
        assert any(not 0 < x < 1 / j for j in (int(1 / x) + 1,))
    assert all(0 <= 0 <= 1 / j for j in range(1, 1000))


def urn(n):
    return [Q(comb(n, k), 2 ** n) for k in range(n + 1)]


def mean_steps(n, target):
    """Solve u_j = 1 + sum P(j->l) u_l for j != target by exact elimination."""
    size = n + 1
    rows = []
    for j in range(size):
        row = [Q(0)] * (size + 1)
        row[j] = Q(1)
        if j != target:
            if j > 0:
                row[j - 1] -= Q(j, n)
            if j < n:
                row[j + 1] -= Q(n - j, n)
            row[size] = Q(1)
        rows.append(row)
    for col in range(size):
        pivot = next(i for i in range(col, size) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        rows[col] = [x / rows[col][col] for x in rows[col]]
        for i in range(size):
            if i != col and rows[i][col]:
                rows[i] = [a - rows[i][col] * b for a, b in zip(rows[i], rows[col])]
    return [rows[j][size] for j in range(size)]


def problem7():
    pik = urn(4)
    assert [p * 16 for p in pik] == [1, 4, 6, 4, 1]
    assert [1 / p for p in pik] == [16, 4, Q(8, 3), 4, 16]
    u = mean_steps(4, 2)
    assert (u[0], u[1], u[3]) == (Q(8, 3), Q(5, 3), Q(5, 3))
    assert 1 + (u[1] + u[3]) / 2 == Q(8, 3)
    u = mean_steps(4, 4)
    assert u[:4] == [Q(64, 3), Q(61, 3), Q(56, 3), Q(15)]
    assert 1 + u[3] == 16


def problem8():
    n, k = 10, 8
    pik = urn(n)
    step = lambda j, l: Q(j, n) if l == j - 1 else Q(n - j, n) if l == j + 1 else Q(0)
    after = {l: step(k, l) for l in range(n + 1) if step(k, l)}
    before = {j: pik[j] * step(j, k) / pik[k] for j in range(n + 1) if step(j, k)}
    assert after == before == {7: Q(4, 5), 9: Q(1, 5)}
    assert sum(j * p for j, p in after.items()) == Q(37, 5)
    two = sum(step(k, j) * step(j, l) * l for j in range(n + 1) for l in range(n + 1) if step(k, j))
    past = sum(pik[a] * step(a, b) * step(b, k) / pik[k] * a
               for a in range(n + 1) for b in range(n + 1) if step(b, k) and step(a, b))
    assert two == past == 5 + Q(4, 5) ** 2 * 3
    near(float(two), "6.92")


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4, problem5,
                                      problem6, problem7, problem8), 1):
        problem()
        print(f"Solution 31.{number}: PASS")
    print("Eight Chapter 31 worked solutions: PASS")
