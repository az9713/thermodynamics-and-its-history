"""Compute every number of section 25.1 (the helix of de Chancourtois, 1862).

Lengths are counted in sixteenths of a turn; with a helix at 45 degrees the
height has the same unit.  Writes no file.
"""
from datetime import date
from fractions import Fraction as F
from itertools import product
from math import isclose, pi, tan

# 1. The two halving rules (CR 54, pp. 757-758).  Scale H = 1; scale O = 100
# is 12.5 times it (premise: equivalents H : O = 1 : 8).
assert F(100, 8) == F(25, 2)
halved = ("H", "N", "F", "Cl", "Br", "I", "P", "As", "K", "Na", "Ag")
assert len(set(halved)) == 11 and not {"Li", "Rb"} & set(halved)
for e in (F(1), F(8), F(35), F(355, 10)):
    oxygen_turns_listed = F(25, 2) * e / 2 / 100
    oxygen_turns_other = F(25, 2) * e / 100
    assert oxygen_turns_listed == e / 16 and oxygen_turns_other == 2 * e / 16
assert 2 * F("85.4") == F("170.8") and 2 * 7 == 14  # Rb, Li under the doubling rule

# 2. The number from a specific heat (p. 759), rebuilt from lead and diamond.
pb_weight, c_pb, c_diamond = 207, 0.0314, 0.1469
constant = pb_weight * c_pb
number = constant / c_diamond
low = pb_weight * (c_pb - 0.00005) / (c_diamond + 0.00005)
high = pb_weight * (c_pb + 0.00005) / (c_diamond - 0.00005)
assert round(constant, 4) == 6.4998 and round(number, 2) == 44.25
assert round(low, 2) == 44.16 and round(high, 2) == 44.33 and round(low) == round(high) == 44
assert 44 - 12 == 2 * 16 and 44 - 43 == 1 and 23 % 16 == 7
print(f"K = {constant:.4f}; diamond number {number:.2f} in [{low:.2f}, {high:.2f}]")

# 3. Geometry.
assert 360 / 16 == 22.5 and isclose(tan(pi / 4), 1.0)
assert [F(s, 16) for s in (16, 32, 24)] == [1, 2, F(3, 2)]


def distance(a, b):
    """Least distance round the circle, in sixteenths."""
    d = (F(a) - F(b)) % 16
    return min(d, 16 - d)


def signed(a, g):
    d = (F(a) - g) % 16
    return d - 16 if d > 8 else d


for a, b in product(range(40), repeat=2):
    assert distance(a, b) == min(abs(a - b - 16 * n) for n in range(-4, 5))

# 4. The bodies of p. 758 with the weights of the German abstract of 1869
# (Z. f. Chemie 12, p. 405): stand-ins, not the numbers of 1862.
table = {
    16: {"O": "16", "S": "32", "Se": "79.4", "Te": "128", "Bi": "210"},
    8: {"Mg": "24", "Ca": "40", "Fe": "56", "Sr": "87.6", "U": "116", "Ba": "137"},
    7: {"Li": "7", "Na": "23", "K": "39", "Mn": "55", "Rb": "85.4"},
}
offsets = {}
for generator, rows in table.items():
    for name, value in rows.items():
        offsets[name] = signed(F(value), generator)
        print(f"  gen {generator:2d} {name:2s} {value:>5s} offset {float(offsets[name]):+.1f}")
exact = [n for n, d in offsets.items() if d == 0]
assert len(offsets) == 16 and len(exact) == 10
outside = {"Li", "Rb", "Bi", "U"}  # not cases of the printed halving rule
covered = [n for n in offsets if n not in outside]
assert len(covered) == 12 and sum(offsets[n] == 0 for n in covered) == 9
assert max(abs(offsets[n]) for n in covered) == 1
assert [float(offsets[n]) for n in ("Se", "Bi", "Sr", "U", "Ba", "Rb")] == [-0.6, 2.0, -0.4, -4.0, 1.0, -1.6]
assert signed(120, 8) == 0
# Beside the oxygen generator (p. 758): one group at +1, the other at -1.
beside = {n: float(signed(F(v), 16)) for n, v in
          (("H", "1"), ("Zn", "65.2"), ("Br", "80"), ("I", "127"), ("Cu", "63.4"), ("Pb", "207"))}
assert beside == {"H": 1.0, "Zn": 1.2, "Br": 0.0, "I": -1.0, "Cu": -0.6, "Pb": -1.0}
# Pairs of p. 969 and the rubidium move.
for odd, even in ((23, 24), (39, 40), (55, 56), (87, 88)):
    assert odd % 16 == 7 and even % 16 == 8 and odd % 2 == 1 and even == odd + 1
assert 85 % 16 == 5 and 87 % 16 == 7 and F(87 - 85, 16) == F(1, 8)
assert (39 - 23, 55 - 39, 40 - 24, 56 - 40) == (16, 16, 16, 16)

# 5. Helices of integer slope (rise per sixteenth of a turn).


def on_both(kappa, n0, n):
    """Is the integer character n a crossing of the slope-kappa helix through n0?"""
    if kappa == 0:
        return n == n0
    # column x of the sloping line at height n; the principal helix needs x = n mod 16
    x = n0 + F(n - n0, kappa)
    return (F(n) - x) % 16 == 0


for kappa in range(-20, 21):
    for k in range(-400, 401):
        direct = on_both(kappa, 32, 32 + k)
        if kappa == 0:
            rule = k == 0
        else:
            rule = k % kappa == 0 and (kappa - 1) * (k // kappa) % 16 == 0
        assert direct == rule, (kappa, k)


def step(kappa):
    return next(k for k in range(1, 400) if on_both(kappa, 0, k))


assert (step(-15), step(17), step(-3), step(3)) == (15, 17, 12, 24)
assert 39 - 24 == 15 and 40 - 23 == 17 and 56 - 32 == 2 * 12 and 128 - 32 == 8 * 12
assert on_both(-15, 24, 39) and on_both(17, 23, 40)
for kappa in (-3, 3):
    assert all(on_both(kappa, 32, n) for n in (56, 128, 200))
assert [n for n in (44, 68, 80) if on_both(-3, 32, n)] == [44, 68, 80]
assert [32 + 12 * m for m in (13, 14)] == [188, 200]
# Two characters k apart lie on the helices of slope k/(k - 16 j).
slope = lambda k, j: F(k, k - 16 * j)
assert (slope(15, 1), slope(17, 1), slope(24, 2), slope(24, 1), slope(15, 0)) == (-15, 17, -3, 3, 1)
for k in range(1, 200):
    for j in range(-6, 7):
        if k != 16 * j:
            s = slope(k, j)
            column = F(k) / s  # run needed to rise k
            assert (column - k) % 16 == 0
# The other reading of "coefficient" (run per rise, slope -1/15) catches every integer.
assert all((k - k / F(-1, 15)) % 16 == 0 for k in range(-50, 51))
print("steps: -15 ->", step(-15), " +17 ->", step(17), " -3 ->", step(-3), " +3 ->", step(3))

# 6. Chance: two characters with independent uniform residues.
for u in range(8):
    hits = sum(distance(a, b) <= u for a, b in product(range(16), repeat=2))
    assert F(hits, 256) == F(2 * u + 1, 16)
assert sum(distance(a, b) <= 8 for a, b in product(range(16), repeat=2)) == 256
for q, u in product((1, 2, 3), (0, 1)):
    hits = sum(any(distance(a, 0) <= u for a in c) for c in product(range(16), repeat=q))
    assert F(hits, 16 ** q) == 1 - (1 - F(2 * u + 1, 16)) ** q
p1 = F(3, 16)
p3 = 1 - (1 - p1) ** 3
assert float(p1) == 0.1875 and round(float(p3), 3) == 0.464
print(f"within one sixteenth: {float(p1):.4f} with one number, {float(p3):.3f} with three")

# 7. Dates.
sittings = [date(1862, 4, d) for d in (7, 14, 21)] + [date(1862, 5, 5), date(1862, 10, 13)]
assert all(s.weekday() == 0 for s in sittings)
assert (sittings[1] - sittings[0]).days == 7
print("PASS")
