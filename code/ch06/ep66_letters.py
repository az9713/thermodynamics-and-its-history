"""code/ch06/ep66_letters.py -- episode 6.6, the letters of 1783 to 1786 (dates, weekdays, intervals, ages).
Standalone. There is no measured quantity in the episode: every number of ch06/ep66.md is a date, a weekday,
an interval in days or an age, and each comes from here. Sections named in the md comments:
  §A weekdays of the letters and readings     §B intervals in days
  §C ages                                      §D the dates that conflict (printed against stated)
  §E "Thursday se'nnight", "next Thursday": the weekday arithmetic of Banks and De Luc
Run: python -X utf8 -I code/ch06/ep66_letters.py   (prints values, then PASS)
"""
import calendar
import datetime as dt
from fractions import Fraction as F

OUT = []


def say(s):
    OUT.append(s)
    print(s)


def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def days(a, b):
    return (dt.date(*b) - dt.date(*a)).days


def ymd(a, b):
    y, m, d = b[0] - a[0], b[1] - a[1], b[2] - a[2]
    if d < 0:
        mb2 = b[1] - 1 or 12
        yb2 = b[0] if b[1] != 1 else b[0] - 1
        d += calendar.monthrange(yb2, mb2)[1]
        m -= 1
    if m < 0:
        m += 12
        y -= 1
    return (y, m, d)


# ------------------------------------------------------------------ §A weekdays
W = [
    ((1783, 4, 26), "Saturday"), ((1783, 6, 24), "Tuesday"), ((1783, 11, 26), "Wednesday"), ((1783, 11, 29), "Saturday"),
    ((1783, 11, 30), "Sunday"), ((1783, 12, 1), "Monday"), ((1783, 12, 7), "Sunday"), ((1783, 12, 13), "Saturday"),
    ((1783, 12, 30), "Tuesday"), ((1784, 1, 15), "Thursday"), ((1784, 2, 9), "Monday"), ((1784, 2, 22), "Sunday"),
    ((1784, 3, 1), "Monday"), ((1784, 3, 4), "Thursday"), ((1784, 3, 6), "Saturday"), ((1784, 3, 29), "Monday"),
    ((1784, 4, 4), "Sunday"), ((1784, 4, 12), "Monday"), ((1784, 4, 15), "Thursday"), ((1784, 4, 17), "Saturday"),
    ((1784, 4, 22), "Thursday"), ((1784, 4, 23), "Friday"), ((1784, 4, 29), "Thursday"), ((1784, 4, 30), "Friday"),
    ((1784, 5, 2), "Sunday"), ((1784, 5, 5), "Wednesday"), ((1784, 5, 6), "Thursday"), ((1784, 5, 11), "Tuesday"),
    ((1784, 5, 12), "Wednesday"), ((1784, 5, 15), "Saturday"), ((1784, 5, 21), "Friday"), ((1784, 5, 25), "Tuesday"),
    ((1784, 5, 27), "Thursday"), ((1784, 5, 28), "Friday"), ((1784, 5, 31), "Monday"), ((1784, 6, 6), "Sunday"),
    ((1784, 8, 9), "Monday"), ((1784, 8, 11), "Wednesday"), ((1784, 11, 11), "Thursday"), ((1785, 5, 9), "Monday"),
    ((1786, 6, 27), "Tuesday"),
]


def sec_a():
    for (y, m, d), want in W:
        assert wd(y, m, d) == want, ((y, m, d), wd(y, m, d), want)
    say("§A %d weekdays checked (e.g. 26 Nov. 1783 Wednesday; 1 Dec. 1783 Monday; 13 Dec. 1783 Saturday; 22, 29 Apr. and 6 May 1784 Thursdays; "
        "15 May 1784 Saturday)" % len(W))


# ------------------------------------------------------------------ §B intervals
I = [
    ("26 Apr. 1783 (Watt to Priestley) to 26 Nov. 1783 (Watt to De Luc)", (1783, 4, 26), (1783, 11, 26), 214),
    ("26 Apr. 1783 to the reading 22 Apr. 1784", (1783, 4, 26), (1784, 4, 22), 362),
    ("24 June 1783 to Laplace's letter of 28 June 1783", (1783, 6, 24), (1783, 6, 28), 4),
    ("24 June 1783 to 1 Dec. 1783 (Watt to Kirwan)", (1783, 6, 24), (1783, 12, 1), 160),
    ("24 June 1783 to 13 Dec. 1783 (Kirwan to Watt)", (1783, 6, 24), (1783, 12, 13), 172),
    ("24 June to 1 July 1783 (Kirwan's 'last July' against June)", (1783, 6, 24), (1783, 7, 1), 7),
    ("26 Nov. 1783 to 1 Dec. 1783", (1783, 11, 26), (1783, 12, 1), 5),
    ("1 Dec. 1783 to 13 Dec. 1783", (1783, 12, 1), (1783, 12, 13), 12),
    ("13 Dec. 1783 to 30 Dec. 1783", (1783, 12, 13), (1783, 12, 30), 17),
    ("1 Dec. 1783 to 15 Jan. 1784", (1783, 12, 1), (1784, 1, 15), 45),
    ("15 Jan. 1784 to De Luc, 9 Feb. 1784", (1784, 1, 15), (1784, 2, 9), 25),
    ("15 Jan. 1784 to De Luc, 1 Mar. 1784", (1784, 1, 15), (1784, 3, 1), 46),
    ("9 Feb. 1784 to 22 Feb. 1784", (1784, 2, 9), (1784, 2, 22), 13),
    ("22 Feb. 1784 to 1 Mar. 1784", (1784, 2, 22), (1784, 3, 1), 8),
    ("1 Mar. 1784 to 6 Mar. 1784", (1784, 3, 1), (1784, 3, 6), 5),
    ("6 Mar. 1784 to 4 Apr. 1784", (1784, 3, 6), (1784, 4, 4), 29),
    ("26 Nov. 1783 to the revision of 17 Apr. 1784", (1783, 11, 26), (1784, 4, 17), 143),
    ("12 Apr. 1784 to the reading 22 Apr. 1784", (1784, 4, 12), (1784, 4, 22), 10),
    ("15 Apr. 1784 (Banks) to the Thursday 22 Apr. 1784", (1784, 4, 15), (1784, 4, 22), 7),
    ("22 Apr. 1784 to 29 Apr. 1784", (1784, 4, 22), (1784, 4, 29), 7),
    ("29 Apr. 1784 to 6 May 1784", (1784, 4, 29), (1784, 5, 6), 7),
    ("26 Nov. 1783 to the reading 29 Apr. 1784", (1783, 11, 26), (1784, 4, 29), 155),
    ("26 Nov. 1783 to the Sequel 30 Apr. 1784", (1783, 11, 26), (1784, 4, 30), 156),
    ("15 Jan. 1784 to the reading 29 Apr. 1784", (1784, 1, 15), (1784, 4, 29), 105),
    ("29 Apr. 1784 to Watt to Fry 15 May 1784", (1784, 4, 29), (1784, 5, 15), 16),
    ("15 May 1784 to Blagden to Watt 25 May 1784", (1784, 5, 15), (1784, 5, 25), 10),
    ("25 May 1784 to 9 Aug. 1784", (1784, 5, 25), (1784, 8, 9), 76),
    ("29 Mar. 1784 (Banks's card on Blagden) to the election 5 May 1784", (1784, 3, 29), (1784, 5, 5), 37),
    ("5 May 1784 to 6 May 1784", (1784, 5, 5), (1784, 5, 6), 1),
    ("11 Aug. 1784 to 11 Nov. 1784", (1784, 8, 11), (1784, 11, 11), 92),
    ("29 Apr. 1784 to the print date 26 Nov. 1784", (1784, 4, 29), (1784, 11, 26), 211),
    ("15 Jan. 1783 to 15 Jan. 1784 (private copies of Cavendish)", (1783, 1, 15), (1784, 1, 15), 365),
    ("29 Apr. 1784 to Watt to De Luc 27 June 1786", (1784, 4, 29), (1786, 6, 27), 789),
    ("26 Apr. 1783 (Watt to Priestley) to Cavendish's reading 15 Jan. 1784", (1783, 4, 26), (1784, 1, 15), 264),
    ("29 Nov. 1783 (Watt at Priestley's 'last night') to 30 Nov. 1783", (1783, 11, 29), (1783, 11, 30), 1),
    ("22 Apr. 1784 to the reading of the Sequel 6 May 1784", (1784, 4, 22), (1784, 5, 6), 14),
    ("6 May 1784 (the Sequel read) to Watt to Fry 15 May 1784", (1784, 5, 6), (1784, 5, 15), 9),
    ("5 May 1784 (Blagden elected Secretary) to Watt to Fry 15 May 1784", (1784, 5, 5), (1784, 5, 15), 10),
]


def sec_b():
    for lab, a, b, want in I:
        got = days(a, b)
        assert got == want, (lab, got, want)
    say("§B %d intervals checked" % len(I))
    for lab, a, b, want in I:
        say(f"§B {lab}: {want} days")


# ------------------------------------------------------------------ §C ages
AGES = [
    ("De Luc, 9 Feb. 1784 (born 8 Feb. 1727)", (1727, 2, 8), (1784, 2, 9), (57, 0, 1)),
    ("De Luc at death, 7 Nov. 1817", (1727, 2, 8), (1817, 11, 7), (90, 8, 30)),
    ("Watt, 26 Nov. 1783 (born 19 Jan. 1736)", (1736, 1, 19), (1783, 11, 26), (47, 10, 7)),
    ("Watt, 29 Apr. 1784", (1736, 1, 19), (1784, 4, 29), (48, 3, 10)),
    ("Watt, 15 May 1784", (1736, 1, 19), (1784, 5, 15), (48, 3, 26)),
    ("Blagden, 5 May 1784 (born 17 Apr. 1748)", (1748, 4, 17), (1784, 5, 5), (36, 0, 18)),
    ("Blagden, 5 May 1784 (17 Apr. 1748 Old Style = 28 Apr. 1748 New Style)", (1748, 4, 28), (1784, 5, 5), (36, 0, 7)),
]


def sec_c():
    for lab, b, e, want in AGES:
        assert ymd(b, e) == want, (lab, ymd(b, e), want)
        say(f"§C {lab}: {want[0]} y {want[1]} m {want[2]} d")


# ------------------------------------------------------------------ §D dates that conflict
def sec_d():
    # Watt's letter to De Luc: print 'November 26, 1784' against the Sequel ('the 26th of November last', 30 Apr. 1784)
    # A date of 26 Nov. 1784 is after the Sequel of 30 Apr. 1784 and after the reading of 29 Apr. 1784 (211 days): it cannot be the date of a letter read on 29 Apr.
    assert dt.date(1784, 11, 26) > dt.date(1784, 4, 29)
    assert wd(1784, 11, 26) == "Friday"
    # 'April 1784' (Watt, 27 June 1786) for the letter to Priestley, written 26 Apr. 1783 (Saturday)
    assert wd(1783, 4, 26) == "Saturday"
    # Banks, 23 Apr. 1784: 'Your letter to Dr. Priestley of April 21, 1783': 21 Apr. 1783 is a Monday, 5 days before 26 Apr.
    assert wd(1783, 4, 21) == "Monday" and days((1783, 4, 21), (1783, 4, 26)) == 5
    # Cavendish's private copies: 'January 15, 1783' is a Wednesday; 15 Jan. 1784 is a Thursday (a Society meeting day)
    assert wd(1783, 1, 15) == "Wednesday" and wd(1784, 1, 15) == "Thursday"
    # a Thursday: Royal Society meetings of 1784 fall on Thursdays (22 Apr., 29 Apr., 6 May)
    for d in ((1784, 4, 22), (1784, 4, 29), (1784, 5, 6)):
        assert wd(*d) == "Thursday"
    say("§D 26 Nov. 1784 is a Friday and 211 days after the reading of 29 Apr. 1784; 21 Apr. 1783 Monday; 15 Jan. 1783 Wednesday")


# ------------------------------------------------------------------ §E 'Thursday se'nnight', 'next Thursday', 'Jeudi dernier'
def sec_e():
    # Banks to Watt, Thursday 15 Apr. 1784: 'next Thursday (the day on which the Royal Society resume their meetings)' = 22 Apr.
    assert wd(1784, 4, 15) == "Thursday"
    nxt = dt.date(1784, 4, 15) + dt.timedelta(days=7)
    assert nxt == dt.date(1784, 4, 22)
    # Banks to Watt, Tuesday 11 May 1784: 'Thursday se'nnight' = the Thursday a week before the last Thursday; 'last Thursday' = 6 May
    last = dt.date(1784, 5, 11) - dt.timedelta(days=(dt.date(1784, 5, 11).weekday() - 3) % 7)   # Thursday is weekday 3
    assert last == dt.date(1784, 5, 6)
    assert last - dt.timedelta(days=7) == dt.date(1784, 4, 29)
    # De Luc to Watt, Wednesday 12 May 1784: 'Jeudi dernier' = 6 May
    last2 = dt.date(1784, 5, 12) - dt.timedelta(days=(dt.date(1784, 5, 12).weekday() - 3) % 7)
    assert last2 == dt.date(1784, 5, 6)
    # Banks to Watt, Friday 23 Apr. 1784: 'last night' = Thursday 22 Apr.
    assert dt.date(1784, 4, 23) - dt.timedelta(days=1) == dt.date(1784, 4, 22)
    # Banks, 23 Apr.: 'Probably, on Thursday, May 6th' is a Thursday
    assert wd(1784, 5, 6) == "Thursday"
    # Watt to Banks, Wednesday 5 May 1784: 'on Sunday last' = 2 May
    assert wd(1784, 5, 2) == "Sunday"
    say("§E 'next Thursday' of Thursday 15 Apr. = 22 Apr.; 'Thursday se'nnight' of Tuesday 11 May = 29 Apr.; 'last Thursday' of 11 May = 6 May; "
        "De Luc's 'Jeudi dernier' of Wednesday 12 May = 6 May; Watt's 'Sunday last' of 5 May = 2 May")


# ------------------------------------------------------------------ §F Laplace's "plus de 2 1/2 gros" in grains (Table II of the Traite: 72 grains to the gros)
def sec_f():
    GROS = 72
    assert F(5, 2) * GROS == 180 and 5 * GROS == 360
    say("§F 2 1/2 gros = %d grains; 5 gros = %d grains (72 grains to the gros, Table II of the Traite, chapter 5)" % (2.5 * GROS, 5 * GROS))


def main():
    for f in (sec_a, sec_b, sec_c, sec_d, sec_e, sec_f):
        f()
    print("PASS")


if __name__ == "__main__":
    main()
