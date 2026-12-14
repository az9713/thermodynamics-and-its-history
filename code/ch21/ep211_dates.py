"""ep211_dates.py: weekdays, day counts, page count and name counts of episode 21.1 (ch21/ep211.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch21/ep211_dates.py   (standard library only).
Every date is New Style. A weekday or a day count of the text is asserted here with the number that the text prints.
Marks: the date of the letter is PRINTED (Italian print It. p. 366, read on the page image by this stage); the dates of the other documents are
named in the notes of the episode; the counts are RECOMPUTED here. The name counts are counts of the machine text of the translation of 1910
(OCR only) and are asserted only as sums, because the text itself is not kept in the repository."""
import datetime as dt

D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
N = 0


def chk(name, cond):
    global N
    N += 1
    if not cond:
        raise SystemExit("FAIL: " + name)


def wd(d):
    return WD[d.weekday()]


def days(a, b):
    return (b - a).days


DATES = {
    "letter": (D(1858, 3, 12), "Fri"),               # "Genova, 12 Marzo 1858", It. p. 366
    "clausius_1857": (D(1857, 1, 5), "Mon"),         # date line of the paper of 1857 (chapter 20)
    "clausius_1858": (D(1858, 8, 14), "Sat"),        # date line of the paper of 1858 (chapter 20)
    "karlsruhe_1858": (D(1858, 9, 18), "Sat"),       # Clausius reads at the meeting of naturalists (chapter 20)
    "bonn_1857": (D(1857, 9, 22), "Tue"),            # Buijs-Ballot at Bonn (chapter 20, OCR only)
    "marriage": (D(1857, 9, 24), "Thu"),             # Cannizzaro's marriage at Florence (Zingales 2012 p. 73, SEC)
    "may_lo": (D(1858, 5, 1), "Sat"),                # "May 1858" by a catalogue note: the two ends of the month
    "may_hi": (D(1858, 5, 31), "Mon"),
    "dec_1": (D(1858, 12, 1), "Wed"),                # "1 December 1858" by the digitiser's date
    "faraday": (D(1872, 5, 30), "Thu"),              # the Faraday Lecture
    "congress_1": (D(1860, 9, 3), "Mon"),            # first session at Karlsruhe, 1860
}
for k, (d, w) in DATES.items():
    chk("weekday of %s is %s" % (k, w), wd(d) == w)


def d(k):
    return DATES[k][0]


L = d("letter")
COUNTS = [
    ("letter to clausius_1858", days(L, d("clausius_1858")), 155),
    ("letter to karlsruhe_1858", days(L, d("karlsruhe_1858")), 190),
    ("clausius_1858 to karlsruhe_1858", days(d("clausius_1858"), d("karlsruhe_1858")), 35),
    ("clausius_1857 to letter", days(d("clausius_1857"), L), 431),
    ("bonn_1857 to letter", days(d("bonn_1857"), L), 171),
    ("marriage to letter", days(d("marriage"), L), 169),
    ("letter to may_lo", days(L, d("may_lo")), 50),
    ("letter to may_hi", days(L, d("may_hi")), 80),
    ("letter to dec_1", days(L, d("dec_1")), 264),
    ("letter to faraday", days(L, d("faraday")), 5193),
    ("letter to congress_1", days(L, d("congress_1")), 906),
]
for name, got, want in COUNTS:
    chk("%s: got %d want %d" % (name, got, want), got == want)

# ---- hand arithmetic of the text
chk("155 = 19 + 30 + 31 + 30 + 31 + 14 (12 March to 14 August: the rest of March, April, May, June, July, then 14 days)", 19 + 30 + 31 + 30 + 31 + 14 == 155)
chk("35 = 17 + 18 (14 August to 31 August, then 18 days of September)", 17 + 18 == 35 and 155 + 35 == 190)
chk("431 = 365 + 26 + 28 + 12 (5 January 1857 to 5 January 1858, then to 12 March 1858; 1858 is not a leap year)", 365 + 26 + 28 + 12 == 431 and 1858 % 4 != 0)
chk("171 = 8 + 31 + 30 + 31 + 31 + 28 + 12 (22 September 1857 to 12 March 1858)", 8 + 31 + 30 + 31 + 31 + 28 + 12 == 171 and 171 - 2 == 169)
chk("50 = 19 + 30 + 1 and 80 = 19 + 30 + 31 and 264 = 19 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 1",
    19 + 30 + 31 == 80 and 19 + 30 + 1 == 50 and 19 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 1 == 264)
chk("the range for 'May 1858' is 50 to 80 days and the day 1 December 1858 is 264 days", (50, 80, 264) == tuple(c[1] for c in COUNTS[6:9]))

# ---- the weekday arithmetic that the text uses
chk("155 days move a Friday to a Saturday (155 = 22 x 7 + 1)", 155 == 22 * 7 + 1 and WD[(WD.index("Fri") + 155) % 7] == "Sat")
chk("190 days move a Friday to a Saturday (190 = 27 x 7 + 1)", 190 == 27 * 7 + 1 and WD[(WD.index("Fri") + 190) % 7] == "Sat")
chk("35 days are 5 weeks: Saturday to Saturday", 35 == 5 * 7)
chk("431 days move a Monday to a Friday (431 = 61 x 7 + 4)", 431 == 61 * 7 + 4 and WD[(WD.index("Mon") + 431) % 7] == "Fri")

# ---- pages and names
chk("Italian pp. 321 to 366 are 46 pages", 366 - 321 + 1 == 46)
chk("the translation of 1910 runs from p. 1 to p. 55 (the page of the date line)", 55 - 1 + 1 == 55)
chk("the six names of the text of the translation: 13 + 11 + 7 + 4 + 2 + 1 = 38 hits", 13 + 11 + 7 + 4 + 2 + 1 == 38)
chk("the first list of names (Gerhardt 12, Dumas 8) has 2 more hits than the second (11, 7)", (12 + 8) - (11 + 7) == 2)

# ---- years that the text prints
chk("5193 days are 14.22 years of 365.25 days", abs(5193 / 365.25 - 14.22) < 0.005)
chk("431 days are 1.18 years of 365.25 days", abs(431 / 365.25 - 1.18) < 0.005)

# ---- the letter is not a Sunday and the day before the reading is a Friday
chk("12 March 1858 is not a Sunday and 17 September 1858 is a Friday", wd(L) != "Sun" and wd(D(1858, 9, 17)) == "Fri")

print("%d checks" % N)
print("PASS")
