"""Independent numerical checks for Chapter 29 S6b R6 and R8. Standard library only."""
from datetime import date
from math import exp, fsum, isclose, log, log1p
from statistics import mean


def check(actual, expected, atol=1e-10):
    if not isclose(actual, expected, abs_tol=atol, rel_tol=1e-12):
        raise AssertionError((actual, expected, atol))


def calibration():
    # A p. 256 and S1 p. 13 versus Z p. 491. Units kgf, m, kg-molecule.
    for density, reference in [(0.08958, 845.050610623283), (0.08956, 845.2393222379824)]:
        volume = 2 / density
        r = 10333 * volume / 273
        check(r, reference)
        check(round(r), 845)
        print(f"H2 density {density}, volume {volume:.7f}, R {r:.8f}")
    check(845.05 * 9.80665 / 1000, 8.2871095825)
    check(845.05 / 423.55, 1.9951599575020658)
    check(846.05 / 423.55, 1.9975209538425214)
    check(845.05 / 423, 1.9977541371158392)
    check((date(1887, 12, 27) - date(1887, 10, 21)).days, 67)
    for delta in [1e-4, 0.1, 1.0]:
        pressure_drop = delta / (1 + delta)
        check(log1p(delta), -log1p(-pressure_drop))
    check(log1p(1), log(2))
    print("Heat equivalents, modern unit conversion, pressure and volume fractions OK")


def two_cylinders():
    # A pp. 269-70, S2 pp. 44-46, Z pp. 489-90.
    # Vary solubility independently of gas and solution pressure coefficients.
    for v, sol_v, scale in [(1, 25, 1.1), (2.25, 0.2, 4.5), (75, 11, 2.0)]:
        v2, sol_v2 = v * scale, sol_v * scale
        bg = 2.5
        for bs in (bg, 1.9 * bg):
            p1, p2 = bg / v, bg / v2
            pi1, pi2 = bs / sol_v, bs / sol_v2
            check((1 / sol_v) / p1, (1 / sol_v2) / p2)
            total = fsum([-pi1 * sol_v, p1 * v, bg * log(v2 / v),
                          -p2 * v2, pi2 * sol_v2, bs * log(sol_v / sol_v2)])
            check(total, (bg - bs) * log(scale))
            if bs == bg:
                check(total, 0)
                check(pi1 / p1, v / sol_v)
            elif abs(total) < 1e-3:
                raise AssertionError("false cancellation")
    print("Two-cylinder work, three Henry ratios, ideal and perturbed coefficients OK")


def solvent_limit():
    # Synthetic dimensionless example: RT = V1* = 1. Gibbs-Duhem and
    # ln(a2) = ln(x) + b*x give ln(a1) = ln(1-x) + b*(x+ln(1-x)).
    # A simple compressible liquid has Vbar1 = exp(-k*p),
    # Vbar2 = 2*exp(-k*p) and hence Vmix = (1+x)*exp(-k*p).
    b, k = 0.4, 0.03
    errors = []
    for x in (0.01, 0.001, 0.0001, 0.00001):
        loga = log1p(-x) + b * (x + log1p(-x))
        pressure = -log1p(k * loga) / k
        check(loga + (1 - exp(-k * pressure)) / k, 0)
        c = x / ((1 + x) * exp(-k * pressure))
        errors.append(pressure / c - 1)
    for e1, e2 in zip(errors, errors[1:]):
        check(e1 / e2, 10, 0.15)
    check(errors[-1] / 1e-5, 1 + (1 + b - k) / 2, 2e-5)
    print("Synthetic pressure integral, relative errors", [f"{e:.7g}" for e in errors])


def empirical_factor():
    # Direct pressure, freezing and vapour checks. No uncertainties inferred.
    check(0.664 * 760, 504.64)
    check(342 * 101 / 1000, 34.542)
    check(13.6 * 34.54 / 845, 0.556, 0.0005)
    check(0.556 * 505 / 279.8, 1.0035025017869907)
    check(0.556 * 50.5 / 279.8, 0.10035025017869907)
    check(5.6 * 58.5 * 0.00604, 1.98, 0.005)
    check(5.6 * 159.5 * 0.00114, 1.018248)
    check(5.6 * 136 * 0.00114, 0.868224)
    check(100 * (1 - 0.00604 / -log1p(-0.00604)), 0.30, 0.005)
    check(2 * 10333 / (0.08956 * 273 * 101 * 423.55), 0.019758484619931772)
    check(0.01976 * 273**2 / 79, 18.64168405063291)
    check(0.02 * 273**2 / 79, 18.868101265822784)
    check(mean([116.6, 118.4, 119.2, 117.5, 118.1]), 117.96)
    check(0.01976 * 280.92**2 / 117.9, 13.226302602748092)
    check(mean([13.05, 12.88, 12.89]), 12.94)
    print("Manometer decimal, sulphate assignment, vapour and freezing numbers OK")


def exponents():
    # Z pp. 505-08. The comparison column in the report records printed values.
    for n, d, result in [(2.26, 2.11, 1.0711), (2.18, 1.91, 1.1414),
                         (1, 2.56, 0.390625), (1, 2.66, 0.37594), (1, 2.64, 0.37879),
                         (1.91, 1.82, 1.0495), (1.94, 1.82, 1.0659), (1.88, 1.82, 1.0330),
                         (3.88, 1.91, 2.0314), (2.06, 1.91, 1.0785), (3.64, 1.91, 1.9058),
                         (0.98, 2, 0.49), (2 * 2.06, 3 * 0.98, 1.40136)]:
        check(n / d, result, 0.00005)
    cases = [(3.96 / 3.57, 1, [0.0411, 0.038, 0.0345, 0.0317],
              [0.04306, 0.04281, 0.04178, 0.04130]),
             (2.06 / 2.02, 2, [0.0238, 0.0237, 0.0240, 0.0241],
              [0.02473, 0.02497, 0.02565, 0.02612])]
    for r, first, conversions, expected in cases:
        r = round(r, 2)
        for j, x in enumerate(conversions):
            v = first * 2**j
            q = x * v ** (r - 1) / (1 - x)**r
            check(q, expected[j], 0.000005)
            check(log(q), log(x / v) - r * log((1 - x) / v))
    check(2.03 * 1.58 * 0.32, 1.026368)
    print("Equilibrium exponents, zinc sulphide fits and Jellett product OK")


def report_constants():
    # Remaining numbers quoted in the report text.
    check(2 / 0.08958, 22.326412, 5e-7)
    check(2 / 0.08956, 22.331398, 5e-7)
    check(100 * (2 - 845.05 / 423) / 2, 0.112, 0.0005)
    check(50.5 / 760, 1 / 15, 0.0005)
    check(10333 / 760, 13.6, 0.005)
    check(101 / 18, 5.6, 0.05)
    check(1 * 18 / 100, 0.18)              # 100 K = i M1 with i = 1, M1 = 18
    check(5.6 * 58.5 * 0.00604, 1.979, 0.0005)
    check(round(0.556 * 505 / 279.8, 3), 1.004)
    check(round(0.556 * 50.5 / 279.8, 4), 0.1004)
    check(2 * 1.98 / (1.04 + 2.53), 1.11, 0.005)
    check(2.06 / (1.04 + 0.98), 1.02, 0.005)
    check(0.01976 * 280.92**2 / 117.9, 13.2, 0.05)
    # Z p. 505-508: calculated coefficients as printed.
    for i, printed, places in [(2.56, 0.39, 2), (2.66, 0.376, 3), (2.64, 0.379, 3)]:
        check(round(1 / i, places), printed)
    # A p. 272 and S1 p. 23: printed table of i from Pfeffer's pressures.
    for t_c, p, printed in [(6.8, 505, 1.00), (13.7, 525, 1.02), (14.2, 510, 0.99),
                            (15.5, 520, 1.00), (22, 548, 1.03), (32, 544, 0.99),
                            (36, 567, 1.02)]:
        value = 0.556 * p / (273 + t_c)
        print(f"sucrose t={t_c} p={p}: i={value:.4f}, printed {printed if t_c != 13.7 else 1.01}")
        check(round(value, 2), printed)  # 13.7: 1.0181, although 1,01 is printed
    check(273 + 7.92, 280.92)
    check(273 + 13.7, 286.7)
    check(round(0.02 * 273**2 / 79, 1), 18.9)
    check(round(2.06 / 1.91, 2), 1.08)
    # Printed source values quoted, not calculated: 0.37866 0.38045 0.438 1.60 1.89 18.5 18.7 100.6.
    print("Report constants OK")


if __name__ == "__main__":
    calibration()
    two_cylinders()
    solvent_limit()
    empirical_factor()
    exponents()
    report_constants()
    print("PASS")
