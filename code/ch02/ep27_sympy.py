# code/ch02/ep27_sympy.py -- SymPy checks of the derivations of ch02/ep27.md:
# (2.142) the air vessel by the reciprocal proportion; (2.144) the isothermal mean
# head; (2.147) the chord bound (mean of a convex head below the mean of its end
# values); (2.148) the time to fill NN under Papin's rule h = v^2/64.
# Run from ROOT:  python -X utf8 code/ch02/ep27_sympy.py      (prints PASS)
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert bool(cond), "FAILED: " + label
    N += 1


V, V0, Hw, x, al, be = sp.symbols("V V_0 H_w x alpha beta", positive=True)

# (2.142) Head above the ordinary when the air of NN occupies V of its first V0:
# (H): p V = p0 V0, p in airs -> p = V0/V; head above the ordinary = Hw (p - 1).
z = Hw * (V0 / V - 1)
check(sp.simplify(z.subs({V: V0 / 3, Hw: 32}) - 64) == 0, "z(V0/3) = 64")
check(sp.simplify(z.subs({V: 2 * V0 / 3, Hw: 32}) - 16) == 0, "z(2V0/3) = 16")

# (2.144) Mean head over the volume expelled: zbar = (1/(V0/3)) int_{V0/3}^{2V0/3} z dV
zbar = sp.integrate(z, (V, V0 / 3, 2 * V0 / 3)) / (V0 / 3)
check(sp.simplify(zbar - Hw * (3 * sp.log(2) - 1)) == 0, "zbar = Hw (3 ln 2 - 1)")
check(sp.simplify(zbar.subs(Hw, 32) - (96 * sp.log(2) - 32)) == 0, "zbar = 96 ln 2 - 32")
# Step by step: the antiderivative of V0/V - 1 is V0 ln V - V
G = V0 * sp.log(V) - V
check(sp.simplify(sp.diff(G, V) - (V0 / V - 1)) == 0, "antiderivative")
step = G.subs(V, 2 * V0 / 3) - G.subs(V, V0 / 3)
check(sp.simplify(sp.expand_log(step, force=True) - (V0 * sp.log(2) - V0 / 3)) == 0, "G(2V0/3) - G(V0/3) = V0 ln 2 - V0/3")
check(abs(float(96 * sp.log(2) - 32) - 34.542) < 0.001, "34.54")
# The work on the water equals (weight of unit volume) x zbar x volume expelled:
# with p - p0 = varpi_w z (z in pieds of water), W = varpi_w int z dV.
w = sp.symbols("varpi_w", positive=True)
W = w * sp.integrate(z, (V, V0 / 3, 2 * V0 / 3))
check(sp.simplify(W - w * zbar * V0 / 3) == 0, "W = varpi_w zbar (V0/3)")

# (2.147) chord bound: z is convex (z'' > 0); on [al, be] the mean of z is at most
# the mean of its end values, with equality only for a linear z.
check(sp.simplify(sp.diff(z, V, 2) - 2 * Hw * V0 / V ** 3) == 0, "z'' = 2 Hw V0 / V^3 > 0")
# chord c(V) through (al, z(al)) and (be, z(be)); c - z >= 0 between them for this z:
c = z.subs(V, al) + (z.subs(V, be) - z.subs(V, al)) * (V - al) / (be - al)
diff = sp.factor(sp.simplify(c - z))
check(sp.simplify(diff - Hw * V0 * (V - al) * (be - V) / (al * be * V)) == 0, "c - z = Hw V0 (V-al)(be-V)/(al be V)")
mean_c = sp.integrate(c, (V, al, be)) / (be - al)
check(sp.simplify(mean_c - (z.subs(V, al) + z.subs(V, be)) / 2) == 0, "mean of the chord = mean of the end values")
gapint = sp.simplify(sp.integrate(diff, (V, al, be)) / (be - al))
num = gapint.subs({Hw: 32, V0: 1, al: sp.Rational(1, 3), be: sp.Rational(2, 3)})
check(sp.simplify(num - (40 - (96 * sp.log(2) - 32))) == 0, "40 - 34.54 is the mean of c - z")

# (2.148) Fill time under h = v^2/64 (v in pieds a second, h in pieds), steam held at a
# head of 64 pieds above the ordinary: driving head 64 - z = 96 - 32 V0/V.
# -dV/dt = a v, v = 8 sqrt(h)  ->  t = int_{V0/3}^{2V0/3} dV / (8 a sqrt(96 - 32 V0/V)).
a = sp.symbols("a", positive=True)
# substitution V = V0 x: t = V0/(8 a sqrt 32) int_{1/3}^{2/3} sqrt(x)/sqrt(3x - 1) dx
check(sp.simplify(1 / (8 * sp.sqrt(96 - 32 / x)) - sp.sqrt(x) / (8 * sp.sqrt(32) * sp.sqrt(3 * x - 1))) == 0,
      "integrand after V = V0 x")
Fx = sp.sqrt(x) * sp.sqrt(3 * x - 1) / 3 + sp.log(sp.sqrt(3 * x) + sp.sqrt(3 * x - 1)) / (3 * sp.sqrt(3))
check(sp.simplify(sp.diff(Fx, x) - sp.sqrt(x) / sp.sqrt(3 * x - 1)) == 0, "antiderivative of sqrt(x)/sqrt(3x-1)")
Ival = sp.simplify(Fx.subs(x, sp.Rational(2, 3)) - Fx.subs(x, sp.Rational(1, 3)))
check(sp.simplify(Ival - (sp.sqrt(6) + sp.sqrt(3) * sp.log(1 + sp.sqrt(2))) / 9) == 0, "I = (sqrt6 + sqrt3 ln(1+sqrt2))/9")
Inum = sp.integrate(sp.sqrt(x) / sp.sqrt(3 * x - 1), (x, sp.Rational(1, 3), sp.Rational(2, 3)))
check(abs(float(Inum) - float(Ival)) < 1e-12, "direct integral agrees")
t = (sp.pi * sp.Rational(23, 24) ** 2 * 3) * Ival / (32 * sp.sqrt(2) * (sp.pi / 36))
check(abs(float(t) - 0.968) < 0.0005, "t = 0.968 s")
check(sp.simplify(sp.sqrt(32) * 8 - 32 * sp.sqrt(2)) == 0, "8 sqrt 32 = 32 sqrt 2")
# (2.149) bullets at 45 degrees: range R = u^2 sin(2 th)/g; vertical height u^2/(2g) = R/2 at 45 degrees
u, g, tt, th = sp.symbols("u g t theta", positive=True)
y = u * sp.sin(th) * tt - g * tt ** 2 / 2
t1 = [r for r in sp.solve(sp.Eq(y, 0), tt) if r != 0][0]
R = sp.simplify(u * sp.cos(th) * t1)
check(sp.simplify(R - u ** 2 * sp.sin(2 * th) / g) == 0, "R = u^2 sin 2theta / g")
R45 = sp.simplify(R.subs(th, sp.pi / 4))
check(sp.simplify(R45 - u ** 2 / g) == 0, "R(45) = u^2/g")
yv = u * tt - g * tt ** 2 / 2
tm = sp.solve(sp.diff(yv, tt), tt)[0]
hmax = sp.simplify(yv.subs(tt, tm))
check(sp.simplify(hmax - u ** 2 / (2 * g)) == 0 and sp.simplify(hmax - R45 / 2) == 0, "height = R/2")

print("zbar =", sp.expand_log(sp.simplify(zbar.subs(Hw, 32)), force=True), "=", float(sp.simplify(zbar.subs(Hw, 32))), "; t =", float(t), "s")

print("PASS (" + str(N) + " checks)")
