# code/ch15/ep155_numbers.py -- every number of episode 15.5 (Helmholtz, Friday 23 July 1847) that is not a printed number,
# and the proof checks of the theorem of pp. 16 to 19 (SymPy, exact).
# Sections: A dates; B the pair sum of p. 16; C two points on a line (Layer 2) and the cycle that fails when phi_ab != phi_ba;
# D the inverse-square law and the integral of p. 14; E the table of p. 37; F the numbers of pp. 27, 33, 35, 36 and Joule's p. 379;
# G the ratio of Helmholtz's numbers to Joule's numbers; H the modern value.
# Standalone: data typed inline from page images (Helmholtz 1847 pp. 14, 16, 17, 33, 35, 36, 37; Phil. Mag. 26 p. 379).
# Run from the book root:  python -X utf8 -I code/ch15/ep155_numbers.py     (prints PASS at the end)
from datetime import date as D
from fractions import Fraction as F
import sympy as sp

N = 0


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAILED: " + label


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


def r(x, n):
    return round(float(x), n)


WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
days = lambda a, b: (b - a).days

# ---------------------------------------------------------------- A dates (15.241)
lecture = D(1847, 7, 23)
mayer_issue = D(1842, 5, 31)
pamphlet_mayer = D(1845, 9, 17)
matteucci = D(1847, 5, 15)
thomson_note = D(1852, 1, 20)
joule_letter = D(1845, 8, 6)
chk("A 23 Jul 1847 Fri", WD[lecture.weekday()] == "Fri")
chk("A 31 May 1842 Tue", WD[mayer_issue.weekday()] == "Tue")
chk("A 17 Sep 1845 Wed", WD[pamphlet_mayer.weekday()] == "Wed")
chk("A 15 May 1847 Sat", WD[matteucci.weekday()] == "Sat")
chk("A 20 Jan 1852 Tue", WD[thomson_note.weekday()] == "Tue")
chk("A 6 Aug 1845 Wed", WD[joule_letter.weekday()] == "Wed")
chk("A 1879 days after 31 May 1842", days(mayer_issue, lecture) == 1879)
chk("A 674 days after 17 Sep 1845", days(pamphlet_mayer, lecture) == 674)
chk("A 69 days before: 15 May 1847", days(matteucci, lecture) == 69)
chk("A 1642 days after: 20 Jan 1852", days(lecture, thomson_note) == 1642)
chk("A 716 days after 6 Aug 1845", days(joule_letter, lecture) == 716)
print("A. days: 1879, 674, 69, 1642, 716")

# ---------------------------------------------------------------- B the pair sum of p. 16 (15.243)
xp, xq, dxp, dxq, phi, rr = sp.symbols("x_p x_q dx_p dx_q phi r")
term_pq = (xp - xq) * dxq * phi / rr          # the member of the first part (a = p, b = q)
term_qp = (xq - xp) * dxp * phi / rr          # the member of the second part (a = q, b = p), phi_qp = phi_pq used
helm = -(xp - xq) * (dxp - dxq) * phi / rr     # what Helmholtz prints on p. 16
chk("B the two members add to the printed pair term", sp.simplify(term_pq + term_qp - helm) == 0)
# with phi_qp = lam * phi_pq the sum is not the printed term unless lam = 1
lam = sp.symbols("lam")
term_qp_lam = (xq - xp) * dxp * lam * phi / rr
diff = sp.simplify(term_pq + term_qp_lam - helm)
chk("B the difference is (1 - lam)(x_q - x_p) dx_p phi / r", sp.simplify(diff - (lam - 1) * (xq - xp) * dxp * phi / rr) == 0)
chk("B the difference is zero only for lam = 1 (dx_p, phi, x_q - x_p nonzero)", sp.solve(sp.Eq(diff, 0), lam) == [1])
# three components: (x_p-x_q)(dx_p-dx_q) + (y..)(..) + (z..)(..) = r dr, from (1/2) d[(dx)^2 + (dy)^2 + (dz)^2] = r dr
t = sp.symbols("t")
X = [sp.Function(n)(t) for n in ("xp", "yp", "zp", "xq", "yq", "zq")]
dxv = [X[0] - X[3], X[1] - X[4], X[2] - X[5]]
r_t = sp.sqrt(sum(d ** 2 for d in dxv))
lhs = sum(d * sp.diff(d, t) for d in dxv)      # (x_p - x_q) d(x_p - x_q) summed over the three axes, per dt
chk("B sum of the three (x_p-x_q)(dx_p-dx_q) = r dr (as dt-derivatives)", sp.simplify(lhs - r_t * sp.diff(r_t, t)) == 0)
print("B. pair sum of p. 16 checked in SymPy; failure term (1-lam)(x_q-x_p) dx_p phi/r")

# ---------------------------------------------------------------- C two points on a line, equal and opposite forces (15.243, 15.244)
c, v, lam_, m, t, r0, x0 = sp.symbols("c v lam m t r0 x0", positive=True)
# phi_ab = c (force on a toward b), phi_ba = lam_ * c (force on b toward a); masses m = 1; constant forces depend on distance only.
xa = x0 + c * t ** 2 / 2
xb = x0 + r0 + v * t - lam_ * c * t ** 2 / 2
rt = sp.simplify(xb - xa)
chk("C r(t) = r0 + v t - (1 + lam) c t^2 / 2", sp.simplify(rt - (r0 + v * t - (1 + lam_) * c * t ** 2 / 2)) == 0)
tstar = 2 * v / ((1 + lam_) * c)
chk("C r(t*) = r0 at t* = 2v / ((1+lam)c)", sp.simplify(rt.subs(t, tstar) - r0) == 0)
T = lambda tt: sp.Rational(1, 2) * sp.diff(xa, t).subs(t, tt) ** 2 + sp.Rational(1, 2) * sp.diff(xb, t).subs(t, tt) ** 2
T0 = sp.simplify(T(0))
Tstar = sp.simplify(T(tstar))
ratio = sp.simplify(Tstar / T0)
chk("C T0 = v^2 / 2", sp.simplify(T0 - v ** 2 / 2) == 0)
chk("C T*/T0 = (4 + (1-lam)^2) / (1+lam)^2", sp.simplify(ratio - (4 + (1 - lam_) ** 2) / (1 + lam_) ** 2) == 0)
chk("C T*/T0 = 1 only for lam = 1", sp.solve(sp.Eq(ratio, 1), lam_) == [1])
chk("C lam = 2 gives 5/9", ratio.subs(lam_, 2) == sp.Rational(5, 9))
chk("C lam = 1/2 gives 17/9", ratio.subs(lam_, sp.Rational(1, 2)) == sp.Rational(17, 9))
chk("C 17/9 = 1.889", r(F(17, 9), 3) == 1.889)
# lam = 1: the power is -phi * rdot, so the work between two states is the integral of phi dr
power = sp.diff(xa, t) * c + sp.diff(xb, t) * (-1) * c   # lam = 1: F_a = +c, F_b = -c
chk("C lam = 1: power = -c * rdot", sp.simplify(power.subs(lam_, 1) + c * sp.diff(rt, t).subs(lam_, 1)) == 0)
print("C. cycle: r returns to r0, T*/T0 = (4+(1-lam)^2)/(1+lam)^2; lam=2: 5/9; lam=1/2: 17/9")

# ---------------------------------------------------------------- D the inverse-square law (15.245)
k, R, r0_, eps = sp.symbols("k R r0 epsilon", positive=True)
rs = sp.symbols("rs", positive=True)
inner = sp.integrate(k / rs ** 2, (rs, eps, R))
chk("D int_eps^R k/r^2 dr = k(1/eps - 1/R)", sp.simplify(inner - k * (1 / eps - 1 / R)) == 0)
chk("D the limit eps -> 0 is infinity", sp.limit(inner, eps, 0, "+") == sp.oo)
chk("D int_r0^oo k/r^2 dr = k/r0", sp.simplify(sp.integrate(k / rs ** 2, (rs, r0_, sp.oo)) - k / r0_) == 0)
chk("D two points released at R reach kinetic energy k(1/r - 1/R); at r = R/1000 it is 999 k/R", sp.simplify((k * (1 / (R / 1000) - 1 / R)) - 999 * k / R) == 0)
print("D. int_0^R k/r^2 dr = oo; int_r0^oo = k/r0; k(1/r-1/R) = 999 k/R at r = R/1000")

# ---------------------------------------------------------------- E the table of p. 37 (15.247)
rows = [(0, "1.544"), (35.5, "1.366"), (78.8, "1.198"), (100, "1.129"), (156.8, "0.904")]     # t, printed "Nach der Formel"
clap = {35.5: ("1.365", "1.292"), 78.8: ("1.208", "1.142"), 100: ("1.115", "1.102"), 156.8: ("1.076", "1.072")}   # Clapeyron b, c
alpha_273 = F(1, 273)
rec = {}
for tt, pr in rows:
    val = F("1.544") / (1 + F(str(tt)) * alpha_273)
    rec[tt] = val
chk("E t=0 row 1.544", r(rec[0], 3) == 1.544)
chk("E recomputed 35.5 -> 1.3663 (print 1.366)", r(rec[35.5], 4) == 1.3663)
chk("E recomputed 78.8 -> 1.1982 (print 1.198)", r(rec[78.8], 4) == 1.1982)
chk("E recomputed 100 -> 1.1301 (print 1.129)", r(rec[100], 4) == 1.1301)
chk("E recomputed 156.8 -> 0.9807 (print 0.904)", r(rec[156.8], 4) == 0.9807)
chk("E 0.9807 - 0.904 = 0.0767", r(rec[156.8] - F("0.904"), 4) == 0.0767)
chk("E 0.904 is 7.8 per cent below 0.9807", r(pct(F("0.904"), rec[156.8]), 1) == -7.8)
alpha_i = lambda tt, pr: (F("1.544") / F(pr) - 1) / F(str(tt))
chk("E implied alpha, row 35.5: 0.003671", r(alpha_i(35.5, "1.366"), 6) == 0.003671)
chk("E implied alpha, row 78.8: 0.003665", r(alpha_i(78.8, "1.198"), 6) == 0.003665)
chk("E implied alpha, row 100: 0.003676", r(alpha_i(100, "1.129"), 6) == 0.003676)
chk("E implied alpha, row 156.8: 0.004515", r(alpha_i(156.8, "0.904"), 6) == 0.004515)
chk("E 1/273 = 0.003663", r(alpha_273, 6) == 0.003663)
chk("E 0.004515 / 0.003663 = 1.233", r(F(r(alpha_i(156.8, "0.904"), 6)) / alpha_273, 3) == 1.233)
chk("E the temperature that gives 0.904 with alpha = 1/273 is 193.3", r((F("1.544") / F("0.904") - 1) * 273, 1) == 193.3)
chk("E Clapeyron b/c at 156.8: 1.076, 1.072; 0.9807 is 8.9 and 8.5 per cent below", r(pct(rec[156.8], F("1.076")), 1) == -8.9 and r(pct(rec[156.8], F("1.072")), 1) == -8.5)
chk("E with 1/267 (Clapeyron's number, L-K13-13) the 156.8 row is 0.9727, still not 0.904", r(F("1.544") / (1 + F("156.8") / 267), 4) == 0.9727)
chk("E the 0 degree row: Clapeyron's a = 1.410 and c = 1.586 against the formula's 1.544", r(pct(F("1.544"), F("1.410")), 1) == 9.5 and r(pct(F("1.544"), F("1.586")), 1) == -2.6)
print("E. table p. 37: 1.3663, 1.1982, 1.1301, 0.9807 against 1.366, 1.198, 1.129, 0.904; alpha 0.004515")

# ---------------------------------------------------------------- F numbers of pp. 27, 33, 35, 36 and Joule p. 379 (15.248, 15.249)
chk("F 4.085 F interval = 2.2694 C", r(F("4.085") * F(5, 9), 4) == 2.2694)
chk("F 0.1738 loss x 23.50 lb = 4.084 (Joule Table IV corrected result, capacity from ep154 (15.190))", r(F("0.1738") * F("23.50"), 3) == 4.084)
chk("F 4.085 / 0.1738 = 23.50 lb of water", r(F("4.085") / F("0.1738"), 2) == 23.50)
chk("F 21.17 lb of water is 90 per cent of 23.50", r(F("21.17") / F("23.50") * 100, 0) == 90)
chk("F 3352 / 4.085 = 820.6 (print 820)", r(F(3352) / F("4.085"), 1) == 820.6)
chk("F 2859 / 136.5 = 20.9 atmospheres (Helmholtz writes 22)", r(F(2859) / F("136.5"), 1) == 20.9)
chk("F 136.5 x 22 = 3003", F("136.5") * 22 == 3003)
chk("F 11.376 x 12 = 136.512 (one foot of Joule's cylinder, ep154 (15.181))", F("11.376") * 12 == F("136.512"))
chk("F 374 / 452 = 0.827", r(F(374, 452), 3) == 0.827)
mean_air = F(481 + 464 + 479, 3)
chk("F mean of 481, 464, 479 = 474.67", r(mean_air, 2) == 474.67)
chk("F 374 / 474.67 = 0.788", r(F(374) / mean_air, 3) == 0.788)
MODERN = F(41868, 10) / F("9.80665")      # kcal_IT / kgf: NIST SP 811 B.8, as in code/ch15/ch15_modern_values.py
chk("F modern 426.935", r(MODERN, 3) == 426.935)
for val, want in ((452, 5.9), (521, 22.0), (481, 12.7), (464, 8.7), (479, 12.2), (374, -12.4)):
    chk("F %d against 426.935" % val, r(pct(val, MODERN), 1) == want)
print("F. 4.085 F = 2.2694 C; 374/452 = 0.827; 374/474.67 = 0.788; 452: +5.9; 521: +22.0; 481, 464, 479: +12.7, +8.7, +12.2; 374: -12.4 per cent")

# ---------------------------------------------------------------- G ratio of Helmholtz's numbers to Joule's numbers (15.248)
pairs = [(452, 774), (521, 890), (481, 823), (464, 795), (479, 820)]   # Helmholtz p. 36 against Joule 1845 (ep154: 774, 890 friction; 823, 795 air; 820 air Table IV)
ratios = [F(a, b) for a, b in pairs]
for (a, b), rt_ in zip(pairs, ratios):
    chk("G ratio %d/%d" % (a, b), 0.5835 < float(rt_) < 0.5856)
chk("G ratio range 0.5836 to 0.5854", r(min(ratios), 4) == 0.5836 and r(max(ratios), 4) == 0.5854)
chk("G 0.54864 is the book's factor; the ratios are 6.4 per cent above it (0.5840 / 0.54864)", r(pct(F("0.5840"), F("0.54864")), 1) == 6.4)
paris = F(367, 1130)       # metres per Pariser Fuss from Mayer's own pair 367 m = 1130 Pariser Fuss (Mayer 1845 p. 15; frame Part 4, rule 11)
chk("G 367 / 1130 = 0.32478", r(paris, 5) == 0.32478)
chk("G 1.8 x 367/1130 = 0.58460, inside the range", r(F(18, 10) * paris, 5) == 0.58460 and min(ratios) < F(18, 10) * paris < max(ratios))
for a, b in pairs:
    chk("G Joule's %d x 0.58460 within 0.8 of Helmholtz's %d" % (b, a), abs(float(F(b) * F(18, 10) * paris) - a) < 0.8)
for b in (774, 890, 823, 795, 820):
    pass
chk("G 774 x 0.54864 = 424.65 (book factor), Helmholtz 452 is 6.4 per cent higher", r(774 * F("0.54864"), 2) == 424.65 and r(pct(452, 774 * F("0.54864")), 1) == 6.4)
print("G. Helmholtz/Joule ratios 0.5836 to 0.5854; 1.8 x 367/1130 = 0.58460; 0.5840 is 6.4 per cent above 0.54864")

# ---------------------------------------------------------------- H the number of checks
print("H. checks: %d" % N)
print("PASS")
