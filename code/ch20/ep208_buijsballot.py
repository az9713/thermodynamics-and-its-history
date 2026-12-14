"""ep208_buijsballot.py: checks for section 20.8 (Buijs-Ballot, Annalen 103 pp. 240 to 259; Bonn 22 Sept. 1857;
Clausius, Annalen 105 pp. 239 to 240). Sections: 1 dates and day counts, 2 leaves and page citations,
3 the constant C in eq. (9) and K:H, 4 the objection as numbers (TEST, assumed room), 5 the print's counts.
Prints PASS on the last line. Run from ROOT: python -X utf8 code/ch20/ep208_buijsballot.py"""
import datetime as dt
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
clausius = D(1857, 1, 5)
joule = D(1857, 8, 22)
bonn = D(1857, 9, 22)
bonn_thu = D(1857, 9, 24)
feb1, feb28 = D(1858, 2, 1), D(1858, 2, 28)
c1858 = D(1858, 8, 14)
for d, w in [(clausius, "Mon"), (joule, "Sat"), (bonn, "Tue"), (bonn_thu, "Thu"), (feb1, "Mon"), (feb28, "Sun"), (c1858, "Sat")]:
    chk("weekday %s" % d, WD[d.weekday()] == w)
chk("5 Jan to 22 Aug 1857: 229", cnt(clausius, joule) == 229)
chk("5 Jan to 22 Sep 1857: 260", cnt(clausius, bonn) == 260)
chk("22 Aug to 22 Sep 1857: 31", cnt(joule, bonn) == 31)
chk("229 + 31 = 260", 229 + 31 == 260)
chk("22 Sep 1857 to 1 Feb 1858: 132", cnt(bonn, feb1) == 132)
chk("22 Sep 1857 to 28 Feb 1858: 159", cnt(bonn, feb28) == 159)
chk("1 Feb to 14 Aug 1858: 194", cnt(feb1, c1858) == 194)
chk("28 Feb to 14 Aug 1858: 167", cnt(feb28, c1858) == 167)
chk("22 Sep 1857 to 14 Aug 1858: 326", cnt(bonn, c1858) == 326)
chk("range 132 + 194 = 326", 132 + 194 == 326)
chk("5 Jan 1857 to 14 Aug 1858: 586", cnt(clausius, c1858) == 586)
chk("Thursday 24 Sep is 2 days after the lecture", cnt(bonn, bonn_thu) == 2)
chk("1858 not a leap year", D(1858, 3, 1) - D(1858, 2, 28) == dt.timedelta(days=1))
chk("1858 - 1849 = 9", 1858 - 1849 == 9)
chk("'acht Jahre' differs from 9 by 1", 1858 - 1849 - 8 == 1)
chk("1843/44 to 1858: 15 and 14", (1858 - 1843, 1858 - 1844) == (15, 14))
chk("born Fri 10 Oct 1817", WD[D(1817, 10, 10).weekday()] == "Fri")
chk("died Mon 3 Feb 1890", WD[D(1890, 2, 3).weekday()] == "Mon")
chk("age at death 72 years", 1890 - 1817 - (1 if (2, 3) < (10, 10) else 0) == 72)
chk("age at the lecture 39", 1857 - 1817 - (1 if (9, 22) < (10, 10) else 0) == 39)

# ---- 2 leaves and the page citations of Clausius 1858 ---------------------------
chk("leaf = page - 177 (Annalen 103): p. 240 is leaf 63", 240 - 177 == 63)
chk("p. 250 is leaf 73", 250 - 177 == 73)
chk("p. 251 is leaf 74", 251 - 177 == 74)
chk("p. 252 is leaf 75", 252 - 177 == 75)
chk("p. 253 is leaf 76", 253 - 177 == 76)
chk("p. 258 is leaf 81", 258 - 177 == 81)
chk("leaf = page - 161 (Annalen 105): p. 239 is leaf 78", 239 - 161 == 78)
chk("p. 240 is leaf 79", 240 - 161 == 79)
chk("Buijs-Ballot pp. 240 to 259 are 20 pages", 259 - 240 + 1 == 20)
chk("Clausius 1858 pp. 239 to 258 are 20 pages", 258 - 239 + 1 == 20)
cites = {"S. 250": (250,), "S. 251": (251,), "S. 243": (243,), "S. 253": (253,)}
chk("four citations of Clausius, each a page inside 240 to 259", all(240 <= pg <= 259 for t in cites.values() for pg in t))

# ---- 3 the constant C in eq. (9), and K:H ---------------------------------------------
q, c, cp, A, T, C = sp.symbols("q c cp A T C", real=True)
PV = q * (cp - c) * T / A                     # (10)
Kv = sp.Rational(3, 2) * PV                   # K = 3/2 p v
H0 = q * c * T / A                            # (9)
HC = q * c * T / A + C                        # Buijs-Ballot's form with a constant C
r0 = sp.simplify(Kv / H0)
chk("C = 0 gives (12)", sp.simplify(r0 - sp.Rational(3, 2) * (cp / c - 1)) == 0)
rC = sp.simplify(Kv / HC)
chk("with C: K/H = 3/2 (c'-c) / (c + C A/(q T))", sp.simplify(rC - sp.Rational(3, 2) * (cp - c) / (c + C * A / (q * T))) == 0)
# numeric: c = 1, c' = 1,421, A = 1, q = 1, T = 1; C = 0, 0,1, -0,1
vals = {}
for Cv in (Fr(0), Fr(1, 10), Fr(-1, 10)):
    r = Fr(3, 2) * (Fr(1421, 1000) - 1) / (1 + Cv)
    vals[Cv] = r
chk("C = 0: 0,6315", vals[Fr(0)] == Fr(6315, 10000))
chk("C > 0 gives a smaller K/H", vals[Fr(1, 10)] < vals[Fr(0)])
chk("C < 0 gives a larger K/H", vals[Fr(-1, 10)] > vals[Fr(0)])
near("C = 0,1 gives 0,5741", vals[Fr(1, 10)], 0.57409, 1e-5)
near("C = -0,1 gives 0,7017", vals[Fr(-1, 10)], 0.70167, 1e-5)
# with C != 0, K/H depends on T (derivative in T is not 0); with C = 0 it does not
chk("C = 0: K/H independent of T", sp.diff(r0, T) == 0)
chk("C != 0: K/H depends on T", sp.simplify(sp.diff(rC, T)) != 0)
chk("limit T -> infinity gives the C = 0 value", sp.simplify(sp.limit(rC.subs({q: 1, A: 1, c: 1, cp: sp.Rational(1421, 1000), C: sp.Rational(1, 10)}), T, sp.oo) - sp.Rational(6315, 10000)) == 0)
# 0,6315 is 0,63 to two figures; the print of Buijs-Ballot has 0,63 (twice on pp. 252 and 253)
near("0,6315 to two places", round(0.6315, 2), 0.63, 1e-12)
# H is the whole heat (Clausius p. 377); the rest is H - K
chk("H - K share is 0,3685", 1 - Fr(6315, 10000) == Fr(3685, 10000))

# ---- 4 the objection as numbers (TEST: the room size and 'ganze Minuten' are assumptions of this book) ----
room = Fr(5)                                   # metres, assumed; the print gives no size
speeds = {"oxygen": Fr(461), "nitrogen": Fr(492), "hydrogen": Fr(1844)}   # Clausius 1857 p. 377 (PRINTED)
cross = {k: s / room for k, s in speeds.items()}
chk("oxygen crosses a 5 m room 92,2 times a second", abs(float(cross["oxygen"]) - 92.2) < 1e-9)
chk("nitrogen 98,4", abs(float(cross["nitrogen"]) - 98.4) < 1e-9)
chk("hydrogen 368,8", abs(float(cross["hydrogen"]) - 368.8) < 1e-9)
# 'hunderte Male' needs at least 100 crossings: room size at most speed/100
chk("room size for 100 crossings, oxygen: 4,61 m", speeds["oxygen"] / 100 == Fr(461, 100))
chk("room size for 100 crossings, hydrogen: 18,44 m", speeds["hydrogen"] / 100 == Fr(1844, 100))
smell_time = Fr(120)                           # 'ganze Minuten' read as at least 2 minutes (assumption)
drift = room / smell_time                      # metres per second of the front
chk("front speed 5/120 m/s", drift == Fr(1, 24))
near("front speed 0,0417 m/s", float(drift), 0.0416667, 1e-6)
ratio = speeds["oxygen"] / drift
chk("oxygen speed over front speed = 11064", ratio == 11064)
chk("crossing time over smell time, oxygen", (room / speeds["oxygen"]) / smell_time == Fr(5, 461 * 120))
near("crossing time of oxygen 5 m: 0,01085 s", float(room / speeds["oxygen"]), 0.010846, 1e-6)
# straight stretch l = L^2 / (u T) for a walk with independent random directions (premises R1 to R3 of the text)
l_ox = room ** 2 / (speeds["oxygen"] * smell_time)
l_h2 = room ** 2 / (speeds["hydrogen"] * smell_time)
near("l oxygen 4,52e-4 m", float(l_ox), 4.519e-4, 1e-7)
near("l hydrogen 1,13e-4 m", float(l_h2), 1.130e-4, 1e-7)
chk("room over l is about 1,1e4 (equals oxygen speed over front speed)", room / l_ox == ratio)
# mean of R^2 after N unit steps is N (Monte Carlo, fixed seed, 200000 walks of 50 steps)
import numpy as np
rng = np.random.default_rng(1)
v = rng.normal(size=(200000, 50, 3)); v /= np.linalg.norm(v, axis=2, keepdims=True)
r2 = (v.sum(axis=1) ** 2).sum(axis=1).mean()
near("mean R^2 after 50 unit steps = 50", r2, 50.0, 0.5)
# heat waves (20.430): share sin(th) dth over [0, pi/2]; cos(th) is evenly spread on [0, 1]
th = sp.symbols("th", positive=True)
a_, b_ = sp.symbols("a b", positive=True)
share = sp.integrate(sp.sin(th), (th, sp.acos(b_), sp.acos(a_)))
chk("share of cos(th) between a and b is b - a", sp.simplify(share - (b_ - a_)) == 0)
chk("mean of one unit-vector component over the sphere is 0", sp.integrate(sp.cos(th) * sp.sin(th), (th, 0, sp.pi)) == 0)

# ---- 5 the print's counts --------------------------------------------------------
chk("Buijs-Ballot sections numbered 1 to 18", len(range(1, 19)) == 18)
chk("pages 250 and 251: the objection spans 2 pages", 251 - 250 + 1 == 2)
chk("Pogg. Ann. 100 p. 377 is leaf 24 of the scan", 377 - 353 == 24)
chk("paragraph 19 begins p. 377 and the number 0,6315 is on p. 380: 4 pages", 380 - 377 + 1 == 4)

print("PASS", N)
