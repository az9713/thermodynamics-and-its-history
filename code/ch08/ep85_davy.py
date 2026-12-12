"""code/ch08/ep85_davy.py -- episode 8.5, Davy's essay on heat in Beddoes, Contributions (Bristol 1799), pp. 5 to 33, the Addenda, p. 212.
Standalone (Fractions, SymPy, the standard library). Every number printed in ch08/ep85.md comes from here. Sections (named in the md comments):
  §A dates, weekdays, ages, intervals            §B the volume of the blocks of Experiment II (SymPy) and its half-unit box
  §C the heat that the melting of the ice would need (a comparison by this book), sensitivities, bounds from the half units of the printed inputs
  §D Experiment III on the same scale             §E the two arguments of the essay as statements of logic (SymPy)
  §F the page numbers of the Addenda and the count of the essays      §G lint of ch08/ep85.md (body, notes, tags, markers, code comments)
Method of the bounds (method d): the half of the last printed unit of each raw printed datum, taken at the corners of the box.
A range over a premise (the density of ice, 772 against 778 foot-pounds) is a sensitivity and is never called a bound.
Run from the book folder: python -X utf8 -I code/ch08/ep85_davy.py   (prints values, then PASS)
"""
import calendar
import itertools
import os
import re
from datetime import date
from fractions import Fraction as F

import sympy as sp
from sympy.logic.inference import satisfiable

MD = "ch08/ep85.md"
SECTIONS = set("ABCDEFG")


def say(s):
    print(s)


def sf(x, n=4):
    """x rounded to n significant digits (as a float)"""
    return float(f"{float(x):.{n}g}")


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def days(a, b):
    return (date(*b) - date(*a)).days


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(a, b):
    d1, d2 = date(*a), date(*b)
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add_ym(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add_ym(d1, y, months)).days


def corners(fn, centers, halves):
    vals = []
    for s in itertools.product([-1, 1], repeat=len(centers)):
        vals.append(fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]))
    return min(vals), max(vals)


# ------------------------------------------------------------------ §A
def sec_a():
    say("§A dates")
    for (y, m, d), w in [((1778, 12, 17), "Thursday"), ((1798, 1, 25), "Thursday"), ((1798, 10, 1), "Monday"),
                         ((1798, 10, 2), "Tuesday"), ((1798, 10, 11), "Thursday"), ((1799, 5, 2), "Thursday")]:
        assert wd(y, m, d) == w, (y, m, d)
        say(f"  {d} {calendar.month_name[m]} {y} is a {w}")
    a = ymd((1778, 12, 17), (1798, 1, 25))
    b = ymd((1778, 12, 17), (1798, 10, 1))
    assert a == (19, 1, 8) and b == (19, 9, 14)
    say(f"  Davy on 25 Jan. 1798: {a[0]} y {a[1]} m {a[2]} d; on 1 Oct. 1798: {b[0]} y {b[1]} m {b[2]} d")
    assert ymd((1778, 12, 17), (1798, 10, 1))[0] < 20
    say("  1 Oct. 1798 is before the twentieth birthday (17 Dec. 1798): 'under twenty years of age' holds")
    dd = {"25 Jan to 1 Apr 1798": days((1798, 1, 25), (1798, 4, 1)), "25 Jan to 30 Apr 1798": days((1798, 1, 25), (1798, 4, 30)),
          "1 Apr 1798 to 2 May 1799": days((1798, 4, 1), (1799, 5, 2)), "30 Apr 1798 to 2 May 1799": days((1798, 4, 30), (1799, 5, 2)),
          "25 Jan 1798 to 2 May 1799": days((1798, 1, 25), (1799, 5, 2)), "1 Oct to 11 Oct 1798": days((1798, 10, 1), (1798, 10, 11))}
    assert dd == {"25 Jan to 1 Apr 1798": 66, "25 Jan to 30 Apr 1798": 95, "1 Apr 1798 to 2 May 1799": 396,
                  "30 Apr 1798 to 2 May 1799": 367, "25 Jan 1798 to 2 May 1799": 462, "1 Oct to 11 Oct 1798": 10}
    for k, v in dd.items():
        say(f"  {k}: {v} days")
    # twenty months before Aug. 1799, four months after
    def shift(y, m, k):
        t = y * 12 + (m - 1) + k
        return t // 12, t % 12 + 1
    assert shift(1799, 8, -20) == (1797, 12) and shift(1797, 12, 4) == (1798, 4) and shift(1797, 12, 20) == (1799, 8)
    say("  Aug. 1799 minus 20 months = Dec. 1797; Dec. 1797 plus 4 months = April 1798; plus 20 months = Aug. 1799")
    # the second statement of John Davy ('early 1799', 'twenty months later'): January to March 1799 minus 20 months
    assert shift(1799, 1, -20) == (1797, 5) and shift(1799, 3, -20) == (1797, 7)
    say("  'early in 1799' (Jan. to March) minus 20 months = May to July 1797 (against Dec. 1797 from the note-book)")
    assert 1836 - 1799 == 37 and 1839 - 1799 == 40 and 1829 < 1836
    say("  1799 to 1836: 37 years; 1799 to 1839: 40 years")


# ------------------------------------------------------------------ §B
def sec_b():
    say("§B volume of the blocks")
    L, W, T = sp.Rational(6), sp.Rational(2), sp.Rational(2, 3)
    V1 = L * W * T
    assert V1 == 8 and 2 * V1 == 16
    say(f"  one block 6 x 2 x 2/3 = {V1} cubic inches; two blocks {2 * V1}")
    # the half-unit box: lengths printed as whole inches (unit 1 inch, half unit 1/2); the thickness is the printed fraction two thirds
    lo, hi = corners(lambda l, w: l * w * F(2, 3), [F(6), F(2)], [F(1, 2), F(1, 2)])
    assert (lo, hi) == (F(11, 2), F(65, 6))
    say(f"  one block over the half-unit box (6 +- 1/2, 2 +- 1/2, thickness 2/3 as printed): {float(lo)} to {sf(hi, 5)} cubic inches")
    say(f"  two blocks: {2 * float(lo)} to {sf(2 * hi, 5)} cubic inches")
    return F(16), 2 * lo, 2 * hi


# ------------------------------------------------------------------ §C
RHO_ICE = F("0.917")       # [assumption] modern density of ice, in units of water
LB_FT3 = F("62.4")         # [assumption] lb of water in a cubic foot
IN3_FT3 = 1728
LAMBDA = F(140)            # Rumford 1799 p. 192, printed "140" (lb-degrees per lb of ice melted)
J772, J778, HP = F(772), F(778), F(33000)


def sec_c(v, vlo, vhi):
    say("§C the heat of melting (comparison by this book)")
    m_in3 = RHO_ICE * LB_FT3 / IN3_FT3
    assert abs(float(m_in3) - 0.033114) < 5e-7
    say(f"  mass per cubic inch (density 0.917, 62.4 lb a cubic foot, both [assumption]): {sf(m_in3, 5)} lb")
    m = v * m_in3
    assert abs(float(m) - 0.5298) < 5e-5
    Q = LAMBDA * m
    assert abs(float(Q) - 74.17) < 0.01
    fp = Q * J772
    assert abs(float(fp) - 57260) < 5
    hm = fp / HP
    assert abs(float(hm) - 1.735) < 0.001
    fp778 = Q * J778
    assert abs(float(fp778) - 57707) < 5
    say(f"  mass of 16 cubic inches: {sf(m, 4)} lb; heat 140 x m = {sf(Q, 5)} lb-degrees")
    say(f"  in foot-pounds at 772: {sf(fp, 4):,.0f}; in minutes of one horse (33,000 foot-pounds a minute): {sf(hm, 4)}")
    say(f"  sensitivity, 778 instead of 772: {sf(fp778, 4):,.0f} foot-pounds (difference {sf(fp778 - fp, 3):,.0f}, {sf((fp778 - fp) / fp * 100, 3)} per cent)")
    # bounds from the half units of the printed inputs: the volume box of §B and 140 +- 1/2
    # the four corners of the box (volume lo or hi, lambda lo or hi)
    vals = [x * m_in3 * y for x in (vlo, vhi) for y in (LAMBDA - F(1, 2), LAMBDA + F(1, 2))]
    qlo, qhi = min(vals), max(vals)
    say(f"  heat over the half-unit box (volume {float(vlo):.0f} to {sf(vhi, 5)} cubic inches; 140 +- 1/2): {sf(qlo, 4)} to {sf(qhi, 4)} lb-degrees")
    say(f"  in foot-pounds at 772: {sf(qlo * J772, 4):,.0f} to {sf(qhi * J772, 4):,.0f}")
    assert float(qlo) < float(Q) < float(qhi)
    # temperatures of Experiment II
    assert 35 - 29 == 6 and 32 - 29 == 3 and 35 - 32 == 3
    d_lo, d_hi = corners(lambda a, b: b - a, [F(29), F(35)], [F(1, 2), F(1, 2)])
    assert (d_lo, d_hi) == (5, 7)
    say(f"  35 - 29 = 6 degrees of a scale that is not printed; over the half units: {d_lo} to {d_hi}")
    say("  if the scale is Fahrenheit [assumption]: 32 - 29 = 3 degrees below, 35 - 32 = 3 degrees above the freezing point 32")
    return Q


# ------------------------------------------------------------------ §D
def sec_d(Q2):
    say("§D Experiment III")
    c = F("0.11")      # [assumption] specific heat of metal used for scale only (the value of Rumford 1798 for his metal)
    mass = F(1, 2)
    dT = 33 - 32
    Q3 = mass * c * dT
    assert Q3 == F("0.055")
    say(f"  half a pound x 0.11 x 1 degree = {float(Q3)} lb-degrees")
    say(f"  in foot-pounds at 772: {sf(Q3 * J772, 4)}")
    lo, hi = corners(lambda a, b: b - a, [F(32), F(33)], [F(1, 2), F(1, 2)])
    assert (lo, hi) == (0, 2)
    say(f"  the rise 33 - 32 over the half units of the two printed temperatures: {lo} to {hi} degrees")
    say(f"  heat over that box: {float(mass * c * lo)} to {float(mass * c * hi)} lb-degrees; foot-pounds at 772: {float(mass * c * lo * J772)} to {sf(mass * c * hi * J772, 4)}")
    say("  Davy's own words: 'at least one degree' (a statement, not a number from the print of 33)")
    ratio = Q2 / Q3
    assert 1348 < float(ratio) < 1350
    say(f"  heat to melt the two blocks (§C) over heat of Experiment III: {sf(ratio, 4)} (a ratio of two comparison figures, each with its assumptions)")
    wax = F(18, 7000)
    assert abs(float(wax) - 0.0025714) < 5e-8
    say(f"  18 grains of wax: {sf(wax, 4)} lb at 7000 grains to the pound [assumption: Davy names no pound]")


# ------------------------------------------------------------------ §E
def sec_e():
    say("§E logic")
    # (8.200): the argument from expansion to 'this motion is heat', pp. 20 to 21
    E, M, G, H = sp.symbols("E M G H")
    prem = sp.And(E, sp.Implies(E, M), G)
    assert satisfiable(sp.And(prem, sp.Not(H))) is not False       # the premises do not entail H
    assert satisfiable(sp.And(prem, sp.Implies(sp.And(M, G), H), sp.Not(H))) is False   # with the identification as a premise they do
    say("  p. 21: from expansion (E), 'corpuscles move or separate' (M) and 'a motion is generated' (G) alone, 'this motion is heat' (H) does not follow;")
    say("  with the identification 'the motion that is generated and that separates the corpuscles is heat' as a premise, H follows")
    # (8.202a): the reductio of pp. 14 to 20
    Hm, R, m1, m2, m3, m4 = sp.symbols("Hm R m1 m2 m3 m4")
    P2 = sp.Implies(sp.And(Hm, R), sp.Or(m1, m2, m3))
    obs = sp.And(R, sp.Not(m1), sp.Not(m2), sp.Not(m3))
    assert satisfiable(sp.And(P2, obs, Hm)) is False
    say("  reductio: with P2 (heat is matter and the temperature rises imply one of three modes) and the three modes excluded, 'heat is matter' is unsatisfiable")
    P2b = sp.Implies(sp.And(Hm, R), sp.Or(m1, m2, m3, m4))
    sat = satisfiable(sp.And(P2b, obs, Hm))
    assert sat is not False and sat[m4] is True
    say("  with a fourth mode m4 allowed in P2, 'heat is matter' is satisfiable (the model has m4 true): the conclusion needs the list of three to be complete")
    # the exclusion of a mode needs its own premise: without not-m3 the same observation is consistent
    obs_no3 = sp.And(R, sp.Not(m1), sp.Not(m2))
    assert satisfiable(sp.And(P2, obs_no3, Hm)) is not False
    say("  without the exclusion of the third mode, 'heat is matter' is satisfiable")


# ------------------------------------------------------------------ §F
def sec_f():
    say("§F the Addenda and the essays")
    printed, before, after = 179, 198, 200
    true_page = before + 1
    assert true_page == after - 1 == 199 and true_page - printed == 20
    say(f"  printed number {printed}; the page before is {before} and the page after {after}, so the place by sequence is {true_page}; difference {true_page - printed}")
    assert 209 - 5 + 1 == 205
    say("  the essays: pp. 5 to 209 are 205 pages (contents: the essay at p. 5, the next item at p. 210)")


# ------------------------------------------------------------------ §G
INTERNAL = re.compile(
    r"REPORT \d|CH0\d-|[Ll]edger|LEDGER|LIVES|EVIDENCE|Annex [AB]|design 3\.|BOOK-DESIGN|BOOK-SPEC|main agent|this writer|the writer of this|"
    r"\bframe\b|\bFrame\b|\btie T\d|\bT-[A-Z]\d|\bT4-\d|(?<![:/])\bT\d{1,2}\b(?!-)|\bL-[A-Z]\d|\d:L-|E-line|\.py\b|decision \d|page map|page-map|working list|life sheet|lives sheet|"
    r"\(Part \d\)|\bPart [1-4]\b|\bstep \d|\bin this step|of this step|plan's|\bplan (?:dates|wrote|says|gives)|\bthe plan\b|\bbrief\b|\bagent\b|record's table|"
    r"the report of this|of the report\b|\bthe report(?:'s)?\b|\bscript\b|units\.py|\bW2\b")
NAMES_UP = re.compile(r"EVIDENCE|REPORT|\bPART\b|LEDGER|LIVES|Evidence row")
NAMES_LO = re.compile(r"\bplan\b|\bframe\b|\bstep\b|\bagent\b|\bbrief\b|\boutline\b", re.I)
NOTE_INTERNAL = re.compile(
    r"EVIDENCE|REPORT \d|LEDGER|[Ll]edger|LIVES|\bframe\b|\bFrame\b|E-line|main agent|\bstep [0-9]|\bW[12]\b|search tool|search result|"
    r"\bthe plan\b|lives report|this stage|previous stage|in this session|an earlier session")
NOTE_TYPE = re.compile(r"\b[Tt]ypes? [DRH]\b|\b[Tt]ypes?: [DRH]\b|Not a claim about the past")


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
    # comments name existing sections
    for m in re.finditer(r"<!-- code: code/ch08/ep85_davy\.py ([^>]*?)-->", raw):
        for sec in re.findall(r"§([A-Z])", m.group(1)):
            if sec not in SECTIONS:
                fails.append("code comment names a missing section " + sec)
    for m in re.finditer(r"<!-- code: ([^ ]+) ", raw):
        if m.group(1) != "code/ch08/ep85_davy.py":
            fails.append("code comment names another file: " + m.group(1))
    # tags
    tags = re.findall(r"\\tag\{(8\.\d+[a-z]?)\}", raw)
    for t in tags:
        n = int(re.match(r"8\.(\d+)", t).group(1))
        if not 200 <= n <= 229:
            fails.append("tag out of block " + t)
    if len(tags) != len(set(tags)):
        fails.append("tag twice")
    say(f"  tags in order of appearance: {', '.join(tags)}")
    # notes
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
        if mn:
            for mm in NOTE_INTERNAL.finditer(line):
                fails.append(f"working name in note {mn.group(1)}: {mm.group(0)}")
            if not NOTE_TYPE.search(line):
                fails.append(f"note {mn.group(1)} has no type letter")
            for mm in itertools.chain(NAMES_UP.finditer(line), NAMES_LO.finditer(line)):
                fails.append(f"working name in note {mn.group(1)}: {mm.group(0)}")
            continue
        for mm in INTERNAL.finditer(line):
            fails.append(f"internal citation in body, line {i}: {mm.group(0)}")
        for mm in itertools.chain(NAMES_UP.finditer(line), NAMES_LO.finditer(line)):
            fails.append(f"working name in body, line {i}: {mm.group(0)}")
    heads = re.findall(r"^### (Situation|Work|Consequence)$", raw, flags=re.M)
    if heads != ["Situation", "Work", "Consequence"]:
        fails.append("headings " + str(heads))
    if not raw.startswith("## 8.5 "):
        fails.append("title")
    words = len(re.findall(r"\S+", nocom))
    say(f"  words (body and notes, comments removed): {words}")
    say(f"  notes: {len(defs)}")
    for f in fails:
        say("  FAIL " + f)
    assert not fails, fails
    return True


def main():
    sec_a()
    v, vlo, vhi = sec_b()
    Q = sec_c(v, vlo, vhi)
    sec_d(Q)
    sec_e()
    sec_f()
    ok = sec_g()
    assert ok, "md missing"
    say("PASS")


if __name__ == "__main__":
    main()
