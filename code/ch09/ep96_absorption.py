"""code/ch09/ep96_absorption.py -- episode 9.6, Henry's paper on the gases that water absorbs (read 23 Dec. 1802, Phil. Trans. 93, 1803)
and Dalton's paper on the absorption of gases by water (read 21 Oct. 1803, Memoirs of the Manchester Society, 2nd series, vol. 1, 1805, pp. 271 to 286).
Standalone (Fractions, SymPy, the standard library). Every number printed in ch09/ep96.md comes from here. Sections (named in the md comments):
  §A dates, weekdays, intervals                    §B the rule of the cubes: the table of p. 272, the model, the strata distances (SymPy)
  §C the mixture of article 4 and the share of oxygen   §D the fraction 1/15 against 17 per cent (SymPy)
  §E the forces of article 15 and the pile of shot      §F the nine rows of Henry's table (corner boxes)
  §G Henry's temperature, residue, pressure and appendix arithmetic    §H the rule of the cubes against Henry's appendix
  §I lint of ch09/ep96.md (body, notes, tags, markers, code comments)
Method of the bounds (method d): the half of the last printed unit of each raw printed datum, taken at the corners of the box.
A range over a premise (the reading of a fraction whose glyph is blurred, the gas of a table) is a sensitivity and is never called a bound.
Run from the book folder: python -X utf8 -I code/ch09/ep96_absorption.py   (prints values, then PASS)
"""
import calendar
import itertools
import os
import re
from datetime import date
from fractions import Fraction as F

import sympy as sp

MD = "ch09/ep96.md"
SELF = "code/ch09/ep96_absorption.py"
SECTIONS = set("ABCDEFGHI")
LOW, HIGH = 230, 269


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
    for (y, m, d), w in [((1802, 12, 8), "Wednesday"), ((1802, 12, 23), "Thursday"), ((1803, 1, 28), "Friday"),
                         ((1803, 10, 21), "Friday")]:
        assert wd(y, m, d) == w, (y, m, d)
        say(f"  {d} {calendar.month_name[m]} {y} is a {w}")
    dd = {"8 Dec 1802 to 23 Dec 1802": days((1802, 12, 8), (1802, 12, 23)),
          "23 Dec 1802 to 28 Jan 1803": days((1802, 12, 23), (1803, 1, 28)),
          "23 Dec 1802 to 21 Oct 1803": days((1802, 12, 23), (1803, 10, 21)),
          "28 Jan 1803 to 21 Oct 1803": days((1803, 1, 28), (1803, 10, 21))}
    assert dd == {"8 Dec 1802 to 23 Dec 1802": 15, "23 Dec 1802 to 28 Jan 1803": 36,
                  "23 Dec 1802 to 21 Oct 1803": 302, "28 Jan 1803 to 21 Oct 1803": 266}
    for k, v in dd.items():
        say(f"  {k}: {v} days")
    assert 36 + 266 == 302
    say("  36 + 266 = 302 days: the reading of Henry lies between the two readings of the earlier episode")


# ------------------------------------------------------------------ §B
TABLE_272 = [(1, ["carbonic acid", "sulphuretted hydrogen", "nitrous oxide"]),
             (2, ["olefiant gas"]),
             (3, ["oxygenous gas", "nitrous gas", "carburetted hydrogen from stagnant water"]),
             (4, ["azotic gas", "hydrogenous gas", "carbonic oxide"]),
             (5, [])]


def sec_b():
    say("§B the rule of the cubes")
    vals = {n: F(1, n ** 3) for n in range(1, 6)}
    assert [vals[n] for n in range(1, 6)] == [1, F(1, 8), F(1, 27), F(1, 64), F(1, 125)]
    say("  1/n^3 for n = 1 to 5: " + ", ".join(str(vals[n]) for n in range(1, 6)))
    say("  as decimals: " + ", ".join(f"{float(vals[n]):.5f}" for n in range(1, 6)))
    assert sum(len(g) for _, g in TABLE_272) == 10
    say("  p. 272 lists " + str(sum(len(g) for _, g in TABLE_272)) + " gases: 3 at n = 1, 1 at n = 2, 3 at n = 3, 3 at n = 4, none at n = 5")
    # Layer 2: if the gas in the water has the spacing n times that outside, its density is 1/n^3 of the outside density
    n, ell = sp.symbols("n ell", positive=True)
    dens = (1 / (n * ell) ** 3) / (1 / ell ** 3)
    assert sp.simplify(dens - 1 / n ** 3) == 0
    say("  SymPy: spacing n*ell against ell gives the density ratio 1/n^3")
    # strata distance: n^3 * ell = n^2 * (n * ell)
    assert sp.simplify(n ** 3 * ell - n ** 2 * (n * ell)) == 0
    for k, want in ((3, 9), (4, 16)):
        assert F(k ** 3, k) == want
        say(f"  n = {k}: n^3 = {k ** 3}; n^3/n = {k ** 3 // k} = n^2")
    assert F(26, 27) + F(1, 27) == 1 and F(63, 64) + F(1, 64) == 1
    say("  p. 283: 26/27 + 1/27 = 1 and 63/64 + 1/64 = 1")


# ------------------------------------------------------------------ §C
def sec_c():
    say("§C the mixture of article 4 (p. 273)")
    az, ox = F(79, 64), F(21, 27)
    say(f"  79/64 = {float(az):.4f}; 21/27 = {float(ox):.4f}; sum = {float(az + ox):.4f}")
    assert (round(float(az), 3), round(float(ox), 3), round(float(az + ox), 3)) == (1.234, 0.778, 2.012)
    assert F("1.234") + F("0.778") == F("2.012")
    ex = 100 * ox / (az + ox)
    rd = 100 * F("0.778") / F("2.012")
    say(f"  oxygen share, exact fractions: {float(ex):.2f}; from the rounded printed 1.234 and .778 and 2.012: {float(rd):.2f}; printed 38")
    assert (round(float(ex), 2), round(float(rd), 2)) == (38.65, 38.67)
    lo, hi = corners(lambda a, o: 100 * (o / 27) / (a / 64 + o / 27), [79, 21], [F(1, 2), F(1, 2)])
    say(f"  box over the half units of 79 and 21: {float(lo):.2f} to {float(hi):.2f}")
    assert (round(float(lo), 2), round(float(hi), 2)) == (37.94, 39.36)
    assert lo <= 38 <= hi
    say("  the printed 38 is inside the box; it is also the truncation of 38.65")
    lo2, hi2 = corners(lambda a, o: (o / 27) * 100 / (a / 64 + o / 27), [79, 21], [F(1, 2), F(1, 2)])
    assert (lo2, hi2) == (lo, hi)
    # the share in the water against the share in the air
    say(f"  oxygen in the air 21; in the gas that water holds {float(ex):.2f}: ratio {float(ex / 21):.3f}")


# ------------------------------------------------------------------ §D
def sec_d():
    say("§D the fraction 1/15 of article 11 against the printed 17 per cent")

    def share(x):
        a = F(79, 100) * x - F(79, 100) / 64
        o = F(21, 100) * x - F(21, 100) / 27
        return 100 * o / (a + o)
    s15 = share(F(1, 15))
    say(f"  reading by this book: air of bulk x per bulk of water, the water keeps back 1/64 of 79/100 and 1/27 of 21/100; x = 1/15 gives {float(s15):.2f} per cent oxygen")
    assert round(float(s15), 2) == 13.37
    xx = sp.symbols("xx", positive=True)

    def solve_x(p):
        p = sp.Rational(p)
        eq = sp.Eq(sp.Rational(21, 100) * xx - sp.Rational(21, 100) / 27,
                   p / 100 * ((sp.Rational(79, 100) * xx - sp.Rational(79, 100) / 64) + (sp.Rational(21, 100) * xx - sp.Rational(21, 100) / 27)))
        sol = sp.solve(eq, xx)
        assert len(sol) == 1
        return sol[0]
    d17 = 1 / float(solve_x(17))
    d165 = 1 / float(solve_x(sp.Rational(33, 2)))
    d175 = 1 / float(solve_x(sp.Rational(35, 2)))
    say(f"  17 per cent needs the air to be 1/{d17:.2f} of the water bulk; 16.5 per cent needs 1/{d165:.2f}; 17.5 per cent needs 1/{d175:.2f}")
    assert round(d17, 2) == 9.18
    assert d165 > 9.18 > d175 or d175 > 9.18 > d165
    say(f"  the printed 17 is a whole number: the data range 16.5 to 17.5 per cent needs 1/{min(d165, d175):.2f} to 1/{max(d165, d175):.2f}; 1/15 is outside it")
    assert not (min(d165, d175) <= 15 <= max(d165, d175))
    for den in (9, 10, 12, 15):
        say(f"    air = 1/{den} of the water: oxygen {float(share(F(1, den))):.2f} per cent")
    say(f"  the fraction at p. 277 is read as 1/15 'as above'; the glyph is not independently settled (sensitivity: 1/9.18 would give 17)")


# ------------------------------------------------------------------ §E
def sec_e():
    say("§E the forces of article 15 and the pile of shot")
    base = F(1, 3)
    say(f"  forces with carbonic acid 1/3 inch: azotic {float(64 * base):.2f} against printed 21; oxygenous {float(27 * base):.2f} against printed 9")
    assert (64 * base, 27 * base) == (F(64, 3), F(9))
    d21 = (F(64, 3) - 21) / 21 * 100
    say(f"  64/3 = 21.33 is {float(d21):.2f} per cent above 21; the printed 21 has the half unit 0.5, box 20.5 to 21.5: 21.33 is inside")
    assert 20.5 <= float(F(64, 3)) <= 21.5
    assert 8.5 <= 9 <= 9.5
    assert 10 ** 2 == 100
    say("  premise 5 (p. 284): distance 10 to 1 gives 100 particles of water: 10^2 = 100; the squares 4, 9, 16: 2^2, 3^2, 4^2")
    assert [k * k for k in (2, 3, 4)] == [4, 9, 16]


# ------------------------------------------------------------------ §F
# Henry, p. 35: (experiment, temperature F, measures of water, measures of gas, quantity absorbed, residue, per 100 inches of water)
ROWS = [(1, 55, 13, 32, 14, 18, 108), (2, 85, 13, 32, 11, 21, 84), (3, 55, 13, 24, 14, 10, 108),
        (4, 55, 10, 15, 10, 5, 100), (5, 55, 20, 20, 18, 2, 90), (6, 55, 19, 19, 16, 3, 84),
        (7, 85, 19, 19, 13, 6, 70), (8, 110, 10, 20, 6, 14, 60), (9, 110, 20, 20, 9, 11, 45)]


def sec_f():
    say("§F Henry's nine rows (p. 35)")
    half = F(1, 2)
    for (e, t, w, g, a, r, p) in ROWS:
        assert g - r == a, ("gas minus residue is the quantity absorbed", e)
        calc = F(100 * a, w)
        lo, hi = corners(lambda w_, g_, r_: 100 * (g_ - r_) / w_, [F(w), F(g), F(r)], [half] * 3)
        lo2, hi2 = corners(lambda w_, a_: 100 * a_ / w_, [F(w), F(a)], [half] * 2)
        inside = lo <= p <= hi
        say(f"  row {e}: {t} F, water {w}, gas {g}, absorbed {a}, residue {r}; 100 a/w = {float(calc):.1f}; printed {p}; "
            f"box over water, gas, residue: {float(lo):.1f} to {float(hi):.1f}; box over water and absorbed: {float(lo2):.1f} to {float(hi2):.1f}; "
            f"printed inside the first box: {inside}")
        assert inside
        assert lo2 <= p <= hi2
    say("  rows 2 and 7 differ from 100 a/w by 0.6 and 1.6; both printed values are inside their boxes")
    assert (round(100 * 11 / 13 - 84, 1), round(70 - 100 * 13 / 19, 1)) == (0.6, 1.6)
    assert (ROWS[5][6], round(100 * 16 / 19, 1)) == (84, 84.2)


# ------------------------------------------------------------------ §G
def sec_g():
    say("§G Henry's temperature, residue, pressure and appendix")
    # pairs of rows with the same water and the same gas at two temperatures: 1 and 2; 6 and 7; 5 and 9
    R = {r[0]: r for r in ROWS}
    out = []
    for (i, j) in ((1, 2), (6, 7), (5, 9)):
        ri, rj = R[i], R[j]
        assert ri[2:4] == rj[2:4]
        dt = rj[1] - ri[1]
        frac10 = F(ri[6] - rj[6], ri[6]) * 10 / dt
        out.append(frac10)
        say(f"  rows {i} and {j}: {ri[1]} F to {rj[1]} F, {ri[6]} to {rj[6]}: fall per 10 F = {float(frac10):.4f} = 1/{float(1 / frac10):.2f}")
    assert [round(float(1 / x), 2) for x in out] == [13.5, 18.0, 11.0]
    lo, hi = corners(lambda a, b: (a - b) * 10 / (a * 30), [F(108), F(84)], [half := F(1, 2)] * 2)
    say(f"  rows 1 and 2 over the half units of 108 and 84: 1/{float(1 / hi):.2f} to 1/{float(1 / lo):.2f} per 10 F; printed about 1/14")
    assert hi >= F(1, 14) >= lo
    say("  the three pairs give 1/18 to 1/11 per 10 F; 1/14 is inside that range (a range over rows, not a bound)")
    # p. 35, experiment 5: residue 7 1/2 per cent of common air, or 0.15 of a measure; p. 36: .13 existed previously; .02 of a measure
    assert F(2) * F(15, 200) == F("0.15")
    assert F("0.15") - F("0.13") == F("0.02")
    assert F(20) / F("0.02") == 1000
    say("  experiment 5: residue 2 measures; 7.5 per cent of 2 = 0.15; 0.15 - .13 = .02; 20 measures against .02 = 1/1000")
    assert F(3) * F(1, 6) == F(1, 2)
    say("  experiment 6: residue 3 measures; 1/6 of common air: 3 x 1/6 = 1/2 of a measure")
    # p. 42: the pressure law and the footnote
    r1 = 1 + F(28, 295) * 10
    r2 = 1 + F(56, 295) * 10
    say(f"  pressure: 1 + 28/29.5 = {float(r1):.3f}; 1 + 56/29.5 = {float(r2):.3f}; against the printed 'twice' and 'thrice': {float((2 - r1) / 2 * 100):.2f} and {float((3 - r2) / 3 * 100):.2f} per cent")
    assert (round(float(r1), 3), round(float(r2), 3)) == (1.949, 2.898)
    assert (round(float((2 - r1) / 2 * 100), 2), round(float((3 - r2) / 3 * 100), 2)) == (2.54, 3.39)
    say(f"  28 inches against 29.5: {float((F(295, 10) - 28) / F(295, 10) * 100):.1f} per cent below")
    assert round(float((F(295, 10) - 28) / F(295, 10) * 100), 1) == 5.1
    # appendix, pp. 275 to 276
    assert 1175 - 1025 == 150
    p1 = F(1025 * 100, 1320)
    say(f"  appendix: 1175 - 1025 = 150 remainder, 15 foreign; 1025 x 100/1320 = {float(p1):.2f} (printed 77.6); divided by 0.9 = {float(p1 / F(9, 10)):.2f} (printed 86)")
    assert (round(float(p1), 2), round(float(p1 / F(9, 10)), 2)) == (77.65, 86.28)
    assert F(135, 150) == F(9, 10)
    say("  0.9 is 135/150, the share of the remainder that is not foreign (reading by this book)")


# ------------------------------------------------------------------ §H
# Henry's appendix table (p. 276): per 100 of water at 60 F, actual and inferred
APP = {"nitrous gas": (F(5), F(5), 3), "oxygenous gas": (F("3.55"), F("3.7"), 3), "carburetted hydrogen": (F("1.40"), None, 3),
       "azotic gas": (F("1.47"), F("1.53"), 4), "hydrogenous gas": (F("1.53"), F("1.61"), 4), "carbonic oxide": (F("2.01"), None, 4)}


def sec_h():
    say("§H the rule of the cubes against Henry's appendix (p. 276)")
    res = {}
    for g, (act, inf, n) in APP.items():
        rule = F(100, n ** 3)
        use = inf if inf is not None else act
        dev = (use - rule) / rule * 100
        res[g] = float(dev)
        say(f"  {g}: n = {n}, rule {float(rule):.4f}; printed {float(use)} ({'inferred' if inf is not None else 'actual'}); {float(dev):+.1f} per cent")
    assert [round(res[g], 1) for g in APP] == [35.0, -0.1, -62.2, -2.1, 3.0, 28.6]
    say("  data bounds of the single printed values (half unit of the last digit):")
    for g, h in (("oxygenous gas", F(5, 100)), ("azotic gas", F(5, 1000)), ("hydrogenous gas", F(5, 1000))):
        act, inf, n = APP[g]
        rule = F(100, n ** 3)
        lo, hi = (inf - h - rule) / rule * 100, (inf + h - rule) / rule * 100
        say(f"    {g}: {float(lo):+.2f} to {float(hi):+.2f} per cent")
        if g == "oxygenous gas":
            assert lo <= 0 <= hi
        else:
            assert not (lo <= 0 <= hi)
    inside = [g for g in APP if abs(res[g]) < 3.1]
    outside = [g for g in APP if abs(res[g]) >= 3.1]
    assert len(inside) == 3 and len(outside) == 3
    say(f"  within 3.1 per cent: {', '.join(inside)}; outside, by {min(abs(res[g]) for g in outside):.1f} to {max(abs(res[g]) for g in outside):.1f} per cent: {', '.join(outside)}")
    # nitrous oxide: rule n = 1 gives 100; the appendix infers 86
    d = F(86 - 100, 100) * 100
    say(f"  nitrous oxide: rule 100; appendix inference 86: {d:+.0f} per cent (the p. 272 footnote says 'not quite its bulk')")
    assert d == -14


# ------------------------------------------------------------------ §I
INTERNAL = re.compile(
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


def sec_i():
    say("§I lint of " + MD)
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
    if not raw.startswith("## 9.6 "):
        fails.append("title")
    for t in ("9.230", "9.231", "9.232", "9.233", "9.240", "9.241", "9.242", "9.243", "9.250"):
        if not any(x == t for x in tags):
            fails.append("tag missing " + t)
    for lab in ("[measured finding", "[model of the time", "[comparison by this book", "[regularity with no derivation"):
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
    sec_g()
    sec_h()
    ok = sec_i()
    assert ok, "md missing"
    say("PASS")


if __name__ == "__main__":
    main()
