# code/ch03/ep36_sympy.py -- symbolic steps of ch03/ep36.md.
# Run from ROOT:  python -X utf8 code/ch03/ep36_sympy.py     (prints PASS)
import sympy as sp

N = 0


def check(c, label):
    global N
    assert c, "FAILED: " + label
    N += 1


# --- 1. the gas is a difference: loss = (mass before) - (mass after) ----------------------------------------------
f0, s0, w0, a0, f1 = sp.symbols("flask salt water acid after", positive=True)       # flask+contents before acid, acid added, weight after
gas = f0 + a0 - f1
check(gas.subs({f0: 1080, a0: 163, f1: 1215}) == 28, "gas = 1080 + 163 - 1215 = 28 gr")
v = sp.symbols("v", nonnegative=True)
dM = f0 + a0 - f1
check(sp.simplify((dM - v) - dM + v) == 0 and (dM.subs({f0: 1080, a0: 163, f1: 1215}) - 0) == 28, "dM = g + v, g = dM - v <= dM for v >= 0; flask 28 gr")
# --- 2. fraction lost and its method-(d) bound --------------------------------------------------------------------
W0, W1, b = sp.symbols("W0 W1 b", positive=True)
L = (W0 - W1) / W0
dL = sp.diff(L, W1)
check(sp.simplify(dL + 1 / W0) == 0, "dL/dW1 = -1/W0")
check(sp.simplify(L.subs(W1, W1 + b) - L + b / W0) == 0 and sp.simplify(L.subs(W1, W1 - b) - L - b / W0) == 0, "W1 +- b moves L by -+ b/W0 (exact: L is linear in W1)")
check((L.subs({W0: 480, W1: 200}) == sp.Rational(7, 12)) and (sp.Rational(10, 480) == sp.Rational(1, 48)), "1 oz: L = 7/12; bound 10/480 = 1/48")
# --- 3. element balance of the calcination of a basic hydrated magnesium carbonate ------------------------------------
# 4 MgCO3 . Mg(OH)2 . n H2O  ->  x MgO + y CO2 + z H2O   (unknown x, y, z; elements Mg, C, O, H)
x, y, z, n = sp.symbols("x y z n", positive=True)
Mg = 4 + 1
C = 4
O = 4 * 3 + 2 + n
H = 2 + 2 * n
eqs = [sp.Eq(Mg, x), sp.Eq(C, y), sp.Eq(O, x + 2 * y + z), sp.Eq(H, 2 * z)]
sol = sp.solve(eqs, [x, y, z], dict=True)[0]
check(sol[x] == 5 and sol[y] == 4 and sp.simplify(sol[z] - (n + 1)) == 0, "balance: 5 MgO + 4 CO2 + (n+1) H2O")
check(sp.simplify(sol[x] + sol[y] * 2 + sol[z] - (4 * 3 + 2 + n)) == 0, "oxygen closes: 5 + 8 + (n+1) = 14 + n")
# mass loss fraction for symbolic molar masses
mMg, mC, mO, mH = sp.symbols("mMg mC mO mH", positive=True)
mMgO, mCO2, mH2O = mMg + mO, mC + 2 * mO, 2 * mH + mO
M_h = 4 * (mMg + mC + 3 * mO) + (mMg + 2 * (mO + mH)) + n * mH2O
loss = 1 - 5 * mMgO / M_h
# the same loss from the products that leave: 4 CO2 + (n+1) H2O
loss2 = (4 * mCO2 + (n + 1) * mH2O) / M_h
check(sp.simplify(loss - loss2) == 0, "loss = (4 CO2 + (n+1) H2O)/M: mass is conserved in the balance")
vals = {mMg: sp.Rational("24.305"), mC: sp.Rational("12.011"), mO: sp.Rational("15.999"), mH: sp.Rational("1.008")}
print("loss, n = 4: %.4f; n = 5: %.4f" % (float(loss.subs(vals).subs(n, 4)), float(loss.subs(vals).subs(n, 5))))
check(round(float(loss.subs(vals).subs(n, 4)), 4) == 0.5691 and round(float(loss.subs(vals).subs(n, 5)), 4) == 0.585, "56.91 and 58.50 percent")
# --- 4. the stoichiometric weight of acid: equal acid for earth and for its calcined form ----------------------------
# MgCO3 + H2SO4 -> MgSO4 + CO2 + H2O and MgO + H2SO4 -> MgSO4 + H2O: one mole of acid per mole of Mg in both
# per unit mass the acid needed by MgO is larger than by MgCO3 by the ratio of molar masses
check(sp.simplify((1 / mMgO) / (1 / (mMg + mC + 3 * mO)) - (mMg + mC + 3 * mO) / mMgO) == 0, "acid per gram of MgO / acid per gram of MgCO3 = M(MgCO3)/M(MgO)")
print("\nep36_sympy.py: %d checks" % N)
print("PASS")
