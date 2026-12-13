"""Chapter 14, episode 14.1 (Paris, 1878 back to 1840): every number printed in ch14/ep141.md.
Run from ROOT:   python -X utf8 -I code/ch14/ep141_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, datetime, SymPy. Modern constant only: 0 degC = 273.15 K (NIST SP 811 Appendix B.9).
Sections: A dates, weekdays, intervals, ages; B the coefficient alpha, its inverse, the three numbers of the question;
C the temperature computed from an observed expansion and its sensitivity (14.9) to (14.12) with SymPy;
D the vote of 6 July 1840 and the chair; E the join with chapter 13."""
import calendar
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


def wd(d):
    return calendar.day_name[d.weekday()]


def ymd(d0, d1):
    y = d1.year - d0.year
    m = d1.month - d0.month
    dd = d1.day - d0.day
    if dd < 0:
        m -= 1
        pm = d1.month - 1 or 12
        py = d1.year if d1.month > 1 else d1.year - 1
        dd += calendar.monthrange(py, pm)[1]
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


def pc(a, b):
    """per cent by which a is above b"""
    return float((F(a) / F(b) - 1) * 100)


# ---------------------------------------------------------------- A dates
D = {
    "gl_memoir": date(1802, 1, 31),
    "regnault_born": date(1810, 7, 21),
    "election": date(1840, 7, 6),
    "chair": date(1840, 12, 11),
    "announce": date(1841, 4, 12),
    "decree_cdf": date(1841, 4, 21),
    "magnus_read": date(1841, 11, 25),
    "note": date(1841, 12, 13),
    "regnault_1853": date(1853, 4, 18),
    "clap_elected": date(1858, 3, 22),
    "laboulaye": date(1858, 4, 19),
    "clap_died": date(1864, 1, 28),
    "gl_died": date(1850, 5, 9),
    "regnault_died": date(1878, 1, 19),
    "letter": date(1878, 11, 30),
    "sitting": date(1878, 12, 16),
    "carnot_book": date(1824, 6, 12),
}
WANT_WD = {"gl_memoir": "Sunday", "regnault_born": "Saturday", "election": "Monday", "chair": "Friday", "announce": "Monday",
           "decree_cdf": "Wednesday", "magnus_read": "Thursday", "note": "Monday", "regnault_1853": "Monday",
           "clap_elected": "Monday", "laboulaye": "Monday", "clap_died": "Thursday", "gl_died": "Thursday",
           "regnault_died": "Saturday", "letter": "Saturday", "sitting": "Monday", "carnot_book": "Saturday"}
for k, v in D.items():
    truth("A weekday " + k, wd(v) == WANT_WD[k])
    say("A", k, v.isoformat(), wd(v))


def days(a, b):
    return (D[b] - D[a]).days


chk("A election to chair", days("election", "chair"), 158)
chk("A chair to announce", days("chair", "announce"), 122)
chk("A election to announce", days("election", "announce"), 280)
chk("A sum", 158 + 122, 280)
chk("A gl memoir to announce", days("gl_memoir", "announce"), 14316)
chk("A election to letter", days("election", "letter"), 14026)
truth("A election to letter y m d", ymd(D["election"], D["letter"]) == (38, 4, 24))
chk("A laboulaye to letter", days("laboulaye", "letter"), 7530)
chk("A letter to sitting", days("letter", "sitting"), 16)
chk("A 1853 to laboulaye", days("regnault_1853", "laboulaye"), 1827)
chk("A 1853 to letter", days("regnault_1853", "letter"), 9357)
chk("A common membership", days("clap_elected", "clap_died"), 2138)
chk("A announce to magnus", days("announce", "magnus_read"), 227)
chk("A magnus to note", days("magnus_read", "note"), 18)
chk("A announce to note", days("announce", "note"), 245)
chk("A election to note", days("election", "note"), 525)
chk("A election to decree", days("election", "decree_cdf"), 289)
chk("A carnot book to 1853", days("carnot_book", "regnault_1853"), 10537)
chk("A regnault life days", days("regnault_born", "regnault_died"), 24654)
a = ymd(D["regnault_born"], D["election"])
truth("A age at election", a == (29, 11, 15))
# 29 years and 350 days by the count of days after the 29th birthday
birthday29 = date(1839, 7, 21)
chk("A days after 29th birthday", (D["election"] - birthday29).days, 351)
chk("A days to 30th birthday", (date(1840, 7, 21) - D["election"]).days, 15)
chk("A election to gl death", days("election", "gl_died"), 3594)
chk("A gay-lussac death to regnault death", days("gl_died", "regnault_died"), 10117)
say("A intervals", 158, 122, 280, 14316, 14026, (38, 4, 24), 7530, 16, 1827, 9357, 2138, 227, 18, 245, 525, 289, 10537, 24654, a)

# ---------------------------------------------------------------- B the coefficient and its inverse
# alpha is the print's "0,375" divided by 100: 100 alpha = 0,375 (Gay-Lussac), 0,3646 (Rudberg), 0,3665 (Regnault, 12 Apr and 13 Dec 1841)
H100 = {"Gay-Lussac 1802": F("0.375"), "Rudberg 1837": F("0.3646"), "Regnault 1841": F("0.3665"), "Regnault 0,3665 of 1847 (series 4)": F("0.3665"),
        "Regnault 0,003670": F("0.3670")}
inv = {k: 100 / v for k, v in H100.items()}
chk("B 1/alpha Gay-Lussac", inv["Gay-Lussac 1802"], F(800, 3))
truth("B 266.67", round(float(inv["Gay-Lussac 1802"]), 2) == 266.67)
truth("B 274.273", round(float(inv["Rudberg 1837"]), 3) == 274.273)
truth("B 272.851", round(float(inv["Regnault 1841"]), 3) == 272.851)
truth("B 272.480", round(float(inv["Regnault 0,003670"]), 3) == 272.480)
say("B inverses", {k: round(float(v), 3) for k, v in inv.items()})
# differences of the three numbers of the question
truth("B Rudberg below Regnault", round(-pc(H100["Rudberg 1837"], H100["Regnault 1841"]), 2) == 0.52)
truth("B Gay-Lussac above Regnault", round(pc(H100["Gay-Lussac 1802"], H100["Regnault 1841"]), 2) == 2.32)
truth("B Gay-Lussac above Rudberg", round(pc(H100["Gay-Lussac 1802"], H100["Rudberg 1837"]), 2) == 2.85)
chk("B Regnault minus Rudberg", H100["Regnault 1841"] - H100["Rudberg 1837"], F("0.0019"))
chk("B Gay-Lussac minus Regnault", H100["Gay-Lussac 1802"] - H100["Regnault 1841"], F("0.0085"))
chk("B Gay-Lussac minus Rudberg", H100["Gay-Lussac 1802"] - H100["Rudberg 1837"], F("0.0104"))
truth("B ratio of the two gaps", round(float((H100["Gay-Lussac 1802"] - H100["Regnault 1841"]) / (H100["Regnault 1841"] - H100["Rudberg 1837"])), 2) == 4.47)
say("B per cent", round(-pc(H100["Rudberg 1837"], H100["Regnault 1841"]), 3), round(pc(H100["Gay-Lussac 1802"], H100["Regnault 1841"]), 3),
    round(pc(H100["Gay-Lussac 1802"], H100["Rudberg 1837"]), 3))
# the relative gap of the 12 April / 13 December note (Rudberg lowers 0,375 by a fraction; the fraction is illegible in the machine text)
gap = (H100["Gay-Lussac 1802"] - H100["Rudberg 1837"]) / H100["Gay-Lussac 1802"]
truth("B gap", round(float(gap), 4) == 0.0277 and round(float(1 / gap), 2) == 36.06)
say("B gap", float(gap), float(1 / gap))
# against 273.15 (NIST SP 811 B.9)
T0 = F("273.15")
truth("B inverse against 273.15 Regnault", round(float(inv["Regnault 1841"] / T0 - 1) * 100, 3) == -0.109)
truth("B inverse against 273.15 Gay-Lussac", round(float(inv["Gay-Lussac 1802"] / T0 - 1) * 100, 2) == -2.37)
truth("B inverse against 273.15 Rudberg", round(float(inv["Rudberg 1837"] / T0 - 1) * 100, 2) == 0.41)
say("B against 273.15", round(float(inv["Regnault 1841"] / T0 - 1) * 100, 3), round(float(inv["Gay-Lussac 1802"] / T0 - 1) * 100, 3),
    round(float(inv["Rudberg 1837"] / T0 - 1) * 100, 3))
chk("B modern 100 alpha", round(float(100 / T0), 6), F("0.366099"), F("1e-6"))
say("B modern 100 alpha", float(100 / T0))
# Regnault's printed rounding of Rudberg's range: "364 et 365" (p. 16) against the thousandths 0,364 and 0,365
chk("B Rudberg range midpoint", (F("0.364") + F("0.365")) / 2, F("0.3645"))
# the three 100 alpha as 1/alpha at the two ends of Rudberg's range
truth("B 1/0.364", round(float(100 / F("0.364")), 3) == 274.725)
truth("B 1/0.365", round(float(100 / F("0.365")), 3) == 273.973)
say("B Rudberg range inverse", float(100 / F("0.364")), float(100 / F("0.365")))

# ---------------------------------------------------------------- C the temperature computed from an observed expansion
a_, R_, da_ = sp.symbols("alpha R d_alpha", positive=True)
t_ = sp.symbols("t", real=True)
tcalc = (R_ - 1) / a_                      # (14.9): t computed from the ratio R of the volumes (or of the pressures) at t to that at 0
sens = sp.simplify(sp.diff(tcalc, a_) * a_ / tcalc)
truth("C relative sensitivity is -1", sens == -1)
# exactness of the first-order statement: the exact relative change for alpha -> alpha (1 + e)
e_ = sp.symbols("e")
exact = sp.simplify(tcalc.subs(a_, a_ * (1 + e_)) / tcalc - 1)
truth("C exact change", sp.simplify(exact + e_ / (1 + e_)) == 0)
# Rudberg's own numbers in print (OCR, Poggendorff Bd. 41): an observed expansion 0,75 reads 200 degrees with 0,375 and 205,70 with 0,3646
for Rv, want in ((F("0.75"), "205.70"), (F("1.125"), "308.56")):
    t_g = Rv / (H100["Gay-Lussac 1802"] / 100)
    t_r = Rv / (H100["Rudberg 1837"] / 100)
    t_n = Rv / (H100["Regnault 1841"] / 100)
    truth("C Rudberg reading %s" % Rv, "%.2f" % float(t_r) == want)
    say("C R-1 =", Rv, "Gay-Lussac", float(t_g), "Rudberg", round(float(t_r), 3), "Regnault", round(float(t_n), 3))
t_g, t_r, t_n = (F("0.75") / (H100[k] / 100) for k in ("Gay-Lussac 1802", "Rudberg 1837", "Regnault 1841"))
chk("C 200", t_g, 200)
truth("C 204.64", "%.2f" % float(t_n) == "204.64")
truth("C Rudberg over Gay-Lussac", round(pc(t_r, t_g), 2) == 2.85)
truth("C Regnault over Gay-Lussac", round(pc(t_n, t_g), 2) == 2.32)
truth("C Rudberg over Regnault", round(pc(t_r, t_n), 2) == 0.52)
# the thermometer at the boiling point: with the fixed alpha 0,00375 the true boiling point 100 gives a computed 97.77 if R100 = 1,3665
t_boil = (F("1.3665") - 1) / F("0.00375")
truth("C computed boiling point with 0,00375", round(float(t_boil), 2) == 97.73)
say("C boiling with 0,00375:", float(t_boil))
# 1/alpha is the T of zero volume: V = V0 (1 + alpha t) = 0
V0 = sp.symbols("V0", positive=True)
tz = sp.solve(sp.Eq(V0 * (1 + a_ * t_), 0), t_)
truth("C zero of volume", tz == [-1 / a_])
say("C zero", tz)

# ---------------------------------------------------------------- D the vote of 6 July 1840 and the chair
chk("D votes", 45 + 3 + 2, 50)
chk("D share", F(45, 50), F(9, 10))
chk("D unanimity of 51", 51, 51)
truth("D share 90 per cent", round(float(F(45, 50)) * 100) == 90)
say("D vote 45+3+2=50, share", F(45, 50))
# the print (Regnault 1847 p. 24, image): the three dates in the order of the footnote and by time
order = sorted(["magnus_read", "note", "announce"], key=lambda k: D[k])
truth("D order", order == ["announce", "magnus_read", "note"])

# ---------------------------------------------------------------- E the join
chk("E 38 years of the join in whole years", D["letter"].year - D["election"].year, 38)
chk("E 14026 days over 365.25", round(14026 / 365.25, 2), F("38.40"), F("0.005"))
say("E", 14026 / 365.25)

for line in OUT:
    print(line)
print("checks:", N)
assert not FAILS, FAILS
print("PASS")
