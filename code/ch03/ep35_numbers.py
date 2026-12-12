# code/ch03/ep35_numbers.py -- every number printed in ch03/ep35.md (Krafft, Richmann).
# Data are typed from the page images (IMG): Krafft 1739 pp. 229-231; Richmann 1750 pp. 153-158, 167, 170-171, 184.
# Run from ROOT:  python -X utf8 code/ch03/ep35_numbers.py     (prints PASS)
import datetime
from fractions import Fraction as F

N = 0


def check(c, label):
    global N
    assert c, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


# ---------------------------------------------------------------- Krafft 1739
section("§K Krafft: two pairs, weight 11 : 8")
pairs = [(F(44), F(120), F(76)), (F(64), F(223, 2), F(84))]       # t_c, t_h, t_x (p. 230)
check(F(11 * 44 + 8 * 120, 19) == 76 and F(11 * 64 + 8 * F(223, 2), 19) == 84, "Krafft: 11 : 8 exact on both pairs")
for tc, th, tx in pairs:
    ratio = (th - tx) / (tx - tc)                                  # gamma/delta = (n - x)/(x - m)
    print("pair %s,%s -> %s: plain mean %s; gamma/delta = %s = %.4f" % (tc, th, tx, (tc + th) / 2, ratio, float(ratio)))
check((F(44) + 120) / 2 == 82 and (F(64) + F(223, 2)) / 2 == F(351, 4), "plain means 82 and 87 3/4")
check((F(120) - 76) / (F(76) - 44) == F(11, 8) and (F(223, 2) - 84) / (F(84) - 64) == F(11, 8), "both ratios are 11/8")


def kr_bounds(n, x, m, dn, dx, dm):          # method (d): each reading moved by half of its last printed unit
    num, den = n - x, x - m
    return (num - dn - dx) / (den + dx + dm), (num + dn + dx) / (den - dx - dm), num / den


k1 = kr_bounds(F(120), F(76), F(44), F(1, 2), F(1, 2), F(1, 2))
k2 = kr_bounds(F(223, 2), F(84), F(64), F(1, 4), F(1, 2), F(1, 2))
print("method (d): pair 1 %.3f to %.3f; pair 2 %.3f to %.3f; 11/8 = %.3f" % (k1[0], k1[1], k2[0], k2[1], 11 / 8))
check([round(float(v), 3) for v in k1] == [1.303, 1.452, 1.375] and [round(float(v), 3) for v in k2] == [1.274, 1.487, 1.375], "bounds 1.303-1.452 and 1.274-1.487")
check(k1[0] < F(11, 8) < k1[1] and k2[0] < F(11, 8) < k2[1], "11/8 inside both intervals")
# Krafft's corollary (p. 230): increment of the colder fluid = delta*b*(n-m)/(gamma*a + delta*b); for a = b: delta/(gamma+delta) (n-m)
check(F(8, 19) == 1 / (F(11, 8) + 1), "a = b: delta/(gamma+delta) = 8/19")
check(F(8, 19) * (120 - 44) == 32 and F(44) + 32 == 76, "pair 1: 8/19 x 76 = 32; 44 + 32 = 76")
check(F(76) - 82 == -6 and F(84) - F(351, 4) == F(-15, 4), "observed minus plain mean: -6 and -3 3/4")
check(F(120 - 76) == 44 and F(76 - 44) == 32 and F(223, 2) - 84 == F(55, 2) and F(84 - 64) == 20 and F(55, 2) / 20 == F(11, 8), "hot part falls 44, cold part rises 32; 27 1/2 and 20: both 11 : 8")

# ---------------------------------------------------------------- Richmann p. 157-158 tables
section("§T Richmann Tables I and II (p. 158)")
T1 = [(5, "68.12", "0.12", 68, "8.00", "76.00", "68.15"), (6, "86.28", "1.28", 85, "7.00", "92.00", "87.20"), (7, "98.73", "0.73", 98, "5.14", "103.14", "99.88"),
      (8, "108.73", "1.73", 107, "5.25", "112.25", "110.00"), (9, "115.75", "2.75", 113, "5.66", "118.66", "115.62"), (10, "120.42", "2.42", 118, "4.90", "122.90", "121.48"),
      (11, "124.37", "1.37", 123, "3.54", "126.54", "125.46"), (12, "128.52", "0.52", 128, "2.42", "130.42", "129.59"), (13, "132.80", "2.80", 130, "4.46", "134.46", "133.80"),
      (14, "134.34", "0.34", 134, "1.85", "135.85", "135.61")]
T2 = [(22, "49.80", "2.20", 52, "1.82", "53.82", "52.00"), (24, "61.92", "0.08", 62, "3.33", "65.33", "63.85"), (26, "70.58", "1.42", 72, "1.54", "73.54", "72.34"),
      (28, "79.42", "0.58", 80, "2.00", "82.00", "81.03"), (30, "86.52", "-1.52", 85, "3.80", "88.80", "88.00"), (32, "90.87", "0.13", 91, "1.94", "92.94", "92.25"),
      (34, "96.26", "0.74", 97, "1.12", "98.12", "97.54"), (36, "101.72", "1.28", 103, "0.39", "103.39", "102.90"), (38, "107.24", "0.76", 108, "0.74", "108.74", "108.32"),
      (40, "111.83", "-0.83", 111, "2.20", "113.20", "112.86"), (42, "114.55", "0.45", 115, "0.81", "115.81", "115.49"), (44, "118.25", "-1.25", 117, "2.41", "119.41", "119.13"),
      (46, "120.04", "-1.04", 119, "2.13", "121.13", "120.88"), (48, "121.85", "0.15", 122, "0.87", "122.87", "122.64"), (50, "124.65", "-0.65", 124, "1.60", "125.60", "125.39"),
      (52, "126.49", "-1.49", 125, "2.38", "127.38", "127.20"), (54, "127.37", "-1.37", 126, "2.22", "128.22", "128.05"), (56, "128.25", "-0.25", 128, "1.07", "129.07", "128.92"),
      (58, "130.13", "-1.63", F(257, 2), "2.37", "130.87", "130.26"), (60, "130.54", "-1.54", 129, "2.27", "131.27", "131.00")]
BOIL = F(212)
check(len(T1) == 10 and len(T2) == 20, "30 rows")


def run(T, n0, t0, add, ref="c4"):
    """Rows: recomputed C.VI, C.V, C.VII. 'ref' = which earlier value stands for the colder ingredient's degree in C.VII."""
    pn, pt, p2, p6 = n0, F(t0), F(t0), F(t0)
    out = []
    for n, c2, c3, c4, c5, c6, c7 in T:
        assert n == pn + add
        c6r = (pn * pt + add * BOIL) / n
        cold = {"c4": pt, "c2": p2, "c6": p6}[ref]
        c7r = (pn * pt + add * BOIL + F(3, 2) * cold) / (n + F(3, 2))
        out.append(dict(n=n, c6r=c6r, c6=F(c6), c5r=c6r - F(c4), c5=F(c5), c7r=c7r, c7=F(c7), c2=F(c2), c4=F(c4)))
        pn, pt, p2, p6 = n, F(c4), F(c2), F(c6)
    return out


R1, R2 = run(T1, 4, 42, 1), run(T2, 20, 38, 2)
rows = R1 + R2
d6 = max(abs(r["c6r"] - r["c6"]) for r in rows)
d5 = max(abs(r["c5r"] - r["c5"]) for r in rows)
print("C.VI largest |recomputed - printed| = %.3f; C.V = %.3f" % (d6, d5))
check(round(float(d6), 3) == 0.027 and float(d5) <= 0.03, "C.VI to 0.027; C.V to 0.03")
r58 = [r for r in R2 if r["n"] == 58][0]
print("row 58: recomputed C.VI %.2f, printed %.2f" % (r58["c6r"], r58["c6"]))
check(round(float(r58["c6r"]), 2) == 130.90 and r58["c6"] == F("130.87"), "row 58: 130.90 against 130.87")
check(sorted(rows, key=lambda r: -abs(r["c6r"] - r["c6"]))[0]["n"] == 58 and abs(r58["c6r"] - r58["c6"]) == max(abs(r["c6r"] - r["c6"]) for r in rows), "row 58 holds the largest difference")
# which printed value did Richmann take for Krafft's second reading?  row n=7 of Table I: C.VI = (6 x C.IV_prev + 212)/7
c6_row7 = F(T1[2][5])
print("row 7: (6 x 85 + 212)/7 = %.2f; (6 x 80 + 212)/7 = %.2f; printed C.VI %s" % (float((6 * 85 + 212) / F(7)), float((6 * 80 + 212) / F(7)), c6_row7))
check(close((6 * 85 + 212) / F(7), 103.14, 0.005) and close((6 * 80 + 212) / F(7), 98.86, 0.005) and c6_row7 == F("103.14"), "Richmann's table uses 85, not 80")
check(T1[1][3] == 85 and T1[0][3] == 68, "C.IV: 68 then 85 (Krafft's table, p. 231)")
# C.VII, three readings of 'the heat of the colder ingredient'
for ref, name in (("c4", "previous C.IV (the observed degree of the water in the vessel)"), ("c2", "previous C.II"), ("c6", "previous C.VI")):
    rr = run(T1, 4, 42, 1, ref) + run(T2, 20, 38, 2, ref)
    cnt = {tol: sum(1 for r in rr if abs(r["c7r"] - r["c7"]) > tol) for tol in (0.02, 0.05, 0.10)}
    a = sum(1 for r in rr[:10] if abs(r["c7r"] - r["c7"]) > 0.05)
    b = sum(1 for r in rr[10:] if abs(r["c7r"] - r["c7"]) > 0.05)
    print("C.VII, cold ingredient = %s: >0.02 in %d, >0.05 in %d (%d of 10 and %d of 20), >0.10 in %d, largest %.2f" % (
        name, cnt[0.02], cnt[0.05], a, b, cnt[0.10], max(float(abs(r["c7r"] - r["c7"])) for r in rr)))
rr = run(T1, 4, 42, 1) + run(T2, 20, 38, 2)
cn = lambda tol: sum(1 for r in rr if abs(r["c7r"] - r["c7"]) > tol)
check((cn(0.02), cn(0.05), cn(0.10)) == (25, 25, 20), "C.VII: 25 above 0.02, 25 above 0.05, 20 above 0.10")
check((sum(1 for r in rr[:10] if abs(r["c7r"] - r["c7"]) > 0.05), sum(1 for r in rr[10:] if abs(r["c7r"] - r["c7"]) > 0.05)) == (5, 20), "5 of 10 and 20 of 20")
# the weight w (in measures) of vessel and thermometer that the printed C.VII implies, at the degree of the previous C.IV:
#   C.VII = (N_prev x C.IV_prev + add x 212 + w x C.IV_prev)/(N + w)   =>   w = (C.VII x N - S)/(C.IV_prev - C.VII)
def solved_w(T, n0, t0, add):
    pn, pt, out = n0, F(t0), []
    for n, c2, c3, c4, c5, c6, c7 in T:
        S = pn * pt + add * BOIL
        out.append((n, (F(c7) * n - S) / (pt - F(c7))))
        pn, pt = n, F(c4)
    return out


W1, W2 = solved_w(T1, 4, 42, 1), solved_w(T2, 20, 38, 2)
print("implied weight w, Table I :", ", ".join("%d: %.2f" % (n, float(w)) for n, w in W1))
print("implied weight w, Table II:", ", ".join("%d: %.2f" % (n, float(w)) for n, w in W2))
in1 = [n for n, w in W1 if abs(w - F(3, 2)) <= F(1, 4)]
in2 = [n for n, w in W2 if abs(w - 3) <= F(1, 4)]
print("Table I rows with w within 0.25 of 1.5: %d of 10; Table II rows with w within 0.25 of 3: %d of 20" % (len(in1), len(in2)))
check(len(in1) == 8 and len(in2) == 18 and [n for n, w in W1 if n not in in1] == [9, 14] and [n for n, w in W2 if n not in in2] == [58, 60], "implied w: 8 of 10 near 1.5 (not rows 9, 14); 18 of 20 near 3 (not rows 58, 60)")
# Table II, w = 3 at the previous C.IV: how many rows differ from the printed C.VII by more than 0.05
def run_w(T, n0, t0, add, w):
    pn, pt, out = n0, F(t0), []
    for n, c2, c3, c4, c5, c6, c7 in T:
        out.append((n, abs((pn * pt + add * BOIL + w * pt) / (n + w) - F(c7))))
        pn, pt = n, F(c4)
    return out


d2 = run_w(T2, 20, 38, 2, 3)
print("Table II with w = 3: rows differing from the printed C.VII by more than 0.05: %d of 20 (%s); largest %.2f at row %d" % (
    sum(1 for n, d in d2 if d > F(5, 100)), [n for n, d in d2 if d > F(5, 100)], float(max(d for n, d in d2)), max(d2, key=lambda t: t[1])[0]))
d1 = run_w(T1, 4, 42, 1, F(3, 2))
check(sum(1 for n, d in d1 if d > F(5, 100)) == 5 and [n for n, d in d2 if d > F(5, 100)] == [22, 58, 60], "w = 1.5 (Table I) leaves 5 rows above 0.05; w = 3 (Table II) leaves rows 22, 58, 60")
# C.II: Krafft's weight of the hot part
fs = []
for T, n0, t0, add in ((T1, 4, 42, 1), (T2, 20, 38, 2)):
    pn, pt = n0, F(t0)
    for n, c2, c3, c4, c5, c6, c7 in T:
        c2v = F(c2)
        fs.append(pn * (c2v - pt) / (add * (BOIL - c2v)))      # weight w of the hot part: x = (a m + w b n)/(a + w b)
        pn, pt = n, F(c4)
print("weight of the hot part from C.II: %.4f to %.4f (8/11 = %.4f)" % (min(fs), max(fs), 8 / 11))
check(round(float(min(fs)), 4) == 0.7254 and round(float(max(fs)), 4) == 0.7292 and 0.7254 < 8 / 11 < 0.7292, "0.7254 to 0.7292 around 8/11")
check(sum(1 for r in T2 if float(r[2]) > 0) == 10 and sum(1 for r in T2 if float(r[2]) < 0) == 10, "Table II: 10 plus, 10 minus")
# the three columns against the thermometer readings (C.IV): how far each lies from it, over the 30 rows
c3 = [F(r[2]) for r in T1 + T2]; c4 = [F(r[3]) for r in T1 + T2]; c5 = [F(r[4]) for r in T1 + T2]; c7 = [F(r[6]) for r in T1 + T2]
d7 = [abs(a - b) for a, b in zip(c7, c4)]
print("C.V: all positive %s; %.2f to %.2f; mean %.3f" % (all(x > 0 for x in c5), min(c5), max(c5), sum(c5) / 30))
print("C.III: %d plus, %d minus; largest |C.III| %.2f; mean |C.III| %.3f" % (sum(1 for x in c3 if x > 0), sum(1 for x in c3 if x < 0), max(abs(x) for x in c3), sum(abs(x) for x in c3) / 30))
print("|C.III| < C.V in %d of 30 rows" % sum(1 for a, b in zip(c3, c5) if abs(a) < b))
print("C.VII - C.IV: above in %d, equal in %d, below in %d; mean %.3f; largest %.2f; |C.VII - C.IV| < |C.III| in %d rows" % (
    sum(1 for a, b in zip(c7, c4) if a > b), sum(1 for a, b in zip(c7, c4) if a == b), sum(1 for a, b in zip(c7, c4) if a < b), sum(d7) / 30, max(d7), sum(1 for a, b in zip(d7, c3) if a < abs(b))))
check(all(x > 0 for x in c5) and min(c5) == F(39, 100) and max(c5) == 8 and round(float(sum(c5) / 30), 3) == 2.841, "C.V: 30 of 30 above 0; 0.39 to 8.00; mean 2.841")
check(sum(1 for x in c3 if x > 0) == 20 and sum(1 for x in c3 if x < 0) == 10 and max(abs(x) for x in c3) == F(14, 5) and round(float(sum(abs(x) for x in c3) / 30), 3) == 1.114, "C.III: 20 plus, 10 minus; largest 2.80; mean 1.114")
check(sum(1 for a, b in zip(c3, c5) if abs(a) < b) == 27, "|C.III| < C.V in 27 of 30 rows")
check(sum(1 for a, b in zip(c7, c4) if a > b) == 28 and sum(1 for a, b in zip(c7, c4) if a == b) == 1 and sum(1 for a, b in zip(c7, c4) if a < b) == 1 and round(float(sum(d7) / 30), 3) == 1.618 and max(d7) == F(19, 5) and sum(1 for a, b in zip(d7, c3) if a < abs(b)) == 6, "C.VII: 28 above, 1 equal, 1 below the reading; mean 1.618; largest 3.80; closer than C.II in 6 rows")
# rows of C.VII (weight 1 1/2 at the previous C.IV) and the count above the (d) bound of the printed C.VI
exact7 = [r["n"] for r in R1 + R2 if abs(r["c7r"] - r["c7"]) <= F(1, 100)]
print("C.VII agrees to 0.01 in rows", exact7, "; Table I differences (recomputed - printed):", {r["n"]: round(float(r["c7r"] - r["c7"]), 2) for r in R1 if abs(r["c7r"] - r["c7"]) > F(1, 100)})
check(exact7 == [5, 6, 8, 12, 13] and {r["n"]: round(float(r["c7r"] - r["c7"]), 2) for r in R1 if abs(r["c7r"] - r["c7"]) > F(1, 100)} == {7: 0.06, 9: 1.38, 10: 0.13, 11: 0.06, 14: -0.32}, "C.VII: Table I rows 5, 6, 8, 12, 13 agree to 0.01; others 0.06, 1.38, 0.13, 0.06, -0.32")
n6 = sum(1 for r in rows if abs(r["c6r"] - r["c6"]) > F(5, 1000))
print("rows where recomputed C.VI differs from the printed by more than 0.005 (the (d) bound):", n6, "of 30")
check(n6 == sum(1 for r in rows if abs(r["c6r"] - r["c6"]) > F(5, 1000)) and 0 < n6 < 30, "count of rows above the (d) bound printed")
# the C. III column is |C.II - C.IV|
check(all(abs(abs(F(r[1]) - F(r[3])) - abs(F(r[2]))) <= F("0.011") for r in T1 + T2), "C.III = |C.II - C.IV| to 0.011")

# ---------------------------------------------------------------- Richmann Exp. III to VI (pp. 170-171)
section("§E Richmann Exp. III to VI")
mean_ = lambda a, m, b, n: (a * F(m) + b * F(n)) / (a + b)
exps = [("III", 24, 64, 12, 178, 100, 102, F(94) + F(2, 5)), ("IV", 1, 88, 1, 172, 126, 130, F(123) + F(7, 19)),
        ("V", 1, 77, 2, 156, 126, F(129) + F(2, 3), F(123) + F(22, 27)), ("VI", 2, 70, 1, 148, 94, 96, None)]
for nm, a, m, b, n, obs, pr_r, pr_k in exps:
    R = mean_(a, m, b, n)
    K = F(11 * a * m + 8 * b * n, 11 * a + 8 * b)
    print("Exp %s: masses %d at %d and %d at %d; observed %s; Richmann mean %s = %.2f (obs - mean %s); Krafft %s = %.2f" % (
        nm, a, m, b, n, obs, R, float(R), obs - R, K, float(K)))
    check(R == pr_r, "Exp %s mean %s" % (nm, pr_r))
    if pr_k is not None:
        check(K == pr_k, "Exp %s Krafft %s" % (nm, pr_k))
check([obs - mean_(a, m, b, n) for nm, a, m, b, n, obs, p1, p2 in exps] == [-2, -4, F(-11, 3), -2], "obs - mean: -2, -4, -3 2/3, -2")
K6 = F(11 * 2 * 70 + 8 * 148, 11 * 2 + 8)
check(K6 == F(2724, 30) == F(454, 5) and K6 == F("90.8"), "Exp. VI Krafft: 2724/30 = 90 4/5 = 90.8")
check(F(4, 25) == F("0.16") and F(4, 5) - F(4, 25) == F(16, 25), "printed 4/25 against computed 4/5: differ by 16/25 = 0.64")
check(F(20, 25) == F(4, 5), "4/5 = 20/25")
check(abs(94 - K6) == F(16, 5) and abs(94 - F(90) - F(4, 25)) == F(384, 100), "observed 94 minus Krafft: 3.2; minus the printed 90 4/25: 3.84")
# Exp. IV with Krafft: 11*88 + 8*172 = 2344; /19 = 123 7/19
check(F(11 * 88 + 8 * 172, 19) == F(2344, 19) and F(2344, 19) == 123 + F(7, 19), "Exp. IV Krafft 2344/19")
# observed lies below Richmann's mean and above Krafft's value in III to V
for nm, a, m, b, n, obs, p1, p2 in exps[:3]:
    check(p2 < obs < mean_(a, m, b, n), "Exp %s: Krafft < observed < mean" % nm)
check(94 > K6 and 94 < F(96), "Exp VI: Krafft below observed below mean")

# Richmann's inference (p. 172, section 7): about 4 degrees "escaped" in IV and V, 2 in VI and III. Air at 66 (p. 170).
AIR = 66
short = {nm: mean_(a, m, b, n) - obs for nm, a, m, b, n, obs, p1, p2 in exps}
exc66 = {nm: F(obs - AIR) for nm, a, m, b, n, obs, p1, p2 in exps}
print("shortfall of the observed degree below his mean:", {k: float(v) for k, v in short.items()})
print("excess of the observed degree over the air (66):", {k: float(v) for k, v in exc66.items()})
print("shortfall / excess:", {k: round(float(short[k] / exc66[k]), 4) for k in short})
check(short == {"III": 2, "IV": 4, "V": F(11, 3), "VI": 2} and exc66 == {"III": 34, "IV": 60, "V": 60, "VI": 28}, "shortfalls 2, 4, 3 2/3, 2 on excesses 34, 60, 60, 28")
rt = [float(short[k] / exc66[k]) for k in short]
check(round(min(rt), 4) == 0.0588 and round(max(rt), 4) == 0.0714, "shortfall/excess lies between 0.0588 and 0.0714")
check(sorted(short, key=lambda k: -short[k])[:2] == ["IV", "V"] and sorted(exc66, key=lambda k: -exc66[k])[:2] == ["IV", "V"], "the two largest shortfalls are in the two hottest mixtures (IV, V)")
# (3.99) each observed degree o moves by its (d) bound 1/2 degree; the ratio (m - o)/(o - 66) has the observed degree in the shortfall and in the excess
obsd = {k: exc66[k] + AIR for k in short}
meanR = {k: short[k] + obsd[k] for k in short}
iv = {k: sorted([(meanR[k] - (obsd[k] + sg)) / ((obsd[k] + sg) - AIR) for sg in (F(-1, 2), F(1, 2))]) for k in short}
print("(3.99) intervals:", {k: (round(float(v[0]), 4), round(float(v[1]), 4)) for k, v in iv.items()})
check({k: (round(float(v[0]), 4), round(float(v[1]), 4)) for k, v in iv.items()} == {"III": (0.0435, 0.0746), "IV": (0.0579, 0.0756), "V": (0.0523, 0.0700), "VI": (0.0526, 0.0909)}, "(3.99) the four intervals of (m - o)/(o - 66) for o +- 1/2")
lo = max(v[0] for v in iv.values()); hi = min(v[1] for v in iv.values())
check(round(float(lo), 4) == 0.0579 and round(float(hi), 4) == 0.0700 and lo < hi, "(3.99) common part 0.0579 to 0.0700")
# Richmann p. 172: observed above Krafft's value, in the order IV > V, and V < VI < III
kv = {nm: F(11 * a * m + 8 * b * n, 11 * a + 8 * b) for nm, a, m, b, n, obs, p1, p2 in exps}
over = {nm: obs - kv[nm] for nm, a, m, b, n, obs, p1, p2 in exps}
print("observed minus Krafft's value:", {k: round(float(v), 2) for k, v in over.items()})
check(over["IV"] > over["V"] and over["V"] < over["VI"] < over["III"], "excess over Krafft: IV > V; V < VI < III (the three statements of p. 172)")

# ---------------------------------------------------------------- Boerhaave
section("§B Boerhaave's half-difference")
check(F(172 - 88, 2) == 42 and 42 < 88, "(n - m)/2 = 42 for 88 and 172, below both parts")
check(F(212 - 32, 2) == 90 and F(212 + 32, 2) == 122 and 122 - 32 == 90, "212 and 32: half-difference 90; mean 122; mean minus 32 = 90")
check(F(88) + F(172 - 88, 2) == 130 and mean_(1, 88, 1, 172) == 130, "equal masses: m + (n-m)/2 = mean = 130")
check(F(172 - 88, 2) == 42 and F(130) - 88 == 42, "the mean exceeds the cold part by 42")
check(126 - 88 == 38 and 130 - 88 == 42, "Exp. IV: rise observed 38; rise by the mean 42")

# ---------------------------------------------------------------- Exp. IX (p. 184, rows 10 to 42)
section("§X Richmann Exp. IX")
# n, minutes, observed, air, calc printed, diff printed   (diff = calc - observed; checked below)
IX = [(10, 50, F("110.5"), F(20), F("111"), F("0.50")), (11, 55, F("105.5"), F(20), F("106.4"), F("0.90")), (12, 60, F("101.25"), F(20), F("101.58"), F("0.33")),
      (13, 65, F("96.25"), F(20), F("97.5"), F("1.25")), (14, 70, F("93"), F("20.5"), F("92.8"), F("-0.20")), (15, 75, F("89.5"), F("20.5"), F("88.73"), F("-0.77")),
      (16, 80, F("86"), F(21), F("84.91"), F("-1.09")), (17, 85, F("83"), F(21), F("81.30"), F("-1.70")), (18, 90, F("79.75"), F(21), F("77.90"), F("-1.85")),
      (19, 95, F("76"), F(21), F("74.67"), F("-1.33")), (20, 100, F("73.5"), F(21), F("71.64"), F("-1.86")), (21, 105, F("71.25"), F(21), F("68.77"), F("-2.48")),
      (22, 110, F("68.75"), F("21.25"), F("66.06"), F("-2.69")), (23, 115, F("66.25"), F("21.25"), F("63.49"), F("-2.76")), (24, 120, F("64"), F("21.25"), F("61.09"), F("-2.91")),
      (25, 125, F("62"), F("21.25"), F("58.80"), F("-3.20")), (26, 130, F("60"), F("21.25"), F("56.65"), F("-3.35")), (27, 135, F("58"), F("21.75"), F("54.61"), F("-3.39")),
      (28, 140, F("56.5"), F("21.75"), F("52.69"), F("-3.81")), (29, 145, F("55.5"), F("22"), F("50.86"), F("-4.64")), (30, 150, F("53.5"), F("22"), F("49.15"), F("-4.35")),
      (31, 155, F("52"), F("22"), F("47.53"), F("-4.47")), (32, 160, F("50.25"), F("22"), F("46.00"), F("-4.25")), (34, 170, F("48"), F("21.75"), F("43.19"), F("-4.81")),
      (36, 180, F("45.5"), F("20.5"), F("40.69"), F("-4.81")), (38, 190, F("41.5"), F("20.5"), F("38.40"), F("-3.10")), (42, 210, F("34.2"), F(19), F("34.41"), F("0.21"))]
IX0 = [(1, 5, F(173), F("19.25"), None, None), (2, 10, F("164.25"), F("19.25"), F("164.5"), F("0.25")), (3, 15, F("155.5"), F("19.25"), F("156.4"), F("0.90")),
       (4, 20, F(148), F("19.25"), F("148.9"), F("0.90")), (5, 25, F(141), F("19.25"), F("141.7"), F("0.70")), (6, 30, F(134), F("19.25"), F("134.9"), F("0.90")),
       (7, 35, F("127.25"), F("19.75"), F("128.5"), F("1.25")), (8, 40, F("121.5"), F(20), F("122.5"), F("1.00")), (9, 45, F(116), F(20), F("116.9"), F("0.90"))]
check(len(IX0) == 9 and all(r[1] == 5 * r[0] for r in IX0), "p. 183: rows 1 to 9")
check(all(r[4] - r[2] == r[5] for r in IX0[1:]), "p. 183: printed diff = calc - observed in rows 2 to 9")
check(len(IX) == 27 and all(r[1] == 5 * r[0] for r in IX), "27 printed rows; minutes = 5 n")
check(all(r[4] - r[2] == r[5] for r in IX), "printed diff = printed calc - observed in all 27 rows")
check(F(1, 5) == F("0.2") and F("34.41") - F("0.21") == F("34.2"), "row 42: the fraction is 1/5 (34.41 - 0.21 = 34.20)")
# the two constants come from the first reading: start 182 in air 20, first reading 173 at 5 min (p. 183, section 15)
a_, b_ = F(182) - 20, F(182) - 173
check((a_, b_) == (162, 9), "a = 182 - 20 = 162; b = 182 - 173 = 9, from the first reading")
check(a_ - b_ + 20 == 173, "the law reproduces the first reading by construction")
exc = lambda n: (a_ - b_) ** n / a_ ** (n - 1)
for n in (10, 20, 30, 42):
    print("n = %d: excess %.4f; +20 = %.2f; +19 = %.2f" % (n, float(exc(n)), float(exc(n)) + 20, float(exc(n)) + 19))
check(round(float(exc(10)) + 20, 2) == 111.47 and round(float(exc(20)) + 20, 2) == 71.65 and round(float(exc(30)) + 20, 2) == 49.16, "111.47, 71.65, 49.16")
check(round(float(exc(42)) + 20, 2) == 34.69 and round(float(exc(42)) + 19, 2) == 33.69, "n = 42: 34.69 (air 20) or 33.69 (air 19)")
pr = {r[0]: r[4] for r in IX}
check(abs(float(exc(10)) + 20 - 111) > 0.46 and round(float(exc(10)) + 20 - 111, 2) == 0.47, "n = 10: 0.47")
check(round(float(exc(20)) + 20 - 71.64, 2) == 0.01 and round(float(exc(30)) + 20 - 49.15, 2) == 0.01 and round(float(exc(42)) + 20 - 34.41, 2) == 0.28, "0.01, 0.01, 0.28")
# the printed 'calc' column against the law with a = 162, b = 9 and constant air 20 (all 27 rows)
dev = [(r[0], float(exc(r[0])) + 20 - float(r[4])) for r in IX]
big = [d for d in dev if abs(d[1]) > 0.02]
print("rows where law (a=162, b=9, air 20) differs from the printed calc by more than 0.02: %d of %d; largest %.2f at n = %d" % (
    len(big), len(dev), max(abs(d[1]) for d in dev), max(dev, key=lambda d: abs(d[1]))[0]))
print("  differences (recomputed - printed calc):", ", ".join("%d: %+.2f" % d for d in dev))
far = [d[0] for d in dev if abs(d[1]) > 0.025]
print("rows differing by more than 0.025:", far, "; within 0.025:", len(dev) - len(far), "of", len(dev))
check(far == [10, 13, 38, 42] and len(dev) - len(far) == 23, "the printed calc follows the law to 0.025 in 23 of 27 rows; not in n = 10, 13, 38, 42")
check(round(dev[3][1], 2) == -0.44 and round([d for d in dev if d[0] == 38][0][1], 2) == 0.06, "n = 13: -0.44; n = 38: +0.06")
# observed minus the law (air 20)
dobs = [(r[0], float(r[2]) - (float(exc(r[0])) + 20)) for r in IX]
print("observed - law (air 20): n=10 %+.2f, n=20 %+.2f, n=30 %+.2f, n=42 %+.2f; largest %+.2f at n = %d" % (
    dobs[0][1], [d for d in dobs if d[0] == 20][0][1], [d for d in dobs if d[0] == 30][0][1], dobs[-1][1],
    max(dobs, key=lambda d: abs(d[1]))[1], max(dobs, key=lambda d: abs(d[1]))[0]))
check(max(dobs, key=lambda d: abs(d[1]))[0] in (34, 36), "the observed minus law is largest at n = 34 or 36")
dev0 = [(r[0], float(exc(r[0])) + 20 - float(r[4])) for r in IX0[1:]]
print("rows 2 to 9, law (air 20) minus printed calc:", ", ".join("%d: %+.2f" % d for d in dev0))
check(max(abs(d[1]) for d in dev0) < 0.085 and round(max(abs(d[1]) for d in dev0), 2) == 0.08, "rows 2 to 9: the law (air 20) differs from the printed calc by at most 0.08")
obs0 = [(r[0], float(r[2]) - float(r[4])) for r in IX0[1:]]
check(all(r[2] < r[4] for r in IX0[1:]), "rows 2 to 9: observed below calc in every row")
allr = IX0[1:] + IX
check(len(allr) == 35 and sum(1 for r in allr if r[4] > r[2]) == 13 and sum(1 for r in allr if r[4] < r[2]) == 22, "35 rows with a calc: calc above observed in 13 (rows 2-13 and 42), below in 22 (rows 14-38)")
check(F(153, 162) == F(17, 18) and close(F(17, 18), 0.9444, 0.0001), "153/162 = 17/18 = 0.9444")

# ---------------------------------------------------------------- calendar
section("§C Calendar and ages")
check(datetime.date(1753, 7, 26) + datetime.timedelta(days=11) == datetime.date(1753, 8, 6), "26 July 1753 OS = 6 Aug 1753 NS")
check(datetime.date(1744, 10, 19) + datetime.timedelta(days=11) == datetime.date(1744, 10, 30), "19 Oct 1744 OS = 30 Oct 1744 NS (if Old Style)")
check(1740 - 1739 == 1 and 1750 - 1744 == 6, "1739 before 1740; 1744 six years before 1750")
check(1744 - 1711 == 33 and 1753 - 1711 == 42 and 1753 - 1744 == 9 and 1750 - 1744 == 6, "Richmann: 33 in 1744; 42 at death (26 July 1753, born 11 July 1711); 9 years from 1744 to 1753")
import math
kap = math.log(18 / 17) / 5
print("kappa = ln(18/17)/5 = %.5f per minute; 1/kappa = %.1f min" % (kap, 1 / kap))
check(round(kap, 5) == 0.01143 and round(1 / kap, 1) == 87.5 and round(math.log(2) / kap, 1) == 60.6, "kappa 0.01143 per minute; 87.5 min; 60.6 min")
# Exp. IX: the law with the air column of the row (instead of the constant 20): observed minus law
rowair = [(r[0], float(r[2]) - (float(exc(r[0])) + float(r[3]))) for r in IX]
mx = max(rowair, key=lambda d: abs(d[1]))
print("observed minus law with the printed air of each row: largest %+.2f at n = %d; n = 10 %+.2f, 20 %+.2f, 30 %+.2f, 42 %+.2f" % (
    mx[1], mx[0], dict(rowair)[10], dict(rowair)[20], dict(rowair)[30], dict(rowair)[42]))
print("printed air column: %s to %s; rows with air 20 exactly: %d of 27" % (min(r[3] for r in IX), max(r[3] for r in IX), sum(1 for r in IX if r[3] == 20)))
check(min(r[3] for r in IX) == 19 and max(r[3] for r in IX) == 22, "air column of rows 10 to 42 runs from 19 to 22")
# selected rows of Exp. IX for the table of ep35.md: n, minutes, observed, air, printed calc, printed diff, law (a = 162, b = 9, air 20), observed - law
def fr(x):
    x = F(x); w, r = divmod(x, 1)
    if x == F(171, 5):
        return "34\u2155"
    return str(w) + {0: "", 1: "\u00bc", 2: "\u00bd", 3: "\u00be"}.get(int(r * 4), "") if (r * 4).denominator == 1 else "%.2f" % float(x)
print("| n | min | observed | air | printed calc | printed diff | law | observed - law |")
for r in IX0 + IX:
    if r[0] in (1, 2, 5, 9, 10, 13, 20, 30, 36, 38, 42):
        lw = float(exc(r[0])) + 20
        print("| %d | %d | %s | %s | %s | %s | %.2f | %+.2f |" % (r[0], r[1], fr(r[2]), fr(r[3]), "" if r[4] is None else ("%.2f" % float(r[4])).rstrip("0").rstrip("."), "" if r[5] is None else "%+.2f" % float(r[5]), lw, float(r[2]) - lw))
check(round(4.80 / 0.125, 1) == 38.4, "4.80 is 38.4 times the (d) bound 1/8 of a reading in quarters")
# Exp. IX: observed minus law (air 20), rows 2 to 13 and rows 14 to 38
od = {r[0]: float(r[2]) - (float(exc(r[0])) + 20) for r in IX0[1:] + IX}
r2_13 = [od[n] for n in range(2, 14)]; r14_38 = [od[r[0]] for r in IX if 14 <= r[0] <= 38]
first1 = min(n for n in od if n >= 14 and od[n] > 1.0)
print("rows 2 to 13: observed minus law from %+.2f to %+.2f; rows 14 to 38: %+.2f to %+.2f; first row above +1: %d" % (min(r2_13), max(r2_13), min(r14_38), max(r14_38), first1))
check(round(min(r2_13), 2) == -1.33 and max(r2_13) < 0 and round(min(r14_38), 2) == 0.22 and round(max(r14_38), 2) == 4.80 and first1 == 16 and all(x > 0 for x in r14_38), "rows 2-13 below the law by 0.25 to 1.33; rows 14-38 above it, 0.22 to 4.80, above 1 from row 16")
check(F(210) / F(175, 2) == F(12, 5) and round(float(F(1, 8) / 162), 4) == 0.0008, "210 min = 2.4 time constants; (1/8)/162 = 0.0008")
check(max(r[3] for r in IX0 + IX) - min(r[3] for r in IX0 + IX) == 3, "air column spans 3 degrees (19 to 22)")
print("\nep35_numbers.py: %d checks" % N)
print("PASS")
