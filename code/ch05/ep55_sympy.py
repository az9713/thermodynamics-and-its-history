# code/ch05/ep55_sympy.py -- SymPy checks of the derivations of episode 5.5 (ch05/ep55.md).
# (1) the diminution phi = (b - a)/b and its extremes under the bound of method (d);
# (2) the ratio r = T_x / T_c of nitrous air taken up, and the phlogiston model of Priestley's inference;
# (3) the premise (L) of Cavendish applied to red lead: the loss as the sum of what left.
# Run from ROOT:  python -X utf8 code/ch05/ep55_sympy.py      (prints PASS at the end)
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


b, a, q = sp.symbols("b a q", positive=True)

# (1) phi = (b - a)/b with b the reading before and a the reading after, as the page prints them (4 1/2 and 3 1/2; the page does not say what the reading contains)
phi = (b - a) / b
dphi_db = sp.simplify(sp.diff(phi, b))
dphi_da = sp.simplify(sp.diff(phi, a))
check(sp.simplify(dphi_db - a / b**2) == 0, "d phi / d b = a / b^2")
check(sp.simplify(dphi_da + 1 / b) == 0, "d phi / d a = -1 / b")
# for b > 0 and a > 0 the first is positive and the second negative: phi increases with b and decreases with a
check(sp.ask(sp.Q.positive(a / b**2), sp.Q.positive(a) & sp.Q.positive(b)) is True, "d phi / d b > 0 for a, b > 0")
check(sp.ask(sp.Q.negative(-1 / b), sp.Q.positive(b)) is True, "d phi / d a < 0 for b > 0")
vals = {b: sp.Rational(9, 2), a: sp.Rational(7, 2)}
check(phi.subs(vals) == sp.Rational(2, 9), "phi(4 1/2, 3 1/2) = 2/9")
lo = phi.subs({b: sp.Rational(9, 2) - sp.Rational(1, 4), a: sp.Rational(7, 2) + sp.Rational(1, 4)})
hi = phi.subs({b: sp.Rational(9, 2) + sp.Rational(1, 4), a: sp.Rational(7, 2) - sp.Rational(1, 4)})
check(lo == sp.Rational(2, 17) and hi == sp.Rational(6, 19), "extremes of phi under +-1/4 on each reading: 2/17 = 0.1176 and 6/19 = 0.3158")
check(lo < sp.Rational(1, 5) < sp.Rational(2, 9) < sp.Rational(1, 4) < hi, "2/17 < 1/5 < 2/9 < 1/4 < 6/19")
# the general extremes with half-width q
lo_g = sp.simplify(phi.subs({b: b - q, a: a + q}))
hi_g = sp.simplify(phi.subs({b: b + q, a: a - q}))
check(sp.simplify(lo_g - (b - a - 2 * q) / (b - q)) == 0 and sp.simplify(hi_g - (b - a + 2 * q) / (b + q)) == 0,
      "general extremes: (b - a - 2q)/(b - q) and (b - a + 2q)/(b + q)")

# (2) nitrous air taken up per measure of the air, T; the ratio r = T_x / T_c (p. 48)
Tx, Tc, r = sp.symbols("T_x T_c r", positive=True)
r_expr = Tx / Tc
check(r_expr.subs({Tx: sp.Rational(5, 2), Tc: sp.Rational(1, 2)}) == 5, "r = (5/2)/(1/2) = 5")
# The phlogiston model, reconstructed: the air has a content c of phlogiston, a saturation value cs is the same for all airs (premise M3),
# and the nitrous air taken up per measure is proportional to the room left, cs - c (premise M2): T = k (cs - c).
c, cs, k, cx, cc = sp.symbols("c c_s k c_x c_c", positive=True)
T = k * (cs - c)
Tx_m, Tc_m = T.subs(c, cx), T.subs(c, cc)
rr = sp.simplify(Tx_m / Tc_m)
check(sp.simplify(rr - (cs - cx) / (cs - cc)) == 0, "inside the model: r = (cs - cx)/(cs - cc); k cancels")
sol = sp.solve(sp.Eq(rr, r), cx)
check(len(sol) == 1 and sp.simplify(sol[0] - (cs - r * (cs - cc))) == 0, "cx = cs - r (cs - cc)")
# cx < cc exactly when r > 1 (given cc < cs)
diff = sp.simplify(cc - sol[0])
check(sp.simplify(diff - (r - 1) * (cs - cc)) == 0, "cc - cx = (r - 1)(cs - cc): positive for r > 1 and cc < cs, so the air of the calx has less phlogiston")
check(sol[0].subs({r: 5}) == cs - 5 * (cs - cc), "with r = 5: cx = cs - 5 (cs - cc)")
# the model gives the ratio of rooms, not the value of cx: cs is not known from any source -> no number
check(sp.simplify(sol[0].subs({cs: 10, cc: 9, r: 5})) == 5, "an example with cs = 10, cc = 9 gives cx = 5 (an illustration of the form only, not a datum)")

# (3) the premise (L): the loss of weight of a closed system is the weight of what left it (Cavendish 1766, p. 154)
W0, W1, g, v = sp.symbols("W0 W1 g v", nonnegative=True)
loss_eq = sp.Eq(W0 - W1, g + v)
check(sp.solve(loss_eq, g)[0] == W0 - W1 - v, "g = (W0 - W1) - v: the loss is an upper bound of the weight g of the gas when v >= 0")
# Priestley (i): loss 174 gr, 20 ounce-measures, 0.6 gr each by the bladder figure: v is what is left over
gg = sp.Rational(3, 5) * 20
check(sp.Integer(174) - gg == 162, "if g = 20 x 0.6 = 12 gr, the remainder v = 174 - 12 = 162 gr is not gas")
check(sp.Rational(162, 174) == sp.Rational(27, 29), "the remainder is 27/29 of the loss")

print("\nchecks run:", N)
print("PASS")
