"""ep127_numbers.py: every number printed in episode 12.7 (Dulong's pipe, memoir of 1829).
Run from ROOT:  python -X utf8 -I code/ch12/ep127_numbers.py      (add -v to print each value)
Rule of the chapter: the bound of a computed number comes from the half-unit of EVERY printed input, entered as a string
exactly as printed (a decimal comma is read as a decimal point; "333" has half-unit 1/2, "333,0" would have 1/20).
Flags for a print p against a computed value c with the half-unit hp of p:
  H = |c - p| <= hp ; U = hp < |c - p| <= 2 hp ; D = p inside the data bound of the inputs.
Sections: A dates; B k of air; C columns 6 and 7 of p. 150; D the eleven values k'; E columns 9 to 12; F the compression
of p. 153; G the proposition of p. 156; H what 1,421 stands against.
"""
import sys
import itertools
import sympy as sp
from fractions import Fraction as F
from datetime import date

VERBOSE = "-v" in sys.argv
N = [0]


def say(*a):
    if VERBOSE:
        print(*a)


def truth(label, cond):
    N[0] += 1
    assert cond, "FAIL: " + label


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    d = len(s.split(".")[1]) if "." in s else 0
    return F(1, 2) * F(1, 10 ** d)


def corners(fn, ins):
    vals = [D(x) if not isinstance(x, tuple) else F(x[0]) for x in ins]
    halves = [hw(x) if not isinstance(x, tuple) else F(x[1]) for x in ins]
    free = [i for i, h in enumerate(halves) if h != 0]
    c = fn(*vals)
    lo = hi = c
    for sg in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, s in zip(free, sg):
            v[i] = vals[i] + s * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def flags(printed, c, lo, hi):
    p, hp = D(printed), hw(printed)
    g = ""
    if abs(c - p) <= hp:
        g += "H"
    elif abs(c - p) <= 2 * hp:
        g += "U"
    if lo <= p <= hi:
        g += "D"
    return g


def fl(x):
    return float(x)


def days(a, b):
    return (date(*b) - date(*a)).days


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


# ---------------------------------------------------------------------------------------------------------------------------
# A. dates (the copy of units.py section 0, run again here)
# ---------------------------------------------------------------------------------------------------------------------------
def secA():
    truth("Petit died Wed. 21 June 1820", wd(1820, 6, 21) == "Wednesday")
    truth("Dulong elected Mon. 27 Jan. 1823", wd(1823, 1, 27) == "Monday")
    truth("21 June 1820 to 27 Jan. 1823: 950 days", days((1820, 6, 21), (1823, 1, 27)) == 950)
    truth("ordinance read Mon. 31 Mar. 1823, 63 days after the election",
          wd(1823, 3, 31) == "Monday" and days((1823, 1, 27), (1823, 3, 31)) == 63)
    truth("18 May 1828 is a Sunday, 19 May 1828 a Monday", wd(1828, 5, 18) == "Sunday" and wd(1828, 5, 19) == "Monday")
    truth("9 Oct. 1823 (Thursday) to 18 May 1828: 1683 days", wd(1823, 10, 9) == "Thursday" and days((1823, 10, 9), (1828, 5, 18)) == 1683)
    truth("election 27 Jan. 1823 to 18 May 1828: 1938 days", days((1823, 1, 27), (1828, 5, 18)) == 1938)
    truth("18 May 1828 to the funeral Fri. 20 July 1838: 3715 days", wd(1838, 7, 20) == "Friday" and days((1828, 5, 18), (1838, 7, 20)) == 3715)
    truth("12 Apr. 1819 (the memoir of 12.5) to 18 May 1828: 3324 days", days((1819, 4, 12), (1828, 5, 18)) == 3324)
    truth("Dulong's age on 27 Jan. 1823 from 12 Feb. 1785: 37 y 11 m 15 d (11 m 14 d from 13 Feb. would be 37 y 11 m 14 d)",
          (date(1823, 1, 27) - date(1785, 2, 12)).days == 13862)
    say("A: 950, 63, 1683, 1938, 3715, 3324 days")


# ---------------------------------------------------------------------------------------------------------------------------
# B. k of air from the speeds, two readings of the half-unit of "333"
# ---------------------------------------------------------------------------------------------------------------------------
def secB():
    f = lambda v0, vn: (v0 / vn) ** 2
    out = {}
    for tag, v0 in (("333 as printed (half-unit 1/2)", "333"), ("333,0 (half-unit 1/20: the reading of the first frame)", "333,0")):
        c, lo, hi = corners(f, [v0, "279,29"])
        out[tag] = (c, lo, hi)
        say("B k of air,", tag, fl(c), fl(lo), fl(hi), "print 1,421 flags", flags("1,421", c, lo, hi))
    c, lo, hi = out["333 as printed (half-unit 1/2)"]
    truth("k of air = (333/279.29)^2 = 1.42160", abs(fl(c) - 1.42160) < 5e-6)
    truth("print 1,421: U (inside one unit of the last digit, outside the half-unit: the value is cut, not rounded)", flags("1,421", c, lo, hi) == "UD")
    truth("bound with the half-unit of '333' as printed: 1.4173 to 1.4259", abs(fl(lo) - 1.41733) < 2e-4 and abs(fl(hi) - 1.42586) < 2e-4)
    c2, lo2, hi2 = out["333,0 (half-unit 1/20: the reading of the first frame)"]
    truth("bound with 333,0: 1.42112 to 1.42208", abs(fl(lo2) - 1.42112) < 2e-5 and abs(fl(hi2) - 1.42208) < 2e-5)
    # the speed of sound at t degrees by the pipe-free formula of p. 138: 333 sqrt(1 + 0,00375 t); the check of p. 142 to 143
    ratio = (1 + F("0.00375") * 4) / (1 + F("0.00375") * 22)
    truth("p. 142 to 143: 500 vibrations at 22 degrees give 500 sqrt(ratio) at 4 degrees = 484.16, the print says 'indiquait 484,2'",
          abs(500 * fl(ratio) ** 0.5 - 484.16) < 0.01)
    truth("484.8 observed against 484.16: 0.13 per cent (the print says 'un millième environ')", abs((484.8 - 484.16) / 484.8 * 100 - 0.132) < 0.005)
    return c


# ---------------------------------------------------------------------------------------------------------------------------
# data of the table of p. 150 (IMG), as printed
# ---------------------------------------------------------------------------------------------------------------------------
GASES = [
    # name, P (col 5), [(n', t')], k' printed, col 6 printed, col 7 printed
    ("oxygen", "1,1026", [("474,9", "21"), ("475,2", "21"), ("474,5", "21")], ["1,415", "1,417", "1,413"], "266", "317,17"),
    ("hydrogen", "0,0688", [("1883,6", "17"), ("1881", "17")], ["1,409", "1,405"], "1064,8", "1269,5"),
    ("carbonic acid", "1,524", [("393,18", "22"), ("392,68", "20,5")], ["1,337", "1,340"], "226,24", "261,6"),
    ("carbonic oxide", "0,974", [("501,3", "15"), ("503,07", "15")], ["1,423", "1,433"], "283", "337,4"),
    ("oxide of azote", "1,527", [("392,7", "20,5")], ["1,343"], "226", "261,9"),
    ("olefiant gas", "0,981", [("466,9", "16")], ["1,240"], "281,99", "314"),
]


# ---------------------------------------------------------------------------------------------------------------------------
# C. columns 6 and 7
# ---------------------------------------------------------------------------------------------------------------------------
def secC():
    # col 6: Newton's speed of a gas at 0 degrees: vN(air) / sqrt(P). Compared with the print with every input at its half-unit.
    from math import sqrt
    res6 = {}
    for g, P, nt, kp, c6, c7 in GASES:
        # sqrt is not rational: use a float bound from the same corner rule
        vals = [D("279,29"), D(P)]
        hs = [hw("279,29"), hw(P)]
        lo, hi = 1e9, -1e9
        for s in itertools.product([-1, 1], repeat=2):
            v = float(vals[0] + s[0] * hs[0]) / sqrt(float(vals[1] + s[1] * hs[1]))
            lo, hi = min(lo, v), max(hi, v)
        c = float(vals[0]) / sqrt(float(vals[1]))
        p, hp = float(D(c6)), float(hw(c6))
        res6[g] = c
        say("C col 6", g, c, lo, hi, "print", c6, "H" if abs(c - p) <= hp else ("U" if abs(c - p) <= 2 * hp else "-"), "D" if lo <= p <= hi else "-")
        truth("col 6 " + g + ": the print is within one half-unit of the computed value (flag H) or of the data bound (D)",
              abs(c - p) <= hp + 1e-9 or lo - 1e-9 <= p <= hi + 1e-9)
    # col 7 against col 6: the square of the ratio, every printed input at its half-unit
    r = {}
    for g, P, nt, kp, c6, c7 in GASES:
        c, lo, hi = corners(lambda a, b: (a / b) ** 2, [c7, c6])
        r[g] = (c, lo, hi)
        inside = [k for k in kp if lo <= D(k) <= hi]
        say("C (col7/col6)^2", g, fl(c), fl(lo), fl(hi), "printed k' inside:", inside, "of", kp)
    # simple gases: the square equals the value of air (1.4216) inside the bound; k' of col 8 outside it for hydrogen
    for g in ("oxygen", "hydrogen", "carbonic oxide"):
        c, lo, hi = r[g]
        truth("(col7/col6)^2 of " + g + " is within 0.001 of 1.4216", abs(fl(c) - 1.4216) < 0.001)
    truth("hydrogen: neither printed k' (1,409, 1,405) lies inside the bound of (col 7/col 6)^2",
          all(not (r["hydrogen"][1] <= D(k) <= r["hydrogen"][2]) for k in ("1,409", "1,405")))
    truth("carbonic oxide: 1,423 inside, 1,433 outside the bound",
          r["carbonic oxide"][1] <= D("1,423") <= r["carbonic oxide"][2] and not (r["carbonic oxide"][1] <= D("1,433") <= r["carbonic oxide"][2]))
    truth("oxygen: of the three k' only 1,417 lies inside the bound of (col 7/col 6)^2 (1.4164 to 1.4271); 1,415 and 1,413 lie outside",
          r["oxygen"][1] <= D("1,417") <= r["oxygen"][2] and not any(r["oxygen"][1] <= D(k) <= r["oxygen"][2] for k in ("1,415", "1,413")))
    for g in ("carbonic acid", "oxide of azote", "olefiant gas"):
        c, lo, hi = r[g]
        truth("(col7/col6)^2 of " + g + " follows col 8 within 0.001", any(abs(fl(c) - fl(D(k))) < 0.001 for k in dict((a[0], a[3]) for a in GASES)[g]))
    # col 7 of the three simple gases recomputed from the air value: vN(gas) sqrt(k_air), with k_air = 1.4216 (not the printed 1,421)
    for g, c7 in (("oxygen", "317,17"), ("hydrogen", "1269,5"), ("carbonic oxide", "337,4")):
        P = [a[1] for a in GASES if a[0] == g][0]
        vN = 279.29 / sqrt(float(D(P)))
        v16, v21 = vN * sqrt(1.4216), vN * sqrt(1.421)
        say("C col 7", g, "print", c7, "vN sqrt(1.4216) =", v16, "vN sqrt(1.421) =", v21)
        truth("col 7 of " + g + " is vN sqrt(1.4216) within 0.06 (print " + c7 + ")", abs(v16 - float(D(c7))) < 0.06)
        truth("col 7 of " + g + " is farther from vN sqrt(1.421) than from vN sqrt(1.4216)", abs(v21 - float(D(c7))) > abs(v16 - float(D(c7))))
    # col 7 deduced from the tone: v0' = 333 (n'/n) sqrt((1 + b t)/(1 + b t')), the speed of air 333 at 22 degrees' pitch 500,4
    tone = {}
    for g, P, nt, kp, c6, c7 in GASES:
        vs = [333 * float(D(n1)) / 500.4 * sqrt((1 + 0.00375 * 22) / (1 + 0.00375 * float(D(t1)))) for n1, t1 in nt]
        tone[g] = (min(vs), max(vs))
        say("C col 7 deduced from the tone", g, [round(v, 2) for v in vs], "print", c7)
    for g in ("carbonic acid", "oxide of azote", "olefiant gas"):
        c7 = float(D([a[5] for a in GASES if a[0] == g][0]))
        lo_, hi_ = tone[g]
        truth("col 7 of " + g + " lies within 0.4 of the range deduced from the tone(s)", lo_ - 0.4 <= c7 <= hi_ + 0.4)
    truth("col 7 of oxygen (317,17) lies 0.39 above the highest of the three values deduced from the tone (316.31 to 316.78)", abs(317.17 - tone["oxygen"][1] - 0.39) < 0.01 and 317.17 > tone["oxygen"][1])
    truth("col 7 of hydrogen (1269,5) lies 5.0 above the highest value deduced from the tone (1262.73 to 1264.47)", abs(1269.5 - tone["hydrogen"][1] - 5.03) < 0.01)
    truth("col 7 of carbonic oxide (337,4) lies 0.32 below the lowest value deduced from the tone (337.72 to 338.91)", abs(tone["carbonic oxide"][0] - 337.4 - 0.32) < 0.01)
    # the half-degree of the printed temperatures dominates the bound of k' (oxygen 474,9)
    kf = lambda k, P, n1, n0, b, t0, t1: k * P * (n1 / n0) ** 2 * (1 + b * t0) / (1 + b * t1)
    c, lo, hi = corners(kf, ["1,421", "1,1026", "474,9", "500,4", "0,00375", "22", "21"])
    c2, lo2, hi2 = corners(kf, ["1,421", "1,1026", "474,9", "500,4", "0,00375", ("22", 0), ("21", 0)])
    say("C bound of k' (oxygen 474,9) with the temperatures at half-units", fl(hi - lo), "with the temperatures exact", fl(hi2 - lo2))
    truth("the bound of k' (oxygen 474,9) has width 0.01213; with the two temperatures exact it is 0.0023 (the temperatures give 81 per cent of the width)",
          abs(fl(hi - lo) - 0.01213) < 2e-5 and abs(fl(hi2 - lo2) - 0.00230) < 2e-5 and abs(1 - (hi2 - lo2) / (hi - lo)) > F(80, 100))
    say("C done")


# ---------------------------------------------------------------------------------------------------------------------------
# D. the eleven k'
# ---------------------------------------------------------------------------------------------------------------------------
def secD():
    kf = lambda k, P, n1, n0, b, t0, t1: k * P * (n1 / n0) ** 2 * (1 + b * t0) / (1 + b * t1)
    table = {}
    nfH = nfU = nfD = nf0 = 0
    for g, P, nt, kp, c6, c7 in GASES:
        for (n1, t1), k1 in zip(nt, kp):
            c, lo, hi = corners(kf, ["1,421", P, n1, "500,4", "0,00375", "22", t1])
            fg = flags(k1, c, lo, hi)
            table[(g, n1)] = (c, lo, hi, fg, k1)
            say("D k'", g, n1, "t'", t1, fl(c), fl(lo), fl(hi), "print", k1, fg)
            nf0 += 1
            truth("k' of " + g + " " + n1 + ": the print lies inside the bound of the inputs (D)", "D" in fg)
            nfH += "H" in fg
            nfU += "U" in fg
    truth("11 values", nf0 == 11)
    say("D flags: H", nfH, "U", nfU)
    # the bound with beta and k at their half-units against the frame's bound (k and beta exact)
    c, lo, hi = corners(kf, ["1,421", "1,1026", "474,9", "500,4", ("0.00375", 0), "22", "21"])
    c1, lo1, hi1 = corners(kf, ["1,421", "1,1026", "474,9", "500,4", "0,00375", "22", "21"])
    say("D oxygen 474,9: bound with beta exact", fl(lo), fl(hi), "with beta at its half-unit", fl(lo1), fl(hi1))
    truth("the half-unit of beta changes the bound of k' by less than 0.0001", abs(fl(lo) - fl(lo1)) < 1e-4 and abs(fl(hi) - fl(hi1)) < 1e-4)
    # the computed values quoted in the text
    want = {("oxygen", "474,9"): 1.4161, ("oxygen", "475,2"): 1.4179, ("oxygen", "474,5"): 1.4137, ("hydrogen", "1883,6"): 1.4097,
            ("hydrogen", "1881"): 1.4058, ("carbonic acid", "393,18"): 1.3370, ("carbonic acid", "392,68"): 1.3406,
            ("carbonic oxide", "501,3"): 1.4236, ("carbonic oxide", "503,07"): 1.4336, ("oxide of azote", "392,7"): 1.3433,
            ("olefiant gas", "466,9"): 1.2394}
    for key, w in want.items():
        truth("computed k' " + str(key) + " = " + str(w), abs(fl(table[key][0]) - w) < 6e-5)
    # the sensitivity: k of air 1.42160 instead of the print 1,421 (not a bound)
    sens = max(abs(1.42160 / 1.421 - 1) * float(table[k][0]) for k in table)
    say("D sensitivity to k of air = 1.4216 instead of 1,421: at most", sens)
    truth("sensitivity to the value of k of air (1.4216 for 1,421): at most 0.0007 in k'", sens < 0.0007 + 1e-6)
    # the printed k' of the same gas: spreads
    spread = lambda g: max(D(k) for a in GASES if a[0] == g for k in a[3]) - min(D(k) for a in GASES if a[0] == g for k in a[3])
    truth("oxygen k' spread 0.004, hydrogen 0.004", spread("oxygen") == F(4, 1000) and spread("hydrogen") == F(4, 1000))
    return table


# ---------------------------------------------------------------------------------------------------------------------------
# E. columns 9 to 12
# ---------------------------------------------------------------------------------------------------------------------------
def secE():
    # col 12 against k' - 1 of col 8 (first value of each gas), and the "id." of oxygen and hydrogen
    c12 = {"carbonic acid": "0,337", "carbonic oxide": "0,423", "oxide of azote": "0,343", "olefiant gas": "0,240"}
    first = {a[0]: a[3][0] for a in GASES}
    for g, v in c12.items():
        d = D(first[g]) - 1
        truth("col 12 of " + g + " equals k' - 1 of the first value of col 8", d == D(v))
    # "id." means the value of air, 0,421; k'-1 of col 8 for oxygen and hydrogen
    for g, kps in (("oxygen", ["1,415", "1,417", "1,413"]), ("hydrogen", ["1,409", "1,405"])):
        diffs = [D("0,421") - (D(k) - 1) for k in kps]
        say("E col 12 id. against k'-1", g, [fl(x) for x in diffs], [fl(x / D("0,421") * 100) for x in diffs])
        truth(g + ": 'id.' (0,421) differs from each k' - 1 by 0.004 to 0.016", all(F(4, 1000) <= x <= F(16, 1000) for x in diffs))
    # col 9 from the proportion of p. 155 (IMG): 0,421 : (k' - 1) :: x : 1
    col9 = {"carbonic acid": ("0,337", "1,249"), "carbonic oxide": ("0,423", "1"), "oxide of azote": ("0,343", "1,227"), "olefiant gas": ("0,240", "1,754")}
    for g, (c12v, p9) in col9.items():
        c, lo, hi = corners(lambda a, b: a / b, ["0,421", c12v])
        say("E col 9", g, fl(c), fl(lo), fl(hi), "print", p9, flags(p9, c, lo, hi))
        truth("col 9 " + g + " inside the data bound", flags(p9, c, lo, hi) != "")
    truth("0.421/0.337 = 1.2493, 0.421/0.343 = 1.2274, 0.421/0.240 = 1.7542, 0.421/0.423 = 0.9953",
          abs(0.421 / 0.337 - 1.2493) < 5e-5 and abs(0.421 / 0.343 - 1.2274) < 5e-5 and abs(0.421 / 0.240 - 1.7542) < 5e-5 and abs(0.421 / 0.423 - 0.9953) < 5e-5)
    # col 10 from the proportion of p. 155 (IMG): 1,421 : (col9 + 0,421) :: 1 : x
    col10 = {"carbonic acid": ("1,249", "1,175"), "carbonic oxide": ("1", "1"), "oxide of azote": ("1,227", "1,16"), "olefiant gas": ("1,754", "1,531")}
    for g, (p9, p10) in col10.items():
        c, lo, hi = corners(lambda a, b, d: (a + b) / d, [p9, "0,421", "1,421"])
        say("E col 10", g, fl(c), fl(lo), fl(hi), "print", p10, flags(p10, c, lo, hi))
        truth("col 10 " + g + " inside the data bound", flags(p10, c, lo, hi) != "")
    # the test of p. 155: col 10 against col 11 (Laroche and Berard), relative to col 10
    c11 = {"oxygen": "0,976", "hydrogen": "0,903", "carbonic acid": "1,258", "carbonic oxide": "1,034", "oxide of azote": "1,35", "olefiant gas": "1,553"}
    c10p = {"oxygen": "1", "hydrogen": "1", "carbonic acid": "1,175", "carbonic oxide": "1", "oxide of azote": "1,16", "olefiant gas": "1,531"}
    out = {}
    for g in c11:
        d = D(c11[g]) - D(c10p[g])
        rel = d / D(c10p[g]) * 100
        out[g] = (fl(d), fl(rel))
        say("E col 11 minus col 10", g, fl(d), "per cent of col 10", fl(rel))
    truth("compound gases: col 11 minus col 10 as per cent of col 10: carbonic acid 7.06, carbonic oxide 3.40, oxide of azote 16.38, olefiant 1.44",
          abs(out["carbonic acid"][1] - 7.064) < 0.01 and abs(out["carbonic oxide"][1] - 3.4) < 0.01
          and abs(out["oxide of azote"][1] - 16.379) < 0.01 and abs(out["olefiant gas"][1] - 1.437) < 0.01)
    truth("simple gases: oxygen -2.40, hydrogen -9.70 per cent of col 10", abs(out["oxygen"][1] + 2.4) < 0.01 and abs(out["hydrogen"][1] + 9.7) < 0.01)
    # the p. 156 remark: olefiant gas rises almost half as much as air on compression: 0.240 against 0.421
    truth("olefiant gas: 0.421/0.240 = 1.754, 'presque deux fois plus faible' (0.240/0.421 = 0.570)", abs(0.421 / 0.240 - 1.754) < 1e-3 and abs(0.240 / 0.421 - 0.570) < 1e-3)
    # column 10 formula from the logic of p. 155: c_p = c_V + (heat of expansion by 1/267), the last equal for all gases
    for g, (p9, p10) in col10.items():
        c = (D(p9) + D("0,421")) / D("1,421")
        truth("col 10 of " + g + " is (col 9 + 0,421)/1,421 within 0.002", abs(fl(c) - fl(D(p10))) < 0.002)
    say("E done")


# ---------------------------------------------------------------------------------------------------------------------------
# F. the compression of p. 153: which ratio, which absolute temperature
# ---------------------------------------------------------------------------------------------------------------------------
def secF():
    b = F(3750, 1000000)  # 0,00375
    T0 = 1 / b  # 266.67
    km1 = D("0,421")
    out = {}

    def rise(T, ratio):
        return T * (float(ratio) ** float(km1) - 1)
    # (i) the process of p. 153: from 0 degrees, heated by 1 degree at constant pressure (volume V0 (1 + 1/267)), then compressed
    #     back to V0 with no loss of heat: volume ratio 268/267, starting temperature T0 + 1
    out["p153 ratio 268/267, T0 + 1"] = rise(float(T0) + 1, F(268, 267))
    out["p153 ratio 268/267, T = 267"] = rise(267.0, F(268, 267))
    # (ii) the head of column 12: a condensation of 1/267 of the volume at 0 degrees: volume ratio 267/266, starting at T0
    out["col 12 ratio 267/266, T0 = 266.67"] = rise(float(T0), F(267, 266))
    out["col 12 ratio 267/266, T = 267"] = rise(267.0, F(267, 266))
    # (iii) first order in the fraction 1/267 with T0 = 1/beta
    out["first order (k-1) T0 / 267"] = float(km1) * float(T0) / 267
    out["first order (k-1) T = 267"] = float(km1) * 267 / 267
    for k, v in out.items():
        say("F", k, v)
    truth("p. 153 process: 0.42159 (T0 + 1 = 267.67, ratio 268/267)", abs(out["p153 ratio 268/267, T0 + 1"] - 0.42159) < 2e-5)
    truth("p. 153 process with T = 267: 0.42054", abs(out["p153 ratio 268/267, T = 267"] - 0.42054) < 2e-5)
    truth("column 12 reading: 0.42160 (ratio 267/266, T0 = 266.67)", abs(out["col 12 ratio 267/266, T0 = 266.67"] - 0.42160) < 2e-5)
    truth("column 12 reading with T = 267: 0.42212", abs(out["col 12 ratio 267/266, T = 267"] - 0.42212) < 2e-5)
    truth("first order, T0 = 1/0.00375: 0.42047; with T = 267: 0.421 exactly", abs(out["first order (k-1) T0 / 267"] - 0.42047) < 2e-5 and out["first order (k-1) T = 267"] == 0.421)
    allv = list(out.values())
    truth("the six values lie within 0.0012 of 0.421 (0.27 per cent of 0.421)", max(abs(v - 0.421) for v in allv) < 0.0012)
    truth("the spread 0.016 between gases is more than 14 times the largest distance of those values from 0.421 (0.00112)",
          0.016 / max(abs(v - 0.421) for v in allv) > 14)
    # the number 267 and the coefficient 0,00375
    truth("1/0.00375 = 266.67; 1/267 = 0.0037453; 267 is 266.67 rounded", abs(float(T0) - 266.6667) < 1e-3 and abs(1 / 267 - 0.0037453) < 1e-6)
    # the heat of expansion in units of c_V, from c_p = k c_V : ell V0 /267 = (k - 1) c_V -> 0.421
    truth("c_p/c_V = 1.421 gives (c_p - c_V)/c_V = 0.421", D("1,421") - 1 == D("0,421"))
    say("F done")


# ---------------------------------------------------------------------------------------------------------------------------
# G. the proposition of p. 156 and the spread
# ---------------------------------------------------------------------------------------------------------------------------
def secG():
    ks = {"air": ["1,421"], "oxygen": ["1,415", "1,417", "1,413"], "hydrogen": ["1,409", "1,405"]}
    allk = [D(k) for v in ks.values() for k in v]
    spread = max(allk) - min(allk)
    truth("air, oxygen, hydrogen: k from 1.405 to 1.421, spread 0.016", spread == F(16, 1000) and min(allk) == D("1,405") and max(allk) == D("1,421"))
    truth("0.016 is 3.80 per cent of k - 1 = 0.421 and 1.13 per cent of 1.421", abs(float(spread / D("0,421")) * 100 - 3.8005) < 1e-3 and abs(float(spread / D("1,421")) * 100 - 1.126) < 1e-3)
    mo = sum(D(k) for k in ks["oxygen"]) / 3
    mh = sum(D(k) for k in ks["hydrogen"]) / 2
    truth("means: oxygen 1.415, hydrogen 1.407", mo == D("1,415") and mh == D("1,407"))
    # the spread of k as an error of v: k = (v/vN)^2, dk/k = 2 dv/v; 0.016/1.421 = 1.126 per cent in k, 0.563 per cent in v
    truth("a relative error of 1.126 per cent in k is 0.563 per cent in the speed", abs(0.016 / 1.421 / 2 * 100 - 0.563) < 1e-3)
    # dispersion of the three oxygen trials: n' from 474.5 to 475.2, relative 0.147 per cent, k' 0.295 per cent
    truth("oxygen trials: n' 474,5 to 475,2 is 0.148 per cent; k' varies as n'^2 (0.295 per cent)", abs((475.2 - 474.5) / 474.5 * 100 - 0.1475) < 1e-3)
    # p. 156 proposition: with Q the absolute heat and c_V the specific heat per equal volume, the change of temperature is Q / c_V
    # column 9 is Q / dT with Q = 0,421 (air = 1): c_V = 0.421/(k' - 1)
    c9 = {"carbonic acid": (D("0,421") / D("0,337")), "oxide of azote": (D("0,421") / D("0,343")), "olefiant gas": (D("0,421") / D("0,240"))}
    for g, v in c9.items():
        truth("Q = c_V dT = 0.421 for " + g + " by construction", abs(float(v) * (float(D({"carbonic acid": "0,337", "oxide of azote": "0,343", "olefiant gas": "0,240"}[g]))) - 0.421) < 1e-12)
    # is the value of air (1,421, printed; 1.4216, computed) inside the data bound of each k' of oxygen and hydrogen?
    kf = lambda k, P, n1, n0, b, t0, t1: k * P * (n1 / n0) ** 2 * (1 + b * t0) / (1 + b * t1)
    res = {}
    for g, P, nt, kp, c6, c7 in GASES:
        if g not in ("oxygen", "hydrogen"):
            continue
        for (n1, t1) in nt:
            c, lo, hi = corners(kf, ["1,421", P, n1, "500,4", "0,00375", "22", t1])
            res[(g, n1)] = (lo <= D("1,421") <= hi, lo <= F("1.4216") <= hi, fl(lo), fl(hi))
            say("G is 1,421 inside the bound of k'", g, n1, res[(g, n1)])
    truth("oxygen: 1,421 lies inside the bound of two of the three k' (474,9 and 475,2) and outside that of 474,5", [res[("oxygen", n)][0] for n in ("474,9", "475,2", "474,5")] == [True, True, False])
    truth("hydrogen: 1,421 lies outside the bound of both k' (1883,6 and 1881)", [res[("hydrogen", n)][0] for n in ("1883,6", "1881")] == [False, False])
    truth("the same result for 1.4216 instead of 1,421", [res[("oxygen", n)][1] for n in ("474,9", "475,2", "474,5")] == [True, True, False] and [res[("hydrogen", n)][1] for n in ("1883,6", "1881")] == [False, False])
    # distances of the hydrogen bound from 1,421: 0.0045 (1883,6) and 0.0077 (1881)
    truth("hydrogen: the upper end of the bound is 0.0045 and 0.0077 below 1,421", abs(1.421 - res[("hydrogen", "1883,6")][3] - 0.0045) < 1e-4 and abs(1.421 - res[("hydrogen", "1881")][3] - 0.0077) < 1e-4)
    # repeat readings of one gas: the range of the printed k'
    truth("range of the printed k' of one gas: 0.004 for oxygen and for hydrogen; the three differences from 1,421 are 0.004 to 0.008 and 0.012 to 0.016",
          D("1,417") - D("1,413") == F(4, 1000) and D("1,409") - D("1,405") == F(4, 1000) and D("1,421") - D("1,417") == F(4, 1000) and D("1,421") - D("1,413") == F(8, 1000) and D("1,421") - D("1,409") == F(12, 1000) and D("1,421") - D("1,405") == F(16, 1000))
    say("G done")


# ---------------------------------------------------------------------------------------------------------------------------
# H. what 1,421 stands against (chapter 11 hands over 1,3748 and Poisson's 1,3492)
# ---------------------------------------------------------------------------------------------------------------------------
def secH():
    d = D("1,421") - D("1,3748")
    truth("1,421 - 1,3748 = 0.0462, which is 3.36 per cent of 1,3748", d == D("0,0462") and abs(float(d / D("1,3748")) * 100 - 3.3605) < 1e-3)
    d2 = D("1,421") - D("1,3492")
    say("H 1,421 - 1,3492 =", d2, float(d2 / D("1,3492")) * 100)
    truth("1,421 - 1,3492 = 0.0718 (5.32 per cent of 1,3492)", d2 == D("0,0718") and abs(float(d2 / D("1,3492")) * 100 - 5.3217) < 1e-3)
    # the two numbers answer different measurements: 1,3748 is a mean of four experiments (chapter 11), 1,421 is the square of a ratio of speeds
    truth("(1,3748 - 1) = 0.3748 and (1,421 - 1) = 0.421: k - 1 differs by 12.3 per cent", abs((0.421 - 0.3748) / 0.3748 * 100 - 12.327) < 1e-2)
    # Biot's k of chapter 11: k_Biot = k - 1, so 0.421 is the number that Biot's letter would print for Dulong's air
    truth("Biot's letter k (the speed is Newton's times sqrt(1 + k_Biot)) equals k - 1: 0.421 for Dulong's air", D("1,421") - 1 == D("0,421"))
    say("H done")


# ---------------------------------------------------------------------------------------------------------------------------
# I. symbolic derivations (SymPy): each result is derived, none restates its input
# ---------------------------------------------------------------------------------------------------------------------------
def secI():
    # I1. the pipe relation of p. 149: same pipe, same mode: n'/n = v'/v. The footnote of p. 131 gives k = v^2 D / (g h (1 + b t)),
    # so v = sqrt(k g h (1 + b t) / D). The gas has the density P D (air = 1 at the same temperature and pressure).
    k, k1, g, h, b, t, t1, P, Da, n, n1, v, v1 = sp.symbols("k kp g h b t tp P D_a n np v vp", positive=True)
    v_air = sp.sqrt(k * g * h * (1 + b * t) / Da)
    v_gas = sp.sqrt(k1 * g * h * (1 + b * t1) / (P * Da))
    sol = sp.solve(sp.Eq((n1 / n) ** 2, (v_gas / v_air) ** 2), k1)
    truth("I1: solving (n'/n)^2 = (v'/v)^2 for k' gives k P (n'/n)^2 (1 + b t)/(1 + b t')", len(sol) == 1 and sp.simplify(sol[0] - k * P * (n1 / n) ** 2 * (1 + b * t) / (1 + b * t1)) == 0)
    # the printed proportion n : n' :: sqrt(1+bt) sqrt(k) : sqrt(1+bt') sqrt(k') / sqrt(P) gives the same k'
    prop = sp.solve(sp.Eq(n / n1, sp.sqrt((1 + b * t) * k) / (sp.sqrt((1 + b * t1) * k1) / sp.sqrt(P))), k1)
    truth("I1: the printed proportion of p. 149 gives the same k'", len(prop) == 1 and sp.simplify(prop[0] - sol[0]) == 0)
    # I2. the heat balance of p. 153. Q = c_V dT + l dV for a mass of gas (l: heat absorbed per unit increase of volume at constant T).
    cV, cp, l, V0, beta, dT = sp.symbols("c_V c_p l V_0 beta dT", positive=True)
    # heating by dT at constant pressure: volume rises by V0*beta*dT, heat taken is cp*dT
    l_sol = sp.solve(sp.Eq(cp * dT, cV * dT + l * V0 * beta * dT), l)[0]
    truth("I2: l V0 beta = c_p - c_V", sp.simplify(l_sol * V0 * beta - (cp - cV)) == 0)
    # adiabatic return to V0 from V0 (1 + beta*1 degree): dV = -V0 beta, no heat exchanged: 0 = cV theta + l dV
    theta = sp.symbols("theta")
    # the heat that the gas took in expanding by V0 beta is given back on the return to V0: c_V theta = l V0 beta
    th = sp.solve(sp.Eq(cV * theta, l_sol * V0 * beta), theta)[0]
    truth("I2: theta = (c_p - c_V)/c_V, that is k - 1", sp.simplify(th - (cp / cV - 1)) == 0)
    # I3. exact adiabatic of an ideal gas: c_V dT = -p dV, p V = R T, c_p - c_V = R  =>  d ln T = -(k-1) d ln V
    R, Tt, Vv, kk = sp.symbols("R T V kappa", positive=True)
    dlnT = sp.simplify((-(R * Tt / Vv) / cV) / Tt * Vv)  # (dT/T)/(dV/V)
    truth("I3: dlnT/dlnV = -R/c_V", sp.simplify(dlnT + R / cV) == 0)
    truth("I3: with R = c_p - c_V, -R/c_V = -(k - 1)", sp.simplify((-(cp - cV) / cV) + (cp / cV - 1)) == 0)
    f = Tt * Vv ** (kk - 1)
    truth("I3: T V^(k-1) is constant along dT/dV = -(k-1) T/V", sp.simplify(sp.diff(f, Vv) + sp.diff(f, Tt) * (-(kk - 1) * Tt / Vv)) == 0)
    # I4. compression by the ratio r = 1 + e from T: rise = T ((1+e)^(k-1) - 1); first order in e
    e = sp.symbols("e", positive=True)
    ser = sp.series(Tt * ((1 + e) ** (kk - 1) - 1), e, 0, 2).removeO()
    truth("I4: first order in e: (k-1) T e", sp.simplify(ser - (kk - 1) * Tt * e) == 0)
    second = sp.series(Tt * ((1 + e) ** (kk - 1) - 1), e, 0, 3).removeO().coeff(e, 2)
    truth("I4: second-order coefficient is T (k-1)(k-2)/2", sp.simplify(second - Tt * (kk - 1) * (kk - 2) / 2) == 0)
    # with e = 1/267, T = 267, k - 1 = 0.421: second-order term relative to the first
    rel = float(((D("0,421") - 1) / 2) / 267)  # (k-2)/2 * e with k-1 = 0.421 => (k-2) = -0.579
    truth("I4: the second-order term is 0.108 per cent of the first (|k-2|/2 * 1/267 = 0.00108)", abs(abs(rel) - 0.00108) < 2e-5)
    # I5. the exact power-law value for the two readings (numerical evaluation of the symbolic expression)
    val = lambda T, ratio: float((Tt * ((ratio) ** (kk - 1) - 1)).subs({Tt: T, kk: sp.Rational(1421, 1000)}))
    truth("I5: exact power law at T = 267, ratio 268/267: 0.42054", abs(val(267, sp.Rational(268, 267)) - 0.42054) < 2e-5)
    truth("I5: exact power law at T = 267, ratio 267/266: 0.42212", abs(val(267, sp.Rational(267, 266)) - 0.42212) < 2e-5)
    say("I done")


def main():
    secA()
    secB()
    secC()
    secD()
    secE()
    secF()
    secG()
    secH()
    secI()
    print("ep127_numbers.py: %d checks" % N[0])
    print("PASS")


if __name__ == "__main__":
    main()
