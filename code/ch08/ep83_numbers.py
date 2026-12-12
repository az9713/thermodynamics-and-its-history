"""code/ch08/ep83_numbers.py  --  episode 8.3, Rumford 1798, Phil. Trans. 88, pp. 98 to 100 (the argument by elimination).
Standalone: inline data, Fractions and SymPy only, no scratch files, no import from other scripts of the folder.
Every number of ch08/ep83.md that is not a printed number of a source comes from this file;
the section is named in the comment of the text, e.g. <!-- code: code/ch08/ep83_numbers.py §2 -->.
Precision rule of the chapter: a bound comes from the half unit of the coarsest printed raw datum behind a number,
not from the digits of the derived number. corners() gives the worst case over the half-unit box of the printed inputs.
A range over a premise (the turns a minute, the loss of heat) is a SENSITIVITY and is never called a bound.
Sections: §1 dates; §2 the heat delivered by the runs and its data bounds; §3 Layer 2 (a conserved content bounded below by one run);
§4 the four alternatives the run does not exclude (dust, surroundings, piston and collars, the water); §5 the rate of rise of Experiment 3.
Run:  python -X utf8 -I code/ch08/ep83_numbers.py      (prints the notes, the number of checks, then PASS)
"""
import itertools
from datetime import date
from fractions import Fraction as F
import sympy as sp

N = 0
FAILS = []
NOTES = []

GR_AV_LB = 7000      # [assumption] grains in the pound avoirdupois (modern; not printed in the paper)


def chk(label, got, want, tol=0):
    global N
    N += 1
    if isinstance(got, tuple):
        if tuple(got) != tuple(want):
            FAILS.append(f"{label}: got {got!r}, want {want!r}")
        return
    if not abs(F(got) - F(want)) <= F(tol):
        FAILS.append(f"{label}: got {float(F(got))!r}, want {float(F(want))!r}, tol {tol}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def corners(fn, centers, halves):
    vals = [fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]) for s in itertools.product([-1, 1], repeat=len(centers))]
    return min(vals), max(vals)


def note(s):
    NOTES.append(s)


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    import calendar
    months = 0
    while True:
        m = d1.month - 1 + months + 1
        yy, mm = d1.year + y + m // 12, m % 12 + 1
        t = date(yy, mm, min(d1.day, calendar.monthrange(yy, mm)[1]))
        if t <= d2:
            months += 1
        else:
            break
    m = d1.month - 1 + months
    yy, mm = d1.year + y + m // 12, m % 12 + 1
    base = date(yy, mm, min(d1.day, calendar.monthrange(yy, mm)[1]))
    return y, months, (d2 - base).days


# printed data (Phil. Trans. 88; pages as in the text of the episode)
M_CYL = F("113.13")      # lb, p. 84
C_CHIPS = F("0.1100")    # p. 82 footnote
M_WATER = F("18.77")     # lb, p. 91
W_IRON = F("1.21")       # lb of water in capacity for heat, p. 93
COUNT3 = F("26.58")      # lb of ice-cold water through 180 degrees, p. 93
DUST1, DUST3 = 837, 4145  # grains Troy, pp. 87 and 96


# ---------------------------------------------------------------------------------------------- §1
def s1():
    chk("25 Jan 1798 is a Thursday", (date(1798, 1, 25).strftime("%A"),), ("Thursday",))
    chk("4 May 1797 to 25 Jan 1798 = 266 days", (date(1798, 1, 25) - date(1797, 5, 4)).days, 266)
    chk("25 Jan 1798 to 2 May 1799 = 462 days", (date(1799, 5, 2) - date(1798, 1, 25)).days, 462)
    chk("2 May 1799 is a Thursday", (date(1799, 5, 2).strftime("%A"),), ("Thursday",))
    truth("Rumford on 25 Jan 1798 = 44 y 9 m 30 d (usual birth date 26 Mar 1753)", ymd(date(1753, 3, 26), date(1798, 1, 25)) == (44, 9, 30))
    truth("Rumford on 2 May 1799 = 46 y 1 m 6 d", ymd(date(1753, 3, 26), date(1799, 5, 2)) == (46, 1, 6))


# ---------------------------------------------------------------------------------------------- §2
def s2():
    # Experiment 3: the printed count
    q3 = COUNT3 * 180
    chk("Q3 = 26.58 x 180 = 4784.4 lb-degrees", q3, F("4784.4"))
    chk("Q3 per minute over 150 minutes = 31.896", q3 / 150, F("31.896"))
    chk("half unit of the printed 26.58 is 0.005 lb = 0.9 lb-degree", F("0.005") * 180, F("0.9"))
    # Experiment 1: the cylinder alone, 60 to 130 degrees in 30 minutes
    q1 = M_CYL * C_CHIPS * 70
    chk("Q1 = 113.13 x 0.1100 x 70 = 871.101", q1, F("871.101"))
    chk("Q1 per minute over 30 minutes = 29.0367", q1 / 30, F("29.0367"), F("5e-5"))
    chk("rate of Exp. 3 against Exp. 1 = 1.0985", (q3 / 150) / (q1 / 30), F("1.0985"), F("5e-4"))
    chk("heat of Exp. 3 against heat of Exp. 1 = 5.492", q3 / q1, F("5.4925"), F("5e-4"))
    chk("150 minutes against 30 minutes = 5", F(150, 30), 5)
    # the rows of p. 93 from the raw data (each at its half unit): water 18.77, cylinder 113.13 at 0.1100, iron 1.21, 60 to 210
    def rows(mw, mc, c, wi, t0, t1):
        return (mw + mc * c + wi) * (t1 - t0)
    centre = rows(M_WATER, M_CYL, C_CHIPS, W_IRON, 60, 210)
    lo, hi = corners(rows, [M_WATER, M_CYL, C_CHIPS, W_IRON, F(60), F(210)],
                     [F("0.005"), F("0.005"), F("0.00005"), F("0.005"), F(1, 2), F(1, 2)])
    chk("rows from the raw data, centre value 4863.6 lb-degrees", centre, F("4863.645"), F("0.001"))
    half = (hi - lo) / 2
    chk("data half-width of that value from the half units of its six raw data = 34.9 lb-degrees", half, F("34.9"), F("0.1"))
    chk("... which is 0.72 per cent", half / centre, F("0.0072"), F("5e-5"))
    chk("the temperature rise (60 and 210, each to the degree) alone gives 1/150 = 0.67 per cent", F(1, 150), F("0.00667"), F("5e-5"))
    gap = centre - q3
    chk("the printed count is 79.2 lb-degrees below the value from the raw data", gap, F("79.245"), F("0.001"))
    truth("the gap is outside the data half-width (2.3 times)", gap > half)
    chk("gap / half-width = 2.3", gap / half, F("2.27"), F("0.01"))
    chk("the lower value 4784.4 is the printed one: 4784.4 + 79.2 = 4863.6", q3 + gap, centre)
    chk("with the row 15.625: 27.005 x 180 = 4860.9", F("27.005") * 180, F("4860.9"))
    # Experiment 1: bound on Q1 from the half units of 113.13, 0.1100 and the rise 60 to 130
    lo1, hi1 = corners(lambda m, c, a, b: m * c * (b - a), [M_CYL, C_CHIPS, F(60), F(130)], [F("0.005"), F("0.00005"), F(1, 2), F(1, 2)])
    half1 = (hi1 - lo1) / 2
    chk("data half-width of Q1 = 12.9 lb-degrees", half1, F("12.88"), F("0.01"))
    chk("... 1.48 per cent of Q1", half1 / q1, F("0.0148"), F("5e-5"))
    note(f"Q3 printed {float(q3)}; rows-from-raw-data {float(centre):.2f} +- {float(half):.2f}; Q1 {float(q1)} +- {float(half1):.2f}")
    # 6 1/2 lb ice and 5 lb: the paper's own words for Exp. 1 (p. 96: "5lb. avoirdupois of ice-cold water 180 degrees")
    chk("Q1/180 = 4.839 lb of ice-cold water, against the printed 5 lb (p. 96)", q1 / 180, F("4.83945"), F("5e-5"))
    chk("the printed 5 lb x 180 = 900 lb-degrees; against Q1 the ratio is 1.033", F(5) * 180 / q1, F("1.0332"), F("5e-4"))


# ---------------------------------------------------------------------------------------------- §3
def s3():
    # Layer 2. A closed system holds a conserved content F0 >= 0; a body gives out Qd in a run; Qd <= F0.
    F0 = sp.Symbol("F0", real=True)
    Qd = sp.Rational(47844, 10)
    sol = sp.solve_univariate_inequality(F0 >= Qd, F0, relational=False)
    truth("sympy: {F0 : F0 >= 4784.4} = [4784.4, oo)", sol == sp.Interval(Qd, sp.oo))
    truth("sympy: the set has no upper bound (supremum = oo)", sol.sup == sp.oo)
    truth("sympy: its smallest element is 4784.4", sol.inf == Qd)
    for k in (1, 6, 12):
        truth(f"the observation Qd = 4784.4 is consistent with F0 = 10^{k} x 4784.4", Qd <= Qd * 10 ** k)
    # k runs from one body with no renewal: F0 >= k Q (the paper prints no count of repeats)
    k, q = sp.symbols("k Q", positive=True)
    truth("sympy: after k runs with no renewal the bound is k Q, and it is linear in k", sp.simplify(sp.diff(k * q, k) - q) == 0)
    chk("two runs of 4784.4 would give F0 >= 9568.8", 2 * F("4784.4"), F("9568.8"))
    chk("three runs of Exp. 1 (871.101) would give F0 >= 2613.303 for the cylinder alone", 3 * F("871.101"), F("2613.303"))
    # the same in time: a content F0 that leaves at the observed constant rate r lasts F0/r minutes
    r = F("4784.4") / 150
    chk("rate r = 31.896 lb-degrees a minute", r, F("31.896"))
    F0s, T = sp.symbols("F0 T", positive=True)
    truth("sympy: F0 >= r T  is the same inequality as T <= F0/r", sp.simplify(sp.solve(sp.Eq(F0s, sp.Rational(31896, 1000) * T), T)[0] - F0s / sp.Rational(31896, 1000)) == 0)
    chk("a run of 150 minutes needs F0 >= 31.896 x 150 = 4784.4", r * 150, F("4784.4"))
    # the premise: no heat enters. If the body also takes in heat Qin during the run, the bound is F0 >= Qd - Qin
    Qin, f0 = sp.symbols("Qin f0", nonnegative=True)
    truth("sympy: with an input Qin during the run the condition f0 + Qin >= Qd is f0 >= Qd - Qin: the bound falls by Qin",
          sp.simplify(sp.solve(sp.Eq(f0 + Qin, Qd), f0)[0] - (Qd - Qin)) == 0)
    chk("an input of the whole Qd would leave the bound at 0", Qd - Qd, 0)


# ---------------------------------------------------------------------------------------------- §4
def s4():
    q1, q3 = M_CYL * C_CHIPS * 70, COUNT3 * 180
    # (1) the dust
    d1 = F(DUST1, GR_AV_LB)
    d3 = F(DUST3, GR_AV_LB)
    chk("837 grains = 0.1196 lb", d1, F("0.119571"), F("5e-7"))
    chk("4145 grains = 0.5921 lb", d3, F("0.592143"), F("5e-7"))
    chk("heat per lb of dust, Exp. 1 = 7285.19 lb-degrees", q1 / d1, F("7285.19"), F("0.005"))
    chk("heat per lb of dust, Exp. 3 = 8079.81 lb-degrees", q3 / d3, F("8079.81"), F("0.005"))
    chk("Exp. 1 in degrees of the metal itself (divide by 0.1100) = 66229", q1 / d1 / C_CHIPS, F("66229.0"), F("0.1"))
    chk("Exp. 3 in degrees of the metal itself = 73452", q3 / d3 / C_CHIPS, F("73452"), F("1"))
    ratio = (q3 / d3) / (q1 / d1)
    chk("Exp. 3 against Exp. 1, heat per unit of dust = 1.109", ratio, F("1.1091"), F("5e-4"))
    lo, hi = corners(lambda c3, g3, m, c, a, b, g1: (c3 * 180 / g3) / (m * c * (b - a) / g1),
                     [COUNT3, F(DUST3), M_CYL, C_CHIPS, F(60), F(130), F(DUST1)],
                     [F("0.005"), F(1, 2), F("0.005"), F("0.00005"), F(1, 2), F(1, 2), F(1, 2)])
    chk("data range of that ratio, lower corner 1.0919", lo, F("1.0919"), F("5e-5"))
    chk("data range of that ratio, upper corner 1.1267", hi, F("1.1267"), F("5e-5"))
    truth("the ratio 1.109 is inside its own range and 1 is outside it: the heat per unit of dust differs between the runs", lo > 1)
    note(f"ratio 1.109 data range {float(lo):.4f} to {float(hi):.4f}")
    # sensitivity (not a bound): if the whole difference of the two ratios were heat lost in Exp. 1 (p. 96: "less of it was lost" in Exp. 3)
    q1_true = q1 * ratio
    chk("sensitivity: Q1 would be 966.1 lb-degrees if the ratio were 1", q1_true, F("966.1"), F("0.1"))
    chk("... a loss of 95.0 lb-degrees in Exp. 1", q1_true - q1, F("95.0"), F("0.1"))
    chk("... 9.8 per cent of 966.1", (q1_true - q1) / q1_true, F("0.0983"), F("5e-4"))
    chk("row 2 of p. 93: 113.13 x 0.1100 x 150/180 = 10.37 lb (the cylinder is given the 150 degrees of the water)", M_CYL * C_CHIPS * 150 / 180, F("10.37"), F("0.005"))
    chk("row 3 of p. 93: 1.21 x 150/180 = 1.008, printed 1.01", W_IRON * 150 / 180, F("1.008"), F("5e-4"))
    chk("dust per half hour: Exp. 3 (4145/5 = 829) against Exp. 1 (837)", F(4145, 5), 829)
    chk("heat per half hour: Exp. 3 = 4784.4/5 = 956.88 against Exp. 1 = 871.101", q3 / 5, F("956.88"))
    chk("ratio of heat per half hour 1.0985 against ratio of dust per half hour 0.9904", (q3 / 5) / q1 / (F(829) / 837), F("1.1091"), F("5e-4"))
    chk("dust per half hour, Exp. 3 over Exp. 1 = 0.9904", F(829, 837), F("0.9904"), F("5e-5"))
    # (3) the piston and the collars: heat per turn, with the turns a minute only 'about 32' (p. 85): a sensitivity
    turns = 32 * 150
    chk("32 turns a minute x 150 minutes = 4800", turns, 4800)
    chk("heat per turn = 4784.4 / 4800 = 0.99675 lb-degrees", q3 / turns, F("0.99675"), F("5e-6"))
    chk("sensitivity: 31 turns a minute gives 1.0289", q3 / (31 * 150), F("1.02890"), F("5e-5"))
    chk("sensitivity: 33 turns a minute gives 0.9665 (4784.4/4950 = 0.96655)", q3 / (33 * 150), F("0.96655"), F("5e-5"))
    # (4) the water
    qw = M_WATER * 150
    chk("heat taken by the water 18.77 x 150 = 2815.5 lb-degrees", qw, F("2815.5"))
    chk("share of the printed count = 0.5885", qw / q3, F("0.5885"), F("5e-5"))
    chk("data half-width of 2815.5 from 18.77 (0.005 lb) and 60, 210 (0.5 degree each) = 19.5",F("0.005") * 150 + M_WATER * 1, F("19.52"), F("0.01"))
    chk("the rest of the count, 4784.4 - 2815.5 = 1968.9", q3 - qw, F("1968.9"))
    chk("... as a share of the printed count = 0.4115", (q3 - qw) / q3, F("0.4115"), F("5e-5"))
    chk("the cylinder at 0.1100 over 150 degrees = 113.13 x 0.1100 x 150 = 1866.6", M_CYL * C_CHIPS * 150, F("1866.645"), F("0.001"))
    chk("the iron part 1.21 x 150 = 181.5", W_IRON * 150, F("181.5"))
    chk("water + cylinder + iron = 4863.6 (the sum of the three, from the raw data)", qw + M_CYL * C_CHIPS * 150 + W_IRON * 150, F("4863.645"), F("0.001"))


# ---------------------------------------------------------------------------------------------- §5
def s5():
    pts = [(0, 60), (60, 107), (90, 142), (120, 178), (140, 200), (150, 210)]
    rates = [F(b[1] - a[1], b[0] - a[0]) for a, b in zip(pts, pts[1:])]
    chk("rate 0 to 60 min = 47/60 = 0.7833 degree a minute", rates[0], F(47, 60))
    chk("rate 60 to 90 min = 1.1667", rates[1], F(35, 30))
    chk("rate 90 to 120 min = 1.2", rates[2], F(6, 5))
    chk("rate 120 to 140 min = 1.1", rates[3], F(11, 10))
    chk("rate 140 to 150 min = 1.0", rates[4], 1)
    # bound on each rate: each reading to one degree: +-1 degree over the interval (times are printed to the minute or the half hour; not bounded here)
    b2 = F(1, 30)       # 90 to 120 minutes: +-1 degree in 30 minutes
    b5 = F(1, 10)       # 140 to 150 minutes: +-1 degree in 10 minutes
    chk("half-width of the rate 90 to 120 min = 1/30 degree a minute", b2, F(1, 30))
    chk("half-width of the rate 140 to 150 min = 1/10 degree a minute", b5, F(1, 10))
    fall = rates[2] - rates[4]
    chk("the rate of rise falls by 0.2 degree a minute from the interval 90-120 to the interval 140-150", fall, F(1, 5))
    truth("the fall 0.2 is outside the sum of the two half-widths (0.1333)", fall > b2 + b5)
    chk("sum of the two half-widths = 0.1333", b2 + b5, F(2, 15))
    # what that fall would mean: if the heat taken by the water and the metal per degree is 32.4243 lb (water 18.77 + cylinder 12.4443 + iron 1.21)
    per_deg = M_WATER + M_CYL * C_CHIPS + W_IRON
    chk("heat to raise the whole by one degree = 18.77 + 12.4443 + 1.21 = 32.4243 lb-degrees", per_deg, F("32.4243"), F("5e-5"))
    chk("at 1.2 degree a minute: 38.91 lb-degrees a minute", per_deg * rates[2], F("38.9092"), F("5e-4"))
    chk("at 1.0 degree a minute: 32.42 lb-degrees a minute", per_deg * rates[4], F("32.4243"), F("5e-5"))
    chk("the mean over 150 minutes by this count = 4863.6/150 = 32.42", per_deg * 150 / 150, F("32.4243"), F("5e-5"))


if __name__ == "__main__":
    for f in (s1, s2, s3, s4, s5):
        f()
    for n in NOTES:
        print(n)
    if FAILS:
        for m in FAILS:
            print("FAIL", m)
        raise SystemExit(f"FAIL ({len(FAILS)} of {N} checks)")
    print(f"{N} checks")
    print("PASS")
