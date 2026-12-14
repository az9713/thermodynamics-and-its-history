"""Episode 18.10: dates of 1865 to 1867 and the chain of Clausius 1865, eqs. (59) to (71).

Self-contained: standard library and SymPy only. Prints PASS at the end.
"""
from datetime import date
import math
import sympy as sp

N_CHECKS = 0


def chk(name, ok, detail=""):
    global N_CHECKS
    N_CHECKS += 1
    print(("ok   " if ok else "FAIL ") + name + (" " + detail if detail else ""))
    assert ok, name


def days(a, b):
    return (b - a).days


# ---------------- A. dates ----------------
d_ep188 = date(1856, 11, 16)
d_1862 = date(1862, 1, 27)
d_1863 = date(1863, 8, 25)
d_zurich = date(1865, 4, 24)      # Annalen 125 p. 353, head
d_geneva = date(1865, 8, 22)      # Phil. Mag. 31 p. 28, note
d_rank1 = date(1865, 9, 4)        # Rankine, Phil. Mag. 30 p. 244 (paper dated Glasgow University)
d_rank2 = date(1865, 11, 15)      # Rankine, Phil. Mag. 30 p. 410 (end of the paper of December)
d_lect = date(1867, 9, 23)        # Clausius, lecture at Frankfurt
for nm, dd, wd in [("24 Apr 1865", d_zurich, "Monday"), ("22 Aug 1865", d_geneva, "Tuesday"),
                   ("4 Sep 1865", d_rank1, "Monday"), ("15 Nov 1865", d_rank2, "Wednesday"),
                   ("23 Sep 1867", d_lect, "Monday")]:
    chk(nm + " is a " + wd, dd.strftime("%A") == wd)
chk("days 16 Nov 1856 -> 24 Apr 1865 = 3081", days(d_ep188, d_zurich) == 3081)
chk("days 27 Jan 1862 -> 24 Apr 1865 = 1183", days(d_1862, d_zurich) == 1183)
chk("days 25 Aug 1863 -> 24 Apr 1865 = 608", days(d_1863, d_zurich) == 608)
chk("days Zurich -> Geneva = 120", days(d_zurich, d_geneva) == 120)
chk("days Geneva -> Rankine of 4 Sep = 13", days(d_geneva, d_rank1) == 13)
chk("days Geneva -> Rankine of 15 Nov = 85", days(d_geneva, d_rank2) == 85)
chk("days Zurich -> 15 Nov 1865 = 205", days(d_zurich, d_rank2) == 205)
chk("days 4 Sep -> 15 Nov 1865 = 72", days(d_rank1, d_rank2) == 72)
chk("days Zurich 1865 -> lecture 1867 = 882", days(d_zurich, d_lect) == 882)
chk("Geneva reading is before the second Rankine paper", d_geneva < d_rank2)

# ---------------- B. the chain of 1865 ----------------
# sign change 1862 -> 1865: dQ(1862, heat given out) = -dQ(1865, heat taken in)
T = sp.symbols("T", positive=True)
dQ65, dH, dZ = sp.symbols("dQ65 dH dZ")
dZ_from_1862 = sp.solve(sp.Eq((-dQ65 + dH) / T + dZ, 0), dZ)[0]   # (II) of 1862 in the 1865 sign
chk("(61): dQ/T = dH/T + dZ from (II) of 1862 in the sign of 1865", sp.simplify(dH / T + dZ_from_1862 - dQ65 / T) == 0)
# (62) to (64): S = Y + Z, integral dQ/T = S - S0
Y, Y0, Z, Z0 = sp.symbols("Y Y0 Z Z0")
S, S0 = Y + Z, Y0 + Z0
chk("(62)-(64): (Y - Y0) + (Z - Z0) = S - S0", sp.simplify((Y - Y0) + (Z - Z0) - (S - S0)) == 0)

# perfect gas, (65) to (67). The book derives C = c + A R from (I), p v = R T, dU = c dT.
Tt, p, v, c, A, R = sp.symbols("T p v c A R", positive=True)
dT_, dp_ = sp.symbols("dT dp")
v_of = R * Tt / p
vT = sp.diff(v_of, Tt)
# dQ = dU + A p dv with dU = c dT and dv = vT dT + vp dp ; compare with dQ = C dT - A T vT dp
vp = sp.diff(v_of, p)
coef_dT = c + A * p * vT          # coefficient of dT from the first law
coef_dp = A * p * vp              # coefficient of dp from the first law
C = sp.simplify(coef_dT)
chk("C = c + A R", sp.simplify(C - (c + A * R)) == 0)
chk("coefficient of dp equals -A T (dv/dT)_p", sp.simplify(coef_dp + A * Tt * vT) == 0)
# (65): dS = (C/T) dT - A (dv/dT)_p dp is integrable
chk("(65) integrable: d/dp (C/T) = d/dT (-A v_T)", sp.simplify(sp.diff(C / Tt, p) - sp.diff(-A * vT, Tt)) == 0)
# (66): dS = c dT/T + A R dv/v, equal to (65) with C = c + A R
vv = sp.symbols("vv", positive=True)
dS65_dT = C / Tt
dS65_dp = -A * vT
dS66_dT = c / Tt + A * R / v_of * sp.diff(v_of, Tt)
dS66_dp = A * R / v_of * sp.diff(v_of, p)
chk("(66) agrees with (65): dT part", sp.simplify(dS65_dT - dS66_dT) == 0)
chk("(66) agrees with (65): dp part", sp.simplify(dS65_dp - dS66_dp) == 0)
# (67) test of the book: c = 3/2, A R = 1, T from 1 to 2, v from 1 to 3
val = 1.5 * math.log(2) + 1.0 * math.log(3)
print("S - S0 = %.4f (c=3/2, AR=1, T 1->2, v 1->3)" % val)
chk("(67) test value is 2.138", abs(val - 2.138) < 0.0005)
# path independence: two paths from (T,v)=(1,1) to (2,3)
tt, vs = sp.symbols("tt vs", positive=True)
path1 = sp.integrate(sp.Rational(3, 2) / tt, (tt, 1, 2)) + sp.integrate(1 / vs, (vs, 1, 3))   # T first, then v
path2 = sp.integrate(1 / vs, (vs, 1, 3)) + sp.integrate(sp.Rational(3, 2) / tt, (tt, 1, 2))   # v first, then T
chk("(67) the two paths give the same value", sp.simplify(path1 - path2) == 0)

# (70), (71): N = -oint dQ/T ; the return is reversible with integral S0 - S
intQ, Sf, Si = sp.symbols("intQ Sf Si")        # integral dQ/T along the given change; S final, S initial
int_return = Si - Sf                            # reversible return from final to initial: S0 - S
N_cycle = -(intQ + int_return)
chk("(71) N = S - S0 - integral dQ/T", sp.simplify(N_cycle - (Sf - Si - intQ)) == 0)
# no heat taken: S - S0 = N
chk("no heat taken (integral = 0): N = S - S0", sp.simplify(N_cycle.subs(intQ, 0) - (Sf - Si)) == 0)

# the book's example: free expansion of a perfect gas, Q = 0, w = 0, T unchanged, v0 -> v1
v0v, v1v = 1.0, 2.0
dS_free = 1.0 * math.log(v1v / v0v)             # A R = 1
print("free expansion, v 1 -> 2: S - S0 = %.4f times A R" % dS_free)
chk("free expansion gives S - S0 = A R log 2 > 0", abs(dS_free - math.log(2)) < 1e-12 and dS_free > 0)

print("PASS (%d checks)" % N_CHECKS)
