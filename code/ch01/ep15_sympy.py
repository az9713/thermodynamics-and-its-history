# code/ch01/ep15_sympy.py -- SymPy checks of the derivations of ch01/ep15.md (episode 1.5).
# Run:  python -X utf8 code/ch01/ep15_sympy.py      (prints PASS at the end)
import sympy as sp

n, N, k, P = sp.symbols("n N k P", positive=True, integer=True)
z, H0, p0, rho0, g, gHg, x, ellstar = sp.symbols("z H_0 p_0 rho_0 g g_Hg x ell_star", positive=True)

# A. (1.81): Hooke's rule "35. and some additional number ... numerator ... the number of the place
#    multipli'd by 35 ... denominator ... the pressure ... sustain'd by that part"
ell_hooke = 35 + 35 * n / (1000 - n)
assert sp.simplify(ell_hooke - 35000 / (1000 - n)) == 0
# general form: l_n = l* N/(N - n) = l* + l* n/(N - n)
assert sp.simplify(ellstar + ellstar * n / (N - n) - ellstar * N / (N - n)) == 0
# B. (1.82): P_n l_n = N l* = H0
assert sp.simplify((N - n) * ellstar * N / (N - n) - N * ellstar) == 0
print("A, B: (1.81) 35 + 35n/(1000-n) = 35000/(1000-n); (1.82) P_n l_n = N l* : OK")

# C. (1.84): hydrostatic equation with rho = rho0 p/p0; solution and uniqueness
p = sp.Function("p")
Hdef = p0 / (rho0 * g)
sol = sp.dsolve(sp.Eq(p(z).diff(z), -rho0 * g * p(z) / p0), p(z), ics={p(0): p0})
assert sp.simplify(sol.rhs - p0 * sp.exp(-z / Hdef)) == 0
# uniqueness step: for any solution q, d/dz (q e^{z/H0}) = 0
q = sp.Function("q")
expr = sp.diff(q(z) * sp.exp(z / H0), z).subs(sp.Derivative(q(z), z), -q(z) / H0)
assert sp.simplify(expr) == 0
# units: p0 as weight per area = (weight density of mercury) x 30 in; rho0 g = gHg/sigma
sigma = sp.Integer(14000)
H0_val = (gHg * 30) / (gHg / sigma)        # inches
assert sp.simplify(H0_val - 420000) == 0 and sp.Rational(420000, 12) == 35000
print("C: (1.84) p = p0 exp(-z/H0), H0 = p0/(rho0 g) = sigma x 30 in = 35000 ft; uniqueness step: OK")

# D. weight above height z in the continuous model equals p(z): int_z^oo rho g dz' = p(z)
pz = p0 * sp.exp(-z / H0)
zz = sp.symbols("zz", positive=True)
rho_g = (p0 / H0) * sp.exp(-zz / H0)     # rho g = (rho0 g) p/p0 = (p0/H0)(p/p0)
assert sp.simplify(sp.integrate(rho_g, (zz, z, sp.oo)) - pz) == 0
# height where the pressure is P/N of p0: H0 ln(N/P); slab between P+1 and P: H0 ln((P+1)/P)
zP = H0 * sp.log(N / P)
assert sp.simplify(pz.subs(z, zP) - p0 * P / N) == 0
slab = sp.simplify(H0 * sp.log(N / P) - H0 * sp.log(N / (P + 1)))
assert sp.simplify(sp.expand_log(slab - H0 * sp.log((P + 1) / P), force=True)) == 0
print("D: weight above z = p(z); level P/N at H0 ln(N/P); slab H0 ln((P+1)/P): OK")

# E. Lemma: 1/(k+1) < ln(1 + 1/k) < 1/k for k >= 1 (equivalently for x = 1/k in (0, 1]:
#    x/(1+x) < ln(1+x) < x). f1 = ln(1+x) - x/(1+x), f2 = x - ln(1+x): f(0) = 0, f' > 0 on x > 0.
f1 = sp.log(1 + x) - x / (1 + x)
f2 = x - sp.log(1 + x)
assert f1.subs(x, 0) == 0 and f2.subs(x, 0) == 0
assert sp.simplify(sp.diff(f1, x) - x / (1 + x) ** 2) == 0
assert sp.simplify(sp.diff(f2, x) - x / (1 + x)) == 0
print("E: lemma x/(1+x) < ln(1+x) < x: derivatives x/(1+x)^2 > 0 and x/(1+x) > 0: OK")

# F. telescoping: sum_{k=a}^{b} (1/k - 1/(k+1)) = 1/a - 1/(b+1); with a = N-n, b = N-1: n/(N(N-n))
a, b = sp.symbols("a b", positive=True, integer=True)
tele = sp.summation(1 / k - 1 / (k + 1), (k, a, b))
assert sp.simplify(tele - (1 / a - 1 / (b + 1))) == 0
assert sp.simplify((1 / a - 1 / (b + 1)).subs({a: N - n, b: N - 1}) - n / (N * (N - n))) == 0
# and sum_{k=a}^{b} ln((k+1)/k) = ln((b+1)/a): check numerically for a range
for aa in range(1, 30):
    for bb in range(aa, 40):
        s = sum(sp.log(sp.Rational(kk + 1, kk)) for kk in range(aa, bb + 1))
        assert sp.simplify(sp.expand_log(s - sp.log(sp.Rational(bb + 1, aa)), force=True)) == 0
# index change: sum_{j=1}^{n} 1/(N-j) = sum_{k=N-n}^{N-1} 1/k  (checked for small N)
for NN in range(2, 40):
    for nn in range(1, NN):
        assert sum(sp.Rational(1, NN - j) for j in range(1, nn + 1)) == sum(sp.Rational(1, kk) for kk in range(NN - nn, NN))
print("F: telescoping sums, index change and n/(N(N-n)): OK")

# G. (1.86)(ii): H_{N-1} > ln N from 1/k > ln((k+1)/k), and H_{N-1} < 1 + ln(N-1) from 1/k < ln(k/(k-1))
for NN in (2, 3, 10, 100, 1000):
    HN1 = sum(sp.Rational(1, kk) for kk in range(1, NN))
    assert HN1 > sp.log(NN) and HN1 < 1 + sp.log(NN - 1) + (0 if NN > 2 else 1)
print("G: ln N < H_(N-1) (< 1 + ln(N-1) for N >= 3): OK")

# H. (1.104) of ep16 is checked in ep16_checks.py.
print("PASS")
