"""Checks for section 29.5 (work of affinity, Etudes 1884 pp. 146-209)."""
from math import log, log10, exp, isclose

# water attraction, p. 183: RT/V_1* in atm per kelvin, V_1* = 18.0 cm3, R = 82.06
print("RT/V per T", 82.06 / 18.0)
print("10.5/4.55 vs ln10", 10.5 / 4.55, log(10))
K = 4.55 * 10333 * 0.018 / 423
print("cal factor", K)
assert abs(K - 2) < 0.002
kgm = 1100 * 10333 * 0.018
print("1100 atm: kgm, cal", kgm, kgm / 423)
assert round(kgm, -2) == 204600 and round(kgm / 423) == 484

# 1 per cent sugar, p. 181 observed, p. 184 calculated, freezing point 0.054
sugar = [(6.8, .664, .668), (13.7, .691, .684), (14.2, .671, .686), (15.5, .684, .689),
         (22, .721, .704), (32, .716, .728), (36, .746, .737)]
ratios, resid = [], []
for th, obs, calc in sugar:
    mine = -10.5 * (273 + th) * log10(1 - 0.0096 * 0.054)
    ratios.append(calc / mine)
    resid.append(obs - calc)
    print(f"sugar {th}: formula {mine:.4f} printed {calc} obs-calc {obs - calc:+.3f}")
print("printed/formula", min(ratios), max(ratios))
print("max residual", max(abs(r) for r in resid))
assert max(abs(r) for r in resid) < 0.0175

# hydrates, pp. 188-190
P = 273 + 50.4
rows = [(40.2, 40.1, 46.3, 205, 38130, 90), (60, 131.3, 122.5, -105, -19530, -46)]
W = {}
for th, fe, mg, D, m, A in rows:
    T = 273 + th
    d = 4.55 * T * log(mg / fe)
    w = 2 * T * log(mg / fe)
    W[th] = w
    print(f"hydrate {th}: D {d:.2f} W {w:.2f} kgm from rounded D {D * 10333 * .018:.0f} /423 {D * 10333 * .018 / 423:.2f}")
    assert round(d) == D and round(w) == A

# Fig. XXVII line with q = 2860
q40 = 90 * P / (P - 313.2)
print("q from +90 at 40.2:", q40)
line = lambda th, q=2860: q * (P - 273 - th) / P
print("line 40.2, 60:", line(40.2), line(60))
assert round(line(40.2), 1) == 90.2 and round(line(60), 1) == -84.9
q60 = -46.20 * P / (P - 333)
print("q needed at 60:", -46 * P / (P - 333), q60)
slope = (W[60] - W[40.2]) / 19.8
zero = 40.2 - W[40.2] / slope
print("straight line through both rows: slope", slope, "zero at C", zero, "q", -slope * (273 + zero))
S2 = 131.3 * exp(line(60) / (2 * 333))
S1 = 122.5 / exp(line(60) / (2 * 333))
print("tension needed at 60: Mg", S2, 122.5 - S2, "or Fe", S1, S1 - 131.3)


# linear heat q = q0 + b (theta - P), fitted to the two rows
def basis(T):
    return (1 - T / P), T * (log(P / T) + 1 - P / T)


(a1, b1), (a2, b2) = basis(313.2), basis(333.0)
det = a1 * b2 - a2 * b1
q0 = (W[40.2] * b2 - W[60] * b1) / det
b = (a1 * W[60] - a2 * W[40.2]) / det
print("linear q fit q0, b:", q0, b, "q(40.2), q(60)", q0 + b * (313.2 - P), q0 + b * (333 - P))

# check the closed form against numeric integration of T int q/th^2
for T in (313.2, 333.0):
    n = 20000
    h = (P - T) / n
    I = sum((q0 + b * (T + (i + .5) * h - P)) / (T + (i + .5) * h) ** 2 for i in range(n)) * h
    x, y = basis(T)
    assert isclose(T * I, q0 * x + b * y, rel_tol=1e-7)

# printed T in the denominator (pp. 179, 195): factor P/T
print("T-denominator factor at 40.2, 60:", P / 313.2, P / 333)

# cycle algebra, p. 195 (correct) and p. 204 (printed q/(A-q) = P/T)
q, T = 2860.0, 313.2
A = q * (P - T) / P
assert isclose(q / (q - A), P / T)
A_bad = q * (P + T) / P
assert isclose(q / (A_bad - q), P / T)
# p. 206: dA/dT = -q/P = (A - q)/T
assert isclose(-q / P, (A - q) / T)

# sulphur, p. 160 (first calculation) and p. 202
def first(dq_rm):
    T = 370.0
    for _ in range(60):
        T = 387.5 - 5.5 * (0.15 / 393 ** 2) / (dq_rm / T ** 2)
    return T - 273


def second(dq_rm):
    r = (0.15 + dq_rm) / 0.15
    return (r - 1) / (r / 387.5 - 1 / 393) - 273


for d in (0.03, 0.035, 0.04, 0.045, 0.05):
    print(f"sulphur 0.0{int(d * 1000):02d}: first {first(d):.2f} second {second(d):.2f}")
assert round(first(.04), 1) == 96.3 and round(second(.04), 1) == 95.2

# electrical: pp. 206-209
q, A = 131600 - 117500, 99200 - 97000
assert (q, A) == (14100, 2200)
Pt = q * 273 / (q - A)
print("silver-copper transition K", Pt, "C", Pt - 273)
for a in (1200, 3200):
    print("  A", a, "->", q * 273 / (q - a) - 273)
T = 273 + 58.6
S = 760 * exp(-85000 / (2 * T))
print("bromine tension mm", S)
assert f"{S:.1e}" == "1.7e-53"
F, cal = 96485.0, 4.184
print("cal per volt per mole of electrons", F / cal)
# numbers quoted in the text
assert round(W[40.2], 2) == 90.05 and round(W[60], 2) == -46.20
assert (round(min(ratios), 3), round(max(ratios), 3)) == (1.009, 1.010)
assert round(q40) == 2854 and 1540 < q60 < 1560 and round(zero, 1) == 53.3
assert round(122.5 - S2) == 7 and round(S1 - 131.3) == 8
assert round(b) == -131 and round(q0 + b * (313.2 - P), -2) == 3500 and round(q0 + b * (333 - P), -2) == 900
assert (round(P / 313.2, 3), round(P / 333, 3)) == (1.033, 0.971)
assert [round(second(d), 1) for d in (.03, .035, .045, .05)] == [89.2, 92.6, 97.2, 98.9]
assert [round(first(d), 1) for d in (.03, .05)] == [90.9, 99.7]
assert [round(q * 273 / (q - a) - 273) for a in (3200, 1200)] == [80, 25]
assert round(Pt, 1) == 323.5 and round(F / cal, -1) == 23060
# Reicher, p. 147: falls and net rates (mm, mm per minute), span at 95.6
assert (368.75 - 364.75, 370.75 - 364.75, 370.75 - 366, 368.75 - 366, 110 - 5) == (4, 6, 4.75, 2.75, 105)
r56, r51, r61 = (368.75 - 366) / 105, (343.5 - 333) / 60, (361.5 - 342.75) / 55
assert round(r56, 2) == 0.03 and round(r51 / r56) == 7 and round(r61 / r56) == 13
assert 370.75 - 364.75 == 6
# neglected solid volume, 18 cm3 at 46.3 mm, against W = 90 cal and against RT
pv = 18e-3 * 46.3 * 133.322 / (1000 * cal)  # kg-cal per kilogram-molecule
print("volume term / W", pv / W[40.2], "/ RT", pv / (2 * 313.2))
assert 2.5e-4 < pv / W[40.2] < 3.5e-4
print("PASS")
