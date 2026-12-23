"""Recompute the numbers of the eight Chapter 26 solutions. Writes nothing."""

from math import cos, exp, isclose, log, pi, sin, sqrt


def near(value, wanted, tol):
    assert abs(value - wanted) <= tol, (value, wanted)


def problem1():
    mean = 1.2 * 467.6
    near(mean, 561.1, 0.05)
    near((mean - 97.6) / (927.4 - 97.6), 0.559, 5e-4)
    near(30.98 - 0.42, 30.56, 1e-9)


def problem2():
    """Finite-time identity (26.64) for the pair in the box, step by step along the exact motion."""
    m, c, length, steps, h = 1.0, 3.0, 2.0, 400_000, 1e-3
    x, v = [0.4, 1.1], [0.9, -0.35]
    omega = sqrt(2 * c / m)
    start = sum(m * a * b for a, b in zip(x, v))
    kinetic = spring = impulse = 0.0
    for _ in range(steps):
        kinetic += h * sum(m * b * b for b in v) / 2
        spring += h * c * (x[1] - x[0]) ** 2 / 2
        mid, vm = (x[0] + x[1]) / 2 + h * (v[0] + v[1]) / 2, (v[0] + v[1]) / 2
        r, w = x[1] - x[0], v[1] - v[0]
        r, w = r * cos(omega * h) + w / omega * sin(omega * h), w * cos(omega * h) - r * omega * sin(omega * h)
        x, v = [mid - r / 2, mid + r / 2], [vm - w / 2, vm + w / 2]
        for i in (0, 1):
            if x[i] > length and v[i] > 0:
                impulse += 2 * m * v[i]
                v[i] = -v[i]
            elif x[i] < 0 and v[i] < 0:
                v[i] = -v[i]
    tau = steps * h
    end = sum(m * a * b for a, b in zip(x, v))
    K, U, F = kinetic / tau, spring / tau, impulse / tau
    near(K, U + F * length / 2 + (end - start) / (2 * tau), 0.01 * K)
    assert F * length / 2 > 0.1 * K                      # the wall term is not small


def problem3():
    g = lambda x: x**4 / 4 - x**2 / 2
    near(1 - 3 * 0.7**2, -0.47, 1e-12)
    near(0.85 * 1 + 0.15 * -1, 0.7, 1e-12)
    near(g(0.7), -0.184975, 1e-12)
    near(g(0.7) - (0.85 * g(1) + 0.15 * g(-1)), 0.065025, 1e-12)


def problem4():
    n = 20_000
    shell = sum((1 + 0.5 * (i + 0.5) / n) ** 2 * 0.5 / n for i in range(n))     # integral of r^2, d = 1
    ratio = 2 * pi * shell / (2 * pi / 3)
    near(ratio, 2.375, 1e-6)
    inverse = log(1 + 1 / 2.375)
    near(inverse, 0.351, 5e-4)
    near(1 / inverse, 2.85, 5e-3)
    near(1 - 2.375 * inverse, 0.17, 5e-3)


def problem5():
    pressure = lambda v, t: 8 * t / (3 * v - 1) - 3 / v**2
    turning = lambda v: (3 * v - 1) ** 2 / (4 * v**3)
    near(turning(2 / 3), 27 / 32, 1e-12)
    near(pressure(2 / 3, 27 / 32), 0, 1e-12)
    root = sqrt(81 - 96 * 0.8)
    for sign, wanted, bound in ((-1, 0.5430, 0.618), (1, 0.8632, 0.982)):
        v = (9 + sign * root) / (16 * 0.8)
        near(v, wanted, 5e-5)
        near(pressure(v, 0.8), 0, 1e-12)
        near(turning(v), bound, 5e-4)


def problem6():
    x, bound = 3 / 7.05, 17000 / 220.3
    near(x, 0.4255, 5e-5)
    near(bound, 77.17, 5e-3)
    near(x / bound, 0.00551, 5e-6)
    near(x / 0.00691, 61.6, 0.05)
    near(x / 0.00495, 86.0, 0.05)
    assert 0.00495 < x / bound < 0.00691


def problem7():
    t = 0.9
    pressure = lambda v: 8 * t / (3 * v - 1) - 3 / v**2
    integral = lambda v: 8 * t / 3 * log(3 * v - 1) + 3 / v
    liquid, vapor = 0.60340190, 2.34884238
    near(pressure(liquid), 0.64699835, 1e-6)
    near(pressure(vapor), 0.64699835, 1e-7)
    near(integral(vapor) - integral(liquid), 0.64699835 * (vapor - liquid), 1e-6)
    share = (1.5 - liquid) / (vapor - liquid)
    near(share, 0.5137, 5e-5)
    near((1 - share) * liquid, 0.2934, 5e-5)
    near(3 * vapor - 1, 6.04653, 5e-6)
    near(3 * liquid - 1, 0.81021, 5e-6)
    y = log((3 * vapor - 1) / (3 * liquid - 1)) / 2
    near(y, 1.0050, 5e-5)
    near(16 / 3 * t * y, 4.824, 5e-4)
    near(3 * (1 / liquid - 1 / vapor) + 0.64699835 * (vapor - liquid), 4.824, 5e-4)


def problem8():
    value = lambda x, tau: tau / (x - 1) * exp(-1 / (tau * x))
    h = 1e-3
    slope = (value(2 + h, 0.25) - value(2 - h, 0.25)) / (2 * h)
    bend = (value(2 + h, 0.25) - 2 * value(2, 0.25) + value(2 - h, 0.25)) / h**2
    near(slope, 0, 1e-6)
    near(bend, 0, 1e-6)
    assert isclose(value(2, 0.25), exp(-2) / 4)
    near(2 * exp(-2), 0.2707, 5e-5)


if __name__ == "__main__":
    for number, check in enumerate((problem1, problem2, problem3, problem4,
                                    problem5, problem6, problem7, problem8), 1):
        check()
        print(f"PASS solution 26.{number}")
