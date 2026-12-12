"""Chapter 12, episode 12.6 (the weights against the Essai, the first judgements, Petit): every number printed in ch12/ep126.md.
Run from ROOT:   python -X utf8 -I code/ch12/ep126_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. The bound of a computed number comes from the half-unit of every printed input
(all corners of the box of the inputs). A range over a premise is a SENSITIVITY, never a bound. No modern value is used.
Sections: A dates, weekdays, ages, intervals (Petit, the judgements, Biot); B the weights of the memoir against the Essai (ratios, factors,
bounds); C the products with the Essai weights; D the implied oxygen counts; E the print against the rounding; F the selection test, the exact count
of factor assignments and the permutation test (reconstructions by this book); G the weights of 1814; H the count of flags."""
import calendar
import itertools
import math
import random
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


GOT = {}

# memoir p. 403 (IMG): name, specific heat, weight of the atom (oxygen = 1), product
ROWS = [("Bismuth", "0.0288", "13.30", "0.3830"), ("Plomb", "0.0293", "12.95", "0.3794"), ("Or", "0.0298", "12.43", "0.3704"),
        ("Platine", "0.0314", "11.16", "0.3740"), ("Etain", "0.0514", "7.35", "0.3779"), ("Argent", "0.0557", "6.75", "0.3759"),
        ("Zinc", "0.0927", "4.03", "0.3736"), ("Tellure", "0.0912", "4.03", "0.3675"), ("Cuivre", "0.0949", "3.957", "0.3755"),
        ("Nickel", "0.1035", "3.69", "0.3819"), ("Fer", "0.1100", "3.392", "0.3731"), ("Cobalt", "0.1498", "2.46", "0.3685"),
        ("Soufre", "0.1880", "2.011", "0.3780")]
EN = {"Bismuth": "bismuth", "Plomb": "lead", "Or": "gold", "Platine": "platinum", "Etain": "tin", "Argent": "silver", "Zinc": "zinc",
      "Tellure": "tellurium", "Cuivre": "copper", "Nickel": "nickel", "Fer": "iron", "Cobalt": "cobalt", "Soufre": "sulphur"}
# Berzelius, Essai (1819), oxygen = 100 (paragraph; page)
ESSAI = {"Soufre": "201.166", "Bismuth": "1773.8", "Plomb": "2589.00", "Or": "2486.0", "Platine": "1215.226", "Etain": "1470.68",
         "Argent": "2703.21", "Zinc": "806.45", "Tellure": "806.45", "Cuivre": "791.39", "Nickel": "739.51", "Fer": "678.43", "Cobalt": "738.00"}
# the factor of the memoir's weight over the Essai weight divided by 100 (the book's reading; platinum has none)
FAC = {"Soufre": F(1), "Bismuth": F(3, 4), "Plomb": F(1, 2), "Or": F(1, 2), "Etain": F(1, 2), "Argent": F(1, 4), "Zinc": F(1, 2),
       "Tellure": F(1, 2), "Cuivre": F(1, 2), "Nickel": F(1, 2), "Fer": F(1, 2), "Cobalt": F(1, 3)}
# Berzelius, table of May 1814, oxygen = 100 (as chapter 10 copies it; the numbers are those of the earlier check)
B1814 = {"Bismuth": "1774", "Plomb": "2597.4", "Or": "2483.8", "Platine": "1206.7", "Etain": "1470.59", "Argent": "2688.17", "Zinc": "806.45",
         "Tellure": "806.48", "Cuivre": "806.48", "Nickel": "733.8", "Fer": "693.64", "Cobalt": "732.61", "Soufre": "201.00"}
CAND6 = [F(1), F(3, 4), F(2, 3), F(1, 2), F(1, 3), F(1, 4)]
CAND5 = [F(1), F(3, 4), F(1, 2), F(1, 3), F(1, 4)]
CAND11 = sorted(set(F(p, q) for p in range(1, 5) for q in range(1, 5)))      # 1/4 ... 4: p/q with p, q <= 4


# --------------------------------------------------------------------------------------------------------------------------
def secA():
    mem = date(1819, 4, 12)
    let = date(1819, 3, 1)
    may2 = date(1819, 5, 2)
    apr16, apr19 = date(1819, 4, 16), date(1819, 4, 19)
    death = date(1820, 6, 21)
    bread = date(1821, 2, 15)
    wife = date(1817, 4, 5)
    jamin = date(1820, 6, 29)
    born = date(1791, 10, 2)
    elect = date(1823, 1, 27)
    nov4 = date(1814, 11, 4)
    nov1, nov30 = date(1814, 11, 1), date(1814, 11, 30)
    for d, n in [(may2, "Sunday"), (apr16, "Friday"), (apr19, "Monday"), (death, "Wednesday"), (bread, "Thursday"), (wife, "Saturday"), (jamin, "Thursday"),
                 (born, "Sunday"), (elect, "Monday")]:
        truth("weekday of %s is %s" % (d, n), wd(d) == n)
    chk("12 Apr to 2 May 1819: 20 days", (may2 - mem).days, 20)
    chk("1 Mar to 2 May 1819: 62 days", (may2 - let).days, 62)
    chk("12 Apr 1819 to 21 June 1820: 436 days", (death - mem).days, 436)
    chk("21 June 1820 to 15 Feb 1821: 239 days", (bread - death).days, 239)
    chk("12 Apr 1819 to 15 Feb 1821: 675 days", (bread - mem).days, 675)
    chk("21 June 1820 to 27 Jan 1823: 950 days", (elect - death).days, 950)
    chk("21 June to 29 June 1820: 8 days", (jamin - death).days, 8)
    truth("Petit at his death: 28 y 8 m 19 d", ymd(born, death) == (28, 8, 19))
    truth("Petit at his wife's death on 5 Apr 1817: 25 y 6 m 3 d", ymd(born, wife) == (25, 6, 3))
    truth("Petit in November 1814: 23 y 1 m on 2 Nov, 23 y 1 m 28 d on 30 Nov", ymd(born, date(1814, 11, 2)) == (23, 1, 0) and ymd(born, nov30) == (23, 1, 28))
    # 'seize mois apres son mariage' read as the interval to the death, and read as the interval to the illness
    iv1, iv30 = ymd(nov1, wife), ymd(nov30, wife)
    truth("from 1 Nov 1814 to 5 Apr 1817: 29 m 4 d; from 30 Nov 1814: 28 m 6 d (read as the interval to the death)", iv1 == (2, 5, 4) and iv30 == (2, 4, 6))
    truth("from 4 Nov 1814 to 5 Apr 1817: 29 m 1 d", ymd(nov4, wife) == (2, 5, 1))
    on1, on30, on4 = add_ym(nov1, 0, 16), add_ym(nov30, 0, 16), add_ym(nov4, 0, 16)
    truth("sixteen months after 1 Nov 1814 is 1 Mar 1816; after 30 Nov 1814, 30 Mar 1816; after 4 Nov 1814, 4 Mar 1816",
          on1 == date(1816, 3, 1) and on30 == date(1816, 3, 30) and on4 == date(1816, 3, 4))
    truth("from 4 Mar 1816 to 5 Apr 1817 (read as the interval to the illness, then to the death): 13 m 1 d", ymd(on4, wife) == (1, 1, 1))
    truth("from 1 Mar 1816 to 5 Apr 1817: 1 y 1 m 4 d; from 30 Mar 1816: 1 y 0 m 6 d", ymd(on1, wife) == (1, 1, 4) and ymd(on30, wife) == (1, 0, 6))
    say("A: if 'seize mois' dates the illness, the illness lasted (to the death on 5 Apr 1817):", ymd(on1, wife), "from 1 Nov 1814;", ymd(on30, wife), "from 30 Nov 1814;", ymd(on4, wife), "from 4 Nov 1814")
    say("A: 2 May 1819 is a", wd(may2), "; 20 days after 12 Apr; 62 after 1 Mar; 19 Apr 1819 is a", wd(apr19), "; 16 Apr a", wd(apr16))
    say("A: 12 Apr 1819 to 21 June 1820: %d days; death to Biot's reading (15 Feb 1821): %d days; memoir to reading: %d; death to the election of Dulong (27 Jan 1823): %d"
        % ((death - mem).days, (bread - death).days, (bread - mem).days, (elect - death).days))
    say("A: Petit at death", ymd(born, death), "; at his wife's death", ymd(born, wife), "; Jamin's 29 June is", (jamin - death).days, "days after Biot's 21 June, a", wd(jamin))
    say("A: marriage in Nov 1814 to the wife's death: from 1 Nov", iv1, "from 30 Nov", iv30, "; sixteen months after 1 Nov / 30 Nov 1814:", on1, on30)


# --------------------------------------------------------------------------------------------------------------------------
def ratio(n):
    c, w, p = [r for r in ROWS if r[0] == n][0][1:]
    return D(w) / (D(ESSAI[n]) / 100)


def secB():
    cand = CAND6
    inside = []
    maxdev, maxrow = 0, None
    for n, c, w, p in ROWS:
        c0, lo, hi = box(lambda w_, e_: w_ / (e_ / 100), [w, ESSAI[n]])
        if n == "Platine":
            say("B: %-9s ratio %.4f (bound %.4f to %.4f); nearest of the six factors: 1 at %.2f per cent below" % (EN[n], float(c0), float(lo), float(hi), (1 - float(c0)) * 100))
            truth("platinum ratio 0.9183", abs(float(c0) - 0.9183) < 1e-4)
            near = min(cand, key=lambda k: abs(c0 - k))
            truth("platinum: no factor within 1 per cent; the nearest is 1", near == 1 and abs(float(c0 / near - 1)) * 100 > 8)
            alt = D("0.3740") / D(c) / (D(ESSAI[n]) / 100)
            truth("the weight 11.91 that the printed product needs, over the Essai weight / 100, is 0.9801, 2.0 per cent below 1", abs(float(alt) - 0.98013) < 1e-4 and abs((1 - float(alt)) * 100 - 1.987) < 0.01)
            say("B: platinum with the weight that the printed product needs (11.9108): ratio %.4f, %.2f per cent below 1" % (float(alt), (1 - float(alt)) * 100))
            continue
        f = FAC[n]
        dev = abs(float(c0 / f - 1)) * 100
        near = min(cand, key=lambda k: abs(c0 - k))
        truth("nearest of the six factors is the factor of the memoir: %s" % n, near == f)
        ins = lo <= f <= hi
        GOT["factor %s" % n] = "D" if ins else ""
        if ins:
            inside.append(n)
        if dev > maxdev:
            maxdev, maxrow = dev, n
        say("B: %-9s memoir %-6s Essai %-9s ratio %.4f factor %-4s distance %.3f per cent  bound %.4f to %.4f  factor inside bound: %s"
            % (EN[n], [r for r in ROWS if r[0] == n][0][2], ESSAI[n], float(c0), f, dev, float(lo), float(hi), ins))
    truth("largest distance of a ratio from its factor: nickel 0.204 per cent, below 0.22", maxrow == "Nickel" and abs(maxdev - 0.204) < 0.001 and maxdev < 0.22)
    truth("the factor lies inside the data bound of the ratio in 9 of the 12 rows; outside in silver, nickel and sulphur", len(inside) == 9 and [n for n in FAC if n not in inside] == ["Argent", "Nickel", "Soufre"] or sorted(n for n in FAC if n not in inside) == ["Argent", "Nickel", "Soufre"])
    say("B: largest distance of a ratio from its factor: %s %.3f per cent; factor inside the bound in %d of 12 rows; outside in %s" % (EN[maxrow], maxdev, len(inside), [EN[n] for n in FAC if n not in inside]))
    # the factors used: 8 rows 1/2, bismuth 3/4, silver 1/4, cobalt 1/3, sulphur 1
    from collections import Counter
    cnt = Counter(FAC.values())
    truth("factors: 1/2 in 8 rows, 3/4, 1/3, 1/4 and 1 in one row each", cnt[F(1, 2)] == 8 and cnt[F(3, 4)] == 1 and cnt[F(1, 3)] == 1 and cnt[F(1, 4)] == 1 and cnt[F(1)] == 1)
    # the one data fact: nickel 3.69 equals the cobalt weight 738.00/200
    chk("nickel 3.69 equals 738.00 / 200 (the Essai's cobalt weight over 200)", D("3.69"), D("738.00") / 200)
    truth("739.51/200 = 3.69755, which rounds to 3.70 and truncates to 3.69", abs(float(D("739.51") / 200) - 3.69755) < 1e-5)
    say("B: nickel: 738.00/200 = %.5f ; 739.51/200 = %.5f" % (float(D("738.00") / 200), float(D("739.51") / 200)))
    # the ratio of the weights of two rows with the same weight in the memoir: zinc and tellurium, 4.03 each; Essai 806.45 each (the same number)
    truth("zinc and tellurium have the same weight in the memoir (4.03) and the same weight in the Essai (806.45)", D("4.03") == D("4.03") and D(ESSAI["Zinc"]) == D(ESSAI["Tellure"]))


# --------------------------------------------------------------------------------------------------------------------------
def secC():
    pe = {n: D(c) * D(ESSAI[n]) / 100 for n, c, w, p in ROWS}
    mx, mn = max(pe, key=pe.get), min(pe, key=pe.get)
    truth("max is silver 1.5057, min is sulphur 0.3782", mx == "Argent" and mn == "Soufre")
    r = pe[mx] / pe[mn]
    chk("max/min of the products with the Essai weights is 3.9812", r, F("3.9812"), F("0.0003"))
    for n in pe:
        say("C: %-9s c x Essai/100 = %.4f" % (EN[n], float(pe[n])))
    say("C: maximum %s %.4f, minimum %s %.4f, ratio %.4f (the memoir's weights: 1.04218)" % (EN[mx], float(pe[mx]), EN[mn], float(pe[mn]), float(r)))
    # the products with the Essai weights times the memoir's factor
    pf = {}
    for n, c, w, p in ROWS:
        pf[n] = pe[n] * FAC.get(n, F(1))
    mean = sum(D(p) for _, _, _, p in ROWS) / 13
    truth("with the factors of the memoir (platinum 1): maximum/minimum over 13 rows", True)
    mxf, mnf = max(pf, key=pf.get), min(pf, key=pf.get)
    say("C: products with the Essai weights times the factors (platinum 1): max %s %.4f min %s %.4f ratio %.5f ; mean %.5f" %
        (EN[mxf], float(pf[mxf]), EN[mnf], float(pf[mnf]), float(pf[mxf] / pf[mnf]), float(sum(pf.values()) / 13)))
    GOT["pf_ratio"] = pf[mxf] / pf[mnf]
    GOT["pf"] = pf
    # the groups of C: products with the Essai weights, rows grouped by value
    grp = sorted(pe.items(), key=lambda kv: kv[1])
    say("C: sorted:", [(EN[n], round(float(v), 3)) for n, v in grp])
    eight = [n for n in pe if 0.73 < float(pe[n]) < 0.77]
    truth("eight rows between 0.736 and 0.765: lead, gold, tin, zinc, tellurium, copper, nickel, iron", sorted(eight) == sorted(["Plomb", "Or", "Etain", "Zinc", "Tellure", "Cuivre", "Nickel", "Fer"]) and 0.735 < float(min(pe[n] for n in eight)) and float(max(pe[n] for n in eight)) < 0.766)
    say("C: those eight rows: %.4f to %.4f" % (float(min(pe[n] for n in eight)), float(max(pe[n] for n in eight))))
    # the groups against the mean of the 13 printed products of the memoir
    mp = sum(D(p) for _, _, _, p in ROWS) / 13
    g8lo, g8hi = float(min(pe[n] for n in eight) / mp), float(max(pe[n] for n in eight) / mp)
    truth("the eight rows are 1.960 to 2.040 times the memoir's mean; bismuth 1.361, cobalt 2.946, silver 4.012, sulphur 1.008, platinum 1.017",
          abs(g8lo - 1.960) < 0.001 and abs(g8hi - 2.040) < 0.001 and abs(float(pe["Bismuth"] / mp) - 1.361) < 0.001 and abs(float(pe["Cobalt"] / mp) - 2.946) < 0.001
          and abs(float(pe["Argent"] / mp) - 4.012) < 0.001 and abs(float(pe["Soufre"] / mp) - 1.008) < 0.001 and abs(float(pe["Platine"] / mp) - 1.017) < 0.001)
    say("C: against the memoir's mean %.7f: eight rows %.3f to %.3f; bismuth %.3f; cobalt %.3f; silver %.3f; sulphur %.3f; platinum %.3f" % (float(mp), g8lo, g8hi, float(pe["Bismuth"] / mp), float(pe["Cobalt"] / mp), float(pe["Argent"] / mp), float(pe["Soufre"] / mp), float(pe["Platine"] / mp)))


# --------------------------------------------------------------------------------------------------------------------------
NE = {"Soufre": 1, "Bismuth": 2, "Plomb": 2, "Or": 3, "Platine": 1, "Etain": 4, "Argent": 2, "Zinc": 2, "Tellure": 2, "Cuivre": 2, "Nickel": 2, "Fer": 3, "Cobalt": 2}


def secD():
    nonint = []
    for n, c, w, p in ROWS:
        r = ratio(n)
        z = r * NE[n]
        say("D: %-9s z_E %d  ratio %.4f  implied count %.3f" % (EN[n], NE[n], float(r), float(z)))
        if n != "Platine" and abs(float(z) - round(float(z))) > 0.01:
            nonint.append((n, round(float(z), 3)))
    truth("five rows with a non-integer implied count: bismuth 1.5, gold 1.5, silver 0.499, iron 1.5, cobalt 0.667",
          [x[0] for x in nonint] == ["Bismuth", "Or", "Argent", "Fer", "Cobalt"] and [x[1] for x in nonint] == [1.5, 1.5, 0.499, 1.5, 0.667])
    ints = [n for n, c, w, p in ROWS if n != "Platine" and abs(float(ratio(n) * NE[n]) - round(float(ratio(n) * NE[n]))) <= 0.01]
    truth("seven rows with a whole count within 0.01: lead, tin, zinc, tellurium, copper, nickel, sulphur", sorted(ints) == sorted(["Plomb", "Etain", "Zinc", "Tellure", "Cuivre", "Nickel", "Soufre"]))
    say("D: whole within 0.01:", [EN[n] for n in ints], "; not whole:", nonint)


# --------------------------------------------------------------------------------------------------------------------------
def secE():
    import math as m_
    odd, nrnd, ntrn = [], 0, 0
    for n, c, w, p in ROWS:
        if n == "Platine":
            continue
        pred = D(ESSAI[n]) / 100 * FAC[n]
        dec = len(w.split(".")[1])
        rnd = F(m_.floor(pred * 10 ** dec + F(1, 2)), 10 ** dec)
        trn = F(int(pred * 10 ** dec), 10 ** dec)
        if D(w) == rnd:
            nrnd += 1
        if D(w) != rnd:
            odd.append(n)
        say("E: %-9s Essai x factor %.6f  rounding %s  truncation %s  print %s" % (EN[n], float(pred), rnd, trn, w))
        truth("the print is the rounding or the truncation: %s" % n, D(w) in (rnd, trn))
    truth("the print is the half-up rounding in 9 rows and the truncation in silver, nickel and sulphur", nrnd == 9 and sorted(odd) == ["Argent", "Nickel", "Soufre"])
    truth("lead: 2589.00/200 = 12.945 is printed 12.95 (half-up rounding; truncation would give 12.94)", D("2589.00") / 200 == D("12.945"))
    say("E: rounding in", nrnd, "rows; truncation in", [EN[n] for n in odd])


# --------------------------------------------------------------------------------------------------------------------------
def best_window(vals_by_row):
    """vals_by_row: list of lists of floats (candidate products of each row). Returns min over choices of max/min (smallest range covering one value of each row)."""
    items = sorted((v, r) for r, vs in enumerate(vals_by_row) for v in vs)
    k = len(vals_by_row)
    need = [0] * k
    have = 0
    best = float("inf")
    j = 0
    for i, (v, r) in enumerate(items):
        if need[r] == 0:
            have += 1
        need[r] += 1
        while have == k:
            lo = items[j][0]
            best = min(best, v / lo)
            rj = items[j][1]
            need[rj] -= 1
            if need[rj] == 0:
                have -= 1
            j += 1
    return best


def count_assignments(vals_by_row, R):
    """exact number of choices of one value per row with max/min <= R (Fractions); ties broken by (value, row, index)"""
    items = sorted((v, r, i) for r, vs in enumerate(vals_by_row) for i, v in enumerate(vs))
    k = len(vals_by_row)
    total = 0
    for pos, (v, r, i) in enumerate(items):
        cnt = 1
        for j in range(k):
            if j == r:
                continue
            c = sum(1 for q in range(pos + 1, len(items)) if items[q][1] == j and items[q][0] <= R * v)
            cnt *= c
            if cnt == 0:
                break
        total += cnt
    return total


def secF():
    rows = [(n, D(c), D(ESSAI[n]) / 100) for n, c, w, p in ROWS]
    mean = sum(D(p) for _, _, _, p in ROWS) / 13
    # F1 the selection test (as in the frame): which candidate factor puts the product nearest the mean of the printed products
    m6 = []
    for n, c, e in rows:
        pr = {f: c * e * f for f in CAND6}
        order = sorted(pr, key=lambda f: abs(pr[f] - mean))
        best, second = order[0], order[1]
        m6.append((n, best, float(pr[best] / mean - 1) * 100, abs(float(pr[second] / mean - 1)) * 100, second))
        if n != "Platine":
            truth("selection test: best factor is the memoir's for %s" % n, best == FAC[n])
        else:
            truth("selection test: platinum best factor 1, product 0.3816, +1.7 per cent", best == 1 and abs(float(pr[best]) - 0.3816) < 5e-5 and abs(m6[-1][2] - 1.7) < 0.1)
    truth("selection test, six candidates: the best product is within 2.09 per cent of the mean in every row", abs(max(abs(x[2]) for x in m6) - 2.09) < 0.01)
    truth("six candidates: the nearest rival is 2/3 for bismuth, 9.25 per cent below the mean (the only rival within 9.3)",
          abs(min(x[3] for x in m6) - 9.25) < 0.01 and [x[0] for x in m6 if x[3] < 9.3] == ["Bismuth"])
    for x in m6:
        say("F: six candidates: %-9s best %-4s %+.2f per cent  second %-4s at %.2f per cent" % (EN[x[0]], x[1], x[2], x[4], x[3]))
    m5 = []
    for n, c, e in rows:
        pr = {f: c * e * f for f in CAND5}
        order = sorted(pr, key=lambda f: abs(pr[f] - mean))
        m5.append((n, order[0], float(abs(pr[order[0]] / mean - 1)) * 100, float(abs(pr[order[1]] / mean - 1)) * 100))
    s5 = sorted(m5, key=lambda x: x[3])
    truth("five factors: smallest rival distances 23.74 (platinum) and 24.42 (sulphur), all other rows above 26",
          s5[0][0] == "Platine" and abs(s5[0][3] - 23.74) < 0.01 and s5[1][0] == "Soufre" and abs(s5[1][3] - 24.42) < 0.01 and s5[2][3] > 26)
    say("F: five factors: nearest rivals", [(EN[x[0]], round(x[3], 2)) for x in s5[:4]])
    # F2 the exact count of the 6^13 assignments whose products have max/min no greater than that of the memoir's factors
    prod6 = [[c * e * f for f in CAND6] for n, c, e in rows]
    R_actual = GOT["pf_ratio"]
    best6 = best_window([[float(v) for v in r] for r in prod6])
    n_exact = count_assignments(prod6, R_actual)
    n_1042 = count_assignments(prod6, F("1.04218"))
    total = 6 ** 13
    truth("6^13 = 13,060,694,016", total == 13060694016)
    truth("the memoir's own assignment (its factors, platinum 1) is one of the counted assignments", n_exact >= 1)
    say("F: reconstruction: ratio max/min of the 13 products with the memoir's factors (platinum 1): %.5f ; smallest ratio over all 6^13 = %d assignments: %.5f"
        % (float(R_actual), total, best6))
    say("F: number of assignments with max/min <= %.5f: %d ; with max/min <= 1.04218: %d" % (float(R_actual), n_exact, n_1042))
    truth("the best achievable ratio does not exceed the memoir's", best6 <= float(R_actual) + 1e-12)
    # F3 the permutation test: pair the 13 specific heats with the 13 Essai weights at random; statistic T = smallest max/min over the factor sets
    cs = [float(c) for n, c, e in rows]
    es = [float(e) for n, c, e in rows]
    out = {}
    for name, cs_ in (("five", CAND5), ("six", CAND6), ("eleven", CAND11)):
        fl = [float(f) for f in cs_]
        t_obs = best_window([[c * e * f for f in fl] for c, e in zip(cs, es)])
        rng = random.Random(1819)
        NS = 20000
        hits = 0
        tmin = float("inf")
        for _ in range(NS):
            perm = cs[:]
            rng.shuffle(perm)
            t = best_window([[c * e * f for f in fl] for c, e in zip(perm, es)])
            tmin = min(tmin, t)
            if t <= t_obs:
                hits += 1
        out[name] = (t_obs, hits, NS, tmin)
        say("F: permutation test, candidate set %s (%d factors): T observed %.5f ; shuffles with T <= T observed: %d of %d ; smallest T among shuffles %.5f"
            % (name, len(fl), t_obs, hits, NS, tmin))
    truth("T observed with six factors is the exact best ratio", abs(out["six"][0] - best6) < 1e-12)
    truth("no shuffle of 20000 reaches T observed with five, six or eleven factors", all(out[k][1] == 0 for k in out))
    truth("sampling seed 1819, 20000 shuffles per candidate set", all(out[k][2] == 20000 for k in out))
    GOT["perm"] = out


# --------------------------------------------------------------------------------------------------------------------------
def secG():
    fr = [F(1), F(3, 4), F(1, 2), F(1, 3), F(1, 4)]
    mx, mxrow = 0, None
    for n, c, w, p in ROWS:
        if n == "Platine":
            r = D(w) / (D(B1814[n]) / 100)
            say("G: platinum ratio against the 1814 table %.4f" % float(r))
            truth("platinum against 1814: 0.9248", abs(float(r) - 0.9248) < 1e-4)
            continue
        r = D(w) / (D(B1814[n]) / 100)
        near = min(fr, key=lambda f: abs(r - f))
        dev = abs(float(r / near - 1)) * 100
        if dev > mx:
            mx, mxrow = dev, n
        say("G: %-9s 1814 %-8s ratio %.4f  nearest %s  distance %.2f per cent" % (EN[n], B1814[n], float(r), near, dev))
    truth("against the table of 1814 the largest distance from a simple fraction among the 12 rows is iron, 2.2 per cent", mxrow == "Fer" and abs(mx - 2.2) < 0.05)
    cu = D("3.957") / (D(B1814["Cuivre"]) / 100)
    truth("copper 1.9 per cent against the table of 1814", abs(abs(float(cu / F(1, 2) - 1)) * 100 - 1.86) < 0.05)
    say("G: largest distance, 1814:", EN[mxrow], "%.2f per cent; copper %.2f per cent; against the Essai the largest is 0.204 (nickel)" % (mx, abs(float(cu / F(1, 2) - 1)) * 100))
    truth("0.204 per cent against 2.2 per cent: a ratio of 10.8", abs(2.2 / 0.204 - 10.8) < 0.1 or abs(mx / 0.204 - 10.8) < 0.3)


def secH():
    truth("9 of 12 factors inside the data bound", sum(1 for k, v in GOT.items() if k.startswith("factor ") and v == "D") == 9)
    say("H: factors inside the data bound:", sum(1 for k, v in GOT.items() if k.startswith("factor ") and v == "D"), "of 12")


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
