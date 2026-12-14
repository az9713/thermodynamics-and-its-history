"""ep205_kronig.py: dates, algebra and numbers of episode 20.5 (ch20/ep205.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch20/ep205_kronig.py   (SymPy 1.x and the standard library).
Section 1: weekdays and day counts (reading, signature, print, second reading, notices).
Section 2: the pressure of Kroenig's pp. 316 to 317: the count of the print, the factor that the print leaves out, the impulse 2 m c.
Section 3: the temperature, the equal numbers of atoms, the masses (pp. 317 to 318).
Section 4: the atom and the earth (pp. 318 to 320): the weight m g/2 of the print and m g with the impulse 2 m c.
Section 5: the speeds of hydrogen and oxygen, the heat Q, and the comparison with the printed speeds of Clausius (pp. 320; TEST).
Marks: PRINTED = a number or a line that the page image shows; RECOMPUTED = computed here; TEST = a reading by this book that
no source prints. No speed is printed by Kroenig."""
import datetime as dt
from fractions import Fraction as Fr
import math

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

# ---------------------------------------------------------------- 1. dates
print("section 1")
kron = D(1856, 5, 30)        # Fortschritte XI p. XIII, by the layout of a list of Fridays (label H)
sign_lo, sign_hi = D(1856, 7, 1), D(1856, 7, 31)   # "Berlin, im Juli 1856": a month only
thomson = D(1856, 5, 12)     # Thomson's answer to Clausius (chapter 18)
jnote = D(1856, 10, 20)      # Joule's note, Phil. Mag. 12 p. 385 (chapter 18)
claus = D(1857, 1, 5)        # Clausius's paper, dated "Zuerich, den 5. Januar 1857" (section 20.1)
second = D(1857, 3, 20)      # Kroenig's second reading, p. XIII
born, died = D(1822, 9, 20), D(1879, 6, 5)
for name, d, w in [("kron", kron, "Fri"), ("sign_lo", sign_lo, "Tue"), ("sign_hi", sign_hi, "Thu"), ("thomson", thomson, "Mon"),
                   ("jnote", jnote, "Mon"), ("claus", claus, "Mon"), ("second", second, "Fri"), ("born", born, "Fri"),
                   ("died", died, "Thu")]:
    chk("weekday of %s is %s" % (name, w), WD[d.weekday()] == w)
SESS = [(1856, 5, 30), (1856, 7, 25), (1856, 10, 17), (1856, 10, 31), (1856, 11, 14), (1856, 11, 28), (1856, 12, 12), (1857, 1, 9),
        (1857, 1, 23), (1857, 2, 6), (1857, 2, 20), (1857, 3, 6), (1857, 3, 20), (1857, 4, 3), (1857, 4, 17), (1857, 5, 1), (1857, 5, 15)]
chk("17 session dates", len(SESS) == 17)
chk("all 17 session dates are Fridays", all(WD[D(*s).weekday()] == "Fri" for s in SESS))
chk("350 days from the first to the last session date", cnt(D(*SESS[0]), D(*SESS[-1])) == 350)
# gaps between neighbouring dates: 14 days or a multiple of 7 (the list gives only some Fridays)
chk("every gap between listed dates is a multiple of 7", all(cnt(D(*a), D(*b)) % 7 == 0 for a, b in zip(SESS, SESS[1:])))
chk("18 days Thomson to the reading", cnt(thomson, kron) == 18)
chk("by hand: 30 - 12 = 18", 30 - 12 == 18)
chk("143 days reading to Joule's note", cnt(kron, jnote) == 143)
chk("by hand: 1 + 30 + 31 + 31 + 30 + 20 = 143", 1 + 30 + 31 + 31 + 30 + 20 == 143)
chk("220 days reading to Clausius's paper", cnt(kron, claus) == 220)
chk("by hand: (31-30) + 30 + 31 + 31 + 30 + 31 + 30 + 31 + 5 = 220", 1 + 30 + 31 + 31 + 30 + 31 + 30 + 31 + 5 == 220)
chk("32 and 62 days reading to the signature month", (cnt(kron, sign_lo), cnt(kron, sign_hi)) == (32, 62))
chk("by hand: 1 + 30 + 1 = 32 and 1 + 30 + 31 = 62", (1 + 30 + 1, 1 + 30 + 31) == (32, 62))
chk("188 and 158 days signature month to Clausius's paper", (cnt(sign_lo, claus), cnt(sign_hi, claus)) == (188, 158))
chk("by hand: 188 = 30 + 31 + 30 + 31 + 30 + 31 + 5 and 158 = 188 - 30", 30 + 31 + 30 + 31 + 30 + 31 + 5 == 188 and 188 - 30 == 158)
chk("74 days Clausius's paper to Kroenig's second reading", cnt(claus, second) == 74)
chk("by hand: 26 + 28 + 20 = 74 (5 Jan to 31 Jan 26, February 28, 20 March 20)", 26 + 28 + 20 == 74)
chk("the second reading is 294 days after the first", cnt(kron, second) == 294 == cnt(kron, claus) + 74)
# age at the reading: 20 Sep 1855 is the 33rd birthday; 253 days later is 30 May 1856
chk("33 years and 253 days: 20 Sep 1855 to 30 May 1856", cnt(D(1855, 9, 20), kron) == 253)
chk("by hand: 10 + 31 + 30 + 31 + 31 + 29 + 31 + 30 + 30 = 253", 10 + 31 + 30 + 31 + 31 + 29 + 31 + 30 + 30 == 253)
# the Annalen: leaf = page - 177 (leaf 138 is p. 315, leaf 145 is p. 322); eight pages
chk("pp. 315 to 322 are 8 pages", 322 - 315 + 1 == 8)
chk("leaves 138 to 145 for pp. 315 to 322", (315 - 177, 322 - 177) == (138, 145))
# Fortschritte XI: leaf = page_number_of_the_roman_series + 5 (leaf 18 is p. XIII): XIII = 13
chk("leaf 18 is p. XIII", 13 + 5 == 18)

# ---------------------------------------------------------------- 2. the pressure of the print
print("section 2")
n, m, c, x, y, z, v, u = sp.symbols("n m c x y z v u", positive=True)
a = c / (2 * x)                                    # impacts per unit time of one atom on the wall yz (the print: a = c/2x)
P = m * c * a * (n / 3)                            # the print's line: P = m c (c/2x) (n/3)
p = P / (y * z)                                    # the print: p = m c (c/2x) (n/3) (1/yz)
chk("p = n m c^2/(6 x y z)", sp.simplify(p - n * m * c**2 / (6 * x * y * z)) == 0)
p_line = p.subs(x, v / (y * z))                    # with x y z = v
chk("with v = x y z: p = n m c^2/(6 v)", sp.simplify(p_line - n * m * c**2 / (6 * v)) == 0)
p_print = n * m * c**2 / v                         # the print's final form after "den constanten Factor fortlassen"
chk("the print's final form is 6 times the line before it", sp.simplify(p_print / p_line) == 6)
# the count of the cubes: n/6 cubes with 6 atoms each; 2 of each 6 move parallel to x
chk("n/6 cubes x 6 atoms = n atoms", Fr(600, 6) * 6 == 600)
chk("2 of each 6 atoms move parallel to x: (n/6) x 2 = n/3", Fr(600, 6) * 2 == Fr(600, 3))
# the count of the impacts by unfolding the path: an atom that leaves the wall at time 0 at speed c along x returns to it at 2x/c, 4x/c, ...
cc, xx, T = Fr(5), Fr(3), Fr(10000)
hits = math.floor(cc * T / (2 * xx))
chk("impacts on one wall in the time T: floor(c T/2x) = 8333", hits == 8333)
chk("the rate is c/2x within 1/T", abs(Fr(hits) / T - cc / (2 * xx)) < 1 / T)
# the impulse of one impact on a heavy wall: the atom of mass m and speed c reverses; wall mass M, limit M -> infinity
M = sp.symbols("M", positive=True)
Vw = 2 * m * M * c / (m + M)                       # momentum of the wall after an elastic head-on impact (wall at rest before)
chk("impulse of one impact tends to 2 m c as the wall mass grows", sp.limit(Vw, M, sp.oo) == 2 * m * c)
chk("by hand: atom speed after = (m - M) c/(m + M); change m c - m (m - M) c/(m + M) = 2 m M c/(m + M)",
    sp.simplify(m * c - m * (m - M) * c / (m + M) - Vw) == 0)
p_2mc = (n / 3) * a * (2 * m * c) / (y * z)
chk("with the impulse 2 m c: p = n m c^2/(3 v)", sp.simplify(p_2mc.subs(x, v / (y * z)) - n * m * c**2 / (3 * v)) == 0)
clausius6 = n * m * u**2 / (3 * v)                 # Clausius 1857, eq. (6), p. 375
chk("this is Clausius's (6) with u = c", sp.simplify(p_2mc.subs(x, v / (y * z)) - clausius6.subs(u, c)) == 0)
chk("the line of the print is one half of it", sp.simplify(p_line / clausius6.subs(u, c)) == sp.Rational(1, 2))
chk("the print's final form is 3 times it", sp.simplify(p_print / clausius6.subs(u, c)) == 3)
# the same count with exact numbers
nn, mm, cs, vv = Fr(6000), Fr(2, 1000), Fr(500), Fr(7, 100)
chk("exact numbers: print line n m c^2/6v and Clausius form n m c^2/3v differ by 2",
    (nn * mm * cs**2 / (3 * vv)) / (nn * mm * cs**2 / (6 * vv)) == 2)

# general form (Layer 2 of 20.245): atoms with the x-component vx between the two walls yz, elastic reflection, no meetings:
# each atom hits the wall at the rate |vx|/(2x) with the impulse 2 m |vx|, so the force is the sum of m vx^2/x and p v = n m <vx^2>
cx, mx, xx2 = Fr(5), Fr(2), Fr(3)
six = [(cx, 0, 0), (-cx, 0, 0), (0, cx, 0), (0, -cx, 0), (0, 0, cx), (0, 0, -cx)]   # the six directions of the print
force = sum((abs(vx) / (2 * xx2)) * (2 * mx * abs(vx)) for vx, vy, vz in six)
mean_vx2 = sum(vx**2 for vx, vy, vz in six) / len(six)
chk("six directions: force = sum of m vx^2/x = 100/3", force == Fr(100, 3) == sum(mx * vx**2 / xx2 for vx, vy, vz in six))
chk("six directions: <vx^2> = c^2/3 = 25/3", mean_vx2 == cx**2 / 3)
chk("force = n m <vx^2>/x with n = 6", force == 6 * mx * mean_vx2 / xx2)
# equal masses, head-on, elastic: the velocities are exchanged (print p. 317); with unequal masses they are not
va, vb, ma, mb = sp.symbols("va vb ma mb")
vaf = ((ma - mb) * va + 2 * mb * vb) / (ma + mb)
vbf = ((mb - ma) * vb + 2 * ma * va) / (ma + mb)
chk("momentum and energy are conserved", sp.simplify(ma * va + mb * vb - ma * vaf - mb * vbf) == 0 and
    sp.simplify(ma * va**2 + mb * vb**2 - ma * vaf**2 - mb * vbf**2) == 0)
chk("equal masses: the velocities are exchanged", sp.simplify(vaf.subs(mb, ma) - vb) == 0 and sp.simplify(vbf.subs(mb, ma) - va) == 0)
chk("masses 1 and 2, speeds 1 and -1: after -5/3 and 1/3, no exchange",
    (vaf.subs({ma: 1, mb: 2, va: 1, vb: -1}), vbf.subs({ma: 1, mb: 2, va: 1, vb: -1})) == (sp.Rational(-5, 3), sp.Rational(1, 3)))
# the three cases of p. 321: two atoms between walls at distance x, each runs wall - collision - wall in the time tau
tau, lam = sp.symbols("tau lambda", positive=True)
chk("case 1: tau = 2 (x/2)/c = x/c gives c/x impacts on each wall, the same as 2 c/(2x) of the free pair",
    sp.simplify(1 / (2 * (x / 2) / c) - 2 * c / (2 * x)) == 0)
chk("tau = lambda x/c: the pressure is 1/lambda times the formula (larger for lambda < 1, smaller for lambda > 1)",
    sp.simplify((1 / (lam * x / c)) / (c / x) - 1 / lam) == 0)

# ---------------------------------------------------------------- 3. the temperature, the equal numbers, the masses
print("section 3")
n1, n2, t1, t2, v1, v2, p1, p2, k = sp.symbols("n1 n2 t1 t2 v1 v2 p1 p2 k", positive=True)
# the print: p = n t/v with t = m c^2 (p. 318); with the factor k of the line before it, p = k n t/v, the same k for every gas
eq1 = sp.Eq(p1, k * n1 * t1 / v1)
eq2 = sp.Eq(p2, k * n2 * t2 / v2)
sol = sp.solve([eq1, eq2], [n1, n2], dict=True)[0]
chk("n1 = p1 v1/(k t1) and n2 = p2 v2/(k t2)", sp.simplify(sol[n1] - p1 * v1 / (k * t1)) == 0 and sp.simplify(sol[n2] - p2 * v2 / (k * t2)) == 0)
chk("equal p, t, v give equal n for any k", sp.simplify((sol[n1] - sol[n2]).subs({p2: p1, t2: t1, v2: v1})) == 0)
# mass ratio from equal numbers: weight of a volume = n m; the ratio of the weights of equal volumes is the ratio of the masses
s_ox, s_hy = Fr(11056, 10000), Fr(692, 10000)      # densities of chapter 14 (Regnault, air = 1): oxygen 1,1056, hydrogen 0,0692
near("ratio of the densities oxygen/hydrogen", s_ox / s_hy, 15.9769, 5e-5)
near("the print's 16 against 15.9769: difference", 16 - float(s_ox / s_hy), 0.0231, 5e-5)
near("the print's 16 is larger than the ratio by 0.14 per cent", (16 / float(s_ox / s_hy) - 1) * 100, 0.1445, 5e-4)

# ---------------------------------------------------------------- 4. the atom and the earth
print("section 4")
g, zz = sp.symbols("g zz", positive=True)
rise = c / g                                        # time to the top: vertical speed c, deceleration g
chk("the atom is at rest at the top after c/g and back after 2c/g", sp.simplify(c - g * rise) == 0)
a_e = 1 / (2 * rise)                                # impacts on the earth per unit time: 1 per 2c/g
chk("impacts per unit time g/(2c)", sp.simplify(a_e - g / (2 * c)) == 0)
chk("print: m c g/(2c) = m g/2", sp.simplify(m * c * a_e - m * g / 2) == 0)
chk("with the impulse 2 m c: m g (the weight)", sp.simplify(2 * m * c * a_e - m * g) == 0)
chk("n atoms: n m g/2 (printed on p. 320)", sp.simplify(n * m * c * a_e - n * m * g / 2) == 0)
# two horizontal walls at vertical distance zz < c^2/(2 g): the atom meets the upper wall with the vertical speed s = sqrt(c^2 - 2 g zz)
s = sp.sqrt(c**2 - 2 * g * zz)
t_up = (c - s) / g                                   # printed: (c - sqrt(c^2 - 2gz))/g
chk("distance covered in t_up is zz", sp.simplify(c * t_up - g * t_up**2 / 2 - zz) == 0)
chk("speed at the upper wall after t_up is s", sp.simplify(c - g * t_up - s) == 0)
a_w = 1 / (2 * t_up)                                 # one impact on each wall per period 2 t_up
down = m * c * a_w                                   # printed: m c g/(2 (c - s))
up = m * s * a_w                                     # printed: m s g/(2 (c - s))
chk("down = m c g/(2(c - s))", sp.simplify(down - m * c * g / (2 * (c - s))) == 0)
chk("up = m s g/(2(c - s))", sp.simplify(up - m * s * g / (2 * (c - s))) == 0)
chk("difference down - up = m g/2", sp.simplify(down - up - m * g / 2) == 0)
chk("with the impulse 2 m c and 2 m s: m g", sp.simplify(2 * down - 2 * up - m * g) == 0)
# exact numbers: c = 5, g = 2, zz = 4: s = 3
cv, gv, zv = Fr(5), Fr(2), Fr(4)
sv = Fr(3)
chk("c^2 - 2 g z = 9 = 3^2", cv**2 - 2 * gv * zv == sv**2)
chk("z = 4 is smaller than c^2/(2 g) = 25/4", zv < cv**2 / (2 * gv) == Fr(25, 4))
dv, uv = cv * gv / (2 * (cv - sv)), sv * gv / (2 * (cv - sv))
chk("down = 5/2 m, up = 3/2 m, difference m = m g/2 with g = 2", (dv, uv, dv - uv) == (Fr(5, 2), Fr(3, 2), 1) and dv - uv == gv / 2)

# ---------------------------------------------------------------- 5. the speeds, the heat
print("section 5")
mw, ms, cw, cs_ = sp.symbols("mw ms cw cs", positive=True)
sol_c = sp.solve(sp.Eq(mw * cw**2, (16 * mw) * cs_**2), cw)
chk("c_w = 4 c_s from m_s = 16 m_w and m_w c_w^2 = m_s c_s^2", sol_c == [4 * cs_])
near("sqrt of the ratio of the densities", math.sqrt(float(s_ox / s_hy)), 3.9971, 5e-5)
near("Clausius's printed speeds 1844 / 461", 1844 / 461, 4.0, 1e-12)
chk("461 x 4 = 1844 exactly", 461 * 4 == 1844)
chk("Q = n m c^2 = n t with t = m c^2", sp.simplify(n * m * c**2 - n * (m * c**2)) == 0)
chk("temperature of Kroenig m c^2 is twice the vis viva (1/2) m c^2 of Clausius's footnote", sp.simplify(m * c**2 / (m * c**2 / 2)) == 2)
chk("Clausius (6a): (3/2) p v = n m u^2/2", sp.simplify(sp.Rational(3, 2) * clausius6 * v - n * m * u**2 / 2) == 0)
chk("the print's own line: p v = n m c^2/6 is one third of n (m c^2/2)", sp.simplify(p_line * v / (n * m * c**2 / 2)) == sp.Rational(1, 3))
chk("with the impulse 2 m c: p v is two thirds of n (m c^2/2)", sp.simplify(clausius6.subs(u, c) * v / (n * m * c**2 / 2)) == sp.Rational(2, 3))
print(N, "checks")
print("PASS")
