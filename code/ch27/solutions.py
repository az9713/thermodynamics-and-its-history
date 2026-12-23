"""Recompute the numbers of the eight Chapter 27 solutions. Writes nothing."""

from math import atan, degrees, exp, isclose, log


def near(value, wanted, tol=1e-9):
    assert abs(value - wanted) <= tol, (value, wanted)


def d(f, x, h=1e-6):
    return (f(x + h) - f(x - h)) / (2 * h)


def problem1():
    def jacobian(V, p, x, y):
        return (d(lambda a: V(a, y), x) * d(lambda b: p(x, b), y)
                - d(lambda b: V(x, b), y) * d(lambda a: p(a, y), x))

    for x, y in ((0.3, 2.0), (1.1, 5.0)):
        near(jacobian(lambda a, b: exp(a), lambda a, b: b * exp(-a), x, y), 1, 1e-6)
        V, p = exp(y), exp(x)
        near(jacobian(lambda a, b: exp(b), lambda a, b: exp(a), x, y) / (-p * V), 1, 1e-6)


def q(v):
    return (v - 1) ** 2 * (v - 3) ** 2


def u(s, v):
    return 20 * s - 10 * v + 7 + (s - 2 - v / 2) ** 2 + q(v)


def problem2():
    f = 0.75 * u(11 / 4, 1) + 0.25 * u(15 / 4, 3)
    near(f, 833 / 16)
    near(u(3, 1.5) - f, 9 / 16)
    near(0.75 * 1 + 0.25 * 3, 1.5)
    near(0.75 * 11 / 4 + 0.25 * 15 / 4, 3)
    for s, v in ((11 / 4, 1), (15 / 4, 3)):
        near(d(lambda a: u(a, v), s), 41 / 2, 1e-6)
        near(-d(lambda b: u(s, b), v), 41 / 4, 1e-6)
    # second route: no two-state mixture on a grid has less energy
    for i in range(0, 101):
        v1 = 0.5 + i * 0.01
        for j in range(1, 101):
            v2 = 1.5 + j * 0.02
            w = (v2 - 1.5) / (v2 - v1)
            for y1 in (-0.5, 0.0, 0.25, 0.5):
                if w > 1 - 1e-9:
                    continue  # v1 = 1.5: the single state, compared above
                y2 = (0.25 - w * y1) / (1 - w)
                e = w * u(y1 + 2 + v1 / 2, v1) + (1 - w) * u(y2 + 2 + v2 / 2, v2)
                assert e >= f - 1e-9


def problem3():
    alpha_p, alpha_t = degrees(atan(0.1 * 10)), degrees(atan(0.1 * 20))
    near(alpha_p, 45)
    near(alpha_p - 30, 15)
    near(alpha_t, 63.43, 0.005)
    near(alpha_t - 30, 33.43, 0.005)


def problem4():
    def total(a):
        return 2 * log(a) + 3 * log(500 - a)

    best = max(range(1, 500), key=total)
    assert best == 200
    near(best / 2, 100)
    near((500 - best) / 3, 100)
    h = 0.01
    near((total(200 + h) - 2 * total(200) + total(200 - h)) / h ** 2, -1 / 12000, 1e-8)
    near(-(1 / 100 ** 2) * (1 / 2 + 1 / 3), -1 / 12000)


def problem5():
    a, b = 1.7, 0.6
    mu1 = lambda z: a * log(1 - z) + b * z * z
    mu2 = lambda z: a * log(z) + b * (1 - z) ** 2
    for z in (0.1, 0.4, 0.8):
        near((1 - z) * d(mu1, z) + z * d(mu2, z), 0, 1e-6)


def rank(rows):
    rows, r = [list(map(float, row)) for row in rows], 0
    for col in range(len(rows[0])):
        pivot = next((i for i in range(r, len(rows)) if abs(rows[i][col]) > 1e-9), None)
        if pivot is None:
            continue
        rows[r], rows[pivot] = rows[pivot], rows[r]
        for i in range(r + 1, len(rows)):
            k = rows[i][col] / rows[r][col]
            rows[i] = [x - k * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def problem6():
    species, reactions, phases = 3, 1, 2
    assert species - reactions + 2 - phases == 2
    # second route: linearized equations in (T, p, x1, x2, x3); x1 NH4Cl, x2 NH3, x3 HCl
    sum_of_fractions = [0, 0, 1, 1, 1]
    sublimation = [0.3, -0.7, 1.3, 0, 0]   # solid and vapor NH4Cl: generic coefficients
    reaction = [0.9, 0.2, -1.1, 0.8, 0.6]  # generic coefficients
    base = [sum_of_fractions, sublimation, reaction]
    assert 5 - rank(base) == 2
    assert 5 - rank(base + [[0, 0, 0, 1, -1]]) == 1


def problem7():
    R, T = 8.314462618, 300
    dS = R * (1 * log(4) + 3 * log(4 / 3))
    near(dS, 18.702, 0.0005)
    near(T * dS, 5611, 0.5)
    # second route: the two isothermal expansions, V to 4V and 3V to 4V
    near(1 * R * log(4 / 1) + 3 * R * log(4 / 3), dS)


def problem8():
    T, E, slope, charge = 298, 1.000, -0.0005, 96485
    work = E * charge
    heat = T * slope * charge
    near(work / 1000, 96.485, 1e-9)
    near(heat / work, -0.149, 1e-12)
    near(heat / 1000, -14.38, 0.005)
    near((heat - work) / 1000, -110.86, 0.005)
    near((heat - work) / -work, 1.149, 1e-12)
    # second route: Gibbs-Helmholtz, H = G - T dG/dT with G(T) = -E(T) * charge
    G = lambda t: -(E + slope * (t - T)) * charge
    assert isclose(G(T) - T * d(G, T, 1e-3), heat - work, rel_tol=1e-9)


if __name__ == "__main__":
    for number, problem in enumerate((problem1, problem2, problem3, problem4,
                                      problem5, problem6, problem7, problem8), 1):
        problem()
        print(f"Solution 27.{number}: PASS")
    print("Eight Chapter 27 worked solutions: PASS")
