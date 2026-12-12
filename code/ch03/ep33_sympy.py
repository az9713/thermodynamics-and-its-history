# code/ch03/ep33_sympy.py -- SymPy checks of every derivation of episode 3.3 (Bernoulli, Hydrodynamica 1738,
# Sectio X). Each section is named in the text as <!-- code: code/ch03/ep33_sympy.py §n -->.
#   §1  Layer 1: the two causes, the weight (3.43), the limit (3.44), the first order (3.45), the pole
#   §2  Layer 2, part A: p = (1/3) n m <v^2> from an isotropic distribution (3.59), the scaling (3.60)
#   §3  Layer 2, part B: a column of rods (3.61), the lattice (3.62), the factor of (3.43) from it (3.63),
#       the comparison with the second virial coefficient of hard spheres (3.64)
#   §4  the work of compression, (3.53): the integral of the equation of motion of p. 229 and p. 231
#   §5  exact rational checks of (3.47), (3.48), (3.50), (3.51), (3.52)
# Run from ROOT:  python -X utf8 code/ch03/ep33_sympy.py      (prints PASS at the end)
from fractions import Fraction as F

import sympy as sp

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def zero(expr):
    return sp.simplify(expr) == 0


def section(t):
    print("\n== " + t + " ==")


# symbols: chapter notation of CH03-FRAME.md (Lambda_0, Lambda_s, s, eta, mu, ell, d_p, v)
s, mu, ell, dp, v, m_p, n, u = sp.symbols("s mu ell d_p v m_p n u", positive=True)
eta = sp.Symbol("eta", positive=True)
Lam0 = sp.Symbol("Lambda_0", positive=True)

# ----------------------------------------------------------------------------------------------
section("§1 Layer 1: pp. 201 to 203")
# first cause, p. 201: natural : compressed = s^(2/3) : 1 (number of particles at the lid n : n / s^(2/3))
n0 = sp.Symbol("n_0", positive=True)
n_s = n0 / s ** sp.Rational(2, 3)
check(zero(n0 / n_s - s ** sp.Rational(2, 3)), "first cause: n_0 : n_s = s^(2/3) : 1")
# second cause, p. 201-202: frequency of impacts inversely as the mean gap between the surfaces
gap0 = ell - dp
gap_s = ell * s ** sp.Rational(1, 3) - dp
freq_ratio = (1 / gap0) / (1 / gap_s)          # natural : compressed
check(zero(freq_ratio - gap_s / gap0), "second cause: natural : compressed = (ell s^(1/3) - d_p) : (ell - d_p)")
# both causes, [p202-b]
force_ratio = (n0 / n_s) * freq_ratio           # natural : compressed
check(zero(force_ratio - s ** sp.Rational(2, 3) * gap_s / gap0), "(3.42) both causes")
# substitution of p. 202: ell : d_p = 1 : cbrt(eta), mu = cbrt(eta), d_p = mu ell
fr_mu = sp.simplify(force_ratio.subs(dp, mu * ell))
check(zero(fr_mu - (s - mu * s ** sp.Rational(2, 3)) / (1 - mu)), "(3.42) with d_p = mu ell: (s - mu s^(2/3)) : (1 - mu)")
# the weight: Lambda_s holds the compressed air, Lambda_0 the natural air, so Lambda_s = Lambda_0 / force_ratio
Lam_s = sp.simplify(Lam0 / fr_mu)
printed = Lam0 * (1 - eta ** sp.Rational(1, 3)) / (s - (eta * s ** 2) ** sp.Rational(1, 3))   # [p202-d]
check(zero(Lam_s.subs(mu, eta ** sp.Rational(1, 3)) - printed), "(3.43) equals the printed form [p202-d]")
check(zero(Lam_s - Lam0 * (1 - mu) / (s - mu * s ** sp.Rational(2, 3))), "(3.43) in mu")
# limit eta -> 0 (3.44)
check(sp.limit(Lam_s, mu, 0) == Lam0 / s, "(3.44) limit mu -> 0 is Lambda_0 / s")
# first order (3.45)
ser = sp.series(Lam_s * s / Lam0, mu, 0, 2).removeO()
check(zero(ser - (1 + mu * (s ** sp.Rational(-1, 3) - 1))), "(3.45) first order: 1 + mu (s^(-1/3) - 1)")
check(sp.simplify(ser.subs(s, sp.Rational(1, 8)) - (1 + mu)) == 0, "(3.45) at s = 1/8 the first-order excess is mu")
# pole: the weight is infinite where the particles touch, s = eta = mu^3
den = s - mu * s ** sp.Rational(2, 3)
sol = sp.solve(sp.Eq(den, 0), s)
check(sol == [mu ** 3], "the denominator vanishes only at s = mu^3 = eta")
# sign of the correction for s < 1 (substitute s = t^3, 0 < t < 1): s(1-mu) - (s - mu s^(2/3)) = mu s^(2/3) (1 - s^(1/3)) > 0,
# so s Lambda_s / Lambda_0 > 1 for s < 1
t = sp.Symbol("t", positive=True)
diff = sp.simplify((s * (1 - mu) - (s - mu * s ** sp.Rational(2, 3))).subs(s, t ** 3))
check(zero(diff - mu * t ** 2 * (1 - t)), "s(1-mu) - (s - mu s^(2/3)) = mu s^(2/3)(1 - s^(1/3)) > 0 for 0 < s < 1")
# the three states of the example of p. 203 (the numbers of §7)
check(F(120, 100) == F(240, 200), "the same ratio 1.2 at density 1 and at density 2")
check(F(240) - F(200) == 2 * (F(120) - F(100)), "the increments 20 and 40 are in the ratio of the densities 1 : 2")
print("section 1 ok")

# ----------------------------------------------------------------------------------------------
section("§2 Layer 2, part A: p = (1/3) n m <v^2>")
th, ph, w = sp.symbols("theta phi w", real=True)
# Wall at x = 0, gas at x > 0, unit normal pointing into the gas. A particle of velocity of speed w at the polar angle
# th from the normal has v_x = w cos th. It reaches the wall if v_x < 0, i.e. th in (pi/2, pi). Substituting
# th -> pi - th, it is the hemisphere th in (0, pi/2) with the particle's |v_x| = w cos th.
# Impacts per unit area and time of the particles in the solid angle d(Omega): n (dOmega / 4 pi) w cos th.
# Impulse per impact: 2 m_p w cos th. Pressure = impulse per area and time.
dOmega_over_4pi = sp.sin(th) / (4 * sp.pi)
integrand = n * dOmega_over_4pi * (w * sp.cos(th)) * (2 * m_p * w * sp.cos(th))
p_one_speed = sp.integrate(sp.integrate(integrand, (ph, 0, 2 * sp.pi)), (th, 0, sp.pi / 2))
check(zero(p_one_speed - n * m_p * w ** 2 / 3), "(3.59) one speed, isotropic: p = n m w^2 / 3")
# <v_x^2> over the full sphere
vx2 = sp.integrate(sp.integrate((w * sp.cos(th)) ** 2 * sp.sin(th) / (4 * sp.pi), (ph, 0, 2 * sp.pi)), (th, 0, sp.pi))
check(zero(vx2 - w ** 2 / 3), "<v_x^2> = w^2/3 on the sphere")
check(zero(p_one_speed - n * m_p * vx2), "p = n m <v_x^2>")
# a distribution of speeds: p is linear in w^2 for each speed shell, so p = (1/3) n m <w^2> (the angular integral
# does not depend on w). Check on two shells with weights a and 1 - a.
a, w1, w2 = sp.symbols("a w1 w2", positive=True)
p_mix = a * p_one_speed.subs(w, w1) + (1 - a) * p_one_speed.subs(w, w2)
check(zero(p_mix - n * m_p * (a * w1 ** 2 + (1 - a) * w2 ** 2) / 3), "(3.59) mixture of two speeds")
# all particles along the axis (Bernoulli's picture): half of them go to the wall, each with w: impacts n w/2, impulse 2 m w
p_axis = (n * w / 2) * (2 * m_p * w)
check(zero(p_axis - n * m_p * w ** 2), "all on the axis: p = n m w^2")
check(zero(p_axis / p_one_speed - 3), "ratio axis : isotropic = 3")
# one third of the particles on each of the three axes, half of those on the normal axis go to the wall (the picture of p. 201 read this way)
p_axis3 = (n / 3) * (w / 2) * (2 * m_p * w)
check(zero(p_axis3 - p_one_speed), "one third of the particles on each axis gives the isotropic pressure n m w^2 / 3")
# scaling (3.60): every speed multiplied by lam multiplies p by lam^2
lam = sp.Symbol("lambda", positive=True)
check(zero(p_one_speed.subs(w, lam * w) - lam ** 2 * p_one_speed), "(3.60) p scales as lambda^2")
# at fixed number density the pressure over density: p / rho = <v^2>/3 with rho = n m
check(zero(p_one_speed / (n * m_p) - w ** 2 / 3), "p / rho = w^2/3")
# the equal-heat theorem of §7: at equal <v^2>, p is proportional to n; the increment of p for an increment of <v^2> is proportional to n
W2 = sp.Symbol("W2", positive=True)            # W2 stands for <v^2>
check(zero(sp.diff(n * m_p * W2 / 3, W2) - n * m_p / 3), "dp / d<v^2> = n m / 3: proportional to the density")
print("section 2 ok")

# ----------------------------------------------------------------------------------------------
section("§3 Layer 2, part B: columns of rods and the factor of p. 202")
# (3.61) the contraction map. Rods i = 1..N from the lid at 0 to the bottom at L, length dp, centres x_i.
# y_i = x_i - (i - 1/2) dp. Constraints: x_1 >= dp/2 <=> y_1 >= 0 ; x_N <= L - dp/2 <=> y_N <= L - N dp ;
# x_{i+1} - x_i >= dp <=> y_{i+1} >= y_i.
N = sp.Symbol("N", positive=True, integer=True)
L = sp.Symbol("L", positive=True)
i = sp.Symbol("i", positive=True, integer=True)
xi, xi1 = sp.symbols("x_i x_ip1", real=True)
yi = xi - (i - sp.Rational(1, 2)) * dp
yi1 = xi1 - ((i + 1) - sp.Rational(1, 2)) * dp
check(zero((yi1 - yi) - ((xi1 - xi) - dp)), "y_{i+1} - y_i = x_{i+1} - x_i - d_p")
check(zero(yi.subs({xi: dp / 2, i: 1})), "x_1 = dp/2 gives y_1 = 0")
check(zero(yi.subs({xi: L - dp / 2, i: N}) - (L - N * dp)), "x_N = L - dp/2 gives y_N = L - N dp")
Lp = L - N * dp
# (3.61) mean force on the lid: sum of m u_k^2 / L'. One ghost of speed u_k bounces between 0 and L':
# period 2L'/u_k, one impact of impulse 2 m u_k per period.
uk = sp.Symbol("u_k", positive=True)
period = 2 * Lp / uk
force_one = 2 * m_p * uk / period
check(zero(force_one - m_p * uk ** 2 / Lp), "(3.61) one ghost: mean force m u^2 / L'")
# equal speeds u: F = N m u^2 / (L - N dp)
F_col = N * m_p * u ** 2 / Lp
check(zero(F_col - m_p * u ** 2 / (L / N - dp)), "(3.62) F = m u^2 / (L/N - d_p) : the gap, not the spacing")
# lattice: natural state: spacing ell0 in all three directions; compressed: ell = ell0 s^(1/3) (the similar lattice)
ell0, A, H = sp.symbols("ell_0 A H", positive=True)
ell_s = ell0 * s ** sp.Rational(1, 3)
n_columns = A / ell_s ** 2
check(zero(n_columns / (A / ell0 ** 2) - s ** sp.Rational(-2, 3)), "the number of columns grows as s^(-2/3): the first cause")
N_per = H * s / ell_s                       # rods in a column of height H s
F_lid = n_columns * m_p * u ** 2 / (H * s / N_per - dp)
check(zero(F_lid - A * m_p * u ** 2 / (ell_s ** 2 * (ell_s - dp))), "(3.62) F_lid = A m u^2 / (ell^2 (ell - d_p))")
F_nat = F_lid.subs(s, 1)
ratio = sp.simplify((F_lid / F_nat).subs(dp, mu * ell0))
bern = (1 - mu) / (s - mu * s ** sp.Rational(2, 3))
check(zero(ratio - bern), "(3.63) the lattice of rods gives the factor (1 - mu)/(s - mu s^(2/3)) of (3.43)")
# the point limit
check(sp.limit(ratio, mu, 0) == 1 / s, "(3.63) at d_p = 0: weights inversely as the spaces")
# pressure of the lattice, in terms of the lattice density n_L = 1 / ell^3 (point limit: p = n_L m u^2)
p_lat = F_lid / A
nL = 1 / ell_s ** 3
check(zero(p_lat / (nL * m_p * u ** 2) - ell_s / (ell_s - dp)), "p / (n_L m u^2) = ell / (ell - d_p)")
# (3.64) series in x = d_p / ell
x = sp.Symbol("x", positive=True)
ser_b = sp.series(1 / (1 - x), x, 0, 4).removeO()
check(zero(ser_b - (1 + x + x ** 2 + x ** 3)), "ell/(ell - d_p) = 1 + x + x^2 + x^3 + ..., x = d_p/ell")
# second virial coefficient of hard spheres from the Mayer function f = -1 for r < d_p, 0 for r > d_p:
r = sp.Symbol("r", positive=True)
B2 = sp.Rational(-1, 2) * sp.integrate(-1 * 4 * sp.pi * r ** 2, (r, 0, dp))
check(zero(B2 - 2 * sp.pi * dp ** 3 / 3), "B_2 = (2 pi / 3) d_p^3 for hard spheres [the Mayer function is the assumption]")
# with n_L = 1 / ell^3: B_2 n_L = (2 pi / 3) x^3
check(zero((B2 / ell ** 3).subs(dp, x * ell) - 2 * sp.pi * x ** 3 / 3), "B_2 n_L = (2 pi/3) x^3")
# the simple cubic lattice of touching spheres: volume fraction pi/6
check(zero(sp.Rational(4, 3) * sp.pi * (dp / 2) ** 3 / dp ** 3 - sp.pi / 6), "touching cubic lattice: volume fraction pi/6")
# eta = mu^3 and the volume fraction at the natural state: phi_0 = (pi/6) eta
check(zero(sp.Rational(4, 3) * sp.pi * (dp / 2) ** 3 / ell0 ** 3 - (sp.pi / 6) * (dp / ell0) ** 3), "phi_0 = (pi/6) mu^3")
print("section 3 ok")

# ----------------------------------------------------------------------------------------------
section("§4 The work of compression, p. 229 to 232")
a, xx, p_, P_, xi_ = sp.symbols("a x p P xi", positive=True)
# §42 (p. 231): the support (weight P) rests on the air; the atmosphere (weight p) also presses down;
# the air below has the elastic pressure a p /(a - x) at the descent x.
# P v dv = (P + p - a p/(a - xi)) dxi
rhs = P_ + p_ - a * p_ / (a - xi_)
check(zero(rhs - (P_ - xi_ * p_ / (a - xi_))), "p. 231: P + p - a p/(a - x) = P - x p/(a - x)")
E = P_ * xx + p_ * xx - a * p_ * sp.log(a / (a - xx))         # [p231-a]: (1/2) P v^2
check(zero(sp.diff(E, xx) - rhs.subs(xi_, xx)), "d/dx of (P x + p x - a p ln(a/(a-x))) = the force")
check(sp.limit(E, xx, 0) == 0, "E(0) = 0")
dl = sp.Symbol("delta", positive=True)           # a = x + delta, so that a - xi > 0 on the whole path (0 <= xi <= x)
check(zero(sp.integrate(rhs.subs(a, xx + dl), (xi_, 0, xx)) - E.subs(a, xx + dl)), "the integral from 0 to x is [p231-a]")
# velocity from the energy: v(x) = sqrt(2 E / P) satisfies P v dv/dx = force
vv = sp.sqrt(2 * E / P_)
check(zero(P_ * vv * sp.diff(vv, xx) - rhs.subs(xi_, xx)), "v(x) = sqrt(2E/P) satisfies P v v' = P + p - a p/(a - x)")
# §40 (p. 229): in the vacuum, the weight p rests on the support and P is added: moving weight P + p
rhs40 = P_ + p_ - a * p_ / (a - xi_)
E40 = (P_ + p_) * xx - a * p_ * sp.log(a / (a - xx))          # [p229-b]: (1/2)(P + p) v^2
check(zero(sp.diff(E40, xx) - rhs40.subs(xi_, xx)), "[p229-b] differentiates to the force of [p229-a]")
# the vis viva passed to the air, W = - p x + a p ln(a/(a - x)) (p. 231) is the work done on the air
W = -p_ * xx + a * p_ * sp.log(a / (a - xx))
# the weights P and p do the work (P + p) x ; (1/2) P v^2 = E stays in the support; the rest passes to the air
check(zero((P_ * xx + p_ * xx - E) - a * p_ * sp.log(a / (a - xx))), "(P + p) x - E = a p ln(a/(a-x))")
check(zero(W - (a * p_ * sp.log(a / (a - xx)) - p_ * xx)), "W = a p ln(a/(a-x)) - p x (p. 231: the vis viva that passes to the air)")
# the work against the isothermal pressure of the enclosed air, from a to a - x: a p ln(a/(a-x))
# (fundamental theorem of calculus; SymPy picks a wrong branch of the logarithm for this definite integral)
work_air = a * p_ * sp.log(a / (a - xx))
check(zero(sp.diff(work_air, xx) - a * p_ / (a - xx)) and sp.limit(work_air, xx, 0) == 0, "d/dx of a p ln(a/(a-x)) = a p/(a - x), and it is 0 at x = 0")
# the work done by the atmosphere p over the same descent is p x: the net is the vis viva "which passes to the air"
check(zero(work_air - p_ * xx - W), "work on the air less p x is W")
# the divergence: W -> infinity as x -> a (an air that can expand without limit holds an infinite vis viva, p. 230)
check(sp.limit(W.subs({a: 1, p_: 1}), xx, 1, "-") == sp.oo, "W diverges as x -> a")
# isothermal check: p V = const with V = A (a - x): the work a p ln(a/(a-x)) is p0 V0 ln(V0/V)
p0, V0, V = sp.symbols("p_0 V_0 V", positive=True)
Vs = sp.Symbol("V_s", positive=True)
Wiso = -sp.integrate(p0 * V0 / V, (V, V0, Vs))          # work done on the gas from V0 to Vs
check(zero(Wiso - p0 * V0 * sp.log(V0 / Vs)), "isothermal work on the gas: p0 V0 ln(V0/Vs)")
print("section 4 ok")

# ----------------------------------------------------------------------------------------------
section("§5 Exact rational checks")
check(F(29 * 600, 28 * 500) == F(87, 70), "(3.50) 29 x 600 / (28 x 500) = 87/70")
check(66 * 144 == 9504, "(3.51) 66 pieds = 9504 lignes")
check(F(11000) * F(7, 3) == F(77000, 3), "(3.52) 11000 x 7/3 = 77000/3")
check(F(523, 1000) * F(100, 76) == F(523, 760), "(3.48) 523/1000 x 100/76 = 523/760")
check(F(55, 73) > F(3, 4) and F(55, 73) - F(3, 4) == F(1, 292), "(3.48) 55/73 exceeds 3/4 by 1/292")
print("section 5 ok")

print("\nPASS  ep33_sympy.py  (%d checks)" % N_CHECKS)
