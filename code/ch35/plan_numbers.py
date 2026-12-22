"""Numbers printed in CH35-PLAN.md, chapter 35. Run: python -X utf8 plan_numbers.py"""
from math import comb, exp, lgamma, log, pi, sqrt


def near(value, expected, tolerance):
    assert abs(value - expected) <= tolerance, (value, expected)
    return value


# 35.9: the paper of 1904, its printed inputs, then Meyer's number as Meyer's page has it
R, N, c = 8.31e7, 6.4e23, 7.06e-15
kappa = near(R / (2 * N), 6.492e-17, 1e-20)
edge = near(2 * (kappa / c) ** (1 / 3), 0.4190, 1e-4)
near(edge / 0.293, 1.430, 1e-3)
near(2 * kappa / 1.380649e-16, 0.940, 1e-3)
meyer = near(6.4e23 * 2.016, 1.290e24, 1e21)
near(R / (2 * meyer), 3.220e-17, 1e-20)
near(2 * (R / (2 * meyer) / c) ** (1 / 3), 0.332, 1e-3)
near((4 * 1.380649e-16 / 7.565733e-15) ** (1 / 3), 0.418, 1e-3)  # modern k and radiation constant

# 35.3: relative fluctuation, kinetic energy of one mole of point atoms
near(sqrt(2 / (3 * 6.02214076e23)), 1.052e-12, 1e-15)
near(sqrt(2 / 3), 0.816, 1e-3)

# 35.4: density of one square against a bath of m squares, total energy = (m + 1) * Theta / 2, at eps = 3 * Theta
def ratio(m, x=3.0):
    """p_shell / p_canonical for one kinetic square of energy x*Theta."""
    total = (m + 1) / 2
    shell = lgamma((m + 1) / 2) - lgamma(0.5) - lgamma(m / 2) - 0.5 * log(total) + (m / 2 - 1) * log(1 - x / total)
    return exp(shell - (-0.5 * log(pi) - x))


ratios = [ratio(m) for m in (10, 100, 1000, 10000)]
print("shell/canonical at 3 Theta:", [round(r, 4) for r in ratios])
assert all(abs(1 - b) < abs(1 - a) for a, b in zip(ratios, ratios[1:])) and abs(1 - ratios[-1]) < 1e-3

# 35.5: a sector of 90 degrees mixed over the circle; index of probability falls by log 4
near(log(4), 1.3863, 1e-4)

# 35.6: joining two equal halves of a gas, nu molecules each
for nu, gap in ((10, 1.736), (1000, 4.026)):
    specific = 2 * nu * log(2)
    generic = specific - (lgamma(2 * nu + 1) - 2 * lgamma(nu + 1))
    near(generic, gap, 1e-3)
    near(generic, 0.5 * log(pi * nu), 0.02)
assert comb(20, 10) == 184756
near(20 * log(2), 13.863, 1e-3)

# 35.7 to 35.9: years between the papers of 1902 and 1903 and the note signed in October 1910
near(1910 + 9 / 12 - (1902 + 5 / 12), 8.33, 0.01)
near(1910 + 9 / 12 - 1903, 7.75, 0.01)
print("PASS")
