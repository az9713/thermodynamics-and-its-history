"""ep209_path.py: checks for section 20.9 (Clausius, Annalen 105 No. 10, pp. 239 to 258, dated Zuerich 14 Aug. 1858).
Sections: 1 dates and day counts, 2 leaves and pages, 3 the chain (W, alpha, l', l, 7a), 4 the example (8) to (10) and the
flag 61 or 62, 5 the probabilities (11) and (12), 6 the proof of the factor 3/4 (this book's, not the print's),
7 Maxwell's factor (date only), 8 the lattice count.
Prints PASS on the last line. Run from ROOT: python -X utf8 code/ch20/ep209_path.py"""
import datetime as dt
import math
from fractions import Fraction as Fr
import sympy as sp

D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
N = 0


def chk(name, cond):
    global N
    N += 1
    if not cond:
        raise SystemExit("FAIL: " + name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(float(got) - float(want)) <= tol)


cnt = lambda a, b: (b - a).days

# ---- 1 dates and day counts ---------------------------------------------------
bonn = D(1857, 9, 22)
joule = D(1857, 8, 22)
feb1, feb28 = D(1858, 2, 1), D(1858, 2, 28)
genoa = D(1858, 3, 12)
paper = D(1858, 8, 14)
k16, k17, k18, k20, k21, k22 = [D(1858, 9, d) for d in (16, 17, 18, 20, 21, 22)]
manual = D(1859, 9, 22)
last19 = D(1865, 4, 24)
for d, w in [(bonn, "Tue"), (joule, "Sat"), (feb1, "Mon"), (feb28, "Sun"), (genoa, "Fri"), (paper, "Sat"),
             (k16, "Thu"), (k17, "Fri"), (k18, "Sat"), (k20, "Mon"), (k21, "Tue"), (k22, "Wed"),
             (manual, "Thu"), (last19, "Mon")]:
    chk("weekday %s" % d, WD[d.weekday()] == w)
chk("22 Sep 1857 to 14 Aug 1858: 326", cnt(bonn, paper) == 326)
chk("22 Aug 1857 to 14 Aug 1858: 357", cnt(joule, paper) == 357)
chk("1 Feb to 14 Aug 1858: 194", cnt(feb1, paper) == 194)
chk("28 Feb to 14 Aug 1858: 167", cnt(feb28, paper) == 167)
chk("12 Mar to 14 Aug 1858: 155", cnt(genoa, paper) == 155)
chk("12 Mar to 18 Sep 1858: 190", cnt(genoa, k18) == 190)
chk("155 + 35 = 190", 155 + 35 == 190)
chk("14 Aug to 16 Sep 1858 (opening of the meeting): 33", cnt(paper, k16) == 33)
chk("14 Aug to 18 Sep 1858: 35", cnt(paper, k18) == 35)
chk("22 Sep 1857 to 18 Sep 1858: 361", cnt(bonn, k18) == 361)
chk("the meeting 16 to 22 Sep 1858 spans 7 calendar days", cnt(k16, k22) + 1 == 7)
chk("14 Aug 1858 to 22 Sep 1859: 404", cnt(paper, manual) == 404)
chk("14 Aug 1858 to 24 Apr 1865: 2445", cnt(paper, last19) == 2445)

# ---- 2 leaves and pages ---------------------------------------------------------
leaf = lambda p: p - 161            # Annalen 105 No. 10, scan sim_annalen-der-physik_1858_105_10
chk("leaf of p. 239 is 78", leaf(239) == 78)
chk("leaf of p. 258 is 97", leaf(258) == 97)
chk("leaf of p. 250 is 89", leaf(250) == 89)
chk("leaf of p. 251 is 90", leaf(251) == 90)
chk("leaf of p. 255 is 94", leaf(255) == 94)
chk("the paper fills 20 page numbers, 239 to 258", 258 - 239 + 1 == 20)
chk("Fortschritte for 1858: page = leaf - 55, p. 325 is leaf 380 and p. 324 is leaf 379", 380 - 55 == 325 and 379 - 55 == 324)

# ---- 3 the chain: W, alpha, l', l, (7a) -------------------------------------------
x, y, d, a_, rho, lam = sp.symbols("x y delta a rho lambda", positive=True)
alpha = sp.symbols("alpha", positive=True)
W = lambda t: sp.exp(-alpha * t)
chk("(1) W(x + y) = W(x) W(y)", sp.simplify(W(x + y) - W(x) * W(y)) == 0)
# the product rule W(x+y)=W(x)W(y), differentiated in y at y=0, gives W' = W'(0) W: solved by dsolve
Wf = sp.Function("W")
sol = sp.dsolve(sp.Eq(Wf(x).diff(x), -alpha * Wf(x)), Wf(x), ics={Wf(0): 1})
chk("W' = -alpha W with W(0) = 1 gives exp(-alpha x)", sp.simplify(sol.rhs - sp.exp(-alpha * x)) == 0)
# (2) first order in the layer delta
ser = sp.series(sp.exp(-alpha * d), d, 0, 2).removeO()
chk("(2) W_delta = 1 - alpha delta to first order", sp.simplify(ser - (1 - alpha * d)) == 0)
# the second order term: the size of what (2) neglects
sec = sp.series(sp.exp(-alpha * d), d, 0, 3).removeO() - ser
chk("the neglected term of (2) is alpha^2 delta^2 / 2", sp.simplify(sec - alpha ** 2 * d ** 2 / 2) == 0)
# (3) the covered share of a plane and of a layer
covered_plane = sp.pi * rho ** 2 / lam ** 2          # one great circle per lambda^2
covered_layer = covered_plane * d / lam               # delta/lambda planes
chk("(3) 1 - (pi rho^2/lambda^2)(delta/lambda) = 1 - (pi rho^2/lambda^3) delta",
    sp.simplify(1 - covered_layer - (1 - sp.pi * rho ** 2 / lam ** 3 * d)) == 0)
alpha_val = sp.pi * rho ** 2 / lam ** 3
chk("(4) alpha = pi rho^2 / lambda^3 from (2) and (3)", sp.simplify(alpha_val * d - covered_layer) == 0)
chk("(5) W = exp(-(pi rho^2/lambda^3) x)", sp.simplify(W(x).subs(alpha, alpha_val) - sp.exp(-alpha_val * x)) == 0)
# the number of points that reach x + dx and x
Nn = sp.symbols("N", positive=True)
reach = Nn * sp.exp(-alpha * x)
caught = sp.simplify(sp.diff(reach, x) * (-1))        # N alpha exp(-alpha x) per unit x
chk("the number caught between x and x + dx is N alpha exp(-alpha x) dx", sp.simplify(caught - Nn * alpha * sp.exp(-alpha * x)) == 0)
# (6) the integral
integ = sp.integrate(x * alpha * sp.exp(-alpha * x), (x, 0, sp.oo))
chk("(6) integral from 0 to infinity of x alpha exp(-alpha x) dx = 1/alpha", sp.simplify(integ - 1 / alpha) == 0)
by_parts = sp.integrate(sp.exp(-alpha * x), (x, 0, sp.oo))   # by parts: [-x e^(-alpha x)] + integral of e^(-alpha x)
chk("by parts: the second integral is 1/alpha as well", sp.simplify(by_parts - 1 / alpha) == 0)
chk("the boundary term x exp(-alpha x) tends to 0 as x tends to infinity", sp.limit(x * sp.exp(-alpha * x), x, sp.oo) == 0)
lprime = sp.simplify((1 / alpha).subs(alpha, alpha_val))
chk("l' = lambda^3/(pi rho^2)", sp.simplify(lprime - lam ** 3 / (sp.pi * rho ** 2)) == 0)
# (7) and (7a)
l_ = sp.Rational(3, 4) * lprime
chk("(7) l = (3/4) lambda^3/(pi rho^2)", sp.simplify(l_ - sp.Rational(3, 4) * lam ** 3 / (sp.pi * rho ** 2)) == 0)
chk("(7a) l/rho = lambda^3 / ((4/3) pi rho^3)", sp.simplify(l_ / rho - lam ** 3 / (sp.Rational(4, 3) * sp.pi * rho ** 3)) == 0)
# the mean path by the survival function: integral of W from 0 to infinity is the same 1/alpha
chk("mean path = integral of W dx = 1/alpha (second derivation)", sp.simplify(by_parts - integ) == 0)
# the print says (5) with the distance x = l' gives W_1: exponent -1
chk("W at x = l' is exp(-1)", sp.simplify(sp.exp(-alpha_val * lprime) - sp.exp(-1)) == 0)

# ---- 4 the example (8) to (10) and the flag 61 or 62 ------------------------------
fill = Fr(1, 1000)
chk("the filling 1/1000 means lambda^3/((4/3) pi rho^3) = 1000", 1 / fill == 1000)
lr = sp.cbrt(4000 * sp.pi / 3)
lr_f = float(lr)
near("(8) lambda/rho = (4000 pi/3)^(1/3) = 16,1199", lr_f, 16.1199, 5e-5)
near("(8) printed 16,12 differs by less than 5e-4", lr_f, 16.12, 5e-4)
chk("(8) the printed 16,12 rounds 16,1199 to two decimals", round(lr_f, 2) == 16.12)
# cross-check: the filling with this lambda/rho
fill_back = (4 / 3) * math.pi / lr_f ** 3
near("cross-check: filling (4/3) pi rho^3/lambda^3 is 1/1000 to 1e-12", fill_back, 1e-3, 1e-12)
chk("cross-check exact: (4/3) pi / (4000 pi/3) = 1/1000", sp.simplify(sp.Rational(4, 3) * sp.pi / (4000 * sp.pi / 3)) == sp.Rational(1, 1000))
fill_printed = (4 / 3) * math.pi / 16.12 ** 3
near("with the printed 16,12 the filling is 0,0010000 to 1e-7", fill_printed, 1e-3, 1e-7)
lp_rho = Fr(4, 3) * 1000
near("(9) l' = (4/3) 1000 rho = 1333,33 rho", float(lp_rho), 1333.33, 5e-3)
chk("(9) printed 1333 is 1333,33 cut at the integer", int(lp_rho) == 1333)
lp_lam = float(lp_rho) / lr_f
near("(9) l' = 82,71 lambda", lp_lam, 82.71, 5e-3)
chk("(9) printed 83 is 82,71 rounded", round(lp_lam) == 83)
l_lam = 1000 / lr_f
near("(10) l = 1000 rho = 62,035 lambda", l_lam, 62.035, 5e-4)
near("(10) 1000/16,12 = 62,03", 1000 / 16.12, 62.03, 5e-3)
chk("l = (3/4) l' in lambda: 0,75 x 82,71 = 62,03", abs(0.75 * lp_lam - l_lam) < 1e-9)
near("(3/4) x 83 = 62,25", 0.75 * 83, 62.25, 1e-12)
# the flag
d61 = (l_lam - 61) / l_lam * 100
d62 = (l_lam - 62) / l_lam * 100
near("61 is 1,67 per cent below the quotient", d61, 1.67, 5e-3)
near("62 is 0,056 per cent below the quotient", d62, 0.056, 5e-4)
near("the quotient 62,035 lies 1,035 lambda above 61 and 0,035 lambda above 62", (l_lam - 61) - (l_lam - 62), 1.0, 1e-12)
near("62,25 against 62,035 is 0,3465 per cent", (62.25 - l_lam) / l_lam * 100, 0.3465, 5e-5)
# what filling would give exactly 61 lambda (a comparison by this book; no claim on how the print was made)
# (7a) with one filling F: l/lambda = F^(-2/3) (3/(4 pi))^(1/3), so F = sqrt(3/(4 pi)) / (l/lambda)^(3/2)
fill_of = lambda ll: math.sqrt(3 / (4 * math.pi)) / ll ** 1.5
near("check: l/lambda = 62,035 gives the filling 1/1000", fill_of(l_lam), 0.001, 1e-9)
fill61 = fill_of(61)
lr61 = ((4 / 3) * math.pi / fill61) ** (1 / 3)
near("a path of exactly 61 lambda needs the filling 0,0010256, that is 1/975", fill61, 0.0010256, 5e-8)
chk("1/fill61 rounds to 975", round(1 / fill61) == 975)
near("and then lambda/rho = 15,985 and l = 975 rho", lr61, 15.985, 5e-4)
chk("a path of exactly 62 lambda needs the filling 1/999", round(1 / fill_of(62)) == 999)
# the two printed readings in lambda from the print's own rounded numbers
near("1333/16,12 = 82,692", 1333 / 16.12, 82.692, 5e-4)
near("1333/16,12 x 3/4 = 62,019", 1333 / 16.12 * 0.75, 62.019, 5e-4)

# ---- 5 the probabilities (11) and (12) ---------------------------------------------
near("(11) e^-1 = 0,3679", math.exp(-1), 0.3679, 5e-5)
chk("(11) printed 0,3679 is e^-1 rounded to four places", round(math.exp(-1), 4) == 0.3679)
near("(11) 1 - 0,3679 = 0,6321 (printed)", 1 - 0.3679, 0.6321, 1e-12)
near("1 - e^-1 = 0,63212", 1 - math.exp(-1), 0.63212, 5e-6)
chk("(11) printed 0,6321 is 1 - e^-1 rounded to four places", round(1 - math.exp(-1), 4) == 0.6321)
near("(12) e^-2 = 0,1353", math.exp(-2), 0.1353, 5e-5)
near("(12) e^-3 = 0,0498", math.exp(-3), 0.0498, 5e-5)
near("e^-10 = 0,0000454 (printed 0,000045)", math.exp(-10), 0.0000454, 5e-8)
chk("printed 0,000045 is e^-10 cut at two figures", round(math.exp(-10), 6) == 0.000045)
near("10 mean paths: 22026 times rarer than 1", 1 / math.exp(-10), 22026.47, 5e-3)
chk("W_1 + (1 - W_1) = 1 and the shares 0,3679 + 0,6321 = 1", abs(0.3679 + 0.6321 - 1) < 1e-12)
# the median path against the mean path, for the print's W = exp(-x/l'): a comparison by this book
med = math.log(2)
near("the median path is ln 2 = 0,6931 of the mean path l'", med, 0.6931, 5e-5)
near("so 1 - 0,3679 = 63,2 per cent of the paths are shorter than l'", (1 - math.exp(-1)) * 100, 63.2, 5e-2)

# ---- 6 the proof of 3/4 (premises P1 to P4; not in the print of 1858) ------------------
u, phi, c = sp.symbols("u phi c", positive=True)
r = 2 * u * sp.sin(phi / 2)                       # relative speed of two molecules of speed u at the angle phi
chk("r^2 = 2 u^2 (1 - cos phi)", sp.simplify(r ** 2 - 2 * u ** 2 * (1 - sp.cos(phi))) == 0)
# P2: all directions equally likely, so phi has the density sin(phi)/2 on 0..pi
norm = sp.integrate(sp.sin(phi) / 2, (phi, 0, sp.pi))
chk("the density sin(phi)/2 on 0..pi has total 1", norm == 1)
rbar = sp.integrate(r * sp.sin(phi) / 2, (phi, 0, sp.pi))
chk("mean relative speed = 4u/3", sp.simplify(rbar - sp.Rational(4, 3) * u) == 0)
# the same by the variable c = cos phi, uniform on -1..1
cr = sp.integrate(u * sp.sqrt(2 - 2 * c) / 2, (c, -1, 1))
chk("mean relative speed = 4u/3 by c = cos phi", sp.simplify(cr - sp.Rational(4, 3) * u) == 0)
# P3 and P4: the rate of collisions is n sigma r (n = 1/lambda^3, sigma = pi rho^2); a path is speed over rate
n_, sig = 1 / lam ** 3, sp.pi * rho ** 2
l_rest = u / (n_ * sig * u)
l_move = u / (n_ * sig * rbar)
chk("others at rest: l' = 1/(n sigma) = lambda^3/(pi rho^2)", sp.simplify(l_rest - lam ** 3 / (sp.pi * rho ** 2)) == 0)
chk("others moving, equal speeds: l = (3/4) l'", sp.simplify(l_move / l_rest - sp.Rational(3, 4)) == 0)
chk("the ratio of the paths is u / (mean relative speed) = 3/4", sp.simplify(u / rbar) == sp.Rational(3, 4))
# bounds: the mean relative speed lies between 0 and 2u
chk("mean relative speed is less than 2u (the head-on value)", sp.simplify(2 * u - rbar) == sp.Rational(2, 3) * u)
# the stated inequality of p. 245: 'not greater' holds because the mean relative speed is not less than u
chk("p. 245 'nicht grösser' holds: 3/4 < 1", sp.Rational(3, 4) < 1)
# the check of the density by one hand value: at phi = pi (head-on) r = 2u, at phi = 0 r = 0
chk("head-on r = 2u and parallel r = 0", sp.simplify(r.subs(phi, sp.pi)) == 2 * u and r.subs(phi, 0) == 0)

# ---- 7 Maxwell's factor (date only; a value of a later book of Clausius, type R) --------
near("1/sqrt(2) = 0,7071", 1 / math.sqrt(2), 0.7071, 5e-5)
chk("0,75 and 0,7071 differ by 5,7 per cent of 0,75", abs((0.75 - 1 / math.sqrt(2)) / 0.75 * 100 - 5.72) < 5e-3)

# ---- 8 the lattice count (what the example says in lattice sides) -----------------------
chk("a path of 62,035 lambda passes 62 whole lattice sides", int(l_lam) == 62)
chk("rho is 1/16,12 of lambda: 0,0620 lambda", abs(1 / lr_f - 0.062035) < 1e-6)
chk("l' / l = 4/3", abs(lp_lam / l_lam - 4 / 3) < 1e-12)

# ---- 9 the shares of the law (5), the cylinder count, and the TEST on the smell (20.498) --------
near("share of paths shorter than 2 l': 1 - e^-2 = 0,8647", 1 - math.exp(-2), 0.8647, 5e-5)
near("share of paths shorter than 3 l': 1 - e^-3 = 0,9502", 1 - math.exp(-3), 0.9502, 5e-5)
near("e^-1 = 0,36788", math.exp(-1), 0.36788, 5e-6)
near("1 - e^-1 = 0,63212", 1 - math.exp(-1), 0.63212, 5e-6)
chk("1 in 22 026 paths is longer than ten mean paths", round(math.exp(10)) == 22026)
# the cylinder count: per unit length the point meets (1/lambda^3) pi rho^2 centres, the same alpha
nu = 1 / lam ** 3
chk("alpha = nu pi rho^2 (the cylinder of radius rho and volume pi rho^2 per unit length)",
    sp.simplify(nu * sp.pi * rho ** 2 - alpha_val) == 0)
# the second moment of the law (5): <x^2> = 2/alpha^2 = 2 l^2
m2 = sp.integrate(x ** 2 * alpha * sp.exp(-alpha * x), (x, 0, sp.oo))
chk("<x^2> = 2/alpha^2 for the law W = exp(-alpha x)", sp.simplify(m2 - 2 / alpha ** 2) == 0)
# the TEST: Q1 room 5 m, Q2 speed 461 m/s, Q3 120 s (assumed in 20.429); R1, R2 as there
L_, u_, T_ = Fr(5), Fr(461), Fr(120)
l_equal = L_ ** 2 / (u_ * T_)
l_expo = L_ ** 2 / (2 * u_ * T_)
near("20.429: equal stretches l = 25/55320 = 4,52e-4 m", float(l_equal), 4.5192e-4, 5e-8)
chk("exponential stretches: l = 25/110640 m, half of the equal-stretch value", l_expo == l_equal / 2 and l_expo == Fr(25, 110640))
near("exponential stretches: l = 2,26e-4 m", float(l_expo), 2.2596e-4, 5e-8)
lam_expo = float(l_expo) / l_lam
lam_equal = float(l_equal) / l_lam
near("lambda <= 3,64e-6 m (exponential stretches, l = 62,035 lambda)", lam_expo, 3.642e-6, 5e-9)
near("lambda <= 7,28e-6 m (equal stretches)", lam_equal, 7.285e-6, 5e-9)
chk("the two lambda bounds differ by the factor 2", abs(lam_equal / lam_expo - 2) < 1e-12)

print("%d checks" % N)
print("PASS")
