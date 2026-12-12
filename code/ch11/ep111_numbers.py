"""Chapter 11, episode 11.1 (Gay-Lussac, "Premier essai", read Mon. 15 Sept. 1806, printed 1807, Arcueil tome 1, pp. 180 to 203):
every number printed in ch11/ep111.md.
Run from ROOT:   python -X utf8 -I code/ch11/ep111_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math. The bound of a computed difference comes from the half-unit of EVERY printed input
(all corners of the box of the inputs). A range over a premise is a SENSITIVITY, never a bound. No modern value is used.
Sections: A dates, weekdays, ages, intervals; B the readings and the four real differences; C fall against density, the author's 0.80;
D the gases against air, the sums; E the thermometer, 5.0 against 0.61; F the paper's own statement of scatter against the differences."""
import calendar
import itertools
from datetime import date
from fractions import Fraction as F

FAILS = []
N = 0
OUT = []


def say(*a):
    OUT.append(" ".join(str(x) for x in a))


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def chk(label, got, want, tol=0):
    truth(label, abs(F(got) - F(want)) <= F(tol))


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    nd = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) * F(1, 10 ** nd)


def box(fn, ins):
    """value at the printed inputs and min, max over all corners of the half-unit box (strings have half-units)"""
    v = [D(x) for x in ins]
    h = [hw(x) for x in ins]
    c = fn(*v)
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(v)):
        r = fn(*[a + g * b for a, b, g in zip(v, h, s)])
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def f(x, nd=4):
    return ("%." + str(nd) + "f") % float(x)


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


# ---------------------------------------------------------------- A dates
def secA():
    read = date(1806, 9, 15)
    chk_wd = {(1806, 9, 15): "Monday", (1807, 7, 9): "Thursday", (1807, 8, 17): "Monday", (1816, 10, 29): "Tuesday",
              (1816, 11, 25): "Monday", (1816, 12, 23): "Monday", (1812, 1, 20): "Monday"}
    for (y, m, d), w in chk_wd.items():
        truth("weekday %d-%02d-%02d" % (y, m, d), wd(y, m, d) == w)
        say("A weekday", date(y, m, d).isoformat(), w)
    iv = [("preface of tome 1 signed 9 July 1807", date(1807, 7, 9), 297),
          ("Poisson reads, Mon 17 Aug 1807", date(1807, 8, 17), 336),
          ("Plana's letter, Tue 29 Oct 1816", date(1816, 10, 29), 3697)]
    for k, d2, want in iv:
        n = (d2 - read).days
        chk("interval to " + k, n, want)
        say("A days from 15 Sept 1806 to", k, "=", n)
    say("A 15 Sept 1806 to 29 Oct 1816 =", ymd(read, date(1816, 10, 29)), "(years, months, days)")
    truth("ten years and 1 m 14 d", ymd(read, date(1816, 10, 29)) == (10, 1, 14))
    ages = [("Laplace, born 23 Mar 1749", date(1749, 3, 23), (57, 5, 23)),
            ("Laplace, born 28 Mar 1749", date(1749, 3, 28), (57, 5, 18)),
            ("Gay-Lussac, born 6 Sept 1778", date(1778, 9, 6), (28, 0, 9)),
            ("Gay-Lussac, born 6 Dec 1778", date(1778, 12, 6), (27, 9, 9))]
    for k, b, want in ages:
        a = ymd(b, read)
        truth("age " + k, a == want)
        say("A age on 15 Sept 1806,", k, "=", a)
    truth("Laplace (23 Mar 1749) is 29 y 5 m 14 d older than Gay-Lussac (6 Sept 1778)",
          ymd(date(1749, 3, 23), date(1778, 9, 6)) == (29, 5, 14))
    say("A Laplace (23 Mar 1749) was", ymd(date(1749, 3, 23), date(1778, 9, 6)), "older than Gay-Lussac (6 Sept 1778)")
    chk("1858 - 1806 = 52 (Biot's note, printed 1858)", 1858 - 1806, 52)
    chk("1807 print: 9 July 1807 is 297 days; 297 / 7 = 42.43 weeks", F(297, 7), F(4243, 100), F(1, 100))


# ---------------------------------------------------------------- B readings
GL = {"air": [("0.76", "0.61", "0.58"), ("0.38", "0.34", "0.34"), ("0.19", "0.20", "0.20")],
      "hydrogen": [("0.76", "0.92", "0.77"), ("0.38", "0.54", "0.54")],
      "carbonic acid": [("0.76", "0.56", "0.50"), ("0.38", "0.30", "0.31")],
      "oxygen": [("0.76", "0.58", "0.56"), ("0.38", "0.31", "0.32")]}


def secB():
    real = []
    for g, rows in GL.items():
        for b, dn, up in rows:
            diff, lo, hi = box(lambda a, c: a - c, [dn, up])
            # the data bound of a difference of two prints each at +-0.005 is +-0.01
            truth("bound 0.01 for " + g + " " + b, hi - diff == F(1, 100) and diff - lo == F(1, 100))
            inside = lo <= 0 <= hi
            if not inside:
                real.append((g, b))
            say("B", g, "b =", b, "fall", dn, "rise", up, "fall - rise =", f(diff, 2), "range", f(lo, 2), "to", f(hi, 2),
                "zero inside" if inside else "REAL difference")
    truth("four real differences, all at b = 0.76", sorted(real) == sorted([(g, "0.76") for g in GL]))
    say("B real differences:", real)
    chk("air 0.03", D("0.61") - D("0.58"), F(3, 100))
    chk("hydrogen 0.15", D("0.92") - D("0.77"), F(15, 100))
    chk("carbonic acid 0.06", D("0.56") - D("0.50"), F(6, 100))
    chk("oxygen 0.02", D("0.58") - D("0.56"), F(2, 100))
    # the larger of the two prints as a fraction (the relative size of each real difference)
    for g, a, b in [("air", "0.61", "0.58"), ("hydrogen", "0.92", "0.77"), ("carbonic acid", "0.56", "0.50"), ("oxygen", "0.58", "0.56")]:
        say("B", g, "(fall - rise) / fall =", f((D(a) - D(b)) / D(a), 4))
    chk("hydrogen (0.92 - 0.77) / 0.92 = 0.1630", (D("0.92") - D("0.77")) / D("0.92"), F(1630, 10000), F(1, 10000))
    chk("air (0.61 - 0.58) / 0.61 = 0.0492", (D("0.61") - D("0.58")) / D("0.61"), F(492, 10000), F(1, 10000))
    chk("carbonic acid (0.56 - 0.50) / 0.56 = 0.1071", (D("0.56") - D("0.50")) / D("0.56"), F(1071, 10000), F(1, 10000))
    chk("oxygen (0.58 - 0.56) / 0.58 = 0.0345", (D("0.58") - D("0.56")) / D("0.58"), F(345, 10000), F(1, 10000))
    # equal at the lower densities: air 0.38, 0.19, hydrogen 0.38
    for g, b in [("air", "0.38"), ("air", "0.19"), ("hydrogen", "0.38")]:
        r = [x for x in GL[g] if x[0] == b][0]
        chk("equal " + g + " " + b, D(r[1]) - D(r[2]), 0)
    # carbonic acid and oxygen at 0.38 differ by 0.01 (inside the bound 0.01: not a real difference)
    chk("carbonic acid 0.38: 0.30 - 0.31 = -0.01", D("0.30") - D("0.31"), F(-1, 100))
    chk("oxygen 0.38: 0.31 - 0.32 = -0.01", D("0.31") - D("0.32"), F(-1, 100))
    # volumes
    chk("two flasks of 12 litres hold 24 litres", 2 * 12, 24)
    # the halving: 1, 1/2, 1/4, 1/8 of the density 0.76 m of mercury
    chk("0.76 / 2 = 0.38", D("0.76") / 2, D("0.38"))
    chk("0.76 / 4 = 0.19", D("0.76") / 4, D("0.19"))
    say("B the author stops at one eighth: 0.76 / 8 =", f(D("0.76") / 8, 3), "(not tabulated)")
    # the room: 19 to 21 degrees and 0.755 to 0.765 m
    chk("room range 21 - 19 = 2 degrees", 21 - 19, 2)
    chk("barometer range 0.765 - 0.755 = 0.010 m", D("0.765") - D("0.755"), D("0.010"))
    chk("barometer mid 0.760 equals the first density", (D("0.755") + D("0.765")) / 2, D("0.76"))


# ---------------------------------------------------------------- C fall against density
def secC():
    f1, f2, f3 = D("0.61"), D("0.34"), D("0.20")
    r1, r2, r3 = D("0.58"), D("0.34"), D("0.20")
    b1, b2, b3 = D("0.76"), D("0.38"), D("0.19")
    chk("density ratio 0.76 / 0.38 = 2", b1 / b2, 2)
    chk("density ratio 0.76 / 0.19 = 4", b1 / b3, 4)
    for lab, x, base, k in [("fall at 0.38 against 0.61", f2, f1, 2), ("fall at 0.19 against 0.61", f3, f1, 4)]:
        say("C", lab, ": ", f(x / base, 4), "; proportional to the density would give", f(F(1, k), 4))
    chk("0.34 / 0.61 = 0.5574", f2 / f1, F(5574, 10000), F(1, 10000))
    chk("0.20 / 0.61 = 0.3279", f3 / f1, F(3279, 10000), F(1, 10000))
    chk("rise 0.34 / 0.58 = 0.5862", r2 / r1, F(5862, 10000), F(1, 10000))
    chk("rise 0.20 / 0.58 = 0.3448", r3 / r1, F(3448, 10000), F(1, 10000))
    chk("half of 0.61 = 0.305", f1 / 2, D("0.305"))
    chk("quarter of 0.61 = 0.1525", f1 / 4, D("0.1525"))
    chk("0.34 - 0.305 = 0.035", f2 - f1 / 2, D("0.035"))
    chk("0.20 - 0.1525 = 0.0475", f3 - f1 / 4, D("0.0475"))
    chk("0.34 / 0.305 = 1.1148", f2 / (f1 / 2), F(11148, 10000), F(1, 10000))
    chk("0.20 / 0.1525 = 1.3115", f3 / (f1 / 4), F(13115, 10000), F(1, 10000))
    # the author's 0.80 = 4 x 0.20 (p. 190); an author's hypothetical correction, with a definition 4
    c, lo, hi = box(lambda a: 4 * a, ["0.20"])
    truth("0.80 is inside the bound of 4 x 0.20", lo <= D("0.80") <= hi)
    chk("4 x 0.20 = 0.80", c, D("0.80"))
    say("C 4 x 0.20 =", f(c, 2), "with the data bound", f(lo, 2), "to", f(hi, 2), "(the factor 4 has half-width 0)")
    chk("0.80 / 0.61 = 1.3115", D("0.80") / f1, F(13115, 10000), F(1, 10000))
    chk("0.80 - 0.61 = 0.19", D("0.80") - f1, D("0.19"))
    chk("half of 0.80 = 0.40 against the print 0.34; 0.34 / 0.40 = 0.85", f2 / (D("0.80") / 2), F(85, 100))
    say("C 0.80 / 2 =", f(D("0.80") / 2, 2), "; 0.34 / 0.40 =", f(f2 / (D("0.80") / 2), 2))
    chk("0.61 / 0.80 = 0.7625", f1 / D("0.80"), F(7625, 10000))
    # the author's reading: 0.34 and 0.20 deviate from 1/2 and 1/4 of 0.61 by a rule he does not state in a number
    chk("the print's 'au moins 0,80' lies above the print 0,61 by 31.15 per cent of 0.61", (D("0.80") - f1) / f1, F(3115, 10000), F(1, 10000))


# ---------------------------------------------------------------- D gases against air; sums
def secD():
    a1, a2 = D("0.61"), D("0.58")
    chk("hydrogen / air, fall, 0.76: 1.508", D("0.92") / a1, F(1508, 1000), F(1, 1000))
    chk("hydrogen / air, rise, 0.76: 1.328", D("0.77") / a2, F(1328, 1000), F(1, 1000))
    chk("carbonic acid / air, fall: 0.918", D("0.56") / a1, F(918, 1000), F(1, 1000))
    chk("carbonic acid / air, rise: 0.862", D("0.50") / a2, F(862, 1000), F(1, 1000))
    chk("oxygen / air, fall: 0.951", D("0.58") / a1, F(951, 1000), F(1, 1000))
    chk("oxygen / air, rise: 0.966", D("0.56") / a2, F(966, 1000), F(1, 1000))
    for g, a, b in [("air", "0.61", "0.58"), ("hydrogen", "0.92", "0.77"), ("carbonic acid", "0.56", "0.50"), ("oxygen", "0.58", "0.56")]:
        say("D", g, "fall + rise at 0.76 =", f(D(a) + D(b), 2))
    chk("air sum 1.19", a1 + a2, D("1.19"))
    chk("hydrogen sum 1.69", D("0.92") + D("0.77"), D("1.69"))
    chk("hydrogen 0.38 / air 0.38 fall: 0.54 / 0.34 = 1.588", D("0.54") / D("0.34"), F(1588, 1000), F(1, 1000))
    chk("hydrogen 0.38 / hydrogen 0.76 fall: 0.54 / 0.92 = 0.587", D("0.54") / D("0.92"), F(587, 1000), F(1, 1000))
    chk("hydrogen 0.38 / hydrogen 0.76 rise: 0.54 / 0.77 = 0.701", D("0.54") / D("0.77"), F(701, 1000), F(1, 1000))
    chk("carbonic acid 0.30 / 0.56 = 0.536", D("0.30") / D("0.56"), F(536, 1000), F(1, 1000))
    chk("oxygen 0.31 / 0.58 = 0.534", D("0.31") / D("0.58"), F(534, 1000), F(1, 1000))
    # the hydrogen fall against the air fall at the two densities, data bounds from the half-units of the four prints
    c1, lo1, hi1 = box(lambda a, b: a / b, ["0.92", "0.61"])
    c2, lo2, hi2 = box(lambda a, b: a / b, ["0.54", "0.34"])
    say("D hydrogen / air fall at 0.76 =", f(c1, 3), "bound", f(lo1, 3), "to", f(hi1, 3), "; at 0.38 =", f(c2, 3), "bound", f(lo2, 3), "to", f(hi2, 3))
    truth("the two bounds do not overlap (a real difference)", hi1 < lo2)
    chk("hydrogen/air bound at 0.76 lower 1.488", lo1, F(1488, 1000), F(1, 1000))
    chk("hydrogen/air bound at 0.76 upper 1.529", hi1, F(1529, 1000), F(1, 1000))
    chk("hydrogen/air bound at 0.38 lower 1.551", lo2, F(1551, 1000), F(1, 1000))
    chk("hydrogen/air bound at 0.38 upper 1.627", hi2, F(1627, 1000), F(1, 1000))
    chk("the paper runs from p. 180 to p. 203: 24 pages", 203 - 180 + 1, 24)
    # the order of the four gases at b = 0.76, fall column: hydrogen > air > oxygen > carbonic acid
    order = sorted(GL, key=lambda g: -D(GL[g][0][1]))
    truth("fall order at 0.76: hydrogen, air, oxygen, carbonic acid", order == ["hydrogen", "air", "oxygen", "carbonic acid"])
    order_r = sorted(GL, key=lambda g: -D(GL[g][0][2]))
    truth("rise order at 0.76: hydrogen, air, oxygen, carbonic acid", order_r == ["hydrogen", "air", "oxygen", "carbonic acid"])
    say("D order at 0.76 (fall and rise):", order)
    truth("hydrogen above air above oxygen above carbonic acid in both columns", order == order_r)
    # the same order as the weights: the paper's conclusion says specific gravity falls as the change rises (no gravity is printed in the paper)
    say("D the paper prints no specific gravity of any gas on these pages; the order of weights is the author's statement, not a number")


# ---------------------------------------------------------------- E the thermometer
def secE():
    c, lo, hi = box(lambda a, b: a / b, ["5.0", "0.61"])
    chk("5.0 / 0.61 = 8.197", c, F(8197, 1000), F(1, 1000))
    say("E 5.0 / 0.61 =", f(c, 3), "data bound", f(lo, 3), "to", f(hi, 3))
    truth("8 is OUTSIDE the data bound 8.049 to 8.347 of 5.0 / 0.61; the book does not write one eighth", not (lo <= 8 <= hi) and lo <= F(82, 10) <= hi)
    c2, lo2, hi2 = box(lambda a, b: b / a, ["5.0", "0.61"])
    say("E 0.61 / 5.0 =", f(c2, 4), "against 1/8 =", f(F(1, 8), 4), "; bound", f(lo2, 4), "to", f(hi2, 4))
    truth("1/8 is OUTSIDE the data bound of 0.61 / 5.0", not (lo2 <= F(1, 8) <= hi2))
    chk("5.0 / 0.80 = 6.25", D("5.0") / D("0.80"), F(25, 4))
    say("E 5.0 / 0.80 =", f(D("5.0") / D("0.80"), 2))
    chk("5.0 - 0.61 = 4.39", D("5.0") - D("0.61"), D("4.39"))
    # a reading by this book of what the ratio would do to the table, with NO model of the vessel: 0.61 x 8.197 = 5.0 (identity)
    chk("0.61 x (5.0 / 0.61) = 5.0", D("0.61") * (D("5.0") / D("0.61")), D("5.0"))
    say("E the ratio is of one experiment, air at 0.76 only; the paper prints no air-thermometer reading for another gas or density")


# ---------------------------------------------------------------- F scatter against differences
def secF():
    scatter = D("0.05")
    for g, a, b in [("air", "0.61", "0.58")]:
        d = D(a) - D(b)
        say("F air fall - rise =", f(d, 2), "; the print's largest departure from the mean at 0.76 is", f(scatter, 2))
        truth("air difference 0.03 is smaller than the printed largest departure 0.05", d < scatter)
    chk("0.05 / 0.61 = 0.082", scatter / D("0.61"), F(82, 1000), F(1, 1000))
    chk("hydrogen difference 0.15 is 3 times 0.05", (D("0.92") - D("0.77")) / scatter, 3)
    say("F the 0.05 of the print is the largest departure of single experiments of the six from the air mean at b = 0.76; no such figure is printed for hydrogen, carbonic acid or oxygen")
    chk("the printed 'six' experiments of air, 'quatre' hydrogen, 'cinq' carbonic acid, 'une seule' oxygen: 6 + 4 + 5 + 1 = 16", 6 + 4 + 5 + 1, 16)


for s in (secA, secB, secC, secD, secE, secF):
    s()
print("\n".join(OUT))
print("checks:", N)
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("PASS")
