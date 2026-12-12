# code/ch05/ep56_sympy.py -- SymPy checks of the derivations of episode 5.6 (ch05/ep56.md).
# (1) the weight per pouce cube, w = (once - 7 gros - 18 grains)/V, as a function of the grains to the gros g and of the volume V;
# (2) the three causes of the gap from 2/3, each solved exactly;
# (3) the mercury fraction and the weight lost by the calx;
# (4) the common air of the retort subtracted from the 78 pouces (p. 431).
# Run from ROOT:  python -X utf8 code/ch05/ep56_sympy.py      (prints PASS at the end)
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


g, V, ell, w = sp.symbols("g V ell w", positive=True)

# (1) with 8 gros to the once and g grains to the gros: 1 once = 8 g; the mercury is 7 g + 18; the loss is 8g - (7g + 18) = g - 18
loss = sp.expand(8 * g - (7 * g + 18))
check(sp.simplify(loss - (g - 18)) == 0, "loss = g - 18")
wgt = (g - 18) / V
check(sp.simplify(wgt.subs({g: 72, V: 78}) - sp.Rational(9, 13)) == 0, "g = 72, V = 78: w = 54/78 = 9/13")
check(sp.simplify(wgt.subs({g: 72, V: 78}) - sp.Rational(2, 3) - sp.Rational(1, 39)) == 0, "9/13 - 2/3 = 1/39")

# (2) the causes
# (i) the units: which g gives w = 2/3 with V = 78
g_sol = sp.solve(sp.Eq(wgt.subs(V, 78), sp.Rational(2, 3)), g)
check(g_sol == [70], "g = 70 gives exactly 2/3")
g_065 = sp.solve(sp.Eq(wgt.subs(V, 78), sp.Rational("0.65")), g)[0]
g_066 = sp.solve(sp.Eq(wgt.subs(V, 78), sp.Rational("0.66")), g)[0]
check(g_065 == sp.Rational("68.7") and g_066 == sp.Rational("69.48"), "g between 68.7 and 69.48 gives 0.65 to 0.66")
# Bayen prints the loss 54 for the same two weights: g - 18 = 54
g_bayen = sp.solve(sp.Eq(loss, 54), g)
check(g_bayen == [72], "Bayen's printed loss 54 gr gives g = 72, if the loss is the difference of the printed weights")
check(8 * 72 == 576, "with g = 72 the once is 576 gr")
# (ii) the loss: which loss gives 2/3 with V = 78; and the volume that gives 2/3 with the loss 54
ell_sol = sp.solve(sp.Eq(ell / 78, sp.Rational(2, 3)), ell)
V_sol = sp.solve(sp.Eq(sp.Integer(54) / V, sp.Rational(2, 3)), V)
check(ell_sol == [52] and V_sol == [81], "loss 52 or volume 81 gives exactly 2/3")
# (iii) the sensitivities: dw/dV and dw/d(ell)
w_expr = ell / V
check(sp.simplify(sp.diff(w_expr, ell) - 1 / V) == 0 and sp.simplify(sp.diff(w_expr, V) + ell / V**2) == 0, "dw/d ell = 1/V; dw/dV = -ell/V^2")
check(sp.simplify(sp.diff(w_expr, V).subs({ell: 54, V: 78}) + sp.Rational(54, 78**2)) == 0, "dw/dV at (54, 78) = -54/6084 = -9/1014")
# one pouce of volume changes w by -w/V = -0.0089; the gap to 2/3 is 0.0256: about 2.9 pouces
dw_dV = sp.Rational(-9, 1014)
check(abs(float(sp.Rational(1, 39) / (-dw_dV)) - 2.8889) < 0.001, "to close the gap 1/39 by the volume alone one needs 2.889 pouces more air to first order; the exact value is 81 - 78 = 3 pouces")
# the common air of the retort at the start (up to 2 pouces) subtracted from the 78: w = 54/76
check(sp.Rational(54, 76) == sp.Rational(27, 38) and sp.Rational(27, 38) > sp.Rational(2, 3), "54/76 = 27/38 = 0.7105 > 2/3")

# (3) the mercury fraction and the weight lost by the calx
f_hg = sp.Rational(522, 576)
check(f_hg == sp.Rational(29, 32), "522/576 = 29/32")
check(1 - f_hg == sp.Rational(3, 32) and float(1 - f_hg) == 0.09375, "the weight lost by the calx: 3/32 = 0.09375")
# the printed loss as a fraction of the calx: 54/576 = 3/32: the same number, an identity
check(sp.Rational(54, 576) == sp.Rational(3, 32), "54/576 = 3/32")
# modern HgO -> Hg + 1/2 O2: oxygen fraction x = O/(Hg + O)
Hg, O = sp.symbols("Hg O", positive=True)
x = O / (Hg + O)
check(sp.simplify(sp.diff(x, O) - Hg / (Hg + O) ** 2) == 0, "d x/d O = Hg/(Hg + O)^2 > 0")
xval = x.subs({Hg: sp.Rational("200.59"), O: sp.Rational("15.999")})
check(abs(float(xval) - 0.07387) < 0.00002, "oxygen fraction of HgO 0.07387 [assumption: atomic weights]")

# (4) the common air of the retort: w = ell/(V - c) where c is the pouces of common air driven into the bell (p. 431: at most about 1; capacity 2)
c = sp.symbols("c", positive=True)
w_c = ell / (V - c)
check(sp.simplify(w_c.subs({ell: 54, V: 78, c: 1}) - sp.Rational(54, 77)) == 0 and sp.simplify(w_c.subs({ell: 54, V: 78, c: 2}) - sp.Rational(27, 38)) == 0, "c = 1: 54/77; c = 2: 54/76 = 27/38")
check(sp.simplify(sp.diff(w_c, c) - ell / (V - c) ** 2) == 0 and sp.diff(w_c, c).subs({ell: 54, V: 78, c: 1}) > 0, "dw/dc > 0: subtracting more common air raises w, away from 2/3")

print("\nchecks run:", N)
print("PASS")
