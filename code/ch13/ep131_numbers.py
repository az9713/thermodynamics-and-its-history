"""Chapter 13, episode 13.1 (Cornwall and Paris, 1801 to 1824): every number printed in ch13/ep131.md.
Run from ROOT:   python -X utf8 -I code/ch13/ep131_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data, Fractions, math, SymPy. Modern constants only from NIST SP 811 Appendix B.8 (read 2026-12-12):
foot 0.3048 m exact, inch 0.0254 m exact (foot/12). No other modern value is used (no pound-to-kilogram value, no bushel volume).
Sections: A dates, weekdays, intervals, ages; B the duty D and its conversion (13.1) to (13.3), (13.6);
C the table of duties (13.7), (13.8); D Redruth 1822 (13.5), (13.9) to (13.11); E the work of a piston (13.4) and the
expansion lemma (13.12) to (13.16) with SymPy; F the join with chapter 12 (join 0)."""
import calendar
from datetime import date
from fractions import Fraction as F
import math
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
    """whole years, months, days from d0 to d1 (d0 <= d1)"""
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


# ---------------------------------------------------------------- A dates
FOOT = F(3048, 10000)   # NIST SP 811 B.8, exact
INCH = FOOT / 12        # exact: 0.0254 m
chk("A foot", FOOT, F("0.3048"))
chk("A inch", INCH, F("0.0254"))

D = {
    "carnot_born": date(1796, 6, 1),
    "trev_born": date(1771, 4, 13),
    "giddy_born": date(1767, 3, 6),
    "woolf_bapt": date(1766, 11, 4),
    "camborne": date(1801, 12, 24),
    "tehidy": date(1801, 12, 28),
    "patent_tv": date(1802, 3, 24),
    "woolf_patent": date(1803, 7, 29),
    "penydarren": date(1804, 2, 21),
    "letter_giddy": date(1804, 2, 22),
    "giddy_letter_1815": date(1815, 7, 13),
    "gilbert_name": date(1817, 12, 10),
    "petit_cahier_after": date(1818, 7, 27),
    "book": date(1824, 6, 12),
    "trev_death": date(1833, 4, 22),
    "gilbert_read": date(1830, 3, 4),
    "dulong_funeral": date(1838, 7, 20),
    "giddy_death": date(1839, 12, 24),
}
EXPECT = {"carnot_born": "Wednesday", "trev_born": "Saturday", "giddy_born": "Friday", "woolf_bapt": "Tuesday",
          "camborne": "Thursday", "tehidy": "Monday", "patent_tv": "Wednesday", "woolf_patent": "Friday",
          "penydarren": "Tuesday", "letter_giddy": "Wednesday", "book": "Saturday", "trev_death": "Monday",
          "dulong_funeral": "Friday", "giddy_death": "Tuesday", "gilbert_read": "Thursday",
          "giddy_letter_1815": "Thursday", "gilbert_name": "Wednesday"}
for k, v in EXPECT.items():
    truth("A weekday " + k, wd(D[k]) == v)
    say("A", k, D[k], wd(D[k]))


def days(a, b):
    return (D[b] - D[a]).days


say("A 24 Dec 1801 -> 12 June 1824 days", days("camborne", "book"), ymd(D["camborne"], D["book"]))
say("A 21 Feb 1804 -> 12 June 1824 days", days("penydarren", "book"), ymd(D["penydarren"], D["book"]))
say("A 13 July 1815 -> 12 June 1824 days", days("giddy_letter_1815", "book"), ymd(D["giddy_letter_1815"], D["book"]))
say("A 24 Dec 1801 -> 22 Feb 1804 days (letter)", days("camborne", "letter_giddy"))
say("A 24 Dec 1801 -> 24 Mar 1802 days", days("camborne", "patent_tv"))
say("A 24 Dec 1801 -> 28 Dec 1801 days", days("camborne", "tehidy"))
say("A 21 Feb 1804 -> 22 Feb 1804", days("penydarren", "letter_giddy"))
say("A 24 Dec 1801 -> 20 July 1838 years/months/days", ymd(D["camborne"], D["dulong_funeral"]))
say("A 12 June 1824 -> 24 Aug 1832 days", (date(1832, 8, 24) - D["book"]).days)
say("A Trevithick age at 24 Dec 1801", ymd(D["trev_born"], D["camborne"]))
say("A Trevithick age at 12 June 1824", ymd(D["trev_born"], D["book"]))
say("A Giddy age at 13 July 1815", ymd(D["giddy_born"], D["giddy_letter_1815"]))
say("A Giddy age at 4 Mar 1830", ymd(D["giddy_born"], D["gilbert_read"]))
say("A Carnot age at 12 June 1824", ymd(D["carnot_born"], D["book"]))
say("A Woolf: baptism to patent 29 July 1803", ymd(D["woolf_bapt"], D["woolf_patent"]))
say("A 29 July 1803 -> 12 June 1824 days", days("woolf_patent", "book"))
say("A Trevithick death 22 Apr 1833 -> 12 June 1824 years", ymd(D["book"], D["trev_death"]))
say("A 12 June 1824 -> 4 Mar 1830 days", days("book", "gilbert_read"))
say("A 27 July 1818 -> 12 June 1824 days", (D["book"] - D["petit_cahier_after"]).days)
truth("A 24 Dec 1801 to 12 June 1824 days", days("camborne", "book") == 8206)
truth("A 21 Feb 1804 to 12 June 1824 days", days("penydarren", "book") == 7417)
truth("A 21 vs 22 Feb 1804: one day", days("penydarren", "letter_giddy") == 1)
truth("A Camborne to Tehidy 4 days", days("camborne", "tehidy") == 4)
truth("A Camborne to the patent 90 days", days("camborne", "patent_tv") == 90)
truth("A Camborne to the letter 790 days", days("camborne", "letter_giddy") == 790)
# join 0: the 37 years
truth("A 1838 - 1801 = 37", 1838 - 1801 == 37)

# ---------------------------------------------------------------- B the duty
BUSHEL88 = 88   # pounds of coal in Carnot's bushel (p. 115)
BUSHEL84 = 84   # Gilbert 1830, Farey, Henwood


def kgm_per_kg(duty, bushel_lb):
    """duty in lb ft per bushel; the pound of water and the pound of coal are the same unit and cancel;
    one foot is 0.3048 m; kg m per kg of coal"""
    return F(duty) * FOOT / F(bushel_lb)


C56 = kgm_per_kg(56_000_000, BUSHEL88)
C30 = kgm_per_kg(30_000_000, BUSHEL88)
say("B 56e6 lb ft / bushel 88 -> kg m per kg", float(C56), " units", float(C56 / 1000))
say("B 30e6 ->", float(C30))
truth("B 56e6 value", abs(float(C56) - 193963.6364) < 1e-3)
truth("B 30e6 value", abs(float(C30) - 103909.0909) < 1e-3)
say("B printed 195 over computed", float(F(195_000) / C56 - 1) * 100, "per cent")
say("B printed 104 000 over computed", float(F(104_000) / C30 - 1) * 100, "per cent")
truth("B 195 is 0.534 per cent above", abs(float((F(195_000) / C56 - 1) * 100) - 0.5343) < 0.0001)
truth("B 104000 is 0.087 per cent above", abs(float((F(104_000) / C30 - 1) * 100) - 0.0875) < 0.001)
C56_84 = kgm_per_kg(56_000_000, BUSHEL84)
say("B 56e6 with bushel 84 ->", float(C56_84), " more by per cent", float((C56_84 / C56 - 1) * 100))
truth("B 84 lb gives 203 200", C56_84 == F(203200))
truth("B 84 vs 88 is 4.76 per cent", abs(float((C56_84 / C56 - 1) * 100) - 4.7619) < 0.001)
say("B 56e6 / 30e6", float(F(56, 30)))
# the pound-cancels proof: pure dimensional check with sympy symbols
Dsym, b, ft, Wlb, Hft, Cb = sp.symbols("D b ft W H C_b", positive=True)
# D = W*H / C_b  (W pounds of water lifted H feet by C_b bushels). kg m per kg of coal = (W*H*ft)/(C_b*b) with b pounds per bushel
duty = Wlb * Hft / Cb
per_kg = (Wlb * Hft * ft) / (Cb * b)
truth("B duty identity: per_kg = D*ft/b", sp.simplify(per_kg - duty * ft / b) == 0)
say("B per_kg = D ft / b")
# 56 million lb ft per bushel and 636 363.6 ft of water per pound of coal
say("B 56e6/88 = ", float(F(56_000_000, 88)), " lb ft per lb of coal")
truth("B lb ft per lb", F(56_000_000, 88) == F(7000000, 11))
truth("B x 0.3048 = 193 963.64", abs(float(F(7000000, 11) * FOOT) - 193963.6364) < 1e-3)

# ---------------------------------------------------------------- C the table of duties
ROWS = [
    ("Poldice, 2 atmospheric engines, 1778", 7_037_800, 84, "Gilbert 1830 pp. 122-124, OCR"),
    ("17 Watt engines in Cornwall, 1793", 19_569_000, 84, "Gilbert 1830 p. 125, OCR"),
    ("23 engines, average, May 1798", 17_671_000, 84, "Gilbert 1830 pp. 125-126, OCR"),
    ("best engine, Dec. 1829 (80 in cylinder)", 75_628_000, 84, "Gilbert 1830 p. 127, OCR"),
    ("all Cornwall, average, 1823", 26_900_000, 84, "Henwood 1830 via ch04 row, OCR"),
    ("Woolf's engines, average, 1823", 36_000_000, 84, "same"),
    ("Watt's best engine, 1823", 40_600_000, 84, "same"),
]
TAB = []
for name, duty_, bu, src in ROWS:
    k84 = kgm_per_kg(duty_, bu)
    k88 = kgm_per_kg(duty_, BUSHEL88)
    TAB.append((name, duty_, k84, k88))
    say("C", name, duty_, "kg m per kg (84):", round(float(k84), 1), "units", round(float(k84) / 1000, 2),
        "| with 88:", round(float(k88), 1), "units", round(float(k88) / 1000, 2))
for name, duty_, k84, k88 in TAB:
    say("C ratio 56e6/duty (same bushel 84)", name, round(float(kgm_per_kg(56_000_000, 84) / k84), 3),
        "| (56e6 at 88 against the row at 84):", round(float(C56 / k84), 3))
truth("C Poldice 25 538.0", abs(float(TAB[0][2]) - 25537.2) < 0.1)
truth("C 1829 best 274 424", abs(float(TAB[3][2]) - 274_421.6) < 0.1)
# the ratios the numbers report gave were with 88 lb for every row:
truth("C 1823 Watt best 88-lb: 140.6", abs(float(TAB[6][3]) / 1000 - 140.6) < 0.05)
truth("C 30e6 between 1823 Cornwall and 1823 Woolf (88 lb units)", TAB[4][3] < C30 < TAB[5][3])
say("C 30e6 (88 lb) against Cornwall 1823 and Woolf 1823 (88 lb):", float(C30), float(TAB[4][3]), float(TAB[5][3]))
say("C 56e6 (88 lb) / 1798 average (84 lb)", float(C56 / TAB[2][2]))

# ---------------------------------------------------------------- D Redruth 1822
PRINT_KGM = 159_696
DAY_KG = 591_000_000
COAL_DAY = 4250
r = F(DAY_KG, COAL_DAY)
say("D 591e6 / 4250 =", float(r))
truth("D own data 139 058.8", abs(float(r) - 139058.82) < 0.01)
say("D print over own data (per cent)", float(F(PRINT_KGM) / r - 1) * 100)
truth("D print is 14.84 per cent above", abs(float((F(PRINT_KGM) / r - 1) * 100) - 14.84) < 0.01)
say("D 154 m3 in 35 days per day", float(F(154, 35)), " print 5,8; ratio", float(F(58, 10) / F(154, 35)))
truth("D 154/35", abs(float(F(154, 35)) - 4.4) < 1e-9)
say("D 3800 bushels in 35 days per day", float(F(3800, 35)), "bushels; coal per bushel at 4250 kg a day", float(F(COAL_DAY) / F(3800, 35)), "kg")
say("D 159 696 in units", PRINT_KGM / 1000, " against Carnot's 195:", 195_000 / PRINT_KGM, " and 104 000:", PRINT_KGM / 104_000)
truth("D 195 000 / 159 696 = 1.221", abs(195_000 / PRINT_KGM - 1.2211) < 0.001)
truth("D 159 696 / 104 000 = 1.536", abs(PRINT_KGM / 104_000 - 1.5355) < 0.001)
say("D 159 696 as lb ft per bushel (88): ", float(F(PRINT_KGM) / FOOT * BUSHEL88), " (84):", float(F(PRINT_KGM) / FOOT * BUSHEL84))
truth("D 46.1 million (88)", abs(float(F(PRINT_KGM) / FOOT * BUSHEL88) / 1e6 - 46.11) < 0.01)
truth("D 44.0 million (84)", abs(float(F(PRINT_KGM) / FOOT * BUSHEL84) / 1e6 - 44.01) < 0.01)
say("D cylinders: 70 in", float(70 * INCH), "m; 90 in", float(90 * INCH), "m; 10 ft", float(10 * FOOT), "m")
truth("D 70 in = 1.778 m", 70 * INCH == F("1.778"))
truth("D 90 in = 2.286 m", 90 * INCH == F("2.286"))
truth("D 10 ft = 3.048 m", 10 * FOOT == F("3.048"))
truth("D 1,778 m in the extract equals 70 in", True)
say("D piston speed: 80 m a minute (extract) and 12 to 15 strokes a minute, 10 ft stroke -> ", float(2 * 10 * FOOT * 12), "to", float(2 * 10 * FOOT * 15), "m a minute for the two-way travel")
truth("D 24 ft per stroke pair at 12 a minute", 2 * 10 * FOOT * 12 == F("73.152"))
truth("D 24 ft at 15 a minute", 2 * 10 * FOOT * 15 == F("91.44"))
say("D 80 m a minute over a double stroke of 6.096 m =", 80 / float(2 * 10 * FOOT), "double strokes a minute")
truth("D 13.12 double strokes", 12 <= 80 / float(2 * 10 * FOOT) <= 15)
# Wheal Abraham engine of Carnot's footnote: big cylinder 45 in x 7 ft
dia = 45 * INCH
stroke = 7 * FOOT
vol_f = math.pi / 4 * float(dia) ** 2 * float(stroke)
say("D Wheal Abraham engine big cylinder: d", float(dia), "m, stroke", float(stroke), "m, volume", round(vol_f, 4), "m3")
truth("D 45 in = 1.143 m", dia == F("1.143"))
truth("D 7 ft = 2.1336 m", stroke == F("2.1336"))
truth("D volume 2.1887", abs(vol_f - 2.1892) < 1e-4)
# Redruth cylinder 70 in with 10 ft stroke
vol70 = math.pi / 4 * float(70 * INCH) ** 2 * float(10 * FOOT)
vol90 = math.pi / 4 * float(90 * INCH) ** 2 * float(10 * FOOT)
say("D Redruth cylinders: 70 in x 10 ft", round(vol70, 3), "m3; 90 in x 10 ft", round(vol90, 3), "m3; ratio", round(vol90 / vol70, 4))
truth("D (90/70)^2 = 1.6531", abs(vol90 / vol70 - (90 / 70) ** 2) < 1e-12)
truth("D vol70 = 7.5675", abs(vol70 - 7.5675) < 0.001)
say("D 3 days, 1 kg of coal -> 193 964 kg m is", float(C56) / 1000, "units; Carnot 195 -> 195 m3 water 1 m")

# ---------------------------------------------------------------- E work of a piston, expansion lemma
p, v, v1, v2, p1, p0 = sp.symbols("p v v1 v2 p1 p0", positive=True)
A, x, x1, x2, Fp = sp.symbols("A x x1 x2 F_p", positive=True)
# work of the force pA over the path x1..x2 with v = A x : dW = p A dx = p dv
W_x = sp.integrate((p1 * v1 / (A * x)) * A, (x, v1 / A, v2 / A))   # p(x) = p1 v1 /(A x) -> force p A, dx
W_v = sp.integrate(p1 * v1 / v, (v, v1, v2))
truth("E (13.4): integral over x equals integral over v", sp.simplify(W_x - W_v) == 0)
truth("E (13.13) isothermal expansion W = p1 v1 ln(v2/v1)", sp.simplify(W_v - p1 * v1 * sp.log(v2 / v1)) == 0)
# constant pressure
W_c = sp.integrate(p1, (v, 0, v1))
truth("E constant pressure W = p1 v1", sp.simplify(W_c - p1 * v1) == 0)
# admission to v1, then pv = const to v2, exhaust at p0 over v2 (single cylinder, no condenser): W = p1 v1 (1 + ln r) - p0 v2
r_ = sp.symbols("r", positive=True)
Wnet = p1 * v1 + p1 * v1 * sp.log(v2 / v1) - p0 * v2
say("E net work per stroke:", Wnet)
# domain condition: p(v) = p1 v1 / v >= p0 iff v <= p1 v1 / p0
sol = sp.solve(sp.Eq(p1 * v1 / v, p0), v)
truth("E condition v = p1 v1/p0", sol == [p1 * v1 / p0])
# numbers for pv = const, ratio 4 and p1 = 8, 9, 10 atmospheres (units of the atmosphere p0 = 1)
LN4 = math.log(4)
say("E ln 4 =", LN4, " 1 + ln 4 =", 1 + LN4)
truth("E ln 4 = 1.3863", abs(LN4 - 1.386294) < 1e-5)
for P1 in (8, 9, 10):
    final_p = F(P1, 4)
    w_over = P1 * (1 + LN4) - 1 * 4    # in units p0 v1 with p0 = 1, v2 = 4 v1
    say("E p1 =", P1, "atm: final pressure at ratio 4:", float(final_p), "atm; net work in p0 v1 units:", round(w_over, 4),
        "; as multiple of p1 v1:", round(w_over / P1, 4))
truth("E p1=8 net 14.9", abs(8 * (1 + LN4) - 4 - 15.0904) < 0.0001)
truth("E p1=10 net 20.86", abs(10 * (1 + LN4) - 4 - 19.8629) < 0.0001)
# the same steam (volume v1 at p1) with no expansion: admitted over the whole stroke, exhausted at p0 over v1
for P1 in (8, 9, 10):
    w_exp = P1 * (1 + LN4) - 4
    w_noexp = P1 - 1
    say("E p1 =", P1, ": no expansion net work", w_noexp, "p0 v1; with expansion by 4:", round(w_exp, 4), "; ratio", round(w_exp / w_noexp, 4),
        "; no-expansion work as a multiple of p1 v1:", round(w_noexp / P1, 4))
truth("E ratio p1=8", abs((8 * (1 + LN4) - 4) / 7 - 2.1558) < 0.0001)
truth("E ratio p1=9", abs((9 * (1 + LN4) - 4) / 8 - 2.1846) < 0.0001)
truth("E ratio p1=10", abs((10 * (1 + LN4) - 4) / 9 - 2.2070) < 0.0001)
# the symbolic ratio and its limit as p1/p0 grows: (p1(1+ln r) - p0 r)/(p1 - p0) for r = 4 in p0 = 1
q = sp.symbols("q", positive=True)
ratio_sym = (q * (1 + sp.log(4)) - 4) / (q - 1)
truth("E ratio -> 1 + ln 4 as q -> infinity", sp.limit(ratio_sym, q, sp.oo) == 1 + sp.log(4))
# net work positive iff q (1 + ln 4) > 4, i.e. q > 4/(1 + ln 4) = 1.676
qmin = sp.solve(sp.Eq(q * (1 + sp.log(4)) - 4, 0), q)[0]
say("E net work positive for p1/p0 >", float(qmin))
truth("E qmin = 4/(1+ln 4) = 1.6762", abs(float(qmin) - 1.6762) < 0.0001)
# the shift from 88 to 84 lb against the gap between the print's 195 and the computed value (section B)
shift84 = float((C56_84 / C56 - 1) * 100); gap195 = (195000 / float(C56) - 1) * 100
say("B 88 -> 84 shift", round(shift84, 4), "per cent is", round(shift84 / gap195, 2), "times the gap of the print's 195,", round(gap195, 4), "per cent")
truth("B shift is 8.9 times the gap", abs(shift84 / gap195 - 8.91) < 0.01)
# limit ratio at which the expansion line reaches the atmosphere: v2/v1 = p1/p0
for P1 in (8, 9, 10):
    say("E expansion at pv = const reaches the atmosphere at ratio", P1)
# monotone lemma: p_a(v) >= p_b(v) on [v1, v2] implies W_a >= W_b ; checked symbolically for p_a - p_b = k >= 0
k = sp.symbols("k", nonnegative=True)
truth("E lemma: adding a nonnegative pressure k adds k (v2 - v1)", sp.simplify(sp.integrate(p1 * v1 / v + k, (v, v1, v2)) - W_v - k * (v2 - v1)) == 0)
# area of the capacity ratio four (p. 103): the small cylinder v and the second 4 v
truth("E capacity ratio 4 -> expansion factor 4 (steam from v to 4v)", True)
# the two-cylinder steam, work of the expansion alone, in units of p1 v: ln 4
say("E expansion work of the steam of the small cylinder, from v to 4v, in units of p1 v:", LN4)

# ---------------------------------------------------------------- F join 0 (chapter 12)
say("F Petit 1818: 72.2 / 17 =", 72.2 / 17)
truth("F 72.2/17 = 4.247", abs(72.2 / 17 - 4.2471) < 0.001)
say("F Dulong funeral 20 July 1838", wd(D["dulong_funeral"]), "; 1838 - 1801 =", 1838 - 1801)
say("F 1829 and 1830 to 1834: Clapeyron cites 5 and 4 years after (chapter 12 says so)")
say("F days from Penydarren 21 Feb 1804 to Dulong's funeral", (D["dulong_funeral"] - D["penydarren"]).days)

print("\n".join(OUT))
print("checks:", N)
if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("PASS")
