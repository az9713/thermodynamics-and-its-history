"""Checks for section 29.6, "A wall that passes water"."""
import math
import os
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import units as u


def half_up(x, places="1"):
    return float(Decimal(str(x)).quantize(Decimal(places), ROUND_HALF_UP))


def close(a, b, tol):
    assert abs(a - b) <= tol, (a, b)


# Boyle table (Stockholm p. 9)
rows = [(1, 535, 535), (2, 1016, 508), (2.74, 1518, 554), (4, 2082, 521), (6, 3075, 513)]
for c, p, printed in rows:
    assert half_up(p / c) == printed, (c, p)
close(554 / 508, 1.09, 0.005)

# Gay-Lussac constant (Stockholm p. 11)
tests = [(14.15, 510, 32, 544, 253.6, 254), (15.5, 520.5, 36, 567, 214.0, 214),
         (13.3, 1431.6, 36.6, 1564, 238.6, 239), (13.3, 908, 37.3, 983, 277.3, 278)]
for t1, p1, t2, p2, mine, printed in tests:
    a = (p1 * t2 - p2 * t1) / (p2 - p1)
    close(a, mine, 0.05)
    close(p1 / p2, (a + t1) / (a + t2), 1e-12)
    assert half_up(a) == (277 if printed == 278 else printed)
for pair, mean in [((254, 214), 234), ((239, 278), 259), ((234, 259), 247)]:
    assert half_up(sum(pair) / 2) == mean

# Pfeffer's single runs (p. 114) behind 14.15 / 510 and 15.5 / 520.5
close((13.5 + 14.8) / 2, 14.15, 1e-9)
close((51.1 + 50.9) / 2 * 10, 510, 1e-9)
close((15.9 + 15.1) / 2, 15.5, 1e-9)
close((52.1 + 52.0) / 2 * 10, 520.5, 1e-9)

# Predictions of the 1887 paper (p. 487)
pred = lambda p2, t1, t2: p2 * (u.T0_H + t1) / (u.T0_H + t2)
for args, printed in [((544, 14.15, 32), 512), ((567, 15.5, 36), 529), ((983, 13.3, 37.3), 907)]:
    assert half_up(pred(*args)) == printed, args
assert half_up(pred(1564, 13.3, 36.6)) == 1446
assert half_up(pred(1564, 13.3, 37.3)) == 1443
assert abs(1446 - 1431.6) / 1431.6 < 0.011

# Soret (p. 488)
assert half_up(17.332 * 293 / 353, "0.1") == 14.4  # print: 14.3 (truncated)
close(17.332 * 293 / 353, 14.386, 0.001)
assert half_up(29.867 * 293 / 353, "0.1") == 24.8

# Reversibility as a limit: Pi = B/V, piston lags by eps
B, v1, v2 = 1.0, 1.0, 2.0
exact = B * math.log(v2 / v1)
for eps in (1e-1, 1e-3, 1e-5):
    n = 20000
    h = (v2 - v1) / n
    w = sum((B / (v1 + (i + 0.5) * h) - eps) * h for i in range(n))
    close(exact - w, eps * (v2 - v1), 1e-8)

# Four-operation cycle: zero sum with Henry's law forces P = p
def cycle(P, p, r, H=3.0):
    cii = 2.0
    ci = cii / r
    Cii, Ci = cii / H, ci / H
    return (P - p) + P * math.log(cii / ci) + (p - P) + p * math.log(Ci / Cii)

close(cycle(7.0, 7.0, 2.5), 0.0, 1e-12)
assert abs(cycle(7.0, 6.0, 2.5)) > 0.5

# Modern derivation: dilute activity a2 = k x exp f(x), with f = b x + c x^2
def ln_a1(x, b, c, n=4000):
    h = x / n
    tail = sum(y * (b + 2 * c * y) / (1 - y) * h for y in (h * (i + 0.5) for i in range(n)))
    return math.log1p(-x) - tail

b, c, rho = 0.7, -0.4, 12.0
for x in (1e-2, 1e-3):
    lead = -x - (1 + b) * x * x / 2
    close(ln_a1(x, b, c), lead, 2 * x ** 3)
    # Gibbs-Duhem: (1-x) dln a1 + x dln a2 = 0
    d = x * 1e-4
    d1 = (ln_a1(x + d, b, c) - ln_a1(x - d, b, c)) / (2 * d)
    d2 = 1 / x + b + 2 * c * x
    close((1 - x) * d1 + x * d2, 0.0, 1e-6)
    V1 = 1.0
    Pi = -ln_a1(x, b, c) / V1                  # in units of RT
    c2 = x / ((1 - x) * V1 + x * rho * V1)
    close(Pi / c2, 1 + (rho + (b - 1) / 2) * x, 60 * x * x)

# Size for 1 g sucrose in 100 g water
n2, n1 = 1 / 342.3, 100 / 18.015
x = n2 / (n1 + n2)
close(x, 5.3e-4, 0.05e-4)
close((12.0 - 0.5) * x, 0.006, 0.0005)
close(0.5 * 4.5e-10 * u.atm_to_pa(0.67), 1.5e-5, 0.6e-5)

# Temperature identity (29.333) for a model activity with V1(T)
R = u.R
V1 = lambda T: 1.8e-5 * math.exp(3e-4 * (T - 300))
lna = lambda T, x=0.02: -x - (1 + 200 / T) * x * x / 2
Pi_T = lambda T: -R * lna(T) / V1(T)           # Pi / T
T, h = 300.0, 1e-3
lhs = (Pi_T(T + h) - Pi_T(T - h)) / (2 * h)
H_excess = -R * T * T * (lna(T + h) - lna(T - h)) / (2 * h)
rhs = H_excess / (T * T * V1(T)) - Pi_T(T) * 3e-4
close(lhs, rhs, abs(rhs) * 1e-5)

# Text checks
here = os.path.dirname(os.path.abspath(__file__))
text = open(os.path.join(here, "..", "..", "ch29", "ep296.md"), encoding="utf-8").read()
tags = [int(n) for n in re.findall(r"\\tag\{29\.(\d+)\}", text)]
assert tags == sorted(set(tags)) and 301 <= tags[0] and tags[-1] <= 360
refs = set(re.findall(r"\[\^296-(\d+)\](?!:)", text))
defs = re.findall(r"^\[\^296-(\d+)\]:", text, re.M)
assert refs == set(defs) and len(defs) == len(set(defs)), (refs ^ set(defs))
assert text.startswith("## 29.6 ") and "\n### Notes\n" in text
assert not re.search(r"\bL29|\.md\b|\.py\b|\bIMG\b|WAIT", text)

print("PASS")
