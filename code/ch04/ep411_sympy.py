# code/ch04/ep411_sympy.py -- SymPy checks of the derivations of episode 4.11 (the indicator as a spring gauge, mean pressure, work, horse power).
# Run from ROOT:  python -X utf8 code/ch04/ep411_sympy.py      (prints PASS at the end)
import sympy as sp

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


k, a, p_atm, p, x, xv = sp.symbols("k a p_atm p x x_v", positive=True)

# S1. (4.323) Static balance of the indicator piston (area a, spring constant k): k x = (p_atm - p) a, x measured from the rest position
#     (p = p_atm).  Assumptions: linear spring ("stretches through equal distances with equal weights", QJS p. 94), no friction, no weight.
x_of_p = sp.solve(sp.Eq(k * x, (p_atm - p) * a), x)[0]
check(sp.simplify(x_of_p - (p_atm - p) * a / k) == 0, "S1: x = (p_atm - p) a / k")
x_vac = x_of_p.subs(p, 0)
check(sp.simplify(x_vac - p_atm * a / k) == 0, "S1b: full vacuum x_v = p_atm a / k")
check(sp.simplify(x_of_p / x_vac - (p_atm - p) / p_atm) == 0, "S1c: x / x_v = (p_atm - p) / p_atm")
# inverse: p from a reading x with the scale fixed by x_v
p_of_x = sp.solve(sp.Eq(x / xv, (p_atm - p) / p_atm), p)[0]
check(sp.simplify(p_of_x - p_atm * (1 - x / xv)) == 0, "S1d: p = p_atm (1 - x / x_v)")
check(sp.simplify(p_of_x.subs(x, xv)) == 0 and sp.simplify(p_of_x.subs(x, 0) - p_atm) == 0, "S1e: p = 0 at x = x_v; p = p_atm at x = 0")
# steam above the atmosphere: p > p_atm gives x < 0 (the spring is compressed), as Farey's scale beyond the zero
check(sp.simplify(sp.diff(x_of_p, p) + a / k) == 0, "S1f: dx/dp = -a/k < 0: a higher pressure lifts the piston")

# S2. (4.326a) The rule of the letter of 1822 (p. 95): a = area of the indicator piston, b = weight laid on it, d = the distance it falls under b,
#     e = the mean distance read from the figure, f = the mean pressure on the engine piston.  "as d to b/a so is e to f": f = b e / (d a).
b_, d_, e_, f_ = sp.symbols("b d e f", positive=True)
f_rule = sp.solve(sp.Eq(d_ / (b_ / a), e_ / f_), f_)[0]
check(sp.simplify(f_rule - b_ * e_ / (d_ * a)) == 0, "S2: f = b e / (d a)")
# calibration of the spring by the weight: k d = b (linearity), then k e / a = b e / (d a)
k_cal = sp.solve(sp.Eq(k * d_, b_), k)[0]
check(sp.simplify(k_cal * e_ / a - f_rule) == 0, "S2b: f = k e / a with k = b/d: the rule is the static balance (4.323) read as a mean")
x_const = b_ / (d_ * a)
check(sp.simplify(x_const * e_ - f_rule) == 0, "S2c: the author's constant b/(d a), printed p. 96 with a b d constant, multiplies e to give f")

# S3. (4.323a) Dynamics: m x'' + c x' + k x = a (p_atm - p(t)), with p_atm - p(t) = P0 + P1 cos(w t) (a step of the load is not needed).
t = sp.symbols("t", real=True)
m, c, w, P1, P0 = sp.symbols("m c w P1 P0", positive=True)
Xc = sp.symbols("Xc", real=True)
X = a * P1 / sp.sqrt((k - m * w**2) ** 2 + (c * w) ** 2)
ph = sp.atan2(c * w, k - m * w**2)
xp = a * P0 / k + X * sp.cos(w * t - ph)
res_ode = m * sp.diff(xp, t, 2) + c * sp.diff(xp, t) + k * xp - a * (P0 + P1 * sp.cos(w * t))
res_num = sp.N(res_ode.subs({m: 0.7, c: 0.4, k: 5.0, w: 1.3, a: 1.1, P0: 0.9, P1: 0.6, t: 0.37}))
res_num2 = sp.N(res_ode.subs({m: 2.0, c: 0.1, k: 3.0, w: 0.4, a: 0.5, P0: 1.2, P1: 2.0, t: 4.1}))
check(abs(res_num) < 1e-12 and abs(res_num2) < 1e-12, "S3: the particular solution satisfies the equation (two parameter sets, residual < 1e-12)")
G = X / (a * P1 / k)
r = sp.symbols("r", positive=True)
zeta = sp.symbols("zeta", positive=True)
Gr = G.subs({c: 2 * zeta * sp.sqrt(m * k), w: r * sp.sqrt(k / m)})
check(sp.simplify(Gr - 1 / sp.sqrt((1 - r**2) ** 2 + (2 * zeta * r) ** 2)) == 0, "S3b: gain G = 1/sqrt((1 - r^2)^2 + (2 zeta r)^2), r = w/w0, w0 = sqrt(k/m)")
check(sp.limit(Gr.subs(zeta, 0), r, 0) == 1, "S3c: G -> 1 as r -> 0: the static reading")
G0 = Gr.subs(zeta, 0)
rstar = sp.solve(sp.Eq(1 / (1 - r**2), sp.Rational(101, 100)), r)
check(len(rstar) == 1 and abs(float(rstar[0]) - 0.0995) < 1e-4, "S3d: undamped gain 1.01 at r = 0.0995 (period ratio 10.05)")
phi = sp.atan(2 * zeta * r / (1 - r**2))
ser = sp.series(phi, r, 0, 2).removeO()
check(sp.simplify(ser - 2 * zeta * r) == 0, "S3e: phase lag 2 zeta r for small r: a time lag 2 zeta / w0")

# S4. (4.326c) Work and mean pressure.  The engine piston (area A, stroke l) feels the net pressure q(x) = p_steam - p_other on one face.
A, l, q = sp.symbols("A l q", positive=True)
xs = sp.symbols("xs", positive=True)
qf = sp.Function("q")
W = sp.integrate(A * q, (xs, 0, l))     # for constant q
check(sp.simplify(W - A * q * l) == 0, "S4: constant net pressure q over the stroke l: W = A q l")
# mean pressure from a figure: pbar = (1/l) int q dx;  the pencil's height is y = (a/k) q, so pbar = (k/a) ybar with ybar = (1/l) int y dx
y_ = sp.symbols("y", positive=True)
check(sp.simplify((k / a) * (a / k * q) - q) == 0, "S4b: q = (k/a) y when the pencil's height y = (a/k) q")
# horse power, double-acting: both faces work: v = 2 l N feet a minute (N double strokes), H = pbar A v / 33000
Nn, d = sp.symbols("N d", positive=True)
v = 2 * l * Nn
H = q * (sp.pi * d**2 / 4) * v / 33000
check(sp.simplify(H - d**2 * q * v / (4 * 33000 / sp.pi)) == 0, "S4c: H = d^2 pbar v / (4 x 33000 / pi)")
check(abs(float(4 * 33000 / sp.pi) - 42016.9) < 0.1 and abs(float(sp.Rational(42000) * sp.pi / (4 * 33000)) - 0.9996) < 1e-4, "S4d: 4 x 33,000/pi = 42,016.9; 42,000 is 0.99960 of it")
# the one-face engine and the double-acting engine: factor 2 (one working stroke a double stroke against two)
check(sp.simplify(H / (H.subs(Nn, Nn / 2)) - 2) == 0, "S4e: a double-acting engine gives twice the power of a single-acting one at the same N, l, d, pbar")

# S5. (4.326b) Mean of n ordinates.  For y(s) on 0 <= s <= 1 and n equal intervals, the mean of the midpoint ordinates is exact for a linear y,
#     and for y = s^2 it is 1/3 - 1/(12 n^2).
n, s, i = sp.symbols("n s i", positive=True, integer=True)
mid_lin = sp.summation(((i - sp.Rational(1, 2)) / n), (i, 1, n)) / n
check(sp.simplify(mid_lin - sp.Rational(1, 2)) == 0, "S5: y = s: the mean of the n midpoint ordinates is 1/2, exact")
mid_sq = sp.summation(((i - sp.Rational(1, 2)) / n) ** 2, (i, 1, n)) / n
check(sp.simplify(mid_sq - (sp.Rational(1, 3) - 1 / (12 * n**2))) == 0, "S5b: y = s^2: the mean of the n midpoint ordinates is 1/3 - 1/(12 n^2)")
right_lin = sp.summation((i / n), (i, 1, n)) / n
check(sp.simplify(right_lin - (sp.Rational(1, 2) + 1 / (2 * n))) == 0, "S5c: y = s: the mean of the n right-end ordinates is 1/2 + 1/(2 n): error 1/(2 n)")
check(sp.Rational(1, 12 * 8**2).evalf(4) < 0.0014 and sp.Rational(1, 12 * 10**2) < sp.Rational(1, 1000), "S5d: 1/(12 n^2) is 0.0013 for n = 8 and 0.00083 for n = 10")

# S6. (4.120) the mean pressure of the diagram with cut-off c: f(c) = c (1 + ln(1/c)); used for the test of the 'eight or ten places'.
cc, xx = sp.symbols("c xx", positive=True)
fc = sp.integrate(1, (xx, 0, cc)) + sp.integrate(cc / xx, (xx, cc, 1))
check(sp.simplify(fc - cc * (1 + sp.log(1 / cc))) == 0, "S6: int_0^1 min(1, c/x) dx = c (1 + ln(1/c))")
check(abs(float(fc.subs(cc, sp.Rational(1, 4))) - 0.5966) < 5e-5, "S6b: f(1/4) = 0.5966")

# S7. Farey's chain: the effective pressure and the horse power.
unb, fric = sp.Rational(975, 100) - sp.Rational(1, 2), sp.Rational(175, 100)
check(unb == sp.Rational(37, 4) and unb - fric == sp.Rational(15, 2), "S7: 9.75 - 0.5 = 9.25; 9.25 - 1.75 = 7.5")
hp_f = sp.Rational(24) ** 2 * 200 * sp.Rational(15, 2) / 42000
check(hp_f == sp.Rational(144, 7) and abs(float(hp_f) - 20.5714) < 1e-4, "S7c: 24^2 x 200 x 7.5 / 42,000 = 144/7 = 20.5714")

# S8. (4.326d) Farey's area rule (p. 485): mean height = (area of the curve / area of the circumscribed parallelogram) x the height of the parallelogram.
Ac, Lx, ym = sp.symbols("A_c L_x y_m", positive=True)
Apar = ym * Lx
mean_y = Ac / Lx
check(sp.simplify(Ac / Apar * ym - mean_y) == 0, "S8: (A_c / A_par) y_max = A_c / L = the mean height")
cl = sp.symbols("c", positive=True)
# for the diagram of cut-off c the curve area is c (1 + ln(1/c)) (height p0 = 1, length 1); the circumscribing parallelogram has area 1
check(sp.simplify((cl * (1 + sp.log(1 / cl))) / 1 * 1 - cl * (1 + sp.log(1 / cl))) == 0, "S8b: the ratio of areas is f(c) itself when p0 = 1 and the length is 1")
# Watt's standard pressure of 33 cubic feet of steam a minute per horse power: H = p V / 33000 with V in cubic inches a minute
Vd, Hh = sp.symbols("Vd Hh", positive=True)
p_std = sp.solve(sp.Eq(Hh, p * Vd / 33000), p)[0]
check(sp.simplify(p_std.subs({Hh: 1, Vd: 33 * 144}) - sp.Rational(33000, 4752)) == 0 and abs(float(sp.Rational(33000, 4752)) - 6.944) < 5e-4, "S8c: p = 33,000 H / V with V = 33 x 144 in^3 a minute: 6.944 lb on the square inch")

print("\nPASS (%d checks)" % N)
