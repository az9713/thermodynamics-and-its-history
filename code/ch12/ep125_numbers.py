"""Chapter 12, episode 12.5 (the memoir of Monday 12 April 1819: the table of p. 403 and the law of p. 405): every number printed in ch12/ep125.md.
Run from ROOT:   python -X utf8 -I code/ch12/ep125_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. The bound of a computed number comes from the half-unit of every printed input
(all corners of the box of the inputs). A range over a premise is a SENSITIVITY, never a bound. No modern value is used.
Sections: A dates, weekdays, ages, intervals; B the 13 products (statistics, deviations); C each printed product against c x m
(bound and flags); D the three readings of platinum; E pairs of rows; F the heat of a particle (Layer 2, SymPy) and the freedom of the
factors (SymPy); G the printed reading error against the spread (a sensitivity); H the count of flags."""
import calendar
import itertools
from datetime import date
from fractions import Fraction as F
import sympy as sp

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
    v = [F(x[0]) if isinstance(x, tuple) else D(x) for x in ins]
    h = [F(x[1]) if isinstance(x, tuple) else hw(x) for x in ins]
    c = fn(*v)
    lo = hi = c
    free = [i for i, x in enumerate(h) if x != 0]
    for s in itertools.product([-1, 1], repeat=len(free)):
        w = list(v)
        for i, sg in zip(free, s):
            w[i] = v[i] + sg * h[i]
        r = fn(*w)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def flags(printed, c, lo, hi):
    p, hp, g = D(printed), hw(printed), ""
    d = abs(c - p)
    if d <= hp:
        g += "H"
    elif d <= 2 * hp:
        g += "U"
    if lo <= p <= hi:
        g += "D"
    return g


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    mo = 0
    while add_ym(d1, y, mo + 1) <= d2:
        mo += 1
    return y, mo, (d2 - add_ym(d1, y, mo)).days


def wd(d):
    return d.strftime("%A")


FLAGLOG = {}


# the table of p. 403 (IMG): name, specific heat, weight of the atom (oxygen = 1), product, all as printed with the decimal comma
ROWS = [("Bismuth", "0,0288", "13,30", "0,3830"), ("Plomb", "0,0293", "12,95", "0,3794"), ("Or", "0,0298", "12,43", "0,3704"),
        ("Platine", "0,0314", "11,16", "0,3740"), ("Etain", "0,0514", "7,35", "0,3779"), ("Argent", "0,0557", "6,75", "0,3759"),
        ("Zinc", "0,0927", "4,03", "0,3736"), ("Tellure", "0,0912", "4,03", "0,3675"), ("Cuivre", "0,0949", "3,957", "0,3755"),
        ("Nickel", "0,1035", "3,69", "0,3819"), ("Fer", "0,1100", "3,392", "0,3731"), ("Cobalt", "0,1498", "2,46", "0,3685"),
        ("Soufre", "0,1880", "2,011", "0,3780")]
NAMES = {"Bismuth": "bismuth", "Plomb": "lead", "Or": "gold", "Platine": "platinum", "Etain": "tin", "Argent": "silver", "Zinc": "zinc",
         "Tellure": "tellurium", "Cuivre": "copper", "Nickel": "nickel", "Fer": "iron", "Cobalt": "cobalt", "Soufre": "sulphur"}


# --------------------------------------------------------------------------------------------------------------------------
def secA():
    mem = date(1819, 4, 12)
    let = date(1819, 3, 1)
    arr = date(1818, 8, 24)
    prize = date(1818, 3, 16)
    report = date(1818, 3, 2)
    apr19, apr26 = date(1819, 4, 19), date(1819, 4, 26)
    may2 = date(1819, 5, 2)
    d12, d13 = date(1785, 2, 12), date(1785, 2, 13)
    petit = date(1791, 10, 2)
    berz = date(1779, 8, 20)
    for d, n in [(mem, "Monday"), (let, "Monday"), (arr, "Monday"), (prize, "Monday"), (report, "Monday"), (apr19, "Monday"), (apr26, "Monday"),
                 (may2, "Sunday"), (date(1819, 4, 16), "Friday")]:
        truth("weekday of %s is %s" % (d, n), wd(d) == n)
    chk("1 Mar to 12 Apr 1819: 42 days", (mem - let).days, 42)
    chk("24 Aug 1818 to 12 Apr 1819: 231 days", (mem - arr).days, 231)
    chk("16 Mar 1818 to 12 Apr 1819: 392 days", (mem - prize).days, 392)
    chk("2 Mar 1818 to 12 Apr 1819: 406 days", (mem - report).days, 406)
    chk("12 Apr to 19 Apr: 7 days; to 26 Apr: 14 days; to 2 May: 20 days", (apr19 - mem).days * 10000 + (apr26 - mem).days * 100 + (may2 - mem).days, 7 * 10000 + 14 * 100 + 20)
    truth("Dulong on 12 Apr 1819: 34 y 2 m 0 d by 12 Feb, 34 y 1 m 30 d by 13 Feb", ymd(d12, mem) == (34, 2, 0) and ymd(d13, mem) == (34, 1, 30))
    truth("Petit on 12 Apr 1819: 27 y 6 m 10 d", ymd(petit, mem) == (27, 6, 10))
    truth("Berzelius on 12 Apr 1819: 39 y 7 m 23 d", ymd(berz, mem) == (39, 7, 23))
    truth("pages 395 to 413 are 19 printed pages", 413 - 395 + 1 == 19)
    say("A: 12 April 1819 is a", wd(mem), "; 42 days after 1 March; 231 after 24 August 1818; 392 after the prize; 406 after the report of 2 March 1818")
    say("A: ages on 12 April 1819: Dulong", ymd(d12, mem), "(12 Feb)", ymd(d13, mem), "(13 Feb); Petit", ymd(petit, mem), "; Berzelius", ymd(berz, mem))


# --------------------------------------------------------------------------------------------------------------------------
def secB():
    prods = [D(p) for _, _, _, p in ROWS]
    mean = sum(prods) / len(prods)
    chk("mean of the 13 printed products", mean, F("0.3752846153846"), F("0.0000000001"))
    spread = (max(prods) - min(prods)) / mean * 100
    truth("spread (max - min)/mean = 4.130 per cent", abs(float(spread) - 4.130) < 0.001)
    chk("max / min = 1.04218", max(prods) / min(prods), F("1.04218"), F("0.00001"))
    truth("max is bismuth 0.3830, min is tellurium 0.3675",
          ROWS[0][3] == "0,3830" and ROWS[7][3] == "0,3675" and max(prods) == D("0.3830") and min(prods) == D("0.3675"))
    devs = [(n, (D(p) - mean) / mean * 100) for n, c, w, p in ROWS]
    truth("7 rows within 1 per cent of the mean, 11 within 2", sum(abs(d) <= 1 for _, d in devs) == 7 and sum(abs(d) <= 2 for _, d in devs) == 11)
    truth("beyond 2 per cent: bismuth +2.056, tellurium -2.074",
          [n for n, d in devs if abs(d) > 2] == ["Bismuth", "Tellure"] and abs(float(devs[0][1]) - 2.056) < 0.001 and abs(float(devs[7][1]) + 2.074) < 0.001)
    truth("beyond 1 per cent: Bi Pb Au Te Ni Co", [n for n, d in devs if abs(d) > 1] == ["Bismuth", "Plomb", "Or", "Tellure", "Nickel", "Cobalt"])
    half = F(1, 20000) / mean * 100
    truth("half-unit of a printed product is 0.0133 per cent of the mean; spread / half-unit = 310", abs(float(half) - 0.013322) < 1e-5 and abs(float(spread / half) - 310.0) < 0.5)
    say("B: mean of the 13 printed products %.7f ; (max-min)/mean %.3f per cent ; max/min %.5f" % (float(mean), float(spread), float(max(prods) / min(prods))))
    say("B: half-unit of one printed product %.4f per cent of the mean; the spread is %.1f half-units" % (float(half), float(spread / half)))
    for n, d in devs:
        say("B:   %-8s %s  %+.3f per cent of the mean" % (NAMES[n], dict((r[0], r[3]) for r in ROWS)[n], float(d)))
    # the sum of squares of the deviations (standard deviation of the 13 printed products, a descriptive statistic of this book)
    var = sum((p - mean) ** 2 for p in prods) / (len(prods) - 1)
    sd = sp.sqrt(sp.Rational(var.numerator, var.denominator))
    truth("sample standard deviation of the 13 products is 0.00478 (1.275 per cent of the mean)", abs(float(sd) - 0.00478) < 1e-5 and abs(float(sd) / float(mean) * 100 - 1.275) < 0.001)
    say("B: sample standard deviation of the 13 printed products %.5f (%.3f per cent of the mean)" % (float(sd), float(sd) / float(mean) * 100))
    # the smallest, middle and largest specific heats and weights: spans
    cs = [D(c) for _, c, _, _ in ROWS]
    ms = [D(w) for _, _, w, _ in ROWS]
    chk("specific heats span 0.1880/0.0288 = 6.528 (ratio)", max(cs) / min(cs), F("0.1880") / F("0.0288"))
    truth("the weights span 13.30/2.011 = 6.614 and the specific heats span 6.528; the 13 products span 1.04218",
          abs(float(max(ms) / min(ms)) - 6.6141) < 1e-3 and abs(float(max(cs) / min(cs)) - 6.5278) < 1e-3)
    say("B: weights span max/min %.4f ; specific heats span max/min %.4f" % (float(max(ms) / min(ms)), float(max(cs) / min(cs))))
    # the order of the table is by increasing specific heat; the weights decrease with it
    up = [i for i in range(12) if cs[i] < cs[i + 1]]
    truth("the table is ordered by increasing specific heat in 11 of 12 steps; the exception is zinc 0.0927 before tellurium 0.0912", len(up) == 11 and [i for i in range(12) if i not in up] == [6])
    say("B: steps of the specific heat down the table that go up: 11 of 12; the step zinc 0,0927 to tellurium 0,0912 goes down")
    truth("the weights decrease down the table except zinc and tellurium, which share 4.03", all(ms[i] >= ms[i + 1] for i in range(12)) and ms[6] == ms[7])


# --------------------------------------------------------------------------------------------------------------------------
def secC():
    nbad = []
    for n, c, w, p in ROWS:
        cm, lo, hi = box(lambda c_, w_: c_ * w_, [c, w])
        g = flags(p, cm, lo, hi)
        FLAGLOG["product %s" % n] = g
        if g == "":
            nbad.append(n)
        say("C: %-8s c x m %.6f  bound %.6f to %.6f  print %s  flags %r" % (NAMES[n], float(cm), float(lo), float(hi), p, g))
    truth("one printed product has no flag (a real difference): platinum", nbad == ["Platine"])
    cm, lo, hi = box(lambda c_, w_: c_ * w_, ["0.0314", "11.16"])
    chk("platinum c x m = 0.350424", cm, F("0.350424"))
    truth("platinum bound endpoints", abs(float(lo) - 0.34970907) < 1e-6 and abs(float(hi) - 0.3511389) < 1e-6)
    truth("platinum printed product is 6.73 per cent above c x m", abs(float(D("0.3740") / cm - 1) * 100 - 6.73) < 0.01)
    truth("the weight that 0.3740 needs is 11.9108 (print 11.16); the specific heat that it needs is 0.033511",
          abs(float(D("0.3740") / D("0.0314")) - 11.9108) < 1e-3 and abs(float(D("0.3740") / D("11.16")) - 0.033513) < 1e-5)
    say("C: platinum: weight needed by the printed product", float(D("0.3740") / D("0.0314")), "; specific heat needed", float(D("0.3740") / D("11.16")))
    # how far outside the bound
    d = D("0.3740") - hi
    say("C: platinum print minus the upper bound: %.6f (%.3f of the half-width %.6f)" % (float(d), float(d / ((hi - lo) / 2)), float((hi - lo) / 2)))
    # the old fixed-tolerance rule: 4 decimals
    nold = 0
    for n, c, w, p in ROWS:
        cw4 = F(round(D(c) * D(w) * 10000), 10000)
        if abs(D(p) - cw4) >= F(1, 10000):
            nold += 1
    truth("fixed rule at four decimals flags 4 rows", nold == 4)
    old = [n for n, c, w, p in ROWS if abs(D(p) - F(round(D(c) * D(w) * 10000), 10000)) >= F(1, 10000)]
    say("C: the fixed rule at four decimals flags", old)
    # flags of tin, silver, sulphur (truncation) against half-up rounding of c x m
    for n in ("Etain", "Argent", "Soufre"):
        c, w, p = [r for r in ROWS if r[0] == n][0][1:]
        cw = D(c) * D(w)
        rnd = F(round(cw * 10000), 10000)
        trn = F(int(cw * 10000), 10000)
        say("C:   %-8s c x m %.6f  rounding %.4f  truncation %.4f  print %s" % (NAMES[n], float(cw), float(rnd), float(trn), p))
    truth("silver and sulphur: the print is the truncation of c x m (0.3759, 0.3780)", D("0.3759") == F(int(D("0.0557") * D("6.75") * 10000), 10000) and D("0.3780") == F(int(D("0.1880") * D("2.011") * 10000), 10000))
    truth("tin: print 0.3779 is neither the rounding 0.3778 nor the truncation 0.3777 of c x m, and lies inside the data bound",
          F(round(D("0.0514") * D("7.35") * 10000), 10000) == D("0.3778") and F(int(D("0.0514") * D("7.35") * 10000), 10000) == D("0.3777") and FLAGLOG["product Etain"] == "D")


# --------------------------------------------------------------------------------------------------------------------------
def stat(lst):
    mm = sum(lst) / len(lst)
    return mm, (max(lst) - min(lst)) / mm * 100


def secD():
    prods = [D(p) for _, _, _, p in ROWS]
    pB = [D(p) if n != "Platine" else D("0.0314") * D("11.16") for n, c, w, p in ROWS]
    pC = [D(p) for n, c, w, p in ROWS if n != "Platine"]
    mA, sA = stat(prods)
    mB, sB = stat(pB)
    mC, sC = stat(pC)
    truth("readings A, B, C: means 0.37528, 0.37347, 0.37539; spreads 4.130, 8.722, 4.129",
          abs(float(mA) - 0.37528) < 5e-6 and abs(float(mB) - 0.37347) < 5e-6 and abs(float(mC) - 0.37539) < 5e-6
          and abs(float(sA) - 4.130) < 0.001 and abs(float(sB) - 8.722) < 0.001 and abs(float(sC) - 4.129) < 0.001)
    devB = [(n, (p - mB) / mB * 100) for (n, c, w, _), p in zip(ROWS, pB)]
    truth("reading B: platinum -6.171, bismuth +2.551, nickel +2.257; 5 within 1 per cent and 10 within 2",
          abs(float(devB[3][1]) + 6.171) < 0.001 and abs(float(devB[0][1]) - 2.551) < 0.001 and abs(float(devB[9][1]) - 2.257) < 0.001
          and sum(abs(d) <= 1 for _, d in devB) == 5 and sum(abs(d) <= 2 for _, d in devB) == 10)
    devC = [(n, (D(p) - mC) / mC * 100) for n, c, w, p in ROWS if n != "Platine"]
    truth("reading C: tellurium -2.102, bismuth +2.027, cobalt -1.836; 6 within 1 per cent and 10 within 2",
          abs(float([d for n, d in devC if n == "Tellure"][0]) + 2.102) < 0.001 and abs(float([d for n, d in devC if n == "Bismuth"][0]) - 2.027) < 0.001
          and abs(float([d for n, d in devC if n == "Cobalt"][0]) + 1.836) < 0.001 and sum(abs(d) <= 1 for _, d in devC) == 6 and sum(abs(d) <= 2 for _, d in devC) == 10)
    say("D: reading A (print 0,3740) mean %.5f spread %.3f ; B (c x m 0.350424) mean %.5f spread %.3f ; C (platinum left out, 12 rows) mean %.5f spread %.3f"
        % (float(mA), float(sA), float(mB), float(sB), float(mC), float(sC)))
    say("D: B: platinum %+.3f bismuth %+.3f nickel %+.3f ; C: tellurium %+.3f bismuth %+.3f cobalt %+.3f"
        % (float(devB[3][1]), float(devB[0][1]), float(devB[9][1]), float([d for n, d in devC if n == "Tellure"][0]),
           float([d for n, d in devC if n == "Bismuth"][0]), float([d for n, d in devC if n == "Cobalt"][0])))
    # the change of the mean by the platinum print: reading A against C
    say("D: A minus C: mean %+.6f" % float(mA - mC))


# --------------------------------------------------------------------------------------------------------------------------
def secE():
    truth("zinc and tellurium: same weight 4.03; c ratio 1.0164, 1.62 per cent of zinc",
          abs(float(D("0.0927") / D("0.0912")) - 1.01645) < 1e-4 and abs(float((D("0.0927") - D("0.0912")) / D("0.0927") * 100) - 1.618) < 0.001)
    truth("weight ratio bismuth / sulphur 6.614", abs(float(D("13.30") / D("2.011")) - 6.6137) < 1e-3)
    # the printed products of zinc and tellurium differ by
    chk("zinc product 0.3736 against tellurium 0.3675: difference 0.0061 (1.63 per cent of the zinc product)", D("0.3736") - D("0.3675"), F("0.0061"))
    truth("1.63 per cent", abs(float(F("0.0061") / D("0.3736") * 100) - 1.633) < 0.001)
    say("E: zinc/tellurium specific heat ratio %.4f ; bismuth/sulphur weight ratio %.4f" % (float(D("0.0927") / D("0.0912")), float(D("13.30") / D("2.011"))))


# --------------------------------------------------------------------------------------------------------------------------
def secF():
    # F1 the heat of a particle: Layer 2 of p. 404
    w, m1, m2, c1, c2, kap, w2 = sp.symbols("w m1 m2 c1 c2 kappa w2", positive=True)
    # premises: number of particles N_X(w) = kappa * w / m_X (the definition of the weight of the atom, oxygen = 1; kappa the same for all bodies);
    # heat for one degree of the weight w: w c_X (the definition of the specific heat); heat per particle h_X = (w c_X)/N_X (additivity over identical particles)
    N1, N2 = kap * w / m1, kap * w / m2
    h1, h2 = w * c1 / N1, w * c2 / N2
    truth("SymPy: h_X = c_X m_X / kappa", sp.simplify(h1 - c1 * m1 / kap) == 0 and sp.simplify(h2 - c2 * m2 / kap) == 0)
    truth("SymPy: h1/h2 = (c1 m1)/(c2 m2), independent of w and kappa", sp.simplify(h1 / h2 - (c1 * m1) / (c2 * m2)) == 0)
    truth("SymPy: h_X does not depend on the weight w taken", sp.simplify(sp.diff(h1, w)) == 0)
    # change of the unit of the weight of the atom: oxygen = lam instead of 1
    lam = sp.symbols("lambda", positive=True)
    truth("SymPy: with all atomic weights multiplied by lambda, every product is multiplied by lambda and the ratio is unchanged",
          sp.simplify(((c1 * lam * m1) / (c2 * lam * m2)) - (c1 * m1) / (c2 * m2)) == 0)
    # the heat of a compound particle: weight M, specific heat c, particle weight m: same formula; heat additivity over the parts of a compound is NOT assumed
    # F2 the freedom of the factors: any set of positive products can be made exactly equal by positive factors
    P1, P2, K = sp.symbols("P1 P2 K", positive=True)
    f1, f2 = K / P1, K / P2
    truth("SymPy: with f_X = K/P_X the products f_X P_X are all equal to K", sp.simplify(f1 * P1 - K) == 0 and sp.simplify(f2 * P2 - K) == 0)
    truth("SymPy: if f1 P1 = f2 P2 then f1/f2 = P2/P1", sp.simplify(sp.solve(sp.Eq(sp.Symbol("f1") * P1, sp.Symbol("f2") * P2), sp.Symbol("f1"))[0] / sp.Symbol("f2") - P2 / P1) == 0)
    # numbers: factors that equalise the 13 printed products exactly to the mean of the table
    prods = [D(p) for _, _, _, p in ROWS]
    mean = sum(prods) / len(prods)
    fs = [mean / p for p in prods]
    say("F: factors that would make the 13 printed products equal to their mean 0.37528: min %.4f max %.4f" % (float(min(fs)), float(max(fs))))
    truth("those factors lie between 0.9800 and 1.0211 (the products are already within 2.1 per cent of the mean)", abs(float(min(fs)) - 0.97985) < 1e-3 and abs(float(max(fs)) - 1.02106) < 1e-3)
    # an exact tie: the numeric example of the lemma with platinum against bismuth
    r = D("0.3830") / D("0.3740")
    say("F: platinum needs to be multiplied by %.5f to reach bismuth's printed product" % float(r))
    truth("platinum factor against bismuth 1.02406", abs(float(r) - 1.02406) < 1e-4)


# --------------------------------------------------------------------------------------------------------------------------
def secG():
    # the printed reading error: half a hundredth of a degree on an excess of 10 to 5 degrees (p. 400): a sensitivity, not a bound
    e = F(1, 200)
    lo, hi = e / 10 * 100, e / 5 * 100
    truth("a reading error of 0.005 degree is 0.05 per cent of an excess of 10 degrees and 0.10 per cent of 5 degrees", abs(float(lo) - 0.05) < 1e-9 and abs(float(hi) - 0.10) < 1e-9)
    mean = sum(D(p) for _, _, _, p in ROWS) / 13
    spread = (D("0.3830") - D("0.3675")) / mean * 100
    truth("the spread 4.130 per cent is 41 to 83 times those percentages", abs(float(spread / hi) - 41.3) < 0.1 and abs(float(spread / lo) - 82.6) < 0.1)
    say("G: reading error 0.005 degree = %.2f to %.2f per cent of the excess; the spread %.3f per cent is %.1f to %.1f times that" % (float(lo), float(hi), float(spread), float(spread / hi), float(spread / lo)))
    # the mass and duration limits: 30 g, 15 minutes (printed); the silver of the vessel and the thermometer are not given
    say("G: the memoir prints no formula, so the book does not convert a reading error into an error of a specific heat")


# --------------------------------------------------------------------------------------------------------------------------
def secH():
    real = [k for k, v in FLAGLOG.items() if v == ""]
    truth("one real difference by the all-inputs rule: the platinum product", real == ["product Platine"])
    nHD = sum(1 for v in FLAGLOG.values() if "D" in v)
    truth("12 of 13 prints inside the data bound", nHD == 12)
    say("H: prints inside their data bound: %d of 13; real differences: %s" % (nHD, real))
    say("H: flags by row:", {k.replace("product ", ""): v for k, v in FLAGLOG.items()})


def main():
    secA()
    secB()
    secC()
    secD()
    secE()
    secF()
    secG()
    secH()
    print("\n".join(OUT))
    print("checks:", N)
    if FAILS:
        print("FAILED:", FAILS)
        raise SystemExit(1)
    print("PASS")


if __name__ == "__main__":
    main()
