"""code/ch09/ep95_mixing.py -- episode 9.5, Dalton's paper on the atmosphere (read 12 Nov. 1802) and on diffusion (read 28 Jan. 1803),
Memoirs of the Manchester Society, 2nd series, vol. 1 (1805), pp. 244 to 270.
Standalone (Fractions, SymPy, the standard library). Every number printed in ch09/ep95.md comes from here. Sections (named in the md comments):
  §A dates, weekdays, intervals                  §B the two proportions of nitrous gas: residues, shares, the model N = 36(1 + x) (SymPy)
  §C hydrogen and water (the measures and the weight)     §D the force of vapour in the atmosphere
  §E Tables I and II and the oxygen at Mount Blanc        §F the experiments of diffusion, pp. 261 to 263
  §G lint of ch09/ep95.md (body, notes, tags, markers, code comments)
Method of the bounds (method d): the half of the last printed unit of each raw printed datum, taken at the corners of the box.
A range over a premise (the scale height of the air, the reading of "79 or 80") is a sensitivity and is never called a bound.
Run from the book folder: python -X utf8 -I code/ch09/ep95_mixing.py   (prints values, then PASS)
"""
import calendar
import itertools
import math
import os
import re
from datetime import date
from fractions import Fraction as F

import sympy as sp

MD = "ch09/ep95.md"
SELF = "code/ch09/ep95_mixing.py"
SECTIONS = set("ABCDEFG")
LOW, HIGH = 190, 229


def say(s):
    print(s)


def sf(x, n=4):
    """x rounded to n significant digits (as a float)"""
    return float(f"{float(x):.{n}g}")


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def days(a, b):
    return (date(*b) - date(*a)).days


def corners(fn, centers, halves):
    vals = []
    for s in itertools.product([-1, 1], repeat=len(centers)):
        vals.append(fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]))
    return min(vals), max(vals)


# ------------------------------------------------------------------ §A
def sec_a():
    say("§A dates")
    for (y, m, d), w in [((1802, 11, 12), "Friday"), ((1803, 1, 28), "Friday"), ((1803, 1, 13), "Thursday"),
                         ((1803, 10, 21), "Friday"), ((1802, 12, 23), "Thursday")]:
        assert wd(y, m, d) == w, (y, m, d)
        say(f"  {d} {calendar.month_name[m]} {y} is a {w}")
    dd = {"12 Nov 1802 to 28 Jan 1803": days((1802, 11, 12), (1803, 1, 28)),
          "13 Jan 1803 to 28 Jan 1803": days((1803, 1, 13), (1803, 1, 28)),
          "28 Jan 1803 to 21 Oct 1803": days((1803, 1, 28), (1803, 10, 21)),
          "23 Dec 1802 to 28 Jan 1803": days((1802, 12, 23), (1803, 1, 28)),
          "12 Nov 1802 to 1 Jul 1804": days((1802, 11, 12), (1804, 7, 1)),
          "12 Nov 1802 to 31 Jul 1804": days((1802, 11, 12), (1804, 7, 31))}
    assert dd == {"12 Nov 1802 to 28 Jan 1803": 77, "13 Jan 1803 to 28 Jan 1803": 15, "28 Jan 1803 to 21 Oct 1803": 266,
                  "23 Dec 1802 to 28 Jan 1803": 36, "12 Nov 1802 to 1 Jul 1804": 597, "12 Nov 1802 to 31 Jul 1804": 627}
    for k, v in dd.items():
        say(f"  {k}: {v} days")
    # (9.201): the three readings of the volume
    assert 77 + 266 == days((1802, 11, 12), (1803, 10, 21)) == 343
    say("  12 Nov 1802 to 21 Oct 1803: 77 + 266 = 343 days")
    # July 1804 is 20 months after November 1802
    assert (1804 * 12 + 7) - (1802 * 12 + 11) == 20
    say("  Nov. 1802 to July 1804: 20 months (the footnote of p. 258 is later than the reading)")


# ------------------------------------------------------------------ §B
def sec_b():
    say("§B two proportions of nitrous gas")
    air, O = 100, 21
    # p. 249 art. 2 and p. 250: 100 air + 36 nitrous gas -> 79 or 80
    for res in (79, 80):
        loss = air + 36 - res
        say(f"  36 case, residue {res}: loss {loss}; oxygen share of the loss 21/{loss} = {F(O, loss)} = {sf(F(O, loss), 4)}")
    assert F(21, 57) == F(7, 19) and F(21, 56) == F(3, 8)
    mid = F(159, 2)
    loss_mid = air + 36 - mid
    assert loss_mid == F(113, 2) and F(O) / loss_mid == F(42, 113)
    say(f"  36 case, residue 79.5 (this book's midpoint, not printed): loss 56.5; share 42/113 = {sf(F(42, 113), 4)}")
    say(f"  sensitivity of the share over the reading of 79 or 80: {sf(F(7, 19), 4)} to {sf(F(3, 8), 4)} (a range over a premise, not a bound)")
    say(f"  p. 251 prints 7/19; 57 x 7/19 = {57 * F(7, 19)} measures of oxygen in the loss")
    assert 57 * F(7, 19) == 21
    # 72 case
    assert 2 * 36 == 72
    for res in (79, 80):
        loss = air + 72 - res
        say(f"  72 case, residue {res}: loss {loss}; share 21/{loss} = {sf(F(O, loss), 4)}")
    assert F(21, 93) == F(7, 31) and F(21, 92) == F(21, 92)
    l72 = air + 72 - F(159, 2)
    assert l72 == F(185, 2) and F(21) / l72 == F(42, 185)
    say(f"  72 case, residue 79.5: loss 92.5; share 42/185 = {sf(F(42, 185), 4)}")
    # nitrous gas per measure of oxygen
    u1, u2 = F(36, 21), F(72, 21)
    assert u1 == F(12, 7) and u2 == F(24, 7)
    say(f"  nitrous gas per measure of oxygen: 36/21 = 12/7 = {sf(u1, 4)}; 72/21 = 24/7 = {sf(u2, 4)}")
    foot = F(7, 2)
    say(f"  p. 272 footnote: 3 1/2 of nitrous gas per measure of oxygen; 3.5 - 24/7 = {foot - u2} = {sf(foot - u2, 3)}")
    assert foot - u2 == F(1, 14)
    say("  if one portion were 1 measure per measure of oxygen: 21 and 42; then 36 - 21 = 15 and 72 - 42 = 30 would be left over (the print gives 36 and 72)")
    assert (36 - 21, 72 - 42) == (15, 30)
    # the half-unit boxes
    lo, hi = corners(lambda a, b: min(a, b), [F(79), F(80)], [F(1, 2), F(1, 2)])
    assert lo == F(157, 2) and max(F(79) + F(1, 2), F(80) + F(1, 2)) == F(161, 2)
    say("  residue 'printed 79 or 80': half-unit box 78.5 to 80.5")
    rlo, rhi = corners(lambda o: air - o, [F(21)], [F(1, 2)])
    assert (rlo, rhi) == (F(157, 2), F(159, 2))
    say(f"  residue of the model, 100 - 21, over the half unit of the printed 21: {float(rlo)} to {float(rhi)}; the print's box 78.5 to 80.5 overlaps it on 78.5 to 79.5")
    # SymPy: the model N = 36 (1 + x), residue independent of x
    x, N = sp.symbols("x N", nonnegative=True)
    u = sp.Rational(12, 7)
    Nx = sp.simplify(21 * u * ((1 - x) + 2 * x))
    assert sp.simplify(Nx - 36 * (1 + x)) == 0
    residue = sp.simplify(100 + Nx - (21 + Nx))
    assert residue == 79
    share = 21 / (21 + Nx)
    s0, s1 = sp.nsimplify(share.subs(x, 0)), sp.nsimplify(share.subs(x, 1))
    assert s0 == sp.Rational(7, 19) and s1 == sp.Rational(7, 31)
    assert sp.diff(share, x).subs(x, sp.Rational(1, 2)) < 0
    say(f"  SymPy: N = 36(1 + x) from {Nx}; residue 100 + N - (21 + N) = {residue} for every x; share 21/(21 + N) = {s0} at x = 0 and {s1} at x = 1 ({sf(float(s1), 4)}); it falls as x rises")
    say(f"  N at x = 0, 1/2, 1: {Nx.subs(x, 0)}, {Nx.subs(x, sp.Rational(1, 2))}, {Nx.subs(x, 1)}")


# ------------------------------------------------------------------ §C
def sec_c():
    say("§C hydrogen and water")
    assert 100 + 60 - 100 == 60 and 60 - 21 == 39
    say("  p. 251 to 252: 100 air + 60 hydrogen leave 100 after the explosion: loss 60 = 21 oxygen + 39 hydrogen")
    h = F(185, 100) * 21
    assert h == F("38.85")
    say(f"  185 per 100 of oxygen x 21 = {float(h)} (printed 39); Monge 196 x .21 = {float(F(196, 100) * 21)}; Davy 192 x .21 = {float(F(192, 100) * 21)}")
    assert F(196, 100) * 21 == F("41.16") and F(192, 100) * 21 == F("40.32")
    lo, hi = corners(lambda a, b: a * b / 100, [F(185), F(21)], [F(1, 2), F(1, 2)])
    say(f"  185 x 21 / 100 over the half units of the printed 185 and 21: {sf(lo, 4)} to {sf(hi, 4)}; the printed 39 is inside it")
    assert lo < 39 < hi and (sf(lo, 4), sf(hi, 4)) == (37.82, 39.88)
    # footnote p. 255
    gO, gH = F("1.127"), F("0.077")
    wO, wH = 100 * gO, 185 * gH
    assert (wO, wH) == (F("112.7"), F("14.245"))
    share = 100 * wH / (wO + wH)
    say(f"  weight of 100 measures of oxygen {float(wO)}, of 185 measures of hydrogen {float(wH)}; hydrogen per 100 of water by weight {sf(share, 4)} (printed 11; box 10.5 to 11.5)")
    assert F(21, 2) < share < F(23, 2) and round(float(share), 2) == 11.22
    sg85 = F(15, 85) * wO / 185
    sg65 = F(15, 65) * wO / 185
    say(f"  specific gravity of hydrogen that 15 to 85 by weight needs with 185 measures: {sf(sg85, 4)} against .077 (ratio {sf(sg85 / gH, 3)}); with 65 in place of 85: {sf(sg65, 4)}")
    assert round(float(sg85), 4) == 0.1075 and round(float(sg85 / gH), 2) == 1.40 and round(float(sg65), 4) == 0.1406


# ------------------------------------------------------------------ §D
E55, E64 = F("0.443"), F("0.597")   # inches of mercury: .443 printed on p. 253; .597 is the table at 64 F


def sec_d():
    say("§D the force of vapour in the atmosphere")
    v = E64 * 54
    assert v == F("32.238")
    say(f"  table at 64 F {float(E64)} x 54 = {float(v)} inches; 1/54 of 29.5 is {sf(F(295, 540), 4)} and of 30 is {sf(F(30, 54), 4)} inches")
    assert round(29.5 / 54, 4) == 0.5463 and round(30 / 54, 4) == 0.5556
    say(f"  .597 / 29.5 = 1/{sf(29.5 / float(E64), 4)}; .597 / 30 = 1/{sf(30 / float(E64), 4)}")
    a, b = 29.5 / float(E64), 30 / float(E64)
    assert round(a, 2) == 49.41 and round(b, 2) == 50.25
    over30, over295 = float(E64) * 54 / 30 - 1, float(E64) * 54 / 29.5 - 1
    say(f"  .597 against 1/54 of 30 inches: {over30 * 100:.1f} per cent above; against 1/54 of 29.5 inches: {over295 * 100:.1f} per cent above")
    assert (round(over30 * 100, 1), round(over295 * 100, 1)) == (7.5, 9.3)
    r30, r295 = 30 / float(E55), 29.5 / float(E55)
    say(f"  table at 55 F {float(E55)}: 30/.443 = {r30:.2f} and 29.5/.443 = {r295:.2f} (printed 'nearly 1/70')")
    assert round(r30, 2) == 67.72 and round(r295, 2) == 66.59
    lo, hi = corners(lambda e: 30 / e, [float(E55)], [0.0005])
    say(f"  30/e over the half unit of the printed .443 (.4425 to .4435): {lo:.2f} to {hi:.2f}")
    assert (round(lo, 2), round(hi, 2)) == (67.64, 67.80)
    say(f"  70 against 67.72: {sf((70 - r30) / 70 * 100, 3)} per cent")
    assert round((70 - r30) / 70 * 100, 1) == 3.3
    say(f"  .443 of 30 inches is {sf(float(E55) / 30 * 100, 3)} per cent")


# ------------------------------------------------------------------ §E
def sec_e():
    say("§E Tables I and II and Mount Blanc")
    force = {"azotic": F("23.36"), "oxygenous": F("6.18"), "aqueous": F("0.44"), "carbonic": F("0.02")}
    sg = {"azotic": F("0.966"), "oxygenous": F("1.127"), "aqueous": F("0.7"), "carbonic": F("1.5")}
    assert sum(force.values()) == 30
    say("  Table I: 23.36 + 6.18 + .44 + .02 = 30.00")
    w = {k: force[k] * sg[k] for k in force}
    tot = sum(w.values())
    assert (w["azotic"], w["oxygenous"], w["aqueous"], w["carbonic"], tot) == (F("22.56576"), F("6.96486"), F("0.308"), F("0.03"), F("29.86862"))
    say(f"  Table II weights: {float(w['azotic'])}, {float(w['oxygenous'])}, {float(w['aqueous'])}, {float(w['carbonic'])}; total {float(tot)}")
    printed = {"azotic": F("75.55"), "oxygenous": F("23.32"), "aqueous": F("1.03"), "carbonic": F("0.10")}
    assert sum(printed.values()) == 100
    for k in force:
        pc = 100 * w[k] / tot
        assert abs(pc - printed[k]) <= F(1, 200), k
        say(f"    {k}: {sf(pc, 5)} per cent against the printed {float(printed[k])}")
    dry = 30 - F("0.44") - F("0.02")
    assert dry == F("29.54")
    ox = F("6.18") / dry
    assert dry - F("6.18") == F("23.36") and F("0.21") * dry == F("6.2034")
    say(f"  dry air {float(dry)} - 6.18 = {float(dry - F('6.18'))} (the printed azotic 23.36); .21 x {float(dry)} = {float(F('0.21') * dry)}")
    say(f"  oxygen by pressure: 6.18/30 = {sf(F('6.18') / 30 * 100, 4)} per cent of 30 inches; 6.18/{float(dry)} = {sf(ox * 100, 4)} per cent of the dry air; 21/100 of 30 = {float(F(21, 100) * 30)}")
    assert F(21, 100) * 30 == F("6.3") and round(float(ox) * 100, 2) == 20.92
    lo, hi = corners(lambda o, e, c: o / (30 - e - c), [F("6.18"), F("0.44"), F("0.02")], [F(1, 200)] * 3)
    say(f"  6.18/(30 - .44 - .02) over the half units of the three printed inputs: {sf(lo * 100, 4)} to {sf(hi * 100, 4)} per cent; the printed 21 has the box 20.5 to 21.5")
    assert 20.5 < float(lo) * 100 and float(hi) * 100 < 21.5 and (sf(lo * 100, 4), sf(hi * 100, 4)) == (20.9, 20.94)
    assert F("1.127") / F("0.966") == F(7, 6)
    say("  1.127/.966 = 7/6 exactly (printed 'as 7 to 6 nearly')")
    mix = F(21, 100) * sg["oxygenous"] + F(79, 100) * sg["azotic"]
    assert mix == F("0.99981")
    say(f"  .21 x 1.127 + .79 x .966 = {float(mix)} (printed: 'exactly the same specific gravity as the atmosphere')")
    # Mount Blanc: independent atmospheres, density of a gas falls as exp(-gamma h / K)
    gO, gN, hh = 1.127, 0.966, 3.0
    res = {}
    for K in (5.0, 5.2, 5.5):
        R = (21 / 79) * math.exp(-(gO - gN) * hh / K)
        res[K] = 100 * R / (1 + R)
        say(f"  height 3 miles, K = {K} miles: oxygen {res[K]:.2f} in 100 (printed 'nearly as 20 to 80')")
    assert tuple(round(res[K], 2) for K in (5.0, 5.2, 5.5)) == (19.44, 19.5, 19.58)
    say(f"  largest distance from 20 over the three: {20 - min(res.values()):.2f}; a sensitivity to K, which is not in the print")
    # source of the trial values of K (modern premise): H = R T / (M g), dry air M = 0.02897 kg/mol, g = 9.807 m/s^2, R = 8.314 J/(mol K), 1 mile = 1609.344 m
    Hmile = lambda T: 8.314 * T / (0.02897 * 9.807) / 1609.344
    assert tuple(round(Hmile(T), 1) for T in (275, 286, 302)) == (5.0, 5.2, 5.5), [Hmile(T) for T in (275, 286, 302)]
    say("  K = R T / (M g) = 5.0, 5.2, 5.5 miles for T = 275, 286, 302 K (modern values, an assumption of this book)")
    assert round(20 - min(res.values()), 2) == 0.56
    # SymPy: the formula of the ratio
    h, K, a, b = sp.symbols("h K a b", positive=True)
    R = sp.Rational(21, 79) * sp.exp(-(a - b) * h / K)
    assert sp.simplify(R.subs(h, 0) - sp.Rational(21, 79)) == 0
    say("  SymPy: the ratio of oxygen to azote is 21/79 at h = 0 and falls as exp(-(gamma_O - gamma_N) h / K)")


# ------------------------------------------------------------------ §F
def sec_f():
    say("§F diffusion, pp. 261 to 263")
    assert F(10) / F(1, 20) == 200 and F(30) / F(1, 3) == 90
    say("  tubes: 10 inches with bore 1/20 inch: 200 bores long; 30 inches with bore 1/3 inch: 90 bores long")
    up, un = F(1, 3), F(2, 3)
    assert up + un == 1
    say("  exp. 3 (3 1/2 hours = 210 minutes): common air in the upper 1/3 and in the under 2/3: 1/3 + 2/3 = 1 phial of common air")
    assert F(7, 2) * 60 == 210
    start, end = F(3, 4), F(1, 5) + F(1, 2)
    assert start - end == F(1, 20) and end == F(7, 10)
    say("  exp. 4 (3 hours): oxygenous gas 3/4 in the under at the start; 1/5 in the upper and about 1/2 in the under after: 1/5 + 1/2 = 7/10, which is 1/20 short of 3/4")
    assert start / 2 == F(3, 8)
    say("  full diffusion of 3/4 of a phial of oxygenous gas would give 3/8 of a phial in each")
    d = F("1.67") - F("1.66")
    lo, hi = corners(lambda p, q: p - q, [F("1.67"), F("1.66")], [F(1, 200), F(1, 200)])
    assert d == F(1, 100) and (lo, hi) == (F(0), F(1, 50))
    say(f"  exp. 5 (15 hours = {15 * 60} minutes): 1.67 and 1.66, difference {float(d)}; over the half unit 0.005 of each: {float(lo)} to {float(hi)}")
    say(f"  that is 0 to {sf(hi / F('1.665') * 100, 3)} per cent of the mean 1.665")
    assert round(float(hi / F("1.665") * 100), 2) == 1.20
    assert 15 * 60 == 900
    say(f"  900 minutes against 210 minutes: ratio {sf(F(900, 210), 4)}")


# ------------------------------------------------------------------ §G
INTERNAL = re.compile(
    r"REPORT \d|CH0\d-|[Ll]edger|LEDGER|LIVES|EVIDENCE|Annex [AB]|design 3\.|BOOK-DESIGN|BOOK-SPEC|main agent|this writer|the writer of this|"
    r"\bframe\b|\bFrame\b|\btie T\d|\bT-[A-Z]\d|\bT4-\d|(?<![:/])\bT\d{1,2}\b(?!-)|\bL-[A-Z]\d|\d:L-|E-line|\.py\b|decision \d|page map|page-map|working list|life sheet|lives sheet|"
    r"\(Part \d\)|\bPart [1-4]\b|\bstep \d|\bin this step|of this step|plan's|\bplan (?:dates|wrote|says|gives)|\bthe plan\b|\bbrief\b|\bagent\b|record's table|"
    r"the report of this|of the report\b|\bthe report(?:'s)?\b|\bscript\b|units\.py|\bW2\b")
NAMES_UP = re.compile(r"EVIDENCE|REPORT|\bPART\b|LEDGER|LIVES|Evidence row")
NAMES_LO = re.compile(r"\bplan\b|\bframe\b|\bstep\b|\bagent\b|\bbrief\b|\boutline\b|record read|date to re-read", re.I)
NOTE_INTERNAL = re.compile(
    r"EVIDENCE|REPORT \d|LEDGER|[Ll]edger|LIVES|\bframe\b|\bFrame\b|E-line|main agent|\bstep [0-9]|\bW[12]\b|search tool|search result|"
    r"\bthe plan\b|lives report|this stage|previous stage|in this session|an earlier session")
NOTE_TYPE = re.compile(r"\b[Tt]ypes? [DRH]\b|\b[Tt]ypes?: [DRH]\b|Not a claim about the past")
FORBID = re.compile(r"partial pressure|Dalton's law|Dalton\u2019s law|atomic weight|Charles's law|Charles\u2019s law|first case of multiple proportions|\batoms?\b|Henry's law|Henry\u2019s law")
QUOTED = re.compile(r"\u201c[^\u201d]*\u201d|\"[^\"]*\"")


def sec_g():
    say("§G lint of " + MD)
    if not os.path.exists(MD):
        say("  (the md file does not exist yet)")
        return False
    raw_bytes = open(MD, "rb").read()
    assert not raw_bytes.startswith(b"\xef\xbb\xbf"), "BOM"
    raw = raw_bytes.decode("utf-8")
    nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
    fails = []
    for m in re.finditer(r"<!-- code: ([^ ]+) ([^>]*?)-->", raw):
        if m.group(1) != SELF:
            fails.append("code comment names another file: " + m.group(1))
        for sec in re.findall(r"§([A-Z])", m.group(2)):
            if sec not in SECTIONS:
                fails.append("code comment names a missing section " + sec)
    tags = re.findall(r"\\tag\{(9\.\d+[a-z]?)\}", raw)
    for t in tags:
        n = int(re.match(r"9\.(\d+)", t).group(1))
        if not LOW <= n <= HIGH:
            fails.append("tag out of block " + t)
    if len(tags) != len(set(tags)):
        fails.append("tag twice")
    say(f"  tags in order of appearance: {', '.join(tags)}")
    defs = re.findall(r"^\[\^([^\]]+)\]:", raw, flags=re.M)
    uses = re.findall(r"\[\^([^\]]+)\](?!:)", nocom)
    if len(defs) != len(set(defs)):
        fails.append("note defined twice")
    if set(defs) - set(uses):
        fails.append("note defined and unused: " + str(sorted(set(defs) - set(uses))))
    if set(uses) - set(defs):
        fails.append("note used and undefined: " + str(sorted(set(uses) - set(defs))))
    for i, line in enumerate(nocom.split("\n"), 1):
        mn = re.match(r"\[\^([^\]]+)\]:", line)
        plain = QUOTED.sub(" ", line)       # quoted period words are allowed
        if mn:
            for mm in NOTE_INTERNAL.finditer(plain):
                fails.append(f"working name in note {mn.group(1)}: {mm.group(0)}")
            if not NOTE_TYPE.search(line):
                fails.append(f"note {mn.group(1)} has no type letter")
            for mm in itertools.chain(NAMES_UP.finditer(plain), NAMES_LO.finditer(plain)):
                fails.append(f"working name in note {mn.group(1)}: {mm.group(0)}")
            for mm in FORBID.finditer(plain):
                fails.append(f"forbidden wording in note {mn.group(1)}: {mm.group(0)}")
            continue
        for mm in INTERNAL.finditer(plain):
            fails.append(f"internal citation in body, line {i}: {mm.group(0)}")
        for mm in itertools.chain(NAMES_UP.finditer(plain), NAMES_LO.finditer(plain)):
            fails.append(f"working name in body, line {i}: {mm.group(0)}")
        for mm in FORBID.finditer(plain):
            fails.append(f"forbidden wording in body, line {i}: {mm.group(0)}")
    heads = re.findall(r"^### (Situation|Work|Consequence)$", raw, flags=re.M)
    if heads != ["Situation", "Work", "Consequence"]:
        fails.append("headings " + str(heads))
    if not raw.startswith("## 9.5 "):
        fails.append("title")
    for t in ("9.190", "9.191", "9.192", "9.193", "9.194", "9.200", "9.201"):
        if not any(x == t for x in tags):
            fails.append("tag missing " + t)
    for lab in ("[measured finding", "[comparison by this book", "[reconstruction by this book"):
        if lab not in raw:
            fails.append("status label missing " + lab)
    for w in ("Gap:", "Layer 1", "Layer 2"):
        if w not in raw:
            fails.append("missing " + w)
    for bad in ("it can be shown", "obviously", "It can be shown", "Obviously"):
        if bad in nocom:
            fails.append("forbidden phrase " + bad)
    words = len(re.findall(r"\S+", nocom))
    say(f"  words (body and notes, comments removed): {words}")
    say(f"  notes: {len(defs)}")
    for f in fails:
        say("  FAIL " + f)
    assert not fails, fails
    return True


def main():
    sec_a()
    sec_b()
    sec_c()
    sec_d()
    sec_e()
    sec_f()
    ok = sec_g()
    assert ok, "md missing"
    say("PASS")


if __name__ == "__main__":
    main()
