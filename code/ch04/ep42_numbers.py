# code/ch04/ep42_numbers.py -- episode 4.2 of chapter 4 (ch04/ep42.md): the pressure of steam: the premise of the ratios,
# Watt's digester points and Tables I and IV, Robison's table (p. 29), Southern's formula and tables (pp. 170 to 172).
# Printed data: Robison/Watt 1822 vol. II pp. 29, 30, 32, 34 (page images seen) and vol. I (Appendix) pp. 169 to 172, 174 (images seen).
# NIST data (saturated water, accessed 2026-12-11) are cut from code/ch04/units.py between NIST-BEGIN and NIST-END.
# A comparison with NIST is [comparison by this book] and an end check, never the choice of a value.
# Run from ROOT:  python -X utf8 code/ch04/ep42_numbers.py     It prints PASS at the end.
import bisect
import math
import pathlib
from fractions import Fraction as F

import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


src = pathlib.Path(__file__).with_name("units.py").read_text(encoding="utf8")
blk = src.split("# NIST-BEGIN")[1].split("# NIST-END")[0]
ns = {}
exec(blk[blk.index("\nNIST = "):], ns)
NIST, NIST_P = ns["NIST"], ns["NIST_P"]
INHG = 6894.757 / 3386.38                      # inches of mercury per psi (NIST SP 811: 6894.757 Pa; 3386.38 Pa at 32 F)


def p_sat(T):
    """NIST saturation pressure in inches of mercury; log-linear between integer degrees (<= 300 F), linear in the sparse table above."""
    if T <= 300:
        a = int(T // 1)
        f = T - a
        if f == 0:
            return NIST_P[a] * INHG
        return math.exp(math.log(NIST_P[a]) * (1 - f) + math.log(NIST_P[a + 1]) * f) * INHG
    ks = sorted(NIST)
    i = bisect.bisect_left(ks, T)
    a, b = ks[i - 1], ks[i]
    return (NIST[a][0] + (NIST[b][0] - NIST[a][0]) * (T - a) / (b - a)) * INHG


KS = sorted(NIST)
PS = [p_sat(T) for T in KS]


def T_sat(p):
    i = bisect.bisect_left(PS, p)
    a, b = KS[i - 1], KS[i]
    return a + (b - a) * (p - PS[i - 1]) / (PS[i] - PS[i - 1])


check(close(INHG, 2.03602, 1e-4) and close(30 / INHG, 14.7344, 1e-3), "1 psi = 2.036 inHg; 30 inHg = 14.73 lb on the square inch")
check(close(p_sat(212), 29.96, 0.01), "NIST saturation pressure at 212 F is 29.96 inHg (14.7147 psia)")

# ------------------------------------------------------------------
section("A. (4.30a) Robison's table, p. 29 (page image seen)")
ROB = {40: 0.1, 50: 0.2, 60: 0.35, 70: 0.55, 80: 0.82, 90: 1.18, 100: 1.6, 110: 2.25, 120: 3.0, 130: 3.95, 140: 5.15, 150: 6.72,
       160: 8.65, 170: 11.05, 180: 14.05, 190: 17.85, 200: 22.62, 210: 28.65, 220: 35.8, 230: 44.5, 240: 54.9, 250: 66.8, 260: 80.3,
       270: 94.1, 280: 105.9}
rr = {T: e / p_sat(T) for T, e in ROB.items()}
print({T: round(v, 3) for T, v in rr.items()})
check(len(ROB) == 25 and close(rr[40], 0.403, 5e-4) and close(rr[150], 0.886, 5e-4) and close(rr[210], 0.995, 5e-4)
      and close(rr[220], 1.022, 5e-4) and close(rr[260], 1.112, 5e-4), "(4.30a) Robison / NIST: 0.403 at 40 F, 0.886 at 150, 0.995 at 210, 1.022 at 220, 1.112 at 260")
check(sum(1 for v in rr.values() if v < 1) == 18 and close(max(rr.values()), 1.112, 5e-4), "(4.30a) 18 of the 25 rows are below NIST; the largest ratio is 1.112 (at 260 F)")
check(close(rr[270], 1.103, 5e-4) and close(rr[280], 1.056, 5e-4), "(4.30a) rows at 270 and 280 F: 1.103 and 1.056")

# ------------------------------------------------------------------
section("B. (4.31) Table IV, p. 34 (page image seen): 36 rows, 213 to 272.5 F, 30 to 82 inches")
IV = {213: 30, 215: 31, 217: 32, 219: 33, 220.5: 34, 222: 35, 223.5: 36, 225: 37, 226.5: 38, 228: 39, 229.5: 40, 231: 41, 232.5: 42,
      234: 43, 235: 44, 236.5: 45, 237.5: 46, 238.5: 47, 240: 49, 242.5: 50, 244.5: 52, 247: 54, 248.5: 56, 250.5: 58, 252.5: 60,
      255: 62, 257: 64, 259: 66, 261: 68, 262.5: 70, 264.5: 72, 266.5: 74, 268: 76, 269.5: 78, 271: 80, 272.5: 82}
check(len(IV) == 36 and sorted(IV.values()) == list(IV.values()), "(4.31) 36 rows in increasing order")
ivr = [e / p_sat(T) for T, e in IV.items()]
dT = [T - T_sat(e) for T, e in IV.items()]
print("Table IV / NIST: min %.3f max %.3f mean %.3f ; printed heat minus NIST heat: min %.2f max %.2f mean %.2f F" % (
    min(ivr), max(ivr), sum(ivr) / 36, min(dT), max(dT), sum(dT) / 36))
check(close(min(ivr), 0.919, 5e-4) and close(max(ivr), 0.982, 5e-4) and close(sum(ivr) / 36, 0.945, 5e-4), "(4.31) Table IV / NIST: 0.919 to 0.982, mean 0.945")
check(all(0.9 < v < 1 for v in ivr), "(4.31) every one of the 36 rows is below NIST")
print("  dT exact: %.3f %.3f %.3f" % (min(dT), max(dT), sum(dT) / 36))
check(close(min(dT), 0.93, 0.01) and close(max(dT), 5.06, 0.01) and close(sum(dT) / 36, 3.21, 0.01), "(4.31) the printed heat is 0.93 to 5.06 F above the NIST heat for the same pressure; mean 3.21 F")
# method (d): half of the last printed digit of the pressure (whole inches: 0.5 inch) and of the heat (half a degree: 0.25 F)
rel_p = [0.5 / e for e in IV.values()]
dlnp_dT = (math.log(p_sat(272.5)) - math.log(p_sat(213))) / (272.5 - 213)
print("rounding bound on e: %.4f to %.4f of e ; d ln p / dT mean over the table %.4f per F" % (min(rel_p), max(rel_p), dlnp_dT))
check(close(max(rel_p), 0.0167, 5e-4) and close(min(rel_p), 0.0061, 5e-4), "(4.31) method (d): half an inch is 1.7 per cent of 30 inches and 0.6 per cent of 82")
check(close(0.25 * dlnp_dT, 0.0049, 5e-4) and (1 - max(ivr)) > 0.25 * dlnp_dT + max(rel_p) * 0 and (1 - max(ivr)) > rel_p[-1], "(4.31) the gap of the best row (1.8 per cent) exceeds the rounding bound of the pressure at 82 in. and of the heat")
ivd = {T: e for T, e in IV.items()}


def iv_at(T):
    ks = sorted(ivd)
    i = bisect.bisect_left(ks, T)
    a, b = ks[i - 1], ks[i]
    return ivd[a] + (ivd[b] - ivd[a]) * (T - a) / (b - a)


# ------------------------------------------------------------------
section("C. (4.34) the digester of 1764-5 (p. 30, image seen): open tube and sealed tube")
ATM = 29.9                                      # [assumption] inches of mercury; Watt prints no barometer for these days
OPEN = ((236, 15), (252, 30))
SEALED = ((252, 29.5), (264, 75.5), (292, 110.5))
for T, e in OPEN + SEALED:
    print("  %d F %5.1f in: total %.3f above-atmosphere %.3f of NIST %.2f" % (T, e, e / p_sat(T), (e + ATM) / p_sat(T), p_sat(T)))
check(close(OPEN[0][1] / p_sat(236), 0.317, 5e-4) and close(OPEN[1][1] / p_sat(252), 0.477, 5e-4), "(4.34) read as total pressure the open-tube points are 0.317 and 0.477 of NIST")
check(close((OPEN[0][1] + ATM) / p_sat(236), 0.949, 5e-4) and close((OPEN[1][1] + ATM) / p_sat(252), 0.952, 5e-4) and close((SEALED[0][1] + ATM) / p_sat(252), 0.944, 5e-4),
      "(4.34) read as above the atmosphere: 0.949, 0.952, and 0.944 for the sealed point at 252 F")
check(close(SEALED[1][1] / p_sat(264), 0.978, 5e-4) and close(SEALED[2][1] / p_sat(292), 0.914, 5e-4)
      and close((SEALED[1][1] + ATM) / p_sat(264), 1.365, 5e-4) and close((SEALED[2][1] + ATM) / p_sat(292), 1.161, 5e-4), "(4.34) sealed points at 264 and 292 F: total 0.978, 0.914; above 1.365, 1.161")
# the open tube has its upper end open to the air (p. 30): the column is the steam pressure minus the atmosphere, so it reads 'above'
for T, e in OPEN:
    tot = e + ATM
    print("  Table IV at %d F: %.2f in; digester open tube (above + atmosphere): %.1f in" % (T, iv_at(T), tot))
check(close(iv_at(236), 44.67, 0.01) and close(iv_at(252), 59.5, 0.01), "(4.34) Table IV interpolated at 236 F and 252 F: 44.67 and 59.5 in.")
check(abs(15 + ATM - iv_at(236)) < 0.5 and abs(30 + ATM - iv_at(252)) < 0.5 and abs(29.5 + ATM - iv_at(252)) < 0.5,
      "(4.34) the 'above' readings of the 1764-5 points, plus 29.9, lie within 0.5 inch of Table IV at 236 F and 252 F")
check(abs(75.5 - iv_at(264)) < 6 and abs(75.5 + ATM - iv_at(264)) > 30 and iv_at(264) < 75.5 < 1.06 * iv_at(264), "(4.34) the sealed point at 264 F is 5.6 per cent above Table IV read as total and 30 inches too high read as above")
for atm in (29.4, 30.0):
    check(abs(30 + atm - iv_at(252)) < 1.0, "(4.34) the choice of the atmosphere 29.4 to 30.0 does not change the agreement beyond 1 inch")

# ------------------------------------------------------------------
section("D. (4.33) Table I, p. 32 (page image seen), and the 0.2 inch of p. 33 to 34")
TI = ((55, 0.15), (74, 0.65), (95, 1.30), (118, 2.68), (135, 4.53), (153, 7.325), (172, 11.95), (189, 18.45), (196.5, 21.26))
r0 = [e / p_sat(T) for T, e in TI]
r1 = [(e + 0.2) / p_sat(T) for T, e in TI]
print("Table I / NIST", [round(v, 3) for v in r0], "\n with +0.2", [round(v, 3) for v in r1])
check(close(min(r0), 0.344, 5e-4) and close(max(r0), 0.990, 5e-4) and close(min(r1), 0.802, 5e-4) and close(max(r1), 1.003, 5e-4), "(4.33) Table I / NIST 0.344 to 0.990; with 0.2 inch added 0.802 to 1.003")
check(close(r1[1], 1.003, 5e-4) and close(r1[2], 0.902, 5e-4) and close(r1[3], 0.882, 5e-4) and close(r1[4], 0.914, 5e-4), "(4.33) with 0.2 added: 1.003 at 74 F; 0.902, 0.882, 0.914 at 95, 118, 135 F")
# method (d) on the first row: 0.15 printed to 0.01 -> bound 0.005 of 0.15 is 3.3 per cent; the offset 0.2 is 133 per cent of 0.15
check(close(0.005 / 0.15, 0.0333, 5e-4) and close(0.2 / 0.15, 1.3333, 5e-4), "(4.33) the offset of 0.2 inch is 1.33 times the first row, 0.15 inch")
# the same offset added to a gauge that reads the total: what constant offset would close each row?
need = [p_sat(T) - e for T, e in TI]
print("offset that would make each row equal NIST:", [round(v, 3) for v in need])
check(max(need) - min(need) > 0.5 and close(need[0], 0.286, 5e-3), "(4.33) no single offset closes all nine rows: the offsets needed range over more than 0.5 inch")

# ------------------------------------------------------------------
section("E. (4.30), (4.32) the premise of the ratios, tested as two readings")
x, T0, h, r = sp.symbols("x T0 h r", positive=True)
# reading 1: one ratio per equal step of heat (a geometrical progression of the elasticities for an arithmetical progression of heats)
# p(T0 + k h) = p0 r^k, so ln p is linear in T
p0, T = sp.symbols("p0 T", positive=True)
pr = p0 * r ** ((T - T0) / h)
check(sp.simplify(sp.diff(sp.log(pr), T, 2)) == 0, "(4.32) reading 1: ln p is linear in T, so p(T + h) / p(T) = r for every T")
check(sp.simplify(pr.subs(T, T0 + h) / pr.subs(T, T0) - r) == 0, "(4.32) reading 1: the ratio per step is r")
# NIST: the ratio per step of 10 F is not constant
step = {t: NIST_P[t + 10] / NIST_P[t] for t in (40, 100, 200, 250)}
print("NIST p(T+10)/p(T):", {t: round(v, 3) for t, v in step.items()})
check(close(step[40], 1.463, 5e-4) and close(step[100], 1.343, 5e-4) and close(step[200], 1.225, 5e-4) and close(step[250], 1.188, 5e-4)
      and step[40] > step[100] > step[200] > step[250], "(4.32) NIST p(T + 10)/p(T): 1.463, 1.343, 1.225, 1.188")
# reading 1 fitted to the two ends of Table IV and carried down to the low heats
r10 = (82 / 30) ** (10 / (272.5 - 213))
print("ratio per 10 F fitted to Table IV ends: %.4f" % r10)
check(close(r10, 1.1840, 5e-4), "(4.32) the ratio per 10 F that joins (213 F, 30 in.) and (272.5 F, 82 in.) is 1.184")
low = {T: 30 * r10 ** ((T - 213) / 10) for T in (100, 150, 55)}
print({T: (round(v, 2), round(v / p_sat(T), 2)) for T, v in low.items()})
check(close(low[150], 30 * r10 ** (-6.3), 1e-9) and close(low[150] / p_sat(150), 1.36, 0.01) and close(low[100] / p_sat(100), 2.30, 0.01) and close(low[55] / p_sat(55), 4.76, 0.01),
      "(4.32) carried to 150, 100 and 55 F, reading 1 gives 1.36, 2.30 and 4.76 times NIST")
# reading 2: Southern's law E = Theta^n / C: the ratio per step is ((Theta + h) / Theta)^n, which falls as Theta grows (as NIST does)
Th, n = sp.symbols("Theta n", positive=True)
ratio_s = ((Th + h) / Th) ** n
check(sp.simplify(sp.diff(ratio_s, Th) + n * h * (Th + h) ** (n - 1) / Th ** (n + 1)) == 0, "(4.32) reading 2: d/dTheta of ((Theta+h)/Theta)^n = - n h (Theta+h)^(n-1) / Theta^(n+1) < 0")
rs = lambda t: ((t + 62) / (t + 52)) ** 5.14                  # ratio per 10 F of the power law with Theta = t + 52
print("Southern's law, ratio per 10 F:", {t: round(rs(t), 3) for t in (40, 100, 200, 250)})
check(rs(40) > rs(100) > rs(200) > rs(250), "(4.32) Southern's law has a ratio per step that falls from 40 to 250 F")

# ------------------------------------------------------------------
section("F. (4.35) to (4.37) Southern's formula and tables (pp. 170 to 172, page images seen)")
CS = F(94250) * 10 ** 6
check(close(math.log10(float(CS)), 10.97428, 1e-5) and abs(math.log10(float(CS)) - 10.97427) < 2e-5, "(4.35) log10 m = 10.97428 against the printed 10.97427")


def south(t, c=CS, k=5.14, off=52.0):
    return (t + off) ** k / float(c) + 0.1


print("formula at 212 F: %.4f in." % south(212))
check(close(south(212), 29.800, 5e-4), "(4.35) the formula gives e = 29.800 inches at 212 F")
check(close(south(212) - 0.1, 29.700, 5e-4), "(4.35) E = Theta^5.14/C_S is 29.700 at 212 F; e = E + 0.1 is 29.800")
# the printed calculated column (p. 172): T, observed, calculated, difference (calculated minus observed)
P172 = {32: (None, 0.18, None), 42: (None, 0.25, None), 52: (None, 0.35, None), 62: (0.52, 0.50, -0.02), 72: (0.73, 0.71, -0.02), 82: (1.02, 1.01, -0.01),
        92: (1.42, 1.42, 0.00), 102: (1.95, 1.96, 0.01), 112: (2.65, 2.67, 0.02), 122: (3.57, 3.58, 0.01), 132: (4.68, 4.74, 0.06),
        142: (6.06, 6.20, 0.14), 152: (7.85, 7.99, 0.14), 162: (9.99, 10.19, 0.20), 172: (12.64, 12.86, 0.22), 182: (15.91, 16.08, 0.17),
        192: (None, 19.91, None), 202: (None, 24.45, None), 212: (29.80, 29.80, 0.00), 250.3: (59.60, 59.69, 0.09),
        293.4: (119.20, 118.32, -0.88), 343.6: (238.40, 237.60, -0.80)}
worst = max(abs(south(t) - c) for t, (o, c, dd) in P172.items())
print("formula minus printed calculated column: max %.3f in." % worst)
print({t: round(south(t) - c, 3) for t, (o, c, dd) in P172.items()})
check(max(abs(south(t) - c) for t, (o, c, dd) in P172.items() if t != 343.6) < 0.0051 and close(south(343.6) - 237.60, -0.026, 0.001),
      "(4.36) the formula reproduces the printed calculated column of p. 172 to 0.005 inch in 21 rows; at 343.6 F it gives 237.574 against the printed 237.60")
check(all(abs((c - o) - dd) < 0.0101 for t, (o, c, dd) in P172.items() if o is not None), "(4.36) the printed 'differences' are calculated minus observed in every row that has both")
# the constants of the second form (p. 172): T = t + 51.3, index 5.13, m = 87344e6, 212 read as boiling at 30 inches
check(close(math.log10(87344e6), 10.94123, 1e-5), "(4.36) log10 (87344 x 10^6) = 10.94123, as printed on p. 172")
south2 = lambda t: (t + 51.3) ** 5.13 / 87344e6 + 0.1
print("second form: 212 F -> %.4f ; 250.3 -> %.3f ; 293.4 -> %.3f ; 343.6 -> %.3f" % (south2(212), south2(250.3), south2(293.4), south2(343.6)))
check(close(south2(212), 30.0, 0.001) and close(south2(250.3), 60.114, 0.001) and close(south2(293.4), 119.181, 0.001) and close(south2(343.6), 239.292, 0.001),
      "(4.36) the second form of p. 172 gives 30.001 at 212 F (the boil at 30 inches), and 60.11, 119.18, 239.29 at 250.3, 293.4, 343.6 F")
# the low-pressure table of p. 171: three sets and a printed mean; the means against the observed column of p. 172
SL = {52: (None, 0.42, 0.40, 0.41), 62: (0.53, 0.52, 0.52, 0.52), 72: (0.73, 0.73, 0.73, 0.73), 82: (1.03, 1.02, 1.02, 1.02),
      92: (1.42, 1.41, 1.42, 1.42), 102: (1.98, 1.92, 1.95, 1.95), 112: (2.67, 2.63, 2.66, 2.55), 122: (3.58, 3.54, 3.58, 3.57),
      132: (4.68, 4.65, 4.72, 4.68), 142: (6.05, 6.00, 6.14, 6.06), 152: (7.86, 7.80, 7.89, 7.85), 162: (9.98, 9.96, 10.04, 9.99),
      172: (12.54, 12.72, 12.67, 12.64), 182: (16.01, 15.84, 15.88, 15.91)}
bad = []
for t, (a, b, c, mp) in SL.items():
    v = [q for q in (a, b, c) if q is not None]
    if abs(sum(v) / len(v) - mp) > 0.006:
        bad.append((t, round(sum(v) / len(v), 3), mp))
print("rows where the printed mean differs from the mean of the sets:", bad)
check([b[0] for b in bad] == [112] and abs(bad[0][1] - 2.653) < 5e-4, "(4.36) the printed mean of p. 171 differs from the mean of its sets only at 112 F (2.55 against 2.653)")
check(P172[112][0] == 2.65 and all(abs(P172[t][0] - SL[t][3]) < 0.006 for t in SL if t != 112 and t in P172 and P172[t][0] is not None), "(4.36) p. 172 prints the observed 2.65 at 112 F: the 2.55 of p. 171 is a misprint of the mean (2.653 from the sets)")
sr = [mp / p_sat(t) for t, (a, b, c, mp) in SL.items()]
print("Southern low table / NIST: %.3f to %.3f" % (min(sr), max(sr)))
check(close(min(sr), 0.921, 5e-4) and close(max(sr), 1.049, 5e-4), "(4.36) printed means over NIST: 0.921 to 1.049 (with the printed 2.55 at 112 F)")
sr2 = [(2.65 if t == 112 else mp) / p_sat(t) for t, (a, b, c, mp) in SL.items()]
check(min(sr2) == min(sr) or close(min(sr2), min(sr), 1e-9), "(4.36) the corrected 2.65 does not change the minimum")
xs, ys = [], []
for t, (a, b, c, mp) in SL.items():
    if t == 112:
        continue
    xs.append(math.log10(t + 52))
    ys.append(math.log10(mp - 0.1))
nn = len(xs)
mx, my = sum(xs) / nn, sum(ys) / nn
slope = sum((p - mx) * (q - my) for p, q in zip(xs, ys)) / sum((p - mx) ** 2 for p in xs)
print("fit of log10 E on log10 Theta, 13 rows: slope %.3f" % slope)
check(close(slope, 4.957, 5e-4), "(4.36) least-squares exponent over the 13 rows: 4.957 against 5.14")
fr = [south(t) / mp for t, (a, b, c, mp) in SL.items() if t != 112]
check(close(min(fr), 0.847, 5e-4) and close(max(fr), 1.022, 5e-4) and close(max(abs(south(t) - mp) for t, (a, b, c, mp) in SL.items() if t != 112), 0.224, 5e-4),
      "(4.36) formula over printed mean: 0.847 to 1.022; largest difference 0.224 inch")
# the fit with the four high points added (the formula was written for the whole range of the letter, 52 to 343.6 F)
xa, ya = list(xs), list(ys)
for t, e in ((212, 29.8), (250.3, 59.6), (293.4, 119.2), (343.6, 238.4)):
    xa.append(math.log10(t + 52))
    ya.append(math.log10(e - 0.1))
na = len(xa)
mxa, mya = sum(xa) / na, sum(ya) / na
slope_a = sum((p - mxa) * (q - mya) for p, q in zip(xa, ya)) / sum((p - mxa) ** 2 for p in xa)
print("fit with the 4 high points added (17 points): slope %.3f" % slope_a)
check(close(slope_a, 5.061, 5e-4), "(4.36) the same fit over the 13 low rows and the four high points gives the exponent 5.061, nearer to 5.14 than 4.957 is")
# the scatter of the three sets (method (b)) and the equivalent column of mercury of the 7 inches of water (p. 170)
sc = {t: (max(v for v in (a, b, c) if v is not None) - min(v for v in (a, b, c) if v is not None)) / mp for t, (a, b, c, mp) in SL.items() if t != 112}
print("range of the three sets over the mean, max:", max(sc, key=sc.get), round(max(sc.values()), 4))
check(close(max(sc.values()), 0.0488, 5e-4) and max(sc, key=sc.get) == 52, "(4.36) method (b): the range of the sets is at most 4.9 per cent of the mean (at 52 F)")
check(close(35 + 7 / 13.6, 35.5147, 5e-4) and 35 + 7 / 13.6 - 30 > 5.5, "(4.36) the suspended column of p. 170: 35 in. of mercury and 7 in. of water (7/13.6 in. of mercury [assumption: 13.6]) is 35.51 in., more than 5.5 in. above a barometer under 30 in.")
# (4.37) the four points: 1, 2, 4 and 8 atmospheres of 29.8 inches (p. 169, p. 170), observed on p. 172
PTS = {212: 29.8, 250.3: 59.6, 293.4: 119.2, 343.6: 238.4}
check(all(close(29.8 * k, e, 1e-9) for k, e in zip((1, 2, 4, 8), PTS.values())), "(4.37) the four pressures are 1, 2, 4 and 8 times 29.8 inches")
pr_ = {t: e / p_sat(t) for t, e in PTS.items()}
print({t: round(v, 3) for t, v in pr_.items()})
check(close(pr_[212], 0.995, 5e-4) and close(pr_[250.3], 0.975, 5e-4) and close(pr_[293.4], 0.965, 5e-4) and close(pr_[343.6], 0.946, 5e-4), "(4.37) printed over NIST: 0.995, 0.975, 0.965, 0.946")
check(0.946 < min(sr) + 0.03 and min(pr_.values()) > 0.94, "(4.37) the four points lie within 6 per cent below NIST")
# the 4 points: the same atmosphere 29.8 against NIST 29.96 at 212 F; Southern's 212 degree is the boil at 29.8 in. by the thermometer rule of 1777
check(close(29.8 / p_sat(212), 0.9947, 5e-4) and close(30.0 / p_sat(212), 1.0013, 5e-4), "(4.37) 29.8 inches is 0.995 of the NIST pressure at 212 F; 30.0 inches is 1.001")
# the heat offset equivalent of the four points (a thermometer reading high)
dTs = {t: t - T_sat(e) for t, e in PTS.items()}
print("printed heat minus NIST heat for the printed pressure:", {t: round(v, 2) for t, v in dTs.items()})
check(close(dTs[212], 0.27, 0.01) and close(dTs[250.3], 1.45, 0.01) and close(dTs[293.4], 2.34, 0.01) and close(dTs[343.6], 5.15, 0.01),
      "(4.37) printed heat minus the NIST heat of the printed pressure: 0.27, 1.45, 2.34, 5.15 F (the last point lies in the sparse NIST table, linear interpolation)")

# ------------------------------------------------------------------
section("G. (4.38) Robison's par. 22 (35 to 80 inches)")
ROB22 = {35: 219, 40: 226, 45: 232, 50: 237, 55: 242, 60: 247, 65: 251, 70: 255, 75: 259, 80: 263}
d22 = {e: T - T_sat(e) for e, T in ROB22.items()}
print({e: round(v, 1) for e, v in d22.items()})
check(all(abs(v) < 4 for v in d22.values()) and close(d22[35], -0.9, 0.06) and close(d22[50], -2.0, 0.06) and close(d22[80], -3.1, 0.06), "(4.38) printed heat minus NIST heat: -0.9 at 35 in., -2.0 at 50, -3.1 at 80")

print("\nPASS (%d checks)" % N)
