"""Chapter 29.7: the gas constant, sugar, vapour pressure, freezing point. Every printed number. PASS."""
import os, sys
from math import log, sqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from units import R, G0, R_H, J_H, J_H_1885, RHO_H2_A, RHO_H2_B, his_R_to_si

miss = set()  # places where the printed value differs from the value computed here


def eq(name, got, printed, nd):
    if round(got, nd) != round(printed, nd):
        miss.add(name)


def mean(x):
    return sum(x) / len(x)


def sem(x):
    m = mean(x)
    return sqrt(sum((a - m) ** 2 for a in x) / (len(x) - 1) / len(x))


# constant
r58 = 10333 * (2 / 0.08958) / 273
r56 = 10333 * (2 / RHO_H2_A) / 273
assert {RHO_H2_A, RHO_H2_B} == {0.08956, 0.08958}
assert round(r58, 4) == 845.0506 and round(r56, 2) == 845.24
assert round(his_R_to_si(R_H), 7) == 8.2871096 and round(R, 4) == 8.3145
assert round(100 * (R / his_R_to_si() - 1), 1) == 0.3
assert round(R_H / J_H, 6) == 1.997754 and round(R_H / J_H_1885, 6) == 1.995160
assert round(100 * (1 - R_H / J_H / 2), 2) == 0.11
assert round(846.05 / 423.55, 6) == 1.997521
assert round(100 * (RHO_H2_B - RHO_H2_A) / RHO_H2_A, 3) == 0.022

# Z p. 493
c = 2 / 342 / 100.6 * 1000
assert round(c, 4) == 0.0581 and round(c / 0.08956, 3) == 0.649
T12 = [(6.8, 50.5, .664, .665, -0.2), (13.7, 52.5, .691, .681, 1.5), (14.2, 51.0, .671, .682, -1.6),
       (15.5, 52.0, .684, .686, -0.3), (22, 54.8, .721, .701, 2.9), (32, 54.4, .716, .725, -1.2),
       (36, 56.7, .746, .735, 1.5)]
for t, cm, atm, calc, d in T12:
    eq(f"atm {t}", cm / 76, atm, 3)
    eq(f"calc {t}", 0.649 * (1 + 0.00367 * t), calc, 3)
    eq(f"diff {t}", 100 * (atm - calc) / calc, d, 1)
assert round(0.649 * (1 + 0.00367 * 13.7), 4) == 0.6816 and round(0.649 * (1 + 0.00367 * 14.2), 4) == 0.6828
assert round(505 / 760, 3) == 0.664 and round(50.5 / 760, 3) == 0.066
assert round(100.6 / 99.6, 4) == 1.0100 and round(100 * 100 / 101, 1) == 99.0
assert round(100.6 * 100 / 101, 1) == 99.6
# Pfeffer
pr = [54.4 / 51.0, 54.8 / 50.5, 56.7 / 52.0]
tr = [305 / 287.2, 295 / 279.8, 309 / 288.5]
assert [round(x, 3) for x in pr] == [1.067, 1.085, 1.090]
assert [round(x, 3) for x in tr] == [1.062, 1.054, 1.071]
assert round(53.5 / 47.2, 2) == 1.13 and round((53.5 - 47.2) * 10) == 63
one = [53.8, 53.2, 53.5]
assert round(mean(one), 1) == 53.5 and round(sem(one), 2) == 0.17
assert round(151.8 / 53.5, 2) == 2.84
assert [round(3 / x * 100, 1) for x in (505, 567)] == [0.6, 0.5]
# A p. 272
V = 342 * 101 / 1000
assert round(V, 2) == 34.54 and round(342 * 100.6 / 1000, 2) == 34.41
assert round(100 * (V / (342 * 100.6 / 1000) - 1), 1) == 0.4
eq("0.556", 10333 / 760 * V / 845, 0.556, 3)
eq("13.6", 10333 / 760, 13.6, 1)
for t, p, i in [(6.8, 505, 1), (13.7, 525, 1.01), (14.2, 510, .99), (15.5, 520, 1), (22, 548, 1.03),
                (32, 544, .99), (36, 567, 1.02)]:
    eq(f"i {t}", 0.556 * p / (t + 273), i, 2)
assert round(0.556 * 525 / 286.7, 3) == 1.018

# de Vries
s = [.591, .595, .619]
for a, b, v in [(.13, .22, .591), (.125, .21, .595), (.13, .21, .619)]:
    eq(f"dv {v}", a / b, v, 3)
assert round(mean(s), 3) == .602
assert round(3 * mean(s), 2) == 1.81 and round(3 * .65, 2) == 1.95 and round((1.81 + 1.95) / 2, 2) == 1.88
assert round(3 * sem(s), 2) == 0.03
assert round((1.95 - 1.81) / 2, 2) == 0.07
tab = {"invert": 1.88, "malic": 1.98, "tartaric": 2.02, "citric": 2.02, "Mg malate": 1.88, "MgSO4": 1.96}
assert [round(v / 1.88, 3) for v in tab.values()] == [1.000, 1.053, 1.074, 1.074, 1.000, 1.043]
assert [round(v / 2, 3) for v in tab.values()] == [0.940, 0.990, 1.010, 1.010, 0.940, 0.980]

# vapour
assert round(101 / 18, 1) == 5.6
d6 = 0.006
assert round(100 * (1 - d6 / -log(1 - d6)), 2) == 0.30
assert round(1 / (5.6 * 342), 6) == 0.000522
assert round(100 * (1 - 0.043 / -log(1 - 0.043)), 1) == 2.2
ether = [.71, .71, .71, .68, .70, .71, .71, .72, .73, .74, .71, .69, .67]
assert len(ether) == 13 and min(ether) == .67 and max(ether) == .74 and round(mean(ether), 2) == .71
CR = [(18, .185, .0102), (137.5, 1.49, .0108), (76, .80, .0105), (154, 1.62, .0105), (119.5, 1.30, .0109),
      (70, .74, .0106), (78, .83, .0106), (142, 1.49, .0105), (109, 1.18, .0109), (74, .71, .0096),
      (58, .59, .0101), (32, .33, .0103)]
for M, K, q in CR:
    eq(f"K/M {M}", K / M, q, 4)
assert [round(K / M, 4) for M, K, q in CR] == [.0103, .0108, .0105, .0105, .0109, .0106, .0106, .0105, .0108, .0096, .0102, .0103]
m = mean([K / M for M, K, q in CR])
assert round(m, 5) == 0.01047 and round(100 * (m / 0.01 - 1)) == 5
assert [round(1 / (100 + n), 4) for n in (4, 5)] == [0.0096, 0.0095]
assert [round(100 * (1 - 1 / (100 + n) / m)) for n in (4, 5)] == [8, 9]
assert round(18 / 100, 2) == 0.18 and round(100 * (.185 / .18 - 1)) == 3

# freezing
mult = 2 * 10333 / J_H_1885 / (101 * 0.08956 * 273)
assert round(mult, 7) == 0.0197585 or round(mult, 5) == 0.01976
rows = [("water", 273, 79, 18.9, 18.7, 18.5, 273), ("acetic", 289.7, 43.2, 38.8, 38.3, 38.6, 289.75),
        ("formic", 281.5, 55.6, 28.4, 28.1, 27.7, 281.52), ("benzene", 277.9, 29.1, 53, 52.5, 50, 277.96),
        ("nitrobenzene", 278.3, 22.3, 69.5, 68.6, 70.7, 278.28)]
zc, sc = [], []
for n, Tz, W, z, sv, obs, Ts in rows:
    a = 0.02 * Tz ** 2 / W
    b = 0.01976 * Ts ** 2 / (29.09 if n == "benzene" else W)
    zc.append(round(a, 2)); sc.append(round(b, 2))
    eq("Z " + n, a, z, 0 if n == "benzene" else 1)
    eq("S " + n, b, sv, 1)
assert zc == [18.87, 38.85, 28.50, 53.08, 69.46]
assert sc == [18.64, 38.40, 28.17, 52.48, 68.62]
assert [round(100 * (z - o) / o, 1) for *_, z, _s, o, _t in rows] == [2.2, 0.5, 2.5, 6.0, -1.7]
formic = [26.5, 29.4, 28.2, 26.1, 27.8, 26.5, 29.7, 28.9, 26.6]
nitro = [69.9, 70.2, 69.8, 70.6, 73.6, 67.4, 73.2, 72.2, 70.3, 69.2, 73.5, 67.5, 71.4]
assert len(formic) == 9 and round(mean(formic), 2) == 27.74
assert len(nitro) == 13 and round(mean(nitro), 2) == 70.68
assert round(2 * 273 ** 2 / (18 * 79), 1) == 104.8 and round(18.5 / .185) == 100
assert round(100 * 2 / 273, 1) == 0.7

# Pettersson
five = [116.6, 118.4, 119.2, 117.5, 118.1]
assert round(mean(five), 2) == 117.96
W = 0.01976 * 280.92 ** 2 / 117.9
assert round(W, 4) == 13.2263 and 273 + 7.92 == 280.92
obs = [13.05, 12.88, 12.89]
assert round(mean(obs), 2) == 12.94 and round(sem(obs), 3) == 0.055
assert round(13.2 - mean(obs), 2) == 0.26 and round(100 * (13.2 - mean(obs)) / 13.2) == 2

# percent read per 100 g of solution: gas column x 1.0100
old = [100 * (a - g) / g for _, _, a, g, _ in T12]
new = [100 * (a - g * 1.0100) / (g * 1.0100) for _, _, a, g, _ in T12]
assert [round(x, 1) for x in new] == [-1.1, 0.5, -2.6, -1.3, 1.8, -2.2, 0.5]
assert all((x > 0) == (y > 0) for x, y in zip(old, new))
assert round(mean(old), 1) == 0.4 and round(mean(new), 1) == -0.6
# pressure ratio over temperature ratio; repeat-run spread in one cell
assert [round(100 * (a / b - 1), 1) for a, b in zip(pr, tr)] == [0.4, 2.9, 1.8]
assert round(100 * (53.8 / 53.2 - 1), 1) == 1.1
# A p. 277: its isotonic i values are the coefficients divided by 1.88, not by 2
A277 = {"invert": 1, "malic": 1.05, "tartaric": 1.07, "citric": 1.07, "Mg malate": 1, "MgSO4": 1.04}
assert all(round(tab[k] / 1.88, 2) == v for k, v in A277.items())
assert not all(round(tab[k] / 2, 2) == v for k, v in A277.items())
assert [round(100 * (1 - x / 1.84)) for x in (1.63, 1.78)] == [11, 3]
print("differs from print:", sorted(miss))
assert miss == {"calc 13.7", "calc 14.2", "i 13.7", "K/M 18", "K/M 109", "K/M 58",
                "Z acetic", "Z formic", "S water", "S acetic", "S formic"}, sorted(miss)
print("PASS")
