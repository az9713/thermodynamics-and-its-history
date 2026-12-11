# code/ch01/ep14_sympy.py -- SymPy checks of the derivations of episode 1.4
# (ch01/ep14.md) and the uncertainty bounds (1.46) and (1.53).
#   S1. Condensation: D = B + C is (M+); E = C x 48/AA = C x 12/A is phat with V0 = 12 in.
#   S2. Rarefaction: D = C - B is (M-); E = C/A is phat with V0 = 1.
#   S3. First tube (p. 58): (H) at V = V0/2 gives h = p0 under (M+).
#   S4. Partial derivatives of r = p - phat in h, p0, V, V0 (both tables).
#   S5. Lemma: on a box of inputs the largest |r - r_read| is taken at a corner;
#       exact corner bound and linear bound for every row; counts inside/outside.
#   S6. The coefficient of the frame (CH01-FRAME Part 2.5): (V0/V) dp0 in place of
#       |1 - V0/V| dp0; the counts it gives (recorded, not used).
# Data typed inline (same values as code/ch01/ep14_tables.py).
# Run:  python -X utf8 code/ch01/ep14_sympy.py      (prints PASS at the end)
from fractions import Fraction as F
from itertools import product
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


h, p0, V, V0, AA, A = sp.symbols("h p0 V V0 AA A", positive=True)

# ---------------------------------------------------------------- S1, S2, S3
B, Cs = sp.symbols("B C", positive=True)
D_cond = B + Cs
check(sp.simplify(D_cond.subs({B: h, Cs: p0}) - (p0 + h)) == 0, "D = B + C is (M+)")
E_cond = Cs * 48 / AA
check(sp.simplify(E_cond.subs({AA: 4 * A}) - Cs * 12 / A) == 0, "C 48/AA = C 12/A with AA = 4A")
check(sp.simplify((p0 * V0 / V).subs({V0: 12, V: A}) - E_cond.subs({Cs: p0, AA: 4 * A})) == 0, "E is phat, V0 = 12")
D_rar = Cs - B
check(sp.simplify(D_rar.subs({B: h, Cs: p0}) - (p0 - h)) == 0, "D = C - B is (M-)")
check(sp.simplify((p0 * V0 / V).subs({V0: 1, V: A}) - (Cs / A).subs(Cs, p0)) == 0, "E = C/A is phat, V0 = 1")
hsol = sp.solve(sp.Eq((p0 + h) * V0 / 2, p0 * V0), h)
check(hsol == [p0], "first tube: h = p0 at V = V0/2")
print("S1-S3: D = B + C is (M+); E = C*48/AA = p0*V0/V with V0 = 12 in; D = C - B is (M-); E = C/A with V0 = 1;"
      " (H) with V = V0/2 under (M+) gives h =", hsol[0])

# ---------------------------------------------------------------- S4 partials
for name, sgn in (("condensation", 1), ("rarefaction", -1)):
    r = p0 + sgn * h - p0 * V0 / V
    check(sp.diff(r, h) == sgn, name + " dr/dh")
    check(sp.simplify(sp.diff(r, p0) - (1 - V0 / V)) == 0, name + " dr/dp0 = 1 - V0/V")
    check(sp.simplify(sp.diff(r, V) - p0 * V0 / V**2) == 0, name + " dr/dV = phat/V")
    check(sp.simplify(sp.diff(r, V0) + p0 / V) == 0, name + " dr/dV0 = -phat/V0")
    # monotone in each input on the domain p0, V, V0 > 0: signs of the partials
    check(sp.diff(r, V).is_positive and sp.diff(r, V0).is_negative, name + " signs in V, V0")
    print(f"S4 {name}: dr/dh = {sgn:+d}, dr/dp0 = 1 - V0/V, dr/dV = p0 V0/V^2 > 0, dr/dV0 = -p0/V < 0")
# r is affine in h and in p0 separately, monotone in V and V0: so on a box each
# one-variable section takes its max and min at an end (lemma of (1.46)).
check(sp.diff(p0 + h - p0 * V0 / V, h, 2) == 0 and sp.diff(p0 + h - p0 * V0 / V, p0, 2) == 0, "affine in h, p0")


# ---------------------------------------------------------------- S5 bounds
def p(s):
    v = F(0)
    for t in s.split():
        v += F(t)
    return v


def rfun(sg, hh, pp, vv, vv0):
    return pp + sg * hh - pp * vv0 / vv


def corner_bound(sg, hh, pp, vv, vv0, dh, dp, dv, dv0):
    base = rfun(sg, hh, pp, vv, vv0)
    return max(abs(rfun(sg, hh + a * dh, pp + b * dp, vv + c * dv, vv0 + d * dv0) - base)
               for a, b, c, d in product((-1, 1), repeat=4))


def lin_bound(hh, pp, vv, vv0, dh, dp, dv, dv0, frame=False):
    ph = pp * vv0 / vv
    cp = vv0 / vv if frame else abs(1 - vv0 / vv)
    return dh + cp * dp + ph * (dv / vv + dv0 / vv0)


# condensation: (AA, B printed, D printed); h is taken as D - C (the printed D enters r)
C = p("29 2/16")
cond = [(48, "29 2/16"), (46, "30 9/16"), (44, "31 15/16"), (42, "33 8/16"), (40, "35 5/16"), (38, "37"),
        (36, "39 4/16"), (34, "41 10/16"), (32, "44 3/16"), (30, "47 1/16"), (28, "50 5/16"), (26, "54 5/16"),
        (24, "58 13/16"), (23, "61 5/16"), (22, "64 1/16"), (21, "67 1/16"), (20, "70 11/16"), (19, "74 2/16"),
        (18, "77 14/16"), (17, "82 12/16"), (16, "87 14/16"), (15, "93 1/16"), (14, "100 7/16"),
        (13, "107 13/16"), (12, "117 9/16")]
check(len(cond) == 25, "25 rows")
dh, dp, dv = F(1, 8), F(1, 32), F(1, 8)  # method (c): half of a quarter inch; (d): half of 1/16 for p0
out_lin, out_cor, out_frame = [], [], []
rows_c = {}
for AAv, D in cond:
    d = p(D)
    vv = F(AAv, 4)
    hh = d - C
    r = rfun(1, hh, C, vv, F(12))
    bl = lin_bound(hh, C, vv, F(12), dh, dp, dv, dv)
    bc = corner_bound(1, hh, C, vv, F(12), dh, dp, dv, dv)
    bf = lin_bound(hh, C, vv, F(12), dh, dp, dv, dv, frame=True)
    check(bc >= bl - F(1, 10**9), "corner bound >= linear bound (condensation)")
    rows_c[AAv] = (r, bl, bc, bf)
    if abs(r) > bl: out_lin.append(AAv)
    if abs(r) > bc: out_cor.append(AAv)
    if abs(r) > bf: out_frame.append(AAv)
check(out_lin == [] and out_cor == [] and out_frame == [], "condensation: all 25 inside every bound")
r12, bl12, bc12, bf12 = rows_c[12]
check(abs(float(bl12) - 6.29) < 0.005 and abs(float(bf12) - 6.32) < 0.005, "AA=12 bounds 6.29 (linear), 6.32 (frame)")
check(bf12 - bl12 == F(1, 32), "frame coefficient exceeds |1 - V0/V| by 1/32 in at AA=12")
print("S5 condensation: all 25 |r| inside the bound. AA = 12: r = %.4f in, linear bound %.4f in, corner bound %.4f in"
      " (frame formula %.4f in)" % (float(r12), float(bl12), float(bc12), float(bf12)))
for AAv in (48, 34, 24, 15):
    r, bl, bc, bf = rows_c[AAv]
    print("   AA = %d: r = %+.4f, linear bound %.4f, corner bound %.4f" % (AAv, float(r), float(bl), float(bc)))
ratio_c = max(abs(rows_c[k][0]) / rows_c[k][1] for k in rows_c if rows_c[k][0] != 0)
kmax = max((k for k in rows_c if rows_c[k][0] != 0), key=lambda k: abs(rows_c[k][0]) / rows_c[k][1])
print("   largest |r| / linear bound = %.3f at AA = %d" % (float(ratio_c), kmax))

# rarefaction: rows with a resolved D; h = C - D
Cr = p("29 3/4")
rar = [(1, "29 3/4"), (2, "14 3/8"), (3, "9 4/8"), (4, "7 1/8"), (5, "5 5/8"), (6, "4 7/8"), (7, "4 2/8"),
       (8, "3 6/8"), (9, "3 3/8"), (10, "3"), (12, "2 5/8"), (16, "2"), (18, "1 7/8"), (20, "1 6/8"),
       (24, "1 4/8"), (28, "1 3/8"), (32, "1 2/8")]
check(len(rar) == 17, "17 rarefaction rows with a resolved D")
dhr, dpr, dvr = F(1, 16), F(1, 8), F(1, 16)  # method (c): half an eighth; (d): half a quarter for p0
o_lin, o_cor, o_frame, o_two = [], [], [], []
rows_r = {}
for Av, D in rar:
    d = p(D)
    vv = F(Av)
    hh = Cr - d
    r = rfun(-1, hh, Cr, vv, F(1))
    bl = lin_bound(hh, Cr, vv, F(1), dhr, dpr, dvr, dvr)
    bc = corner_bound(-1, hh, Cr, vv, F(1), dhr, dpr, dvr, dvr)
    bf = lin_bound(hh, Cr, vv, F(1), dhr, dpr, dvr, dvr, frame=True)
    b2 = lin_bound(hh, Cr, vv, F(1), 2 * dhr, 2 * dpr, 2 * dvr, 2 * dvr)
    check(bc >= bl - F(1, 10**9), "corner >= linear (rarefaction)")
    rows_r[Av] = (r, bl, bc, bf)
    if abs(r) > bl: o_lin.append(Av)
    if abs(r) > bc: o_cor.append(Av)
    if abs(r) > bf: o_frame.append(Av)
    if abs(r) > b2: o_two.append(Av)
check(o_lin == [28, 32] and o_cor == [28, 32], "rarefaction: outside at A = 28, 32 (linear and corner)")
check(o_frame == [18, 20, 24, 28, 32], "frame formula: outside at A = 18, 20, 24, 28, 32")
check(o_two == [], "bound of one whole division: no row outside")
print("S5 rarefaction: |r| outside the bound at A =", o_lin, "(linear) and", o_cor, "(corner); inside at the other",
      17 - len(o_lin), "rows with a resolved D")
for Av in (4, 18, 20, 24, 28, 32):
    r, bl, bc, bf = rows_r[Av]
    print("   A = %d: r = %+.4f, linear bound %.4f, corner bound %.4f, frame formula %.4f"
          % (Av, float(r), float(bl), float(bc), float(bf)))
check(abs(float(rows_r[4][1]) - 0.7373) < 5e-5, "A=4 linear bound")
print("   with a bound of one whole division (all deltas doubled): no row outside")
m24 = rows_r[24][1] - abs(rows_r[24][0])
check(abs(float(m24) - 0.0026) < 5e-5, "A=24 inside by 0.0026 in")
print("   A = 24: inside the linear bound by %.4f in" % float(m24))
print("S6 frame coefficient (V0/V) dp0: outside at A =", o_frame, "(recorded; the text uses |1 - V0/V| dp0)")
# relative size of the bound at A = 32 against p-hat
r32, bl32, bc32, bf32 = rows_r[32]
print("   A = 32: bound / phat = %.1f %% ; r / phat = %.2f %%" % (float(bl32 / (Cr / 32)) * 100, float(r32 / (Cr / 32)) * 100))

print("\n%d checks" % N)
print("PASS")
