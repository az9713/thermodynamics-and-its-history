"""Episode 10.6 (Ampere's letter to Berthollet, Annales de chimie 90, 1814): every number of ch10/ep106.md. Run from ROOT:
    python -X utf8 -I code/ch10/ep106_numbers.py
Standalone (inline data, Fractions only). Precision rule: a bound comes from the half-unit of EVERY printed input (a printed whole
number has a half-unit box too); a definition or a count has half-width 0. Flags of a printed number against a computed one:
H = inside the half-unit of the printed digits, U = inside one unit but outside the half-unit, D = inside the data bound;
none of the three = a real difference. Last line: PASS."""
import itertools
import calendar
from fractions import Fraction as F
from datetime import date

N = [0]
FAILS = []


def chk(label, got, want, tol=0):
    N[0] += 1
    if isinstance(got, (tuple, list)) or isinstance(want, (tuple, list)):
        try:
            ok = len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want))
        except (TypeError, ValueError):
            ok = list(got) == list(want)
    else:
        ok = abs(F(got) - F(want)) <= F(tol)
    if not ok:
        FAILS.append(label)
        print("FAIL", label, got, want)


def truth(label, cond):
    N[0] += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    return F(1, 2) * F(1, 10 ** (len(s.split(".")[1]) if "." in s else 0))


def bound(fn, ins):
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0])); halves.append(F(x[1]))
        else:
            vals.append(D(x)); halves.append(hw(x))
    free = [i for i, h in enumerate(halves) if h != 0]
    c = fn(*vals)
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, sg in zip(free, s):
            v[i] = vals[i] + sg * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def prec_all(label, printed, fn, ins, expect):
    c, lo, hi = bound(fn, ins)
    p, hp = D(printed), hw(printed)
    d = c - p
    got = "H" if abs(d) <= hp else ("U" if abs(d) <= 2 * hp else "")
    if lo <= p <= hi:
        got += "D"
    N[0] += 1
    if got != expect:
        FAILS.append(label)
        print("FAIL prec_all", label, repr(got), repr(expect), float(d), float(lo), float(hi))
    return c, lo, hi


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add_ym(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add_ym(d1, y, months)).days


def days(a, b):
    return (date(*b) - date(*a)).days


# ---- section 0 (§0): dates, weekdays, intervals, ages -------------------------------------------------------------------------
for ymd_, w in {(1813, 9, 30): "Thursday", (1813, 11, 4): "Thursday", (1813, 11, 23): "Tuesday", (1813, 12, 8): "Wednesday",
                (1814, 3, 11): "Friday", (1814, 4, 30): "Saturday", (1814, 9, 3): "Saturday", (1814, 10, 8): "Saturday",
                (1775, 1, 20): "Friday", (1822, 7, 8): "Monday"}.items():
    chk("weekday %s" % (ymd_,), wd(*ymd_) == w, True)
for a, b, n in [((1813, 11, 23), (1813, 12, 8), 15), ((1813, 12, 8), (1814, 3, 11), 93), ((1813, 11, 23), (1814, 3, 11), 108),
                ((1814, 3, 11), (1814, 4, 30), 50), ((1814, 4, 30), (1814, 9, 3), 126), ((1813, 9, 30), (1813, 11, 23), 54),
                ((1814, 3, 11), (1814, 9, 3), 176)]:
    chk("days %s to %s" % (a, b), days(a, b), n)
chk("Ampere on 23 Nov. 1813", ymd(date(1775, 1, 20), date(1813, 11, 23)), (38, 10, 3))
chk("Ampere on 11 Mar. 1814", ymd(date(1775, 1, 20), date(1814, 3, 11)), (39, 1, 19))
# Ampere's election: November 1814, the day not found: both ends of the range after the volume date
chk("election in Nov. 1814, days after 30 Apr. 1814 (range)",
    (days((1814, 4, 30), (1814, 11, 1)), days((1814, 4, 30), (1814, 11, 30))), (185, 214))
truth("the volume date 30 Apr. 1814 is before the letter to Pictet and the election", date(1814, 4, 30) < date(1814, 9, 3) < date(1814, 11, 1))
# the order of the two texts of 1814: the memoir of Avogadro is communicated in Jan. and printed in Feb. 1814 (month only);
# the volume of Ampere is dated 30 Apr. 1814: the latest day of the Feb. number is before the volume date of the letter
chk("end of Feb. 1814 to 30 Apr. 1814 (days, smallest gap)", days((1814, 2, 28), (1814, 4, 30)), 61)
chk("start of Feb. 1814 to 30 Apr. 1814 (days, largest gap)", days((1814, 2, 1), (1814, 4, 30)), 88)

# ---- section 1 (§1): the table of 23 forms (p. 71) -----------------------------------------------------------------------------------------
# name, tetrahedra, octahedra, vertices (molecules), triangles, quadrilaterals, hexagons, octagons, faces, as printed
T = [("Tetraedre", 1, 0, 4, 4, 0, 0, 0, 4), ("Octaedre", 0, 1, 6, 8, 0, 0, 0, 8), ("Parallelipipede", 2, 0, 8, 0, 6, 0, 0, 6),
     ("Prisme hexaedre", 0, 2, 12, 0, 6, 2, 0, 8), ("Dodecaedre", 2, 1, 14, 0, 12, 0, 0, 12), ("Hexadecaedre", 1, 1, 10, 16, 0, 0, 0, 16),
     ("Triacontaedre", 2, 2, 20, 24, 6, 0, 0, 30), ("Trioctaedre", 0, 3, 18, 32, 0, 0, 0, 32), ("Trapezoidal", 2, 3, 26, 0, 24, 0, 0, 24),
     ("Tetra-tetraedre", 4, 0, 16, 28, 0, 0, 0, 28), ("Penta-tetraedre", 5, 0, 20, 12, 12, 0, 0, 24), ("Hexa-tetraedre", 6, 0, 24, 0, 6, 8, 0, 14),
     ("Hexa-tetraedre pyramide", 6, 1, 30, 24, 0, 8, 0, 32), ("Cubo-hexa-tetraedre", 8, 0, 32, 48, 6, 0, 0, 54), ("Amphiedre", 8, 1, 38, 24, 24, 0, 0, 48),
     ("Pentacontaedre", 6, 2, 36, 36, 12, 2, 0, 50), ("Octocontaedre", 6, 3, 42, 80, 0, 0, 0, 80), ("Octo-tetraedre", 8, 0, 32, 0, 6, 12, 0, 18),
     ("Eptacontaedre", 8, 2, 44, 64, 2, 4, 0, 70), ("Trioctaedre pyramide", 8, 3, 50, 48, 24, 0, 0, 72), ("Tetra-octaedre", 0, 4, 24, 8, 0, 0, 6, 14),
     ("Penta-octaedre", 0, 5, 30, 56, 0, 0, 0, 56), ("Epta-octaedre", 0, 7, 42, 80, 0, 0, 0, 80)]
chk("23 forms", len(T), 23)
for n_, t, o, v, tri, q, h, oc, f in T:
    chk("vertices = 4 tetrahedra + 6 octahedra: " + n_, v, 4 * t + 6 * o)
    chk("faces = sum of the face kinds: " + n_, f, tri + q + h + oc)
vs = sorted({r[3] for r in T})
chk("18 different numbers of molecules", len(vs), 18)
chk("the 18 numbers", vs, [4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 26, 30, 32, 36, 38, 42, 44, 50])
chk("smallest and largest", (vs[0], vs[-1]), (4, 50))
truth("every number of molecules is even", all(v % 2 == 0 for v in vs))
absent = [k for k in range(4, 51, 2) if k not in vs]
chk("even numbers from 4 to 50 that no form has", absent, [22, 28, 34, 40, 46, 48])
chk("forms of tetrahedra only", sum(1 for r in T if r[1] > 0 and r[2] == 0), 7)
chk("forms of octahedra only", sum(1 for r in T if r[1] == 0 and r[2] > 0), 6)
chk("forms of both", sum(1 for r in T if r[1] > 0 and r[2] > 0), 10)
chk("the five primitive forms", [r[3] for r in T[:5]], [4, 6, 8, 12, 14])
chk("number of forms with a repeated count (20, 24, 30, 32, 42 twice)", 23 - len(vs), 5)
for k in (20, 24, 30, 32, 42):
    chk("two forms with %d molecules" % k, sum(1 for r in T if r[3] == k), 2)

# ---- section 2 (§2): the molecules of the gas particles (pp. 47 to 48; 82 to 85) ----------------------------------------------------------
O = Nn = H = F(4)
Cl = F(8)
counts = {"nitrous gas": O / 2 + Nn / 2, "nitrous oxide": Nn + O / 2, "steam": H + O / 2, "ammonia": Nn / 2 + 3 * H / 2,
          "hydrochloric gas": H / 2 + Cl / 2}
chk("nitrous gas 4", counts["nitrous gas"], 4)
chk("nitrous oxide 6", counts["nitrous oxide"], 6)
chk("steam 6", counts["steam"], 6)
chk("ammonia 8", counts["ammonia"], 8)
chk("hydrochloric gas 6", counts["hydrochloric gas"], 6)
for k, v in counts.items():
    truth("the count of %s is one of the 18 numbers of the table" % k, v in vs)
# euchlorine as the evidence file reads pp. 83 to 85: 4 volumes = 4 particles of 8 molecules (2 of oxygen, 6 of chlorine)
chk("euchlorine: 4 particles of 2 + 6 molecules", 4 * (2 + 6), 32)
chk("euchlorine: oxygen molecules 8 = 2 particles of 4", (4 * 2, F(4 * 2) / O), (8, 2))
chk("euchlorine: chlorine molecules 24 = 3 particles of 8", (4 * 6, F(4 * 6) / Cl), (24, 3))
truth("32 molecules is a number of the table; so is 8 for one particle", 32 in vs and 8 in vs)
chk("a particle of oxygen has 4 molecules and one of chlorine 8: ratio of molecules", Cl / O, 2)
truth("the least number of molecules of a particle is 4 (the tetrahedron)", min(vs) == 4)

# ---- section 3 (§3): the potash numbers (p. 77) --------------------------------------------------------------------------------------------
ox = "19.945"
prec_all("potash 100 + 19,945 (printed 119,945)", "119.945", lambda a, b: a + b, [(100, 0), ox], "HD")
prec_all("oxygen of the retained water, 4/3 of 19,945 (printed 26,593)", "26.593", lambda a: a * F(4, 3), [ox], "HD")
# a quarter of the potash against the weight 30,139: all printed inputs at the half-unit (19,945 and 30,139)
c, lo, hi = bound(lambda o, w: (w / ((100 + o) / 4) - 1) * 100, [ox, "30.139"])
chk("30,139 against a quarter of 119,945 (per cent)", float(c), 0.5094, 0.0001)
chk("bound of that per cent (lower, upper)", (float(lo), float(hi)), (0.50731, 0.51149), 0.00002)
truth("zero lies outside that bound", not (lo <= 0 <= hi))
# the water of 30,139 and its oxygen 26,593: the ratio is 15 : 17 to the last printed digit (inference of this book)
prec_all("26,593 x 17/15 (printed 30,139)", "30.139", lambda a: a * F(17, 15), ["26.593"], "HD")
chk("the oxygen share of water on oxygen 15 and hydrogen 1: 15 / 17", float(F(15, 17)), 0.88235, 0.00001)

if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("ep106: %d checks" % N[0])
print("PASS")
