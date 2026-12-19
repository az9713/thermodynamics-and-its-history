# ponytail: checks for the frame of chapter 24 (W1a). Run from the book root: python -X utf8 code/ch24/units.py ; prints PASS.
# Sections: 1 dates, weekdays, day counts; 2 the conventions of h and of the vis viva (P1, P2, P4); 3 P1 section I (circles, sphere in space);
# 4 P1 section II (n points on the energy shell); 5 P2 (mean vis viva, specific heats); 6 P3 (the time fraction and the limit of p. 710);
# 7 P4 (three energies, one collision type; the device of p. 310 and its limit; E* of p. 367); 8 Maxwell's being (two chambers); 9 leaf rules.
# A printed value that does not follow from the printed inputs is asserted as a FLAG with its two numbers (never corrected).
import math
from datetime import date
from fractions import Fraction as F
import sympy as sp

def near(a, b, rel):
    return abs(a - b) <= rel * abs(b)

# ---------------------------------------------------------------- 1 dates
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
D = date
WK = [((1844, 2, 20), "Tue"), ((1860, 9, 3), "Mon"), ((1865, 10, 12), "Thu"), ((1866, 2, 8), "Thu"), ((1866, 5, 31), "Thu"), ((1866, 12, 17), "Mon"), ((1866, 12, 19), "Wed"),
      ((1867, 12, 11), "Wed"), ((1867, 12, 23), "Mon"), ((1868, 3, 7), "Sat"), ((1868, 3, 19), "Thu"), ((1868, 10, 8), "Thu"), ((1869, 6, 17), "Thu"), ((1870, 6, 25), "Sat"),
      ((1870, 11, 7), "Mon"), ((1871, 4, 13), "Thu"), ((1871, 5, 16), "Tue"), ((1871, 11, 1), "Wed"), ((1872, 1, 26), "Fri"), ((1872, 10, 10), "Thu"), ((1872, 10, 19), "Sat"),
      ((1873, 8, 30), "Sat"), ((1873, 9, 22), "Mon"), ((1873, 9, 25), "Thu"), ((1873, 12, 1), "Mon"), ((1874, 4, 9), "Thu")]
for (y, m, d), w in WK:
    assert WD[D(y, m, d).weekday()] == w, (y, m, d)
iv = lambda a, b: (D(*b) - D(*a)).days
CNT = [((1867, 12, 11), (1873, 9, 22), 2112), ((1868, 10, 8), (1871, 4, 13), 917), ((1871, 4, 13), (1872, 10, 10), 546), ((1868, 10, 8), (1872, 10, 10), 1463),
       ((1871, 4, 13), (1871, 5, 16), 33), ((1873, 9, 22), (1873, 9, 25), 3), ((1873, 9, 25), (1874, 4, 9), 196), ((1867, 12, 11), (1868, 10, 8), 302), ((1872, 10, 10), (1873, 9, 22), 347),
       ((1866, 12, 17), (1867, 12, 11), 359), ((1866, 2, 8), (1871, 5, 16), 1923), ((1866, 2, 8), (1867, 12, 11), 671), ((1867, 12, 11), (1871, 4, 13), 1219), ((1869, 6, 17), (1871, 4, 13), 665), ((1871, 5, 16), (1871, 11, 1), 169), ((1871, 11, 1), (1872, 10, 10), 344), ((1873, 8, 30), (1873, 9, 22), 23),
       ((1868, 10, 8), (1871, 5, 16), 950), ((1871, 4, 13), (1873, 9, 22), 893)]
for a, b, n in CNT:
    assert iv(a, b) == n, (a, b, iv(a, b), n)
assert iv((1866, 2, 8), (1871, 5, 16)) / 365.25 > 5.2          # "more than four years earlier" (Boltzmann p. 212) is true: 5.3 years
print("1 dates: %d weekdays, %d day counts asserted" % (len(WK), len(CNT)))

# ---------------------------------------------------------------- 2 conventions of h
# P1 section 1 (plane, mass 1, vis viva c^2): phi(c) = 2 h c exp(-h c^2); modern 1/kT = 2h because the kinetic energy is c^2/2.
c, h, m = sp.symbols('c h m', positive=True)
phi1 = 2 * h * c * sp.exp(-h * c**2)
assert sp.simplify(sp.integrate(phi1, (c, 0, sp.oo)) - 1) == 0
mean_c2 = sp.simplify(sp.integrate(c**2 * phi1, (c, 0, sp.oo)))
assert sp.simplify(mean_c2 - 1 / h) == 0                                       # <c^2> = 1/h; plane: <kinetic energy> = 1/(2h) = kT, so 1/kT = 2h
# P1 sections 2 and 3 and P2, P4 (vis viva m c^2/2): weight exp(-h m c^2/2); mean vis viva of one atom 3/(2h); modern 1/kT = h
phi3 = sp.sqrt(2 * h**3 / sp.pi) * c**2 * sp.exp(-h * c**2 / 2)                 # mass 1, p. 534
assert sp.simplify(sp.integrate(phi3, (c, 0, sp.oo)) - 1) == 0
assert sp.simplify(sp.integrate((c**2 / 2) * phi3, (c, 0, sp.oo)) - sp.Rational(3, 2) / h) == 0
# P2 p. 397: Maxwell's form 4 sqrt(h^3/pi) c^2 exp(-h c^2)
assert sp.simplify(sp.integrate(4 * sp.sqrt(h**3 / sp.pi) * c**2 * sp.exp(-h * c**2), (c, 0, sp.oo)) - 1) == 0
# P4 point case: f = C sqrt(x) exp(-h x), x = m v^2/2: number density N = C Gamma(3/2)/h^(3/2); mean x = 3/(2h) (p. 368: T = 3/(2h))
x, C = sp.symbols('x C', positive=True)
Nn = sp.integrate(C * sp.sqrt(x) * sp.exp(-h * x), (x, 0, sp.oo))
assert sp.simplify(sp.integrate(x * C * sp.sqrt(x) * sp.exp(-h * x), (x, 0, sp.oo)) / Nn - sp.Rational(3, 2) / h) == 0
print("2 h: P1 sec.1 mean c^2 = 1/h (plane); P1 secs.2-3, P2, P4 mean vis viva 3/(2h); the two h differ by the factor 2 and by m")

# ---------------------------------------------------------------- 3 P1 section I
# circles: phi(c)/c * phi(ck)/ck = phi(c1')/c1' * phi(ck')/ck' when c1^2 + ck^2 = c1'^2 + ck'^2 (p. 523); solution phi = b c exp(-h c^2)
ph = lambda t: 2 * h * t * sp.exp(-h * t**2)
c1, ck, c1p = sp.symbols('c1 ck c1p', positive=True)
ckp = sp.sqrt(c1**2 + ck**2 - c1p**2)
assert sp.simplify(sp.log(ph(c1) / c1 * ph(ck) / ck) - sp.log(ph(c1p) / c1p * ph(ckp) / ckp)) == 0
# the functional equation chi(w1) + chi(wk) = chi(w1') + chi(w1 + wk - w1') for chi = log(phi/c) as a function of w = c^2 (p. 523): chi = -h w + const solves it
w1, wk, w1p, h0, c0 = sp.symbols('w1 wk w1p h0 c0')
chi = lambda w: -h0 * w + c0
assert sp.simplify(chi(w1) + chi(wk) - chi(w1p) - chi(w1 + wk - w1p)) == 0
# sphere in space with force a function of the distance, mass 1 (P1 p. 534): b = sqrt(2 h^3/pi), mean 3/(2h): asserted in section 2
# 1D elastic collision map (p. 527): determinant -1, vis viva and momentum kept (exact)
def det2(A): return A[0][0] * A[1][1] - A[0][1] * A[1][0]
for (mm, MM) in [(F(1), F(1)), (F(1), F(2)), (F(3), F(5)), (F(2, 7), F(9, 4))]:
    A = [[(mm - MM) / (mm + MM), 2 * MM / (mm + MM)], [2 * mm / (mm + MM), (MM - mm) / (mm + MM)]]
    assert det2(A) == -1
    for cc, CC in [(F(1), F(-2)), (F(5, 3), F(7, 4))]:
        c2 = A[0][0] * cc + A[0][1] * CC; C2 = A[1][0] * cc + A[1][1] * CC
        assert mm * cc**2 + MM * CC**2 == mm * c2**2 + MM * C2**2 and mm * cc + MM * CC == mm * c2 + MM * C2
print("3 P1 section I: phi = 2 h c exp(-h c^2) solves the equation of p. 523; the 1D collision map has determinant -1")

# ---------------------------------------------------------------- 4 P1 section II
def comp(total, parts): return math.comb(total + parts - 1, parts - 1)
for n in (2, 3, 4, 5, 7):
    for p in (10, 40, 120):
        tot = F(0); mean = F(0)
        for j in range(p + 1):
            w = F(comp(p - j, n - 1), comp(p, n)); tot += w; mean += w * j
        assert tot == 1 and mean == F(p, n)
def dens(n, p, j, kappa=1.0):                       # discrete marginal as a density in k = j n kappa / p
    return comp(p - j, n - 1) / comp(p, n) / (n * kappa / p)
form = lambda n, k, kappa=1.0: (n - 1) * (n * kappa - k) ** (n - 2) / (n * kappa) ** (n - 1)
assert near(form(3, 1.0), 4 / 9, 1e-12)             # 2 (3 kappa - kappa) / (3 kappa)^2 = 0.4444
assert near(dens(3, 600, 200), 0.44334, 5e-4) and abs(dens(3, 600, 200) - form(3, 1.0)) < 2.5e-3     # p. 548: 0.44334 against 0.44444
assert abs(dens(3, 6000, 2000) - form(3, 1.0)) < abs(dens(3, 600, 200) - form(3, 1.0)) / 5
for k in (0.5, 1.0, 2.0, 4.0):                       # limit n large: (n-1)(n-k)^(n-2)/n^(n-1) -> exp(-k)
    n_ = 10**5; assert abs(math.exp(math.log(n_ - 1) + (n_ - 2) * math.log(n_ - k) - (n_ - 1) * math.log(n_)) - math.exp(-k) / 1.0 * 1.0) < 1e-3   # form(n, k, kappa=1) for large n, in logs
print("4 P1 section II: marginal (n-1)(n kappa - k)^(n-2)/(n kappa)^(n-1); n = 3, p = 600 gives %.5f against %.5f" % (dens(3, 600, 200), form(3, 1.0)))

# ---------------------------------------------------------------- 5 P2
beta = lambda g: 2 / (3 * (g - 1))                    # total vis viva of a molecule against the progressive part, from gamma = c_p/c_v
assert near(beta(F(4, 3)), 2, 1e-12) and near(beta(1.41), 1.626, 1e-3) and near(beta(1.41) / 2, 0.813, 1e-3) and near(beta(1.33), 2.0202, 1e-4)
print("5 P2 p. 418: gamma 1.41 gives beta %.4f (print 1.63) and %.4f per atom (print 0.81); gamma 1.33 gives %.4f" % (beta(1.41), beta(1.41) / 2, beta(1.33)))

# ---------------------------------------------------------------- 6 P3
# lambda free atoms, total vis viva a on the shell: the time fraction of r atoms in a cell is proportional to (a - chi1)^(3 (lambda - r)/2 - 1);
# with rho = a/lambda fixed, chi1 fixed: (1 - chi1/a)^(3 lambda/2) -> exp(-h chi1), h = 3/(2 rho) (the form of p. 710)
rho, chi1 = 1.0, 0.7
for lam, tol in ((10, 0.3), (100, 0.03), (1000, 0.003), (100000, 3e-5)):
    a = lam * rho
    g = (1 - chi1 / a) ** (3 * (lam - 1) / 2 - 1)
    assert abs(g - math.exp(-1.5 * chi1 / rho)) < tol, (lam, g)
print("6 P3: (1 - chi/a)^(3(lambda-1)/2 - 1) -> exp(-3 chi/(2 rho)); at lambda = 1000 the difference from the limit is %.5f" % abs((1 - chi1 / 1000) ** (3 * 999 / 2 - 1) - math.exp(-1.05)))

# ---------------------------------------------------------------- 7 P4
# (a) three energies 1, 2, 3 and the collision (1,3) <-> (2,2): E = sum f log f; dE/dt = -K (f1 f3 - f2^2)(log f1 f3 - log f2^2)
f1, f2, f3, K = sp.symbols('f1 f2 f3 K', positive=True)
net = K * (f1 * f3 - f2**2)
df = [-net, 2 * net, -net]
E3 = sum(f * sp.log(f) for f in (f1, f2, f3))
dE = sum(sp.diff(E3, f) * dd for f, dd in zip((f1, f2, f3), df))
assert sp.simplify(sp.expand_log(dE + K * (f1 * f3 - f2**2) * (sp.log(f1 * f3) - sp.log(f2**2)), force=True)) == 0
def rhs(v, k=1.0):
    n_ = k * (v[0] * v[2] - v[1]**2); return [-n_, 2 * n_, -n_]
def rk4(v, hh):
    k1 = rhs(v); k2 = rhs([a + hh / 2 * b for a, b in zip(v, k1)]); k3 = rhs([a + hh / 2 * b for a, b in zip(v, k2)]); k4 = rhs([a + hh * b for a, b in zip(v, k3)])
    return [a + hh / 6 * (p + 2 * q + 2 * r + s) for a, p, q, r, s in zip(v, k1, k2, k3, k4)]
v = [0.7, 0.05, 0.25]; Es = []
for _ in range(4000):
    Es.append(sum(a * math.log(a) for a in v)); v = rk4(v, 0.01)
assert all(b <= a + 1e-12 for a, b in zip(Es, Es[1:])) and near(Es[0], -0.74603, 1e-4) and near(Es[-1], -0.94041, 1e-4) and abs(v[0] * v[2] - v[1]**2) < 1e-6
# (b) the device of p. 310: energies eps, 2 eps, ..., p eps; w_k = sqrt(k) u_k; limit eps -> 0 of E1 = sum sqrt(k) u_k log(u_k / eps^(3/2)) with u_k = eps^(3/2) C exp(-h k eps)
Cc, hh = 1.7, 0.9
a_ = 0.5 * math.sqrt(math.pi / hh**3) * Cc
limit = a_ * math.log(Cc) - 3 * a_ / 2                      # a log C - b h with b h = 3a/2 (Gamma(5/2) = 3 sqrt(pi)/4)
assert sp.gamma(sp.Rational(5, 2)) == 3 * sp.sqrt(sp.pi) / 4
errs = []
for eps in (0.4, 0.2, 0.1, 0.05, 0.025):
    S = 0.0
    for k in range(1, int(40 / (hh * eps)) + 1):
        uk = eps**1.5 * Cc * math.exp(-hh * k * eps); S += math.sqrt(k) * uk * math.log(uk / eps**1.5)
    errs.append(abs(S - limit))
assert all(b < a for a, b in zip(errs, errs[1:])) and near(errs[0], 0.0409, 2e-2) and near(errs[-1], 0.0007, 0.1)
# (c) E* of p. 367 for the normalised Maxwell form with <u^2 + v^2 + w^2> = 2T/m: -N log[V (4 pi T/3m)^(3/2)] - 3N/2 (N = 1 here)
m_, T_, V_ = sp.symbols('m T V', positive=True); u_, v_, w_ = sp.symbols('u v w', real=True)
fs = sp.exp(-3 * m_ / (4 * T_) * (u_**2 + v_**2 + w_**2)) / (V_ * (4 * sp.pi * T_ / (3 * m_)) ** sp.Rational(3, 2))
Ei = lambda e: sp.integrate(sp.integrate(sp.integrate(e, (u_, -sp.oo, sp.oo)), (v_, -sp.oo, sp.oo)), (w_, -sp.oo, sp.oo))
assert sp.simplify(Ei(fs) * V_ - 1) == 0
Estar = sp.simplify(V_ * Ei(fs * sp.log(fs)))
assert sp.simplify(sp.expand_log(Estar + sp.log(V_ * (4 * sp.pi * T_ / (3 * m_)) ** sp.Rational(3, 2)) + sp.Rational(3, 2), force=True)) == 0
print("7 P4: three energies E falls from %.5f to %.5f; device limit %.6f, errors %s; E* of p. 367 confirmed" % (Es[0], Es[-1], limit, ", ".join("%.4f" % e for e in errs)))

# ---------------------------------------------------------------- 8 Maxwell's being (letter of 11 Dec. 1867 and Theory of Heat p. 308), two chambers, exact
def mean(xs): return F(sum(xs), len(xs))
def energy(xs): return F(sum(xs), 2)
A, B = [1, 5], [2, 4]                                         # equal means 3; the being passes the swifter A -> B and the slower B -> A
assert mean(A) == mean(B) == 3
A2 = [v_ for v_ in A if v_ != max(A)] + [min(B)]; B2 = [v_ for v_ in B if v_ != min(B)] + [max(A)]
assert energy(A2) + energy(B2) == energy(A) + energy(B) and mean(A2) == F(3, 2) and mean(B2) == F(9, 2)
A, B = [2, 6], [1, 5]                                         # the letter: A hotter; mean A 4, mean B 3 at the start
mA, mB = mean(A), mean(B)
assert (mA, mB) == (4, 3)
a_out = [v_ for v_ in A if v_ < mB]; b_out = [v_ for v_ in B if v_ > mA]
A3 = [v_ for v_ in A if v_ not in a_out] + b_out; B3 = [v_ for v_ in B if v_ not in b_out] + a_out
assert mean(A3) == F(11, 2) and mean(B3) == F(3, 2) and energy(A3) + energy(B3) == energy(A) + energy(B)
print("8 being: equal start A [1,5] B [2,4] gives means 3/2 and 9/2; the letter case A [2,6] B [1,5] gives 11/2 and 3/2 (exact)")

# ---------------------------------------------------------------- 9 leaf rules tested in step 6 and by the frame agent on page images
LEAF = {"sbaww_63_2_0679-0711": lambda p: p - 679, "sim_annalen-der-physik_1871_144_10": lambda p: p - 161, "theoryheat00maxwgoog": lambda p: p + 18}
assert LEAF["sbaww_63_2_0679-0711"](707) == 28 and LEAF["sbaww_63_2_0679-0711"](708) == 29 and LEAF["sim_annalen-der-physik_1871_144_10"](271) == 110 and LEAF["theoryheat00maxwgoog"](308) == 326
print("PASS")
