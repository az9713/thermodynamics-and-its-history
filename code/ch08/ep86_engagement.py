"""code/ch08/ep86_engagement.py -- episode 8.6, the engagement of Davy at the Royal Institution, 1799 to 1802.
Standalone (Fractions, SymPy, the standard library). Every number printed in ch08/ep86.md comes from here. Sections (named in the md comments):
  §A weekdays and ages              §B the dates of the engagement: the table of acts and the intervals between them
  §C the terms: pounds and guineas, the prospects, bounds from the half unit of the printed sums
  §D the income of the Institution: the sum, the changes, bounds   §E later dates: Garnett, Young, Rumford's leaving, Davy's professorship
  §F lint of ch08/ep86.md (body, notes, tags, markers, code comments)
Method of the bounds (method d): the half of the last printed unit of each raw printed datum, taken at the corners of the box.
Dates count printed calendar days; no hour is printed, so the intervals are exact counts of those days and carry no bound.
Run from the book folder: python -X utf8 -I code/ch08/ep86_engagement.py   (prints values, then PASS)
"""
import calendar
import itertools
import os
import re
from datetime import date
from fractions import Fraction as F

import sympy as sp

MD = "ch08/ep86.md"
SECTIONS = set("ABCDEF")


def say(s):
    print(s)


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


def pct(x, nd=1):
    return round(float(x) * 100, nd)


# ------------------------------------------------------------------ §A
def sec_a():
    say("§A weekdays and ages")
    W = [((1778, 12, 17), "Thursday"), ((1753, 3, 26), "Monday"), ((1799, 3, 7), "Thursday"), ((1799, 3, 9), "Saturday"),
         ((1799, 3, 23), "Saturday"), ((1799, 5, 2), "Thursday"), ((1799, 9, 14), "Saturday"), ((1799, 12, 23), "Monday"),
         ((1800, 2, 3), "Monday"), ((1801, 1, 5), "Monday"), ((1801, 1, 31), "Saturday"), ((1801, 2, 16), "Monday"),
         ((1801, 3, 8), "Sunday"), ((1801, 3, 11), "Wednesday"), ((1801, 3, 16), "Monday"), ((1801, 4, 25), "Saturday"),
         ((1801, 6, 1), "Monday"), ((1801, 6, 15), "Monday"), ((1801, 7, 6), "Monday"), ((1802, 4, 26), "Monday"),
         ((1802, 5, 3), "Monday"), ((1802, 5, 9), "Sunday"), ((1802, 5, 31), "Monday"), ((1803, 3, 11), "Friday"),
         ((1804, 2, 2), "Thursday"), ((1829, 5, 29), "Friday")]
    for (y, m, d), w in W:
        assert wd(y, m, d) == w, (y, m, d)
        say(f"  {d} {calendar.month_name[m]} {y} is a {w}")
    assert wd(1801, 4, 28) == "Tuesday" and wd(1801, 4, 21) == "Tuesday"
    say("  the Tuesdays nearest to 25 April 1801 are 21 April and 28 April 1801")
    r = ymd((1753, 3, 26), (1801, 2, 16))
    d = ymd((1778, 12, 17), (1801, 2, 16))
    d2 = ymd((1778, 12, 17), (1801, 4, 25))
    dd = ymd((1778, 12, 17), (1829, 5, 29))
    assert r == (47, 10, 21) and d == (22, 1, 30) and d2 == (22, 4, 8) and dd == (50, 5, 12)
    say(f"  Rumford on 16 Feb. 1801: {r[0]} y {r[1]} m {r[2]} d; Davy on 16 Feb. 1801: {d[0]} y {d[1]} m {d[2]} d; Davy on 25 Apr. 1801: {d2[0]} y {d2[1]} m {d2[2]} d")
    n = days((1778, 12, 17), (1829, 5, 29))
    assert n == 18425 and abs(n / 365.25 - 50.44) < 0.005
    say(f"  Davy on 29 May 1829: {dd[0]} y {dd[1]} m {dd[2]} d = {n} days = {n / 365.25:.2f} years")
    assert d[0] + 1 == 23
    say("  the page head 'ÆT. 23' of Bence Jones for 1801: 22 completed years is the 23rd year of age [comparison by this book]")


# ------------------------------------------------------------------ §B
def sec_b():
    say("§B the dates of the engagement")
    rows = [((1801, 1, 5), "Rumford calls on Underwood"), ((1801, 1, 31), "Davy to his mother"), ((1801, 2, 16), "managers' minute; Rumford's letter"),
            ((1801, 3, 8), "Davy to Gilbert"), ((1801, 3, 11), "Davy arrives"), ((1801, 3, 16), "Rumford reports to the managers"),
            ((1801, 4, 25), "first lecture")]
    prev = None
    for dte, what in rows:
        gap = "" if prev is None else f"{days(prev, dte)} days after the row above"
        say(f"  {dte[2]} {calendar.month_name[dte[1]]} {dte[0]} {wd(*dte)}: {what}; {gap}")
        prev = dte
    assert days((1801, 1, 5), (1801, 2, 16)) == 42 and days((1801, 1, 31), (1801, 2, 16)) == 16
    assert days((1801, 2, 16), (1801, 3, 11)) == 23 and days((1801, 3, 11), (1801, 4, 25)) == 45
    assert F(45, 7).limit_denominator(1000) == F(45, 7) and abs(45 / 7 - 6.4286) < 5e-5
    say(f"  5 Jan. to 16 Feb.: 42 days; 31 Jan. to 16 Feb.: 16 days; 16 Feb. to 11 March: 23 days; 11 March to 25 April: 45 days = {45 / 7:.2f} weeks")
    assert days((1801, 1, 5), (1801, 1, 31)) == 26 and days((1801, 3, 8), (1801, 3, 11)) == 3
    assert days((1801, 2, 16), (1801, 3, 16)) == 28 and days((1801, 3, 16), (1801, 4, 25)) == 40 and days((1801, 2, 16), (1801, 3, 8)) == 20
    say("  16 Feb. to 16 March: 28 days; 16 March to 25 April: 40 days")
    assert days((1801, 3, 11), (1801, 6, 1)) == 82 and days((1801, 2, 16), (1801, 6, 1)) == 105
    say("  11 March to 1 June 1801: 82 days; 16 Feb. to 1 June 1801: 105 days")


# ------------------------------------------------------------------ §C
def sec_c():
    say("§C the terms")
    g = F(100)
    pounds = g * F(21, 20)
    assert pounds == 105 and F(105 - 100, 100) == F(1, 20)
    say("  100 guineas x 21/20 = 105 pounds ([assumption]: 21 shillings to the guinea, 20 to the pound); 105 against 100: 5 per cent")
    lo, hi = corners(lambda a, b: a * F(21, 20) - b, [F(100), F(100)], [F(1, 2), F(1, 2)])
    say(f"  over the half units of the two printed 100s (a 'one hundred guineas' and a '100l.'): the difference lies between {float(lo)} and {float(hi)} pounds")
    assert float(lo) == 3.975 and float(hi) == 6.025
    l3, h3 = corners(lambda a, b: a / b, [F(300), F(100)], [F(1, 2), F(1, 2)])
    l5, h5 = corners(lambda a, b: a / b, [F(500), F(100)], [F(1, 2), F(1, 2)])
    assert F(300, 100) == 3 and F(500, 100) == 5 and 500 - 300 == 200
    say(f"  300 against 100: 3 times, over the half units {float(l3):.3f} to {float(h3):.3f}; 500 against 100: 5 times, over the half units {float(l5):.3f} to {float(h5):.3f}")
    ld, hd = corners(lambda a, b: a - b, [F(500), F(300)], [F(1, 2), F(1, 2)])
    assert (ld, hd) == (199, 201)
    say(f"  500 minus 300 = 200 pounds, over the half units {float(ld):.0f} to {float(hd):.0f}")
    g_ = sp.symbols("g_")
    sol = sp.solve(sp.Eq(sp.Rational(21, 20) * g_, 100), g_)[0]
    assert sol == sp.Rational(2000, 21) and abs(float(sol) - 95.238) < 5e-4
    say("  SymPy: 100 pounds are 2000/21 = 95.238 guineas (the conversion 21/20 is a premise; no source for it was found)")


# ------------------------------------------------------------------ §D
def sec_d():
    say("§D the income")
    inc = {1799: 6379, 1800: 11047, 1801: 3474, 1802: 2999}
    s = sum(inc.values())
    assert s == 23899
    say(f"  sum of the four years: {s} pounds")
    lo, hi = corners(lambda a, b, c, d: a + b + c + d, [F(v) for v in inc.values()], [F(1, 2)] * 4)
    assert (lo, hi) == (23897, 23901)
    say(f"  over the half units of the four printed sums: {float(lo):.0f} to {float(hi):.0f}")
    for (y0, y1) in [(1799, 1800), (1800, 1801), (1801, 1802)]:
        a, b = F(inc[y0]), F(inc[y1])
        dif = b - a
        rel = dif / a
        dlo, dhi = corners(lambda p, q: q - p, [a, b], [F(1, 2), F(1, 2)])
        rlo, rhi = corners(lambda p, q: (q - p) / p, [a, b], [F(1, 2), F(1, 2)])
        say(f"  {y1} against {y0}: {int(dif):+d} pounds ({pct(rel, 2)} per cent; to one decimal {pct(rel, 1)}); over the half units {float(dlo):+.0f} to {float(dhi):+.0f} pounds, {pct(rlo, 2)} to {pct(rhi, 2)} per cent")
    assert inc[1800] - inc[1799] == 4668 and inc[1801] - inc[1800] == -7573 and inc[1802] - inc[1801] == -475
    assert abs(pct(F(4668, 6379), 2) - 73.18) < 0.01 and abs(pct(F(-7573, 11047), 2) + 68.55) < 0.01 and abs(pct(F(-475, 3474), 2) + 13.67) < 0.01
    r = F(inc[1802], inc[1800])
    say(f"  1802 against the highest year 1800: {pct(r, 1)} per cent of it")
    assert abs(pct(r, 1) - 27.1) < 0.05


# ------------------------------------------------------------------ §E
def sec_e():
    say("§E later dates")
    pairs = {"23 Dec 1799 to 15 June 1801 (Garnett)": ((1799, 12, 23), (1801, 6, 15), 539),
             "16 Feb 1801 to 9 May 1802": ((1801, 2, 16), (1802, 5, 9), 447),
             "23 Mar 1799 to 9 May 1802": ((1799, 3, 23), (1802, 5, 9), 1142),
             "11 Mar 1801 to 9 May 1802": ((1801, 3, 11), (1802, 5, 9), 424),
             "7 Mar 1799 to 23 Mar 1799": ((1799, 3, 7), (1799, 3, 23), 16),
             "7 Mar 1799 to 2 May 1799": ((1799, 3, 7), (1799, 5, 2), 56),
             "14 Sep 1799 to 3 Feb 1800": ((1799, 9, 14), (1800, 2, 3), 142),
             "14 Sep to 23 Dec 1799": ((1799, 9, 14), (1799, 12, 23), 100),
             "23 Dec 1799 to 3 Feb 1800": ((1799, 12, 23), (1800, 2, 3), 42),
             "26 Apr to 3 May 1802": ((1802, 4, 26), (1802, 5, 3), 7), "3 May to 9 May 1802": ((1802, 5, 3), (1802, 5, 9), 6),
             "9 May to 31 May 1802": ((1802, 5, 9), (1802, 5, 31), 22), "9 May 1802 to 11 Mar 1803": ((1802, 5, 9), (1803, 3, 11), 306),
             "9 May 1802 to 2 Feb 1804": ((1802, 5, 9), (1804, 2, 2), 634),
             "15 June to 6 July 1801": ((1801, 6, 15), (1801, 7, 6), 21), "1 June to 15 June 1801": ((1801, 6, 1), (1801, 6, 15), 14),
             "25 Apr 1801 to 1 June 1801": ((1801, 4, 25), (1801, 6, 1), 37)}
    for k, (a, b, want) in pairs.items():
        assert days(a, b) == want, k
        say(f"  {k}: {want} days")
    y = ymd((1799, 3, 23), (1802, 5, 9))
    assert y == (3, 1, 16)
    say(f"  23 March 1799 to 9 May 1802: {y[0]} y {y[1]} m {y[2]} d")


# ------------------------------------------------------------------ §F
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


def sec_f():
    say("§F lint of " + MD)
    if not os.path.exists(MD):
        say("  (the md file does not exist yet)")
        return False
    raw_bytes = open(MD, "rb").read()
    assert not raw_bytes.startswith(b"\xef\xbb\xbf"), "BOM"
    raw = raw_bytes.decode("utf-8")
    nocom = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
    fails = []
    for m in re.finditer(r"<!-- code: code/ch08/ep86_engagement\.py ([^>]*?)-->", raw):
        for sec in re.findall(r"§([A-Z])", m.group(1)):
            if sec not in SECTIONS:
                fails.append("code comment names a missing section " + sec)
    for m in re.finditer(r"<!-- code: ([^ ]+) ", raw):
        if m.group(1) != "code/ch08/ep86_engagement.py":
            fails.append("code comment names another file: " + m.group(1))
    tags = re.findall(r"\\tag\{(8\.\d+[a-z]?)\}", raw)
    for t in tags:
        n = int(re.match(r"8\.(\d+)", t).group(1))
        if not 230 <= n <= 259:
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
    if not raw.startswith("## 8.6 "):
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
    sec_b()
    sec_c()
    sec_d()
    sec_e()
    ok = sec_f()
    assert ok, "md missing"
    say("PASS")


if __name__ == "__main__":
    main()
