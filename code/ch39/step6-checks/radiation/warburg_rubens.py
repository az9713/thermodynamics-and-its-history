"""Recompute the printed numbers of Warburg (p. 78-85) and Rubens (p. 87-91), Brussels 1912.
lambda in micrometre, c (second radiation constant) in micrometre kelvin."""
from math import exp, pi

# Warburg p. 80: phi = c/(lambda T)
assert abs(14580 / 490 - 29) < 1 and abs(14580 / 1056 - 14) < 0.5
assert abs(14580 / 530 - 27) < 1 and abs(14580 / 1200 - 12) < 0.5
# p. 83-84: c = V h/k with Planck's h and k of 1901
assert abs(3e10 * 6.55e-27 / 1.346e-16 - 1.46) < 0.001  # cm K
assert abs(pi**4 / 15 - 6.4938) < 2e-4
# p. 84: e from sigma and c. sigma = 5.32e-5 erg cm^-2 s^-1 K^-4 (Kurlbaum 1898; NOT printed by
# Warburg, agent's input), R = 8.315e7 erg/K, 9654 emu per gram equivalent (printed)
for c2, printed in ((1.46, 4.69e-10), (1.42, 4.32e-10)):
    e = 5.32e-5 * c2**3 * 9654 / (6.4938 * 2 * pi * 8.315e7)
    assert abs(e / printed - 1) < 0.006, (c2, e)
    print("e", c2, e)

# Rubens p. 90: deflection proportional to B(T) - B(293 K), matched to 132 at 1273 K
T = (85, 773, 1773)
tab = {  # observed, Planck, Wien, Rayleigh-Jeans
    "fluorite": ((-15.5, 64.3, 201.5), (-15.0, 62.5, 202), (-41, 88.9, 155), (-28.3, 64.7, 199.6)),
    "rock salt": ((-20.6, 64.5, 196.8), (-21.9, 63.8, 200), (-107.5, 96, 147.5), (-28.3, 64.7, 199.6)),
}


def col(B):
    return [132 * (B(t) - B(293)) / (B(1273) - B(293)) for t in T]


print("RJ", col(lambda t: t))
for lam in (24.0, 31.6, 51.2):
    for c2 in (14500, 14600):
        P = col(lambda t: 1 / (exp(c2 / lam / t) - 1))
        W = col(lambda t: exp(-c2 / lam / t))
        print(lam, c2, "Planck", [round(x, 1) for x in P], "Wien", [round(x, 1) for x in W])
# the ratios Rubens states at liquid air
assert abs(abs(-28.3 + 20.6) / abs(-21.9 + 20.6) - 6) < 0.2
assert abs(abs(-28.3 + 15.5) / abs(-15.0 + 15.5) - 26) < 0.5
# lambda T values
assert abs(18 * 1760 - 32000) < 400 and abs(14600 / 32000 - 0.45) < 0.01
assert abs(51.2 * 1740 - 90000) < 1000 and abs(14500 / 90000 - 0.16) < 0.005
# agreement with the print: rock salt fits 51.2 um; fluorite (24.0 and 31.6 um mixed) has no
# printed effective wavelength; 28 um (agent's fit) reproduces the Planck column
P = col(lambda t: 1 / (exp(14500 / 51.2 / t) - 1))
assert all(abs(a - b) < 1.0 for a, b in zip(P, tab["rock salt"][1])), P
P = col(lambda t: 1 / (exp(14500 / 28.0 / t) - 1))
assert all(abs(a - b) < 0.8 for a, b in zip(P, tab["fluorite"][1])), P
print("PASS")
