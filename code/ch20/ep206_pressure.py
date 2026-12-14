"""ep206_pressure.py: dates, algebra and numbers of episode 20.6 (ch20/ep206.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch20/ep206_pressure.py   (SymPy 1.x and the standard library).
Section 1: weekdays, day counts, the leaves of the scan.
Section 2: the pressure of Clausius 1857, pp. 372 to 375: the share of directions, equations (1) to (6), (6a), the whole-sphere check, Kroenig's one-third form.
Section 3: the speed, pp. 375 to 377: equation (7), the constant 235130 against its inputs, equation (8), the speeds 461, 492, 1844.
Section 4: the speeds beside a modern table (TEST, one table) and beside Joule's number.
Marks: PRINTED = a number or a line that the page image shows; RECOMPUTED = computed here; TEST = a comparison with an input that the
print does not give (the densities of chapter 14; the modern constants). Every date is New Style."""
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

# ---------------------------------------------------------------- 1. dates and leaves
print("section 1")
claus = D(1857, 1, 5)          # "Zuerich, den 5. Januar 1857." (p. 380, section 20.1)
kron = D(1856, 5, 30)
aug_lo, aug_hi = D(1857, 8, 1), D(1857, 8, 31)   # Phil. Mag. 14, No. 91, "Aug. 1857": a month only
issue = D(1858, 8, 28)         # "Ausgegeben am 28. August 1858", title page of the Jahresbericht for 1857 (machine text, not confirmed in this copy)
chk("5 Jan 1857 is a Monday", WD[claus.weekday()] == "Mon")
chk("28 Aug 1858 is a Saturday", WD[issue.weekday()] == "Sat")
chk("220 days Kroenig's reading to Clausius's date", cnt(kron, claus) == 220)
chk("208 to 238 days from 5 Jan 1857 to the number of August 1857", (cnt(claus, aug_lo), cnt(claus, aug_hi)) == (208, 238))
chk("by hand: 26 + 28 + 31 + 30 + 31 + 30 + 31 + 1 = 208 (5 Jan to 31 Jan 26, Feb 28, Mar 31, Apr 30, May 31, Jun 30, Jul 31, 1 Aug)",
    26 + 28 + 31 + 30 + 31 + 30 + 31 + 1 == 208)
chk("600 days from 5 Jan 1857 to 28 Aug 1858", cnt(claus, issue) == 600)
chk("by hand: 5 Jan 1857 to 5 Jan 1858 is 365; 5 Jan to 28 Aug 1858 is 26 + 28 + 31 + 30 + 31 + 30 + 31 + 28 = 235; 365 + 235 = 600",
    365 + (26 + 28 + 31 + 30 + 31 + 30 + 31 + 28) == 600)
chk("leaf = page - 353: pp. 371 to 377 are leaves 18 to 24", (371 - 353, 377 - 353) == (18, 24))
chk("pp. 353 to 380 are 28 pages", 380 - 353 + 1 == 28)

# ---------------------------------------------------------------- 2. the pressure
print("section 2")
th, n, m, u, h, a_, v, q = sp.symbols("theta n m u h a v q", positive=True)
# the share of directions: zone between theta and theta + d theta over the hemisphere
zone = 2 * sp.pi * sp.sin(th)                         # area of the zone per d theta on the unit sphere: circumference x arc
hemi = 2 * sp.pi                                      # area of the hemisphere
share = sp.simplify(zone / hemi)
chk("the share is sin(theta) d theta", share == sp.sin(th))
chk("the shares add to 1 from 0 to pi/2", sp.integrate(share, (th, 0, sp.pi / 2)) == 1)
chk("the zone area integrates to the hemisphere", sp.integrate(zone, (th, 0, sp.pi / 2)) == hemi)
# equation (1): the way between two impacts on the same wall is 2h/cos(theta); the time is 2h/(u cos(theta))
way = 2 * h / sp.cos(th)
rate1 = u / way                                       # impacts per unit time of one molecule
chk("(1) u cos(theta)/(2h)", sp.simplify(rate1 - u * sp.cos(th) / (2 * h)) == 0)
# (2) the impacts of the molecules of the interval
rate2 = n * share * rate1
chk("(2) (n u/2h) cos(theta) sin(theta)", sp.simplify(rate2 - n * u / (2 * h) * sp.cos(th) * sp.sin(th)) == 0)
# (3) the momentum given at one impact: the normal part m u cos(theta) is reversed, the part along the wall is not changed
px_in, px_out = m * u * sp.cos(th), -m * u * sp.cos(th)
imp = px_in - px_out
chk("(3) 2 m u cos(theta)", sp.simplify(imp - 2 * m * u * sp.cos(th)) == 0)
# (4) the momentum per unit time from the interval
mom4 = sp.simplify(rate2 * imp)
chk("(4) (n m u^2/h) cos^2(theta) sin(theta)", sp.simplify(mom4 - n * m * u**2 / h * sp.cos(th)**2 * sp.sin(th)) == 0)
# (5) the integral from 0 to pi/2
F5 = sp.integrate(mom4, (th, 0, sp.pi / 2))
chk("(5) n m u^2/(3h): the momentum per unit time given to ONE wall", sp.simplify(F5 - n * m * u**2 / (3 * h)) == 0)
chk("by hand: the integral of cos^2 sin from 0 to pi/2 is [-cos^3/3] = 1/3", sp.integrate(sp.cos(th)**2 * sp.sin(th), (th, 0, sp.pi / 2)) == sp.Rational(1, 3))
chk("by hand: the antiderivative -cos^3(theta)/3 has the derivative cos^2 sin", sp.simplify(sp.diff(-sp.cos(th)**3 / 3, th) - sp.cos(th)**2 * sp.sin(th)) == 0)
# the pressure on the unit of area: wall area a, volume v = a h
p5 = F5 / a_
chk("p = n m u^2/(3 a h)", sp.simplify(p5 - n * m * u**2 / (3 * a_ * h)) == 0)
p6 = p5.subs(h, v / a_)
chk("(6) p = n m u^2/(3 v)", sp.simplify(p6 - n * m * u**2 / (3 * v)) == 0)
chk("(6a) (3/2) p v = n m u^2/2", sp.simplify(sp.Rational(3, 2) * p6 * v - n * m * u**2 / 2) == 0)
chk("both walls would give twice the force (the print's (5) is the force on one wall)", sp.simplify(2 * F5 - 2 * n * m * u**2 / (3 * h)) == 0)
# the whole-sphere check: the mean of cos^2(theta) over all directions
ph = sp.symbols("phi")
mean_cos2 = sp.integrate(sp.integrate(sp.cos(th)**2 * sp.sin(th), (th, 0, sp.pi)), (ph, 0, 2 * sp.pi)) / (4 * sp.pi)
chk("the mean of cos^2(theta) over the whole sphere is 1/3", mean_cos2 == sp.Rational(1, 3))
chk("the same mean over the hemisphere with the share sin(theta)", sp.integrate(sp.cos(th)**2 * sp.sin(th), (th, 0, sp.pi / 2)) == sp.Rational(1, 3))
# Kroenig's form: one third of the molecules on the normal, each with the impulse 2 m u and u/(2h) impacts per unit time
F_kron = (n / 3) * (u / (2 * h)) * (2 * m * u)
chk("(n/3)(u/2h)(2 m u) = n m u^2/(3h): the same force", sp.simplify(F_kron - F5) == 0)
chk("with the impulse m u (the print of Kroenig) the force is one half", sp.simplify((n / 3) * (u / (2 * h)) * (m * u) / F5) == sp.Rational(1, 2))
# sampling check of the share and of the mean of cos^2: a deterministic grid over the hemisphere (midpoint rule)
K = 20000
s1 = sum(math.sin((i + 0.5) * math.pi / 2 / K) * math.pi / 2 / K for i in range(K))
s2 = sum(math.cos((i + 0.5) * math.pi / 2 / K)**2 * math.sin((i + 0.5) * math.pi / 2 / K) * math.pi / 2 / K for i in range(K))
near("midpoint rule: sum of the shares", s1, 1.0, 1e-8)
near("midpoint rule: integral of cos^2 sin", s2, 1 / 3, 1e-8)
# the law of the print: p v = T x Const  =>  (3/2) p v proportional to T
T, Cst = sp.symbols("T Const", positive=True)
chk("(3/2) p v = (3/2) Const T: proportional to T", sp.simplify(sp.Rational(3, 2) * (Cst * T) - sp.Rational(3, 2) * Cst * T) == 0)
# the footnote: vis viva = half of m u^2; (6a): the vis viva of translation of n molecules is (3/2) p v
chk("n x (1/2) m u^2 = (3/2) p v", sp.simplify(n * m * u**2 / 2 - sp.Rational(3, 2) * p6 * v) == 0)

# ---------------------------------------------------------------- 3. the speed
print("section 3")
g, p_, ro, TT = sp.symbols("g p rho T", positive=True)
# (7): n m = q/g; u^2 = 3 p v/(n m) = 3 g p v/q
chk("u^2 = 3 p v/(n m)", sp.simplify(3 * p6 * v / (n * m) - u**2) == 0)
chk("(7) u^2 = 3 g p v/q with n m = q/g", sp.simplify((3 * p_ * v / (q / g)) - 3 * g * p_ * v / q) == 0)
gg, pp, vol = Fr("9.80896"), Fr(10333), Fr("0.7733")
K1 = 3 * gg * pp * vol                                  # the print's own inputs
near("3 x 9,80896 x 10333 x 0,7733", K1, 235135.7465392, 5e-7)
K2 = 3 * float(gg) * float(pp) / 1.293187               # the unrounded volume 1/1,293187 (chapter 14: 1,293187 kg per m^3)
near("1/1,293187 is 0,77328337", 1 / 1.293187, 0.7732833689, 5e-10)
near("3 g p/1,293187", K2, 235130.68956, 5e-6)
chk("the printed 235130 is the integer part of 235130,69 and not the rounded value", math.floor(K2) == 235130 and round(K2) == 235131)
near("the print's 235130 against its own product: 5,75", float(K1) - 235130, 5.7465392, 5e-7)
near("5,75 is 2,4 parts in 100,000 of the product", (float(K1) - 235130) / float(K1) * 1e5, 2.4440, 5e-4)
near("0,76 x 13596,02 = 10332,98 (chapter 14); the print has 10333", 0.76 * 13596.02, 10332.9752, 5e-8)
near("the difference of 10333 from it is 0,0248", 10333 - 0.76 * 13596.02, 0.0248, 5e-8)
chk("by hand: 485^2 = 235225", 485**2 == 235225)
chk("by hand: 484,9^2 = 235128,01 and 484,91^2 = 235137,7081", (Fr("484.9")**2, Fr("484.91")**2) == (Fr("235128.01"), Fr("235137.7081")))
chk("so the root of 235130 lies between 484,90 and 484,91", Fr("484.9")**2 < 235130 < Fr("484.91")**2)
near("the root of 235130 by one step: 484,9 + 1,99/969,8", 484.9 + 1.99 / 969.8, 484.90205, 5e-6)
near("sqrt 235130", math.sqrt(235130), 484.90205197, 5e-8)
near("sqrt 235135,75", math.sqrt(235135.75), 484.90798096, 5e-8)
near("sqrt 235130,69", math.sqrt(K2), 484.90276299, 5e-8)
chk("the three roots round to 485 as a whole number", [round(math.sqrt(x)) for x in (235130, 235135.75, K2)] == [485, 485, 485])
# (8): u = 485 sqrt(T/(273 rho)); at T = 273 and rho = 1 it is 485 (printed)
chk("(8) at T = 273, rho = 1: u = sqrt(235130) = 484,90 (printed 485)", abs(math.sqrt(235130) - 485) < 0.1)
# the speeds with the densities of chapter 14 (the print gives none): TEST
DENS = {"oxygen": 1.1056, "nitrogen": 0.9713, "hydrogen": 0.0692}
PRINT = {"oxygen": 461, "nitrogen": 492, "hydrogen": 1844}
f485 = {k: 485 / math.sqrt(r) for k, r in DENS.items()}
fex = {k: math.sqrt(235130) / math.sqrt(r) for k, r in DENS.items()}
near("oxygen 485/sqrt(1,1056)", f485["oxygen"], 461.25674, 5e-5)
near("nitrogen 485/sqrt(0,9713)", f485["nitrogen"], 492.11323, 5e-5)
near("hydrogen 485/sqrt(0,0692)", f485["hydrogen"], 1843.69336, 5e-5)
near("oxygen sqrt(235130)/sqrt(1,1056)", fex["oxygen"], 461.16359, 5e-5)
near("nitrogen sqrt(235130)/sqrt(0,9713)", fex["nitrogen"], 492.01385, 5e-5)
near("hydrogen sqrt(235130)/sqrt(0,0692)", fex["hydrogen"], 1843.32102, 5e-5)
chk("the 485 form rounds to the printed 461, 492, 1844", [round(f485[k]) for k in PRINT] == [PRINT[k] for k in PRINT])
chk("the exact-constant form rounds to 461, 492, 1843 (hydrogen differs from the print)", [round(fex[k]) for k in PRINT] == [461, 492, 1843])
# the densities that give 1844 in the 485 form: 1843,5 <= 485/sqrt(rho) < 1844,5
lo485, hi485 = (485 / 1844.5)**2, (485 / 1843.5)**2
near("1844 in the 485 form needs rho from 0,069139", lo485, 0.0691395, 5e-7)
near("1844 in the 485 form needs rho up to 0,069215", hi485, 0.0692145, 5e-7)
chk("0,0692 lies inside, 0,06926 lies outside", lo485 <= 0.0692 < hi485 and not (lo485 <= 0.06926 < hi485))
near("hydrogen with 0,06926 and 485", 485 / math.sqrt(0.06926), 1842.89459, 5e-5)
near("hydrogen with 0,06926 and the exact constant", math.sqrt(235130) / math.sqrt(0.06926), 1842.52241, 5e-5)
near("oxygen, density 1,10563, exact constant", math.sqrt(235130) / math.sqrt(1.10563), 461.15733, 5e-5)
near("nitrogen, density 0,97137, exact constant", math.sqrt(235130) / math.sqrt(0.97137), 491.99612, 5e-5)
near("the ratio of the printed speeds 1844/461", 1844 / 461, 4.0, 1e-12)
near("sqrt(1,1056/0,0692)", math.sqrt(1.1056 / 0.0692), 3.99715, 5e-5)
# the remark of p. 377: the mean speed that gives the same vis viva: u^2 = mean of the squares
speeds = [Fr(300), Fr(400), Fr(500)]
mean_sq = sum(s_**2 for s_ in speeds) / len(speeds)
chk("speeds 300, 400, 500: the mean of the squares is 500000/3 = 166666,67", mean_sq == Fr(500000, 3))
chk("the speed u with the same vis viva for three equal speeds is 408,25; the arithmetic mean is 400", abs(math.sqrt(mean_sq) - 408.2483) < 5e-5 and sum(speeds) / 3 == 400)

# ---------------------------------------------------------------- 4. beside a modern table and beside Joule
print("section 4")
R, T0 = 8.314462618, 273.15                              # NIST CODATA R; 0 degC (code/ch20/ch20_modern_values.py)
MM = {"hydrogen": 2 * 1.008e-3, "nitrogen": 2 * 14.007e-3, "oxygen": 2 * 15.999e-3}
urms = {k: math.sqrt(3 * R * T0 / mm) for k, mm in MM.items()}
near("modern hydrogen", urms["hydrogen"], 1838.37, 0.01)
near("modern nitrogen", urms["nitrogen"], 493.16, 0.01)
near("modern oxygen", urms["oxygen"], 461.44, 0.01)
near("printed over modern, hydrogen", 1844 / urms["hydrogen"], 1.0031, 5e-5)
near("printed over modern, nitrogen", 492 / urms["nitrogen"], 0.9976, 5e-5)
near("printed over modern, oxygen", 461 / urms["oxygen"], 0.9990, 5e-5)
near("modern ratio hydrogen/oxygen", urms["hydrogen"] / urms["oxygen"], 3.98397, 5e-5)
FT = 0.3048
near("Joule's 6055 ft/s in m/s", 6055 * FT, 1845.564, 5e-4)
near("Joule's number over 1844", 6055 * FT / 1844, 1.00085, 5e-5)
near("485 m/s in ft/s", 485 / FT, 1591.21, 5e-3)
print(N, "checks")
print("PASS")
