"""ep201_dates.py: weekdays and day counts of episode 20.1 (ch20/ep201.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch20/ep201_dates.py   (standard library only).
Every date is New Style. A weekday or a day count of the text is asserted here with the number that the text prints.
Marks: a date is PRINTED when a document gives it (the date line of the paper of 1857, p. 380, read on the page image);
the others are dates of other documents, named in the notes of the episode; the counts are RECOMPUTED here."""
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


# ---- the dates of the episode, with the weekday that the text prints
DATES = {
    "gas_paper": (D(1857, 1, 5), "Mon"),          # date line, Annalen 100 p. 380 (page image)
    "last_act_19": (D(1865, 4, 24), "Mon"),       # the last dated act of chapter 19
    "manual_preface": (D(1859, 9, 22), "Thu"),    # preface of the Manual (chapter 19)
    "path_paper": (D(1858, 8, 14), "Sat"),        # date line of the paper of 1858 (chapter 20, episode 20.9)
    "kronig_read": (D(1856, 5, 30), "Fri"),       # by the layout of a list (label H)
    "kronig_sign_lo": (D(1856, 7, 1), "Tue"),     # "Berlin, im Juli 1856": first day
    "kronig_sign_hi": (D(1856, 7, 31), "Thu"),    # last day
    "lecture": (D(1857, 2, 12), "Thu"),
    "kronig_second": (D(1857, 3, 20), "Fri"),
    "hirn_report": (D(1857, 3, 22), "Sun"),
    "clausius_called": (D(1855, 8, 29), "Wed"),
    "clausius_letter": (D(1856, 3, 20), "Thu"),
    "joule_note": (D(1856, 10, 20), "Mon"),
    "clausius_reply": (D(1856, 11, 16), "Sun"),
    "paper_1850_lo": (D(1850, 4, 1), "Mon"),      # the paper of 1850 was printed in April and May 1850: the two ends (1 April to 31 May)
    "paper_1850_hi": (D(1850, 5, 31), "Fri"),
    "herapath_memoir": (D(1820, 5, 23), "Tue"),   # "May 23, 1820" at the end of the print, Annals of Philosophy n.s. 1 p. 416
    "waterston_written": (D(1845, 9, 1), "Mon"),
    "joule_read": (D(1848, 10, 3), "Tue"),
    "joule_letter": (D(1857, 8, 22), "Sat"),      # Joule's letter to the editors of the Phil. Mag. (episode 20.4)
    "aug_1": (D(1857, 8, 1), "Sat"),              # the English print is of Aug. 1857: the two ends of the month
    "aug_31": (D(1857, 8, 31), "Mon"),
}
for k, (d, w) in DATES.items():
    chk("weekday of %s is %s" % (k, w), wd(d) == w)

g = DATES["gas_paper"][0]


def d(k):
    return DATES[k][0]


# ---- the counts, each with the number that the text prints
COUNTS = [
    ("last_act_19 minus gas_paper (the join to chapter 19)", days(g, d("last_act_19")), 3031),
    ("path_paper to last_act_19", days(d("path_paper"), d("last_act_19")), 2445),
    ("manual_preface to last_act_19", days(d("manual_preface"), d("last_act_19")), 2041),
    ("kronig_read to gas_paper", days(d("kronig_read"), g), 220),
    ("kronig_sign_lo to gas_paper", days(d("kronig_sign_lo"), g), 188),
    ("kronig_sign_hi to gas_paper", days(d("kronig_sign_hi"), g), 158),
    ("kronig_read to kronig_sign_lo", days(d("kronig_read"), d("kronig_sign_lo")), 32),
    ("kronig_read to kronig_sign_hi", days(d("kronig_read"), d("kronig_sign_hi")), 62),
    ("gas_paper to lecture", days(g, d("lecture")), 38),
    ("lecture to hirn_report", days(d("lecture"), d("hirn_report")), 38),
    ("gas_paper to hirn_report", days(g, d("hirn_report")), 76),
    ("gas_paper to kronig_second", days(g, d("kronig_second")), 74),
    ("clausius_called to clausius_letter", days(d("clausius_called"), d("clausius_letter")), 204),
    ("clausius_called to gas_paper", days(d("clausius_called"), g), 495),
    ("clausius_letter to gas_paper", days(d("clausius_letter"), g), 291),
    ("clausius_reply to gas_paper", days(d("clausius_reply"), g), 50),
    ("kronig_read to joule_note", days(d("kronig_read"), d("joule_note")), 143),
    ("paper_1850_lo to gas_paper", days(d("paper_1850_lo"), g), 2471),
    ("paper_1850_hi to gas_paper", days(d("paper_1850_hi"), g), 2411),
    ("gas_paper to joule_letter", days(g, d("joule_letter")), 229),
    ("gas_paper to path_paper", days(g, d("path_paper")), 586),
    ("gas_paper to aug_1", days(g, d("aug_1")), 208),
    ("gas_paper to aug_31", days(g, d("aug_31")), 238),
    ("herapath_memoir to gas_paper", days(d("herapath_memoir"), g), 13376),
    ("waterston_written to gas_paper", days(d("waterston_written"), g), 4144),
    ("joule_read to gas_paper", days(d("joule_read"), g), 3016),
    ("joule_read to kronig_read", days(d("joule_read"), d("kronig_read")), 2796),
]
for name, got, want in COUNTS:
    chk("%s: got %d want %d" % (name, got, want), got == want)

# ---- the years that the text prints (calendar years of the interval, from the counts above)
chk("3031 days is 8.30 years of 365.25 days", abs(3031 / 365.25 - 8.30) < 0.005)
chk("2411 to 2471 days is 6.60 to 6.77 years", abs(2411 / 365.25 - 6.60) < 0.005 and abs(2471 / 365.25 - 6.77) < 0.005)
chk("13376 days is 36.62 years", abs(13376 / 365.25 - 36.62) < 0.005)
chk("4144 days is 11.35 years", abs(4144 / 365.25 - 11.35) < 0.005)
chk("3016 days is 8.26 years", abs(3016 / 365.25 - 8.26) < 0.005)
chk("220 days is 7.2 months of 30.44 days", abs(220 / 30.44 - 7.23) < 0.01)

# ---- the order of the five dates of the statement on priority (the text lists them in this order)
order = [d("herapath_memoir"), d("waterston_written"), d("joule_read"), d("kronig_read"), g]
chk("the five dates are in increasing order", order == sorted(order))

# ---- the page count of the paper: pp. 353 to 380 inclusive
chk("pp. 353 to 380 are 28 pages", 380 - 353 + 1 == 28)

# ---- the claim that the 17 Berlin session dates of the list are all Fridays is checked in code/ch20/units.py section 1 (17 dates);
# here only the day of Krönig's reading is repeated.
chk("30 May 1856 is a Friday", wd(d("kronig_read")) == "Fri")

# ---- the sums that tie the intervals together
chk("32 + 188 = 220 and 62 + 158 = 220", 32 + 188 == 220 and 62 + 158 == 220)
chk("586 + 2445 = 3031", 586 + 2445 == 3031)
chk("38 + 38 = 76", 38 + 38 == 76)
chk("204 + 291 = 495", 204 + 291 == 495)
chk("2471 - 2411 = 60 days (1 April to 31 May)", 2471 - 2411 == 60 and days(d("paper_1850_lo"), d("paper_1850_hi")) == 60)

# ---- the hand arithmetic of the text (episode 20.1, lines (20.7) to (20.9))
for name, n, w_from, w_to in [("38", 38, "Mon", "Thu"), ("74", 74, "Mon", "Fri"), ("76", 76, "Mon", "Sun"), ("220", 220, "Fri", "Mon"),
                              ("3031", 3031, "Mon", "Mon"), ("204", 204, "Wed", "Thu")]:
    chk("%d days move %s to %s" % (n, w_from, w_to), WD[(WD.index(w_from) + n) % 7] == w_to)
chk("38 = 3, 74 = 4, 76 = 6 modulo 7", (38 % 7, 74 % 7, 76 % 7) == (3, 4, 6))
chk("220 = 31 x 7 + 3 and 3031 = 433 x 7", 220 == 31 * 7 + 3 and 3031 == 433 * 7)
chk("hand count 30 May to 30 Dec 1856: 31+30+31+31+30+31+30 = 214, plus 6 = 220", 31 + 30 + 31 + 31 + 30 + 31 + 30 == 214 and 214 + 6 == 220)
chk("hand count 3031: 8 x 365 + 2 = 2922 and 26 + 28 + 31 + 24 = 109", 8 * 365 + 2 == 2922 and 26 + 28 + 31 + 24 == 109 and 2922 + 109 == 3031)
chk("leap days 1860 and 1864 lie between 5 Jan 1857 and 5 Jan 1865 and 1865 is not leap",
    [y for y in range(1857, 1865) if (y % 4 == 0)] == [1860, 1864] and 1865 % 4 != 0)
chk("hand count 586: 365 + 212 + 9", 365 + 212 + 9 == 586 and 31 + 28 + 31 + 30 + 31 + 30 + 31 == 212)
chk("the print of Clausius p. 376: product 3 g p v = 235135.7465 against the printed 235130", abs(3 * 9.80896 * 10333 * 0.7733 - 235135.7465) < 5e-4
    and abs(3 * 9.80896 * 10333 * 0.7733 - 235130 - 5.7465) < 5e-4 and abs((3 * 9.80896 * 10333 * 0.7733 - 235130) / 235130 * 100 - 0.0024) < 5e-5)
chk("3/2 x (1.421 - 1) = 0.6315, the printed K/H (a numerical agreement only; the relation is the work of 20.7)", abs(1.5 * (1.421 - 1) - 0.6315) < 1e-12)
chk("the leap year 1856 has 366 days and 30 May to 5 Jan lies in 1856 to 1857", dt.date(1856, 12, 31).timetuple().tm_yday == 366)

print("%d checks" % N)
print("PASS")
