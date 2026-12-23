"""Recomputes the numbers of the eight Chapter 25 worked solutions.
Standard library only. Writes no file. Ends with PASS."""

from fractions import Fraction as F


def near(value, printed):
    """value rounds to the printed decimal (half a unit of its last digit)."""
    places = len(printed.split(".")[1]) if "." in printed else 0
    assert abs(value - float(printed)) <= 0.5 * 10 ** -places + 1e-9, (value, printed)


def problem1():
    found = [kappa for kappa in range(-200, 201)
             if kappa and 96 % kappa == 0 and (kappa - 1) * (96 // kappa) % 16 == 0]
    assert found == [-6, -3, -2, -1, 1, 2, 3, 6]


def problem2():
    grid = [[7 * j + i + 1 for j in range(8)] for i in range(7)]
    grid[6][0], grid[0][1] = 8, 7
    steps = {(i + 1, j + 1): grid[i][j + 1] - grid[i][j] for i in range(7) for j in range(7)}
    assert {k: v for k, v in steps.items() if v != 7} == {(7, 1): 6, (1, 1): 6, (1, 2): 8}
    assert list(steps.values()).count(7) == 46


def problem3():
    order = ("H Li Be B C N O F Na Mg Al Si P S Cl K Ca ? Ti V Cr Mn Fe ?Er Ni ?Yt Cu Zn ? ? As ?In "
             "Se Br Rb Sr Zr Ce Nb La Di Mo Rh Ru Pl Ag Cd Ur Sn Th Sb I Te Cs").split()
    place = {symbol: n for n, symbol in enumerate(order, 1)}
    assert [place[s] for s in ("O", "S", "Se", "Te")] == [7, 14, 33, 53]
    assert [place[s] for s in ("F", "Cl", "Br", "I")] == [8, 15, 34, 52]


def problem4():
    series = [180, 182, 186, 197.4, 198, 199, 200, 197, 210, 204, 207]
    assert sum(a > b for a, b in zip(series, series[1:])) == 2
    assert sum(a > b for i, a in enumerate(series) for b in series[i + 1:]) == 6
    rest = [w for w in series if w not in (197, 210)]
    assert rest == sorted(rest)
    for i in range(len(series)):
        one = series[:i] + series[i + 1:]
        assert one != sorted(one)


def problem5():
    for low, high, found, mean, error in ((9.4, 87, 40, "48.2", "8.2"), (32, 125, 78, "78.5", "0.5")):
        mid = (low + high) / 2
        near(mid, mean)
        near(mid - found, error)
        near(((high - found) - (found - low)) / 2, error)


def problem6():
    beta = 0.3790 / 2.0000
    near(426 * beta - 24, "56.727")
    near((426 * beta - 24) / (1 - beta), "69.99")
    slope = 402 / (1 - beta) ** 2
    near(slope, "612.0")
    near(slope * 0.0001 / 2.0000, "0.031")


def problem7():
    # (25.367): one Sc2O3 is 3/2 ScO2 by formula weight
    for e in (F(1), F(15), F(100, 7)):
        assert 6 * e + 48 == F(3, 2) * (4 * e + 32)
    # salt per Sc2O3: oxide 1, oxalic anhydride 3, potassium oxalate 1, water 3
    units = F(3, 2)
    per_sco2 = [1] + [F(n) / units for n in (3, 1, 3)]
    assert per_sco2 == [1, 2, F(2, 3), 2]
    assert [3 * n for n in per_sco2] == [3, 6, 2, 6]


def problem8():
    near(72.32 + 506.12, "578.44")
    near(578.44 / 28.9, "20.02")
    near(506.16 / 28.9, "17.51")


for number, problem in enumerate((problem1, problem2, problem3, problem4,
                                  problem5, problem6, problem7, problem8), 1):
    problem()
    print(f"Solution 25.{number}: PASS")
print("PASS")
