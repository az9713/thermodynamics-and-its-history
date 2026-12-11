# code/ch01/ep13_funiculus.py -- every number of ch01/ep13.md (episode 1.3, Linus's funiculus)
# and the SymPy checks of its derivations. Exact arithmetic with fractions.Fraction.
# Data typed inline:
#   Boyle, Defence 1662, p. 60, condensation table, columns AA and B (EVIDENCE.md REPORT 6.1,
#     section 5e; the same rows as code/ch01/units.py section 2).
#   Boyle, Defence 1662, p. 64, rarefaction table, columns A and B, rows with a resolved B
#     (REPORT 6.1, section 5f; units.py section 3).
#   Power 1664, Exp. 9, pp. 126-127: standards 28|4, 27|4, 28|4 (REPORT 6.2; units.py section 4).
# Bounds: CH01-FRAME.md Part 2.5 (method (c) for Boyle: 1/8 in on h, V, V0; method (d) for
#   Power's standards: half of the last printed digit, 0.05 in).
# Run:  python -X utf8 code/ch01/ep13_funiculus.py     (prints PASS at the end)
from fractions import Fraction as F
from itertools import product
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def p(s):
    parts = s.split()
    v = F(int(parts[0]))
    if len(parts) > 1:
        v += F(parts[1])
    return v


def mixed(x):
    x = F(x)
    w = x.numerator // x.denominator
    r = x - w
    return f"{w}" if r == 0 else (f"{w} {r.numerator}/{r.denominator}" if w else f"{r.numerator}/{r.denominator}")


# ---------------------------------------------------------------------------
print("== A. SymPy: the balance (1.33), the finger (1.34), the J-tube in the model (1.35) ==")
q, h, pa, ptop, phi = sp.symbols("q h p_a p_top varphi", real=True)
# (1.33) J-tube: the enclosed air carries the open surface push q plus the column h.
# (1.33b) inverted tube: the top of the column carries q minus h.
# Both are the balance of an incompressible column, levels measured in inches of mercury.
balJ = sp.Eq(pa, q + h)
balI = sp.Eq(ptop, q - h)
# with q >= 0, p_a >= h
qn, hn = sp.symbols("qn hn", nonnegative=True)
check(sp.simplify((qn + hn) - hn) == qn, "p_a - h = q >= 0")
# strict reading of Linus p. 25 (q = 0): p_a = h
check(sp.solve(balJ.subs(q, 0), pa) == [h], "q = 0 gives p_a = h")
# inverted tube with a cord of pull varphi >= 0 and no air: p_top = -varphi, so h = q + varphi
check(sp.solve(balI.subs(ptop, -phi), h) == [q + phi], "h = q + varphi")
# (1.34) the finger on the top of the tube: outer push q on its back, p_top = q - h below it
net_spring = sp.simplify(q - (q - h))
net_cord = sp.simplify(phi.subs(phi, h) - 0)  # strict reading q = 0: the cord pulls with varphi = h
check(net_spring == h and net_cord == h, "finger: both accounts give h")
print("(1.33): p_a = q + h; p_top = q - h; cord with no air: h = q + varphi")
print("(1.34): net push on the finger = q - (q - h) = h; cord account (q = 0): varphi = h")

# ---------------------------------------------------------------------------
print("\n== B. SymPy: the hypothesis (H) with the push q left unknown (1.36) ==")
V, V0, h0, K = sp.symbols("V V_0 h_0 K", positive=True)
# (H) for the enclosed air of the J-tube: (q + h) V = (q + h0) V0
sol = sp.solve(sp.Eq((q + h) * V, (q + h0) * V0), q)
check(len(sol) == 1, "one solution for q")
qsol = sp.simplify(sol[0])
check(sp.simplify(qsol - (h * V - h0 * V0) / (V0 - V)) == 0, "q = (h V - h0 V0)/(V0 - V)")
print("q =", qsol)
# monotone in each input when h > h0 and V0 > V: the corners of the box give the bounds
b, v, v0, b0 = sp.symbols("b v v0 b0", real=True)
qq = (b * v - b0 * v0) / (v0 - v)
d_b = sp.simplify(sp.diff(qq, b))
d_v = sp.simplify(sp.diff(qq, v))
d_v0 = sp.simplify(sp.diff(qq, v0))
d_b0 = sp.simplify(sp.diff(qq, b0))
check(sp.simplify(d_b - v / (v0 - v)) == 0, "dq/dh = V/(V0 - V)")
check(sp.simplify(d_v - v0 * (b - b0) / (v0 - v) ** 2) == 0, "dq/dV = V0 (h - h0)/(V0 - V)^2")
check(sp.simplify(d_v0 + v * (b - b0) / (v0 - v) ** 2) == 0, "dq/dV0 = -V (h - h0)/(V0 - V)^2")
check(sp.simplify(d_b0 + v0 / (v0 - v)) == 0, "dq/dh0 = -V0/(V0 - V)")
print("partial derivatives: dq/dh =", d_b, "; dq/dV =", d_v, "; dq/dV0 =", d_v0, "; dq/dh0 =", d_b0)
# (H) with (M-) in the inverted tube: one constant, no free function
p0s = sp.symbols("p_0", positive=True)
hs = sp.solve(sp.Eq((p0s - h) * V, p0s * V0), h)
check(len(hs) == 1 and sp.simplify(hs[0] - p0s * (1 - V0 / V)) == 0, "(H)+(M-): h = p0 (1 - V0/V)")
print("(H) with (M-): h =", sp.simplify(hs[0]))

# ---------------------------------------------------------------------------
print("\n== C. Boyle's J-tube, Defence p. 60: the column h = B in the model (1.35) ==")
C_cond = p("29 2/16")
cond = [  # AA (quarter-inch spaces), B (inches of mercury), as printed
    (48, "00"), (46, "01 7/16"), (44, "02 13/16"), (42, "04 6/16"), (40, "06 3/16"),
    (38, "07 14/16"), (36, "10 2/16"), (34, "12 8/16"), (32, "15 1/16"), (30, "17 15/16"),
    (28, "21 3/16"), (26, "25 3/16"), (24, "29 11/16"), (23, "32 3/16"), (22, "34 15/16"),
    (21, "37 15/16"), (20, "41 9/16"), (19, "45"), (18, "48 12/16"), (17, "53 11/16"),
    (16, "58 2/16"), (15, "63 15/16"), (14, "71 5/16"), (13, "78 11/16"), (12, "88 7/16"),
]
check(len(cond) == 25, "25 rows")
rows = [(F(AA, 4), p(B)) for AA, B in cond]  # (V in inches, h in inches)
Vmax, hmax = rows[-1]
check(Vmax == 3 and hmax == p("88 7/16"), "largest h 88 7/16 at V = 3 in (AA = 12)")
r_h = hmax / C_cond
check(r_h == F(1415, 466), "88 7/16 / 29 2/16 = 1415/466")
print("largest h:", mixed(hmax), "in at V = 3 in; h / 29 2/16 = %.4f" % float(r_h))
dh = F(1, 8)
r_h_lo = (hmax - dh) / (C_cond + F(1, 32))
print("with the bounds (h - 1/8)/(29 2/16 + 1/32) = %.4f" % float(r_h_lo))
check(r_h_lo > 3, "still more than 3 standards at the bound")
above = [AA for (AA, _), (Vv, hh) in zip(cond, rows) if hh > C_cond]
above_b = [AA for (AA, _), (Vv, hh) in zip(cond, rows) if hh - dh > C_cond + F(1, 32)]
check(len(above) == 13 and above == above_b and max(above) == 24, "13 rows with h above 29 2/16, also at the bound")
print("rows with h above 29 2/16:", len(above), "(AA = 24 down to 12), the same at the bound")
D12 = hmax + C_cond
check(D12 == p("117 9/16") and D12 / C_cond == F(1881, 466), "D at AA = 12")
print("Boyle's D at AA = 12 =", mixed(D12), "= %.4f times 29 2/16" % float(D12 / C_cond))
over100 = [AA for (AA, _), (Vv, hh) in zip(cond, rows) if hh + C_cond > 100]
check(over100 == [14, 13, 12], "B + C above 100 in at AA = 14, 13, 12")
print("B + C above 100 in at AA =", over100)

# ---------------------------------------------------------------------------
print("\n== D. (1.36): the push q that (H) needs, row by row with the row AA = 48 ==")
Vs, hs0 = rows[0]
check(Vs == 12 and hs0 == 0, "start row V0 = 12 in, h0 = 0")
qs, ivs = [], []
for (AA, _), (Vv, hh) in zip(cond[1:], rows[1:]):
    qv = (hh * Vv - hs0 * Vs) / (Vs - Vv)
    corners = []
    for bb, vv, vv0, bb0 in product((hh - dh, hh + dh), (Vv - dh, Vv + dh), (Vs - dh, Vs + dh), (-dh, dh)):
        check(vv0 - vv > 0 and bb > bb0, f"box is inside the domain at AA={AA}")
        corners.append((bb * vv - bb0 * vv0) / (vv0 - vv))
    lo, hi = min(corners), max(corners)
    qs.append((AA, qv))
    ivs.append((AA, lo, hi))
# tightest row AA = 46: V + 1/8 = 11 5/8 < 11 7/8 = V0 - 1/8; h - 1/8 = 1 5/16 > 1/8 = h0 + 1/8
V46, h46 = rows[1]
check(V46 + dh == F(93, 8) < F(95, 8) == Vs - dh and h46 - dh == F(21, 16) > hs0 + dh, "AA = 46 inequalities")
check(all(rows[i + 1][0] < rows[i][0] and rows[i + 1][1] > rows[i][1] for i in range(1, 24)),
      "each later row has smaller V and larger h")
qmin = min(qs, key=lambda t: t[1])
qmax = max(qs, key=lambda t: t[1])
print("q from 24 rows: %.3f (AA = %d) to %.3f (AA = %d)" % (float(qmin[1]), qmin[0], float(qmax[1]), qmax[0]))
check(abs(float(qmin[1]) - 29.0625) < 1e-9 and abs(float(qmax[1]) - 33.0625) < 1e-9, "q range 29.0625 to 33.0625")
check([AA for AA, qv in qs if qv == F(465, 16)] == [16, 15], "smallest q = 29 1/16 at AA = 16 and 15")
print("smallest q = 29 1/16 at AA = 16 and at AA = 15; largest 33 1/16 at AA = 46")
q12 = dict(qs)[12]
check(q12 == F(1415, 48), "q from AA = 12: 265 5/16 / 9 = 1415/48")
print("q from AA = 12 alone:", mixed(q12), "= %.4f in" % float(q12))
lo_min = min(ivs, key=lambda t: t[1])
check(lo_min[0] == 46 and abs(float(lo_min[1]) - 17.885) < 0.001, "smallest lower bound 17.885 at AA = 46")
print("smallest lower bound of any row: %.3f in (AA = %d): every row excludes q = 0" % (float(lo_min[1]), lo_min[0]))
I_lo = max(t[1] for t in ivs)
I_hi = min(t[2] for t in ivs)
I_lo_AA = max(ivs, key=lambda t: t[1])[0]
I_hi_AA = min(ivs, key=lambda t: t[2])[0]
check(I_lo < I_hi, "the 24 intervals have a common part")
check(abs(float(I_lo) - 27.654) < 0.001 and abs(float(I_hi) - 31.196) < 0.001, "intersection 27.654 to 31.196")
check(I_lo <= C_cond <= I_hi, "29 2/16 lies in the intersection")
print("common part of the 24 intervals: %.3f (from AA = %d) to %.3f (from AA = %d) in; contains 29 2/16 = 29.125"
      % (float(I_lo), I_lo_AA, float(I_hi), I_hi_AA))
# Row AA = 16: printed B 58 2/16 is in doubt (frame (1.44)); the other reading is 58 12/16.
b16 = p("58 12/16")
q16b = b16 * 4 / (12 - 4)
c16 = [(bb * vv - bb0 * vv0) / (vv0 - vv) for bb, vv, vv0, bb0 in
       product((b16 - dh, b16 + dh), (F(4) - dh, F(4) + dh), (12 - dh, 12 + dh), (-dh, dh))]
ivs_b = [t for t in ivs if t[0] != 16] + [(16, min(c16), max(c16))]
I_hi_b = min(t[2] for t in ivs_b)
I_hi_b_AA = min(ivs_b, key=lambda t: t[2])[0]
I_lo_b = max(t[1] for t in ivs_b)
check(q16b == F(235, 8) and abs(float(I_hi_b) - 31.216) < 0.001 and I_hi_b_AA == 15 and I_lo_b == I_lo,
      "with B(16) = 58 12/16")
print("with B = 58 12/16 at AA = 16: q there = %s = %.3f; common part %.3f to %.3f (upper end from AA = %d)"
      % (mixed(q16b), float(q16b), float(I_lo_b), float(I_hi_b), I_hi_b_AA))
below, above_ = C_cond - I_lo, I_hi - C_cond
check(abs(float(below) - 1.471) < 0.001 and abs(float(above_) - 2.071) < 0.001, "1.471 below, 2.071 above 29 2/16")
print("common part: %.3f in below and %.3f in above 29 2/16" % (float(below), float(above_)))
check(abs(float(I_lo / 29) - 0.9536) < 0.0001, "27.654 / 29 = 95.36 %")
print("lowest common value / 29 = %.2f %%" % (float(I_lo / 29) * 100))
# least squares over all 25 rows: h V = K - q V
xs = [Vv for Vv, _ in rows]
ys = [hh * Vv for Vv, hh in rows]
mx = sum(xs) / len(xs)
my = sum(ys) / len(ys)
slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
q_ls = -slope
K_ls = my - slope * mx
check(abs(float(q_ls) - 29.060) < 0.001 and abs(float(K_ls) - 351.468) < 0.001, "least squares q, K")
print("least squares over 25 rows (h V = K - q V): q = %.3f in, K = %.3f in^2" % (float(q_ls), float(K_ls)))

# ---------------------------------------------------------------------------
print("\n== E. (1.37): the inverted tube; any table fits a free pull (rarefaction rows) ==")
rar = [(1, "0"), (2, "15 3/8"), (3, "20 2/8"), (4, "22 5/8"), (5, "24 1/8"), (6, "24 7/8"), (7, "25 4/8"),
       (8, "26"), (9, "26 3/8"), (10, "26 6/8"), (12, "27 1/8"), (18, "27 7/8"), (20, "28"), (24, "28 2/8"),
       (28, "28 3/8"), (32, "28 4/8")]
check(len(rar) == 16, "16 rows with a resolved B")
pts = [(sp.Rational(A), sp.Rational(p(B).numerator, p(B).denominator)) for A, B in rar]
x = sp.symbols("x", real=True)
pieces = []
for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
    pieces.append((y1 + (y2 - y1) / (x2 - x1) * (x - x1), x <= x2))
pieces.append((pts[-1][1], True))
G = sp.Piecewise(*pieces)
check(all(G.subs(x, xi) == yi for xi, yi in pts), "interpolant through all 16 points")
slopes = [(y2 - y1) / (x2 - x1) for (x1, y1), (x2, y2) in zip(pts, pts[1:])]
check(all(s > 0 for s in slopes), "every slope positive: B rises with A in every legible row")
print("piecewise-linear function through the 16 rows; all 15 slopes positive; smallest slope %s in per in"
      % min(slopes))
# (H) instead fixes h from one constant: h = 29 3/4 (1 - 1/A)
C_rar = sp.Rational(119, 4)
hH = [C_rar * (1 - sp.Rational(1, xi)) for xi, _ in pts]
check(hH[0] == 0 and hH[-1] == sp.Rational(119, 4) * sp.Rational(31, 32), "(H) values at A = 1 and 32")
print("(H): h(1) = 0, h(32) =", hH[-1], "=", float(hH[-1]), "in; printed 28 4/8")

# ---------------------------------------------------------------------------
print("\n== F. (1.38): Power's standard at the foot and the top of Pendle Hill ==")
def bar(s):
    a, c = s.split("|")
    return F(int(a)) + F(int(c), 10 ** len(c))
church, beacon, barlow = bar("28|4"), bar("27|4"), bar("28|4")
diff = church - beacon
check(diff == 1, "28.4 - 27.4 = 1.0")
d = F(5, 100)
check(diff - 2 * d == F(9, 10) and diff + 2 * d == F(11, 10), "bound 0.9 to 1.1")
rel = diff / church
check(abs(float(rel) * 100 - 3.521) < 0.001, "1/28.4 = 3.521 %")
check(barlow - beacon == 1, "Barlow back to 28.4")
print("church 28.4, beacon 27.4, Barlow 28.4: difference %.1f in, bound %.1f to %.1f in (method (d)); %.2f %% of 28.4"
      % (float(diff), float(diff - 2 * d), float(diff + 2 * d), float(rel) * 100))

# ---------------------------------------------------------------------------
print("\n== G. Dates ==")
# Power's licence 5 Aug 1663 (leaf 10), title 1664; Linus 1661; Linus born 1595 (SEC)
check(1661 - 1595 == 66, "Linus 65 or 66 in 1661")
check(1664 - 1661 == 3, "Power's book three years after the Tractatus")
print("Linus in 1661: 65 or 66 years old (birthday not in the record); Power's title page 1664, licence 5 Aug 1663")

print("\n%d checks. PASS" % N)
