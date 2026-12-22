"""Numbers of section 39.4 (the constant of radiation). Writes no file."""
from math import pi, exp, log

F, R = 9654, 8.31e7  # emu per g-equivalent (printed); R of section 34.8
I = pi**4 / 15
assert abs(I - 6.49394) < 1e-5 and abs(I / 6.4938 - 1) < 3e-5


def e(sigma, c2):  # c2 in cm K, result in 1e-10 esu; (39.181)
    return sigma * c2**3 * F / (6.4938 * 2 * pi * R) * 1e10


# k from (39.182) and e = F V k / R reproduce (39.181) for any V
for V in (3e10, 2.998e10):
    k = 5.3e-5 * 1.46**3 / (I * 2 * pi * V)
    assert abs(F * V * k / R * 1e10 / e(5.3e-5, 1.46) - 1) < 3e-5
# the total emission integral, by sum
assert abs(6 * sum(n**-4 for n in range(1, 4000)) - I) < 1e-8


def S(p):
    return p / (1 - exp(-p))


assert [f"{S(p):.2f}" for p in (0.16, 1, 8, 29)] == ["1.08", "1.58", "8.00", "29.00"]
for p in (0.16, 8, 29):  # (39.184) against a finite difference in T and c2
    lnE = lambda lt, lc: -log(exp(p * exp(lc - lt)) - 1)
    d = 1e-6
    assert abs((lnE(d, 0) - lnE(-d, 0)) / (2 * d) / S(p) - 1) < 1e-5
    assert abs((lnE(0, d) - lnE(0, -d)) / (2 * d) / -S(p) - 1) < 1e-5
assert f"{0.001 * S(29) * 100:.1f}" == "2.9" and f"{0.001 * S(0.16) * 100:.1f}" == "0.1"
assert abs(-log(1 - exp(-12)) - 6e-6) < 5e-7  # neglected term at phi = 12
assert abs(14580 / 490 - 29.8) < 0.1 and abs(14580 / 1200 - 12.15) < 0.01
assert abs(1056 / 1600 - 0.66) < 1e-9 and abs(0.65 * 1600 - 1040) < 1e-9
assert f"{800 / 14500 * 100:.1f}" == "5.5"
assert f"{1273 / (1600 - 1273):.1f}" == "3.9"
assert abs(-log((1600 * 1.001 - 1273) / (1600 * 1.001) / (327 / 1600)) / 0.001 + 1273 / 327) < 0.02
assert (700 + 273, 1400 + 273, 1000 + 273, 1500 + 273) == (973, 1673, 1273, 1773)

# e
s_planck = 7.31e5 / (373**4 - 273**4)
assert f"{s_planck:.3e}" == "5.296e-05"
assert f"{(5.32e-5 / s_planck - 1) * 100:.2f}" == "0.45"
table = [f"{e(s, c):.3f}" for s in (s_planck, 5.32e-5) for c in (1.46, 1.42)]
assert table == ["4.693", "4.318", "4.714", "4.337"], table
assert (f"{e(s_planck, 1.46):.2f}", f"{e(s_planck, 1.42):.2f}") == ("4.69", "4.32")
assert f"{(14200 / 14600) ** 3:.3f}" == "0.920"
# Planck's unrounded c2 gives 4,69 itself
assert f"{e(s_planck, 3e10 * 4.8658e-11):.2f}" == "4.69"
assert f"{(100 / 97 - 1) * 100:.1f}" == "3.1" and f"{(1 - (14200 / 14600) ** 3) * 100:.1f}" == "8.0"
solve = [round(14600 * (v / e(s_planck, 1.46)) ** (1 / 3), -1) for v in (4.23, 4.65, 4.79, 4.89)]
assert solve == [14100, 14560, 14700, 14800], solve
assert f"{4.89 - 4.23:.2f}" == "0.66" and f"{4.69 - 4.32:.2f}" == "0.37"

# Rubens p. 90 against Tables I and II of section 34.4 (85, 293, 773, 1273, 1773 K)
p90 = {
    "f": ((-15.5, 0, 64.3, 132, 201.5), (-15.0, 0, 62.5, 132, 202), (-41, 0, 88.9, 132, 155),
          (-28.3, 0, 64.7, 132, 199.6)),
    "r": ((-20.6, 0, 64.5, 132, 196.8), (-21.9, 0, 63.8, 132, 200), (-107.5, 0, 96, 132, 147.5),
          (-28.3, 0, 64.7, 132, 199.6)),
}
ch34 = {  # observed, Wien, Planck as in section 34.4
    "f": ((-15.5, 0, 64.3, 132, 201.5), (-41.0, 0, 88.9, 132, 155), (-15.0, 0, 62.5, 132, 202)),
    "r": ((-20.6, 0, 64.5, 132, 196.8), (-107.5, 0, 96, 132, 147.5), (-21.9, 0, 63.8, 132, 200)),
}
for x in "fr":
    obs, pl, wi, rj = p90[x]
    assert (obs, wi, pl) == ch34[x]
line = [f"{132 * (t - 293) / 980:.1f}" for t in (85, 773, 1773)]
assert line == ["-28.0", "64.7", "199.3"], line
dist = [(f"{abs(p90[x][1][i] - p90[x][0][i]):.1f}", f"{abs(p90[x][3][i] - p90[x][0][i]):.1f}")
        for x in "fr" for i in (0, 2, 4)]
assert dist == [("0.5", "12.8"), ("1.8", "0.4"), ("0.5", "1.9"),
                ("1.3", "7.7"), ("0.7", "0.2"), ("3.2", "2.8")], dist
assert sum(float(b) < float(a) for a, b in dist) == 3
assert round(12.8 / 0.5) == 26 and round(7.7 / 1.3) == 6
# half a unit of the last digit in observed, Planck and Rayleigh-Jeans
assert (int((12.8 - 0.1) / 0.6), round((12.8 + 0.1) / 0.4)) == (21, 32)
assert f"{(20 / 1600) ** 5:.0e}" == "3e-10"
# (39.189): first display of 39.2 minus h nu/2
for x in (0.5, 2, 20):
    U = 0.5 * (exp(x) + 1) / (exp(x) - 1)
    assert abs((U - 0.5) * (exp(x) - 1) - 1) < 1e-6

# exercise
assert f"{(146 / 142) ** 3:.3f}" == "1.087" and f"{3 * 400 / 14200 * 100:.1f}" == "8.5"
assert round(14600 * (4.89 / 4.69) ** (1 / 3)) == 14805
assert round(14600 * (4.89 / e(5.32e-5, 1.46)) ** (1 / 3), -1) == 14780
print("PASS")
