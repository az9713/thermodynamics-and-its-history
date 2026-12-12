"""Episode 7.2: SymPy checks of the derivations (7.39) to (7.41). Run from ROOT: python -X utf8 -I code/ch07/ep72_sympy.py
Last line: PASS."""
import sympy as sp

N = 0


def ok(label, cond):
    global N
    N += 1
    assert cond, label


# (7.39) Crawford: heat lost by the air = heat gained by the water and the vessel, with capacities c per unit of matter
ca, cw, Ma, Mw, dta, dtw, eps = sp.symbols("c_a c_w M_a M_w dt_a dt_w epsilon", positive=True)
alpha = sp.Symbol("alpha", positive=True)
sol = sp.solve(sp.Eq(ca * Ma * dta, cw * Mw * dtw), ca)[0]
ok("7.39 c_a/c_w = (M_w/M_a)(dt_w/dt_a)", sp.simplify(sol / cw - (Mw / Ma) * (dtw / dta)) == 0)
A = (Mw / Ma) * (dtw / dta)
vals = {Mw: 16, Ma: sp.Rational(10, 852), dtw: 3, dta: 47}
ok("7.39 16 x 852/10 x 3/47 = 87.0128 (with 1363.2)", sp.simplify(A.subs(vals) - sp.Rational(16 * 852, 10) * sp.Rational(3, 47)) == 0)
ok("7.39 numeric value 87.0128", abs(float(A.subs(vals)) - 87.0128) < 1e-4)
ok("7.39 with M_w/M_a = 1363 the value is 87 exactly", sp.Rational(1363) * sp.Rational(3, 47) == 87)
# sensitivity to the rise and to the fall
ok("7.39 dA/d(dt_w) at the data = 1363.2/47 = 29.0043", abs(float(sp.diff(A, dtw).subs(vals)) - 1363.2 / 47) < 1e-9)
ok("7.39 dA/d(dt_a) at the data = -87.0128/47", abs(float(sp.diff(A, dta).subs(vals)) + 87.0128 / 47) < 1e-3)
# a loss eps (in units of heat per unit capacity of water) to the surroundings: the air gives c_a M_a dt_a = c_w (M_w dt_w + eps)
sol2 = sp.solve(sp.Eq(ca * Ma * dta, cw * (Mw * dtw + eps)), ca)[0] / cw
ok("7.39 with a loss eps: alpha = (M_w dt_w + eps)/(M_a dt_a)", sp.simplify(sol2 - (Mw * dtw + eps) / (Ma * dta)) == 0)
ok("7.39 a loss of 1/4 degree on 16 ounces (eps = 4) moves alpha by 4/(10/852 x 47) = 7.2511",
   abs(float((sol2 - A).subs({eps: sp.Rational(16, 4)}).subs(vals)) - 7.2511) < 1e-3)

# (7.40) Wilcke: a body of weight m and specific heat s (water = 1) at A, put in an equal weight of ice-cold water (0) -> mixture N
s, m, Aa, Nn, K = sp.symbols("s m A N K", positive=True)
mixed = sp.solve(sp.Eq(m * s * (Aa - Nn), m * 1 * (Nn - 0)), s)[0]
ok("7.40 s = N/(A - N)", sp.simplify(mixed - Nn / (Aa - Nn)) == 0)
Kw = (Aa - Nn) / Nn
ok("7.40 s = 1/K with K = (A - N)/N", sp.simplify(mixed - 1 / Kw) == 0)
mw = sp.Symbol("m_w", positive=True)
mixed2 = sp.solve(sp.Eq(m * s * (Aa - Nn), mw * (Nn - 0)), s)[0]
ok("7.40 with unequal weights s = (m_w/m)/K", sp.simplify(mixed2 - (mw / m) / Kw) == 0)
ok("7.40 gold row 1: K(73; 7/2) = 139/7", sp.nsimplify(Kw.subs({Aa: 73, Nn: sp.Rational(7, 2)})) == sp.Rational(139, 7))
# the temperature of the mixture from s: N = A s/(1 + s)
Nsol = sp.solve(sp.Eq(Nn, Aa * s / (1 + s)), Nn)
ok("7.40 N = A s/(1 + s) agrees with s = N/(A - N)", sp.simplify(sp.solve(sp.Eq(s, Nn / (Aa - Nn)), Nn)[0] - Aa * s / (1 + s)) == 0)
# a heat capacity that depends on the temperature: with s a function of the temperature the equation is an integral
t = sp.Symbol("t", positive=True)
s0, s1 = sp.symbols("s_0 s_1", positive=True)
sl = s0 + s1 * t
lhs = sp.integrate(sl, (t, Nn, Aa))
ok("7.40 with s linear in t the mean s over N to A is s_0 + s_1 (A + N)/2", sp.simplify(lhs / (Aa - Nn) - (s0 + s1 * (Aa + Nn) / 2)) == 0)

# (7.41) the size of a derived digit against a raw datum
dK_dN = sp.diff(Kw, Nn)
dK_dA = sp.diff(Kw, Aa)
ok("7.41 dK/dN = -A/N^2", sp.simplify(dK_dN + Aa / Nn ** 2) == 0)
ok("7.41 dK/dA = 1/N", sp.simplify(dK_dA - 1 / Nn) == 0)
b1 = (Aa / Nn ** 2 / 8).subs({Aa: 73, Nn: sp.Rational(7, 2)})
b3 = (Aa / Nn ** 2 / 8).subs({Aa: 53, Nn: sp.Rational(5, 2)})
ok("7.41 bound from N at row 1 = 0.745", abs(float(b1) - 0.7449) < 1e-3)
ok("7.41 bound from N at row 3 = 1.06", abs(float(b3) - 1.06) < 1e-9)
ok("7.41 the half-unit of the third decimal of K is 0.0005, smaller than the row-1 bound by a factor above 1000", float(b1) / 0.0005 > 1000)

print("checks:", N)
print("PASS")
