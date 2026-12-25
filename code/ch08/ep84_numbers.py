"""code/ch08/ep84_numbers.py  --  episode 8.4, Fordyce 1785 (Phil. Trans. 75, pp. 361 to 365) and Rumford 1799 (Phil. Trans. 89, pp. 179 to 194).
Standalone: inline data, Fractions and SymPy only, no scratch files, no import from other scripts of the folder.
Every number of ch08/ep84.md that is not a printed number of a source comes from this file;
the section is named in the comment of the text, e.g. <!-- code: code/ch08/ep84_numbers.py §3 -->.
Precision rule of the chapter: a bound comes from the half unit of the printed raw data behind a number, not from the digits of the derived number.
corners() gives the worst case over the half-unit box of the printed inputs.
A range over a premise (31 or 33 turns, the weight of the load, the ounce used) is a SENSITIVITY and is never called a bound.
Sections: §1 dates; §2 Fordyce's weighing; §3 the pendulum figures; §4 the first run of 1787; §5 the limits of 1/700000 and one millionth;
§6 the final design; §7 the latent-heat arithmetic and the gold; §8 the reconstruction per grain and per degree; §9 the balance of Fordyce against the limits of Rumford.
Run:  python -X utf8 -I code/ch08/ep84_numbers.py      (prints the notes, the number of checks, then PASS)
"""
import itertools
from datetime import date
from fractions import Fraction as F
import sympy as sp

N = 0
FAILS = []
NOTES = []

GR_AV_OZ = F(875, 2)    # [assumption] grains in the ounce avoirdupois (437.5; modern, not printed in the papers)
GR_TROY_OZ = 480        # [assumption] grains in the ounce Troy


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
    import calendar
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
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


# ---------------------------------------------------------------- §1 dates
def sec1():
    fordyce = date(1785, 4, 28)
    r98 = date(1798, 1, 25)
    r99 = date(1799, 5, 2)
    chk("28 Apr 1785 is a Thursday (weekday 3)", fordyce.weekday(), 3)
    chk("2 May 1799 is a Thursday (weekday 3)", r99.weekday(), 3)
    chk("25 Jan 1798 is a Thursday (weekday 3)", r98.weekday(), 3)
    chk("days from Fordyce's reading to Rumford's reading", (r99 - fordyce).days, 5117)
    chk("... as years, months, days", ymd(fordyce, r99), (14, 0, 4))
    chk("days from 25 Jan 1798 to 2 May 1799", (r99 - r98).days, 462)
    chk("... 5117 = 14 x 365 + 3 leap days (1788, 1792, 1796) + 4", 14 * 365 + 3 + 4, 5117)
    note("5117 days = 14 y 0 m 4 d from Fordyce to Rumford 1799; 462 days after 25 Jan 1798")


# ---------------------------------------------------------------- §2 Fordyce's weighing (Phil. Trans. 75, pp. 361 to 363)
W_FORD = 2150 + F(31, 32)          # grains: "weighed 2150 31/32 of a grain exactly" (p. 362)
DIV = F(1, 1600)                   # one division of the index (p. 361)


def sec2():
    chk("W = 2150 31/32 = 2150.96875", W_FORD, F("2150.96875"))
    chk("1/16 grain as a fraction of W: W/(1/16) = 34415.5", W_FORD * 16, F("34415.5"))
    gain = F(3, 16) + 4 * DIV
    loss = F(1, 8) + 5 * DIV
    net = gain - loss
    chk("gain on freezing: 3/16 + 4 divisions = 0.19 grain", gain, F("0.19"))
    chk("loss on warming: 1/8 + 5 divisions = 0.128125 grain", loss, F("0.128125"))
    chk("net retained gain = 0.061875 grain", net, F("0.061875"))
    chk("net = 1/16 - 1/1600 (printed as '1/16, all but one division')", net, F(1, 16) - DIV)
    chk("... in divisions: 99", net / DIV, 99)
    chk("... as a fraction of W: 1/34763 (W / 0.061875 = 34763.1)", W_FORD / net, F("34763.1"), F("0.1"))
    chk("gain 3/16 as a fraction of W: 1/11471.8", W_FORD / F(3, 16), F("11471.83"), F("0.01"))
    chk("whole gain 0.19 as a fraction of W: 1/11321", W_FORD / gain, F("11320.9"), F("0.1"))
    # one division as a fraction of the load of 4 to 5 ounces (p. 361), ounce avoirdupois [assumption]
    lo, hi = 4 * GR_AV_OZ, 5 * GR_AV_OZ
    chk("load 4 oz = 1750 grains", lo, 1750)
    chk("load 5 oz = 2187.5 grains", hi, F("2187.5"))
    chk("one division is one part in 2.8e6 of a 4 oz load", lo / DIV, 2_800_000)
    chk("one division is one part in 3.5e6 of a 5 oz load", hi / DIV, 3_500_000)
    # a division against the retained gain: the printed gain is 99 divisions, so it is about 99 half-division units wide in the rounding of 1/1600 grain
    chk("half a division 1/3200 grain is 0.51 per cent of the retained gain 0.061875 grain (99 divisions)", (DIV / 2) / net, F("0.0050505"), F("1e-6"))
    note("Fordyce W 2150.96875; 1/16 = 1/34415.5 of W; net 0.061875 = 99 divisions = 1/34763 of W")


# ---------------------------------------------------------------- §3 the pendulum figures (p. 363 to 364), Layer 2 by SymPy
def sec3():
    w = W_FORD
    chk("1/28000 of W = 0.0768 grain", w / 28000, F("0.076820"), F("5e-6"))
    chk("... against 1/16 grain: ratio 1.229", (w / 28000) / F(1, 16), F("1.2291"), F("5e-4"))
    chk("one second in 28000 is 3.0857 seconds a day", F(86400, 28000), F("3.085714"), F("1e-6"))
    chk("1/14000 = 2 x 1/28000", F(1, 14000), 2 * F(1, 28000))
    chk("1/14000 of W = 0.1536 grain", w / 14000, F("0.153640"), F("5e-6"))
    # modern check: pendulum period T = 2 pi sqrt(L/g); a fractional decrease eps in g increases T by the fraction eps/2 at first order
    g, g0, eps, L = sp.symbols("g g0 epsilon L", positive=True)
    T = 2 * sp.pi * sp.sqrt(L / g)
    dT = sp.series(T.subs(g, g0 * (1 - eps)) / T.subs(g, g0) - 1, eps, 0, 2).removeO()
    truth("SymPy: relative change of the period to first order = eps/2", sp.simplify(dT - eps / 2) == 0)
    seconds_a_day = F(86400, 2 * 28000)
    chk("modern: 1/28000 weaker gravity gives 1/56000 s a swing, 1.543 s a day", seconds_a_day, F("1.542857"), F("1e-6"))
    chk("... a factor 2 against Fordyce's 3.0857 s a day", F(86400, 28000) / seconds_a_day, 2)
    note("pendulum: Fordyce 3.0857 s a day; modern first-order check 1.543 s a day (factor 2)")


# ---------------------------------------------------------------- §4 the first run of 1787 (Phil. Trans. 89, pp. 180 to 182)
WATER = F("4107.86")
BOTTLE = F("703.37")
TOTAL = F("4811.23")
GAIN_PRINT = F("0.134")       # "134/1000 parts of a grain"


def sec4():
    chk("water 4107.86 + bottle 703.37 = 4811.23", WATER + BOTTLE, TOTAL)
    gain = TOTAL / 35904
    chk("gain 4811.23/35904 = 0.134003 grain", gain, F("0.134003"), F("1e-6"))
    chk("printed 134/1000: difference from 0.134003 is 3e-6 grain", abs(gain - GAIN_PRINT), F("3e-6"), F("1e-6"))
    chk("4811.23/0.134 = 35904.7", TOTAL / GAIN_PRINT, F("35904.7"), F("0.1"))
    # data bound: halves are 0.005 on each of the two raw weights (their sum 0.01) and 0.0005 on 0.134
    lo, hi = corners(lambda a, b, g: (a + b) / g, [WATER, BOTTLE, GAIN_PRINT], [F("0.005"), F("0.005"), F("0.0005")])
    chk("data bound of the fraction, low: 35771", lo, F("35771"), F("1"))
    chk("data bound of the fraction, high: 36040", hi, F("36040"), F("1"))
    truth("printed 35904 lies inside its data bound", lo <= 35904 <= hi)
    chk("the gain in half units of the weights (0.005): 26.8", GAIN_PRINT / F("0.005"), F("26.8"))
    chk("the gain as a fraction of the water alone: 1/30656", WATER / GAIN_PRINT, F("30655.7"), F("0.1"))
    # comparison with Fordyce's fractions
    ford_ret = W_FORD / (F(1, 16) - DIV)
    ford_nom = W_FORD * 16
    chk("Rumford 35904 / Fordyce nominal 34415.5 = 1.0433", F(35904) / ford_nom, F("1.04325"), F("5e-4"))
    chk("Rumford 35904 / Fordyce retained 34762 = 1.0329", F(35904) / ford_ret, F("1.03287"), F("5e-4"))
    note("first run: 4811.23 grains, gain 1/35904 = 0.134003 grain (printed 134/1000); fraction data range 35771 to 36040")


# ---------------------------------------------------------------- §5 the limits of p. 187 on the three bases
BASES = {"run 1 (4811.23)": F("4811.23"), "third trial (4012.46)": F("4012.46"), "final design (4214.28)": F("4214.28")}


def sec5():
    first = TOTAL / 35904
    want = {
        "run 1 (4811.23)": ("0.0068732", "0.0048112", "19.50", "27.85"),
        "third trial (4012.46)": ("0.0057321", "0.0040125", "23.38", "33.40"),
        "final design (4214.28)": ("0.0060204", "0.0042143", "22.26", "31.80"),
    }
    for k, b in BASES.items():
        l7, l6 = b / 700000, b / 1_000_000
        w7, w6, r7, r6 = want[k]
        chk(f"{k}: 1/700000 limit grain", l7, F(w7), F("5e-8"))
        chk(f"{k}: one millionth limit grain", l6, F(w6), F("5e-8"))
        chk(f"{k}: first-run gain / 1/700000 limit", first / l7, F(r7), F("0.01"))
        chk(f"{k}: first-run gain / one millionth limit", first / l6, F(r6), F("0.01"))
    chk("1000000/700000 = 1.4286", F(1000000, 700000), F("1.428571"), F("1e-6"))
    b = F("4214.28")
    chk("limit 4214.28e-6 grain = 0.0042143", b / 1_000_000, F("0.0042143"), F("5e-8"))
    chk("... is 0.84 of the half unit 0.005 grain of the printed weights", (b / 1_000_000) / F("0.005"), F("0.8429"), F("5e-4"))
    chk("... and the limit 4811.23/700000 is 1.37 half units", (TOTAL / 700000) / F("0.005"), F("1.3746"), F("5e-4"))
    note("limits grain: 0.0068732/0.0048112; 0.0057321/0.0040125; 0.0060204/0.0042143; ratios 19.50/27.85; 23.38/33.40; 22.26/31.80")


# ---------------------------------------------------------------- §6 the final design (pp. 188 to 190)
def sec6():
    chk("room of 61 degrees against the cold room of 29 degrees F: 32 degrees", 61 - 29, 32)
    chk("the cold room of 30 degrees against the readings of 29: 1 degree below the air set", 30 - 29, 1)
    chk("hours: 24 in the warm room, 48 in the cold room (the cold stay is twice the warm one)", F(48, 24), 2)
    chk("the freezing point 32 degrees F lies 3 degrees above the reading 29", 32 - 29, 3)
    note("final design: three bottles of 4214.28 grains; 61 degrees over 24 hours; 30 degrees over 48 hours; all thermometers at 29 degrees F")


# ---------------------------------------------------------------- §7 the latent-heat arithmetic and the gold (pp. 192 to 193)
def sec7():
    chk("32 + 140 = 172 (printed 162)", 32 + 140, 172)
    chk("212 - 172 = 40", 212 - 172, 40)
    chk("212 - 162 = 50 (printed '60 short')", 212 - 162, 50)
    chk("222 - 162 = 60 (the boiling point that would give the printed 60 from the printed 162)", 222 - 162, 60)
    chk("1000 : 50 = 20", F(1000, 50), 20)
    chk("140 x 20 = 2800", 140 * 20, 2800)
    chk("4214 grains in ounces avoirdupois = 9.632", F(4214) / GR_AV_OZ, F("9.6320"), F("5e-4"))
    chk("4214.28 grains in ounces avoirdupois = 9.633", F("4214.28") / GR_AV_OZ, F("9.6326"), F("5e-4"))
    chk("4214 grains in ounces Troy = 8.779", F(4214) / GR_TROY_OZ, F("8.7792"), F("5e-4"))
    chk("9 3/4 oz avoirdupois = 4265.625 grains", F("9.75") * GR_AV_OZ, F("4265.625"))
    chk("... against 4214: ratio 1.0122", (F("9.75") * GR_AV_OZ) / 4214, F("1.01225"), F("5e-5"))
    chk("9 3/4 oz Troy = 4680 grains, ratio 1.1105 to 4214", (F("9.75") * GR_TROY_OZ) / 4214, F("1.11058"), F("5e-5"))
    # the gold step is a computation: the heat of water freezing (140 deg per grain) shared by an equal mass of gold of capacity 1/20 of water's
    cap_ratio = F(50, 1000)
    chk("gold's capacity for heat is 50/1000 of water's, so the same heat raises it 20 times as far", 1 / cap_ratio, 20)
    lam, q = sp.symbols("lambda q", positive=True)
    truth("SymPy: heat = capacity x rise, rise_gold / rise_water = 1/(50/1000) = 20",
          sp.simplify((q / sp.Rational(50, 1000)) / q - 20) == 0)
    note("latent heat arithmetic: 32+140 = 172 (print 162); 212-172 = 40; 212-162 = 50 (print 60); 1000:50 = 20; 140 x 20 = 2800; 4214 grains = 9.632 oz av = 8.779 oz Troy")


# ---------------------------------------------------------------- §8 the reconstruction per grain and per degree
LAMBDA = 140   # degrees of Fahrenheit per grain of water that freezes (p. 192); [assumption] that the whole 4107.86 grains freeze


def sec8():
    l6 = F(1, 1_000_000) / LAMBDA
    l7 = F(1, 700000) / LAMBDA
    chk("limit one millionth per grain-degree: 7.143e-9", l6, F("7.1429e-9"), F("5e-13"))
    chk("limit 1/700000 per grain-degree: 1.0204e-8", l7, F("1.0204e-8"), F("5e-13"))
    run1 = (TOTAL / 35904) / (WATER * LAMBDA)
    chk("first run: 0.134003 / (4107.86 x 140) = 2.3301e-7 grain per grain-degree", run1, F("2.3301e-7"), F("5e-11"))
    chk("... over the one millionth limit: 32.62", run1 / l6, F("32.62"), F("0.01"))
    chk("... over the 1/700000 limit: 22.83", run1 / l7, F("22.83"), F("0.01"))
    # final design, whole-mass basis: 4214.28 grains of water, 140 degrees each, limit 4214.28e-6 grain
    fin = F("4214.28") / 1_000_000 / (F("4214.28") * LAMBDA)
    truth("the per-grain-degree limit is independent of the mass in the final design", fin == l6)
    note("per grain-degree: limits 7.143e-9 and 1.0204e-8; first run 2.3301e-7; 32.62 and 22.83 times")


# ---------------------------------------------------------------- §9 Fordyce's balance and Rumford's limits
def sec9():
    lo_load, hi_load = 4 * GR_AV_OZ, 5 * GR_AV_OZ
    div_lo = DIV / lo_load      # fraction of load at 4 oz
    div_hi = DIV / hi_load      # fraction of load at 5 oz
    chk("division / 4 oz load = 3.571e-7", div_lo, F("3.5714e-7"), F("5e-11"))
    chk("division / 5 oz load = 2.857e-7", div_hi, F("2.8571e-7"), F("5e-11"))
    one_m = F(1, 1_000_000)
    seven = F(1, 700000)
    chk("one millionth over a division at 4 oz: 2.8", one_m / div_lo, F("2.8"), F("0.005"))
    chk("1/700000 over a division at 5 oz: 5.0", seven / div_hi, F("5.0"), F("0.005"))
    note("Rumford's limits are 2.8 to 5.0 times a Fordyce division as a fraction of the load (ounce avoirdupois, assumption)")


def main():
    for f in (sec1, sec2, sec3, sec4, sec5, sec6, sec7, sec8, sec9):
        f()
    for s in NOTES:
        print(s)
    if FAILS:
        for s in FAILS:
            print("FAIL:", s)
        print(f"{N} checks, {len(FAILS)} FAIL")
        raise SystemExit(1)
    print(f"{N} checks")
    print("PASS")


main()
