"""Chapter 14, episode 14.4 (Paris, 1843 to 1845: the Minister, the Commission, the large apparatus, Magnus's printed memoir, Izarn, Thomson):
every number printed in ch14/ep144.md.
Run from ROOT:   python -X utf8 -I code/ch14/ep144_numbers.py          (last line PASS)
Standalone: inline data, datetime (New Style, proleptic Gregorian), Fractions, math, SymPy. No modern constant is used.
Sections: A dates, weekdays and intervals; B pressures (atmospheres of 760 mm, the table of p. 626, p. 551); C volumes of the large apparatus (pp. 539 to 540);
D the thin-wall force balance (a derivation of this book; no strength of copper or iron is used); E ages."""
import math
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


def near(label, got, want, tol):
    truth(label + " (got %r, want %r)" % (got, want), abs(float(got) - float(want)) <= tol)


def wd(d):
    return d.strftime("%A")


def days(a, b):
    return (b - a).days


# ---------------------------------------------------------------- A. dates
D = {
    "ordinance Legrand": date(1839, 5, 18), "end Legrand": date(1847, 12, 20), "circular": date(1843, 12, 15),
    "note 13 Dec 1841": date(1841, 12, 13), "Magnus reaches": date(1844, 4, 1), "Izarn first": date(1844, 7, 22), "Izarn 23": date(1844, 7, 23),
    "Izarn 27": date(1844, 7, 27), "Izarn 12 Aug": date(1844, 8, 12), "Izarn 15 Aug": date(1844, 8, 15), "Izarn last": date(1844, 8, 16),
    "notes presented": date(1845, 1, 20), "introduced": date(1845, 3, 3), "letter 5 Mar": date(1845, 3, 5), "looking on": date(1845, 3, 14),
    "offers": date(1845, 3, 15), "letter 16 Mar": date(1845, 3, 16), "letter 30 Mar": date(1845, 3, 30), "letter 14 Apr": date(1845, 4, 14),
    "letter 26 Apr": date(1845, 4, 26), "leaves": date(1845, 5, 7), "memoirs read": date(1845, 12, 15),
}
WD = {"ordinance Legrand": "Saturday", "end Legrand": "Monday", "circular": "Friday", "note 13 Dec 1841": "Monday", "Magnus reaches": "Monday", "Izarn first": "Monday",
      "Izarn 23": "Tuesday", "Izarn 27": "Saturday", "Izarn 12 Aug": "Monday", "Izarn 15 Aug": "Thursday", "Izarn last": "Friday", "notes presented": "Monday",
      "introduced": "Monday", "letter 5 Mar": "Wednesday", "looking on": "Friday", "offers": "Saturday", "letter 16 Mar": "Sunday", "letter 30 Mar": "Sunday",
      "letter 14 Apr": "Monday", "letter 26 Apr": "Saturday", "leaves": "Wednesday", "memoirs read": "Monday"}
for k, v in D.items():
    truth("weekday of %s: %s" % (k, WD[k]), wd(v) == WD[k])
say("A. weekdays:", {k: wd(v) for k, v in D.items()})
term = days(D["ordinance Legrand"], D["end Legrand"])
say("   Legrand's term as under-secretary of state, 18 May 1839 to 20 December 1847:", term, "days")
truth("3138 days", term == 3138)
near("3138 days is 8 years 7 months 2 days (18 May 1839 to 18 Dec 1847 is 8 y 7 m; plus 2 d)", term / 365.2425, 8.59, 0.01)
since = days(D["note 13 Dec 1841"], D["Magnus reaches"])
say("   13 December 1841 to 1 April 1844:", since)
truth("840 days", since == 840)
truth("15 December 1843 to 1 April 1844: 108 days", days(D["circular"], D["Magnus reaches"]) == 108)
iz = days(D["Izarn first"], D["Izarn last"])
say("   Izarn, 22 July to 16 August 1844:", iz, "days;", "16 August 1844 to 20 January 1845:", days(D["Izarn last"], D["notes presented"]))
truth("25 days", iz == 25)
truth("16 August 1844 to 20 January 1845: 157 days", days(D["Izarn last"], D["notes presented"]) == 157)
truth("22 July 1844 to 20 January 1845: 182 days", days(D["Izarn first"], D["notes presented"]) == 182)
truth("1 April 1844 to Monday 3 March 1845: 336 days", days(D["Magnus reaches"], D["introduced"]) == 336)
truth("3 March to 15 March 1845: 12 days", days(D["introduced"], D["offers"]) == 12)
truth("15 March to 7 May 1845: 53 days", days(D["offers"], D["leaves"]) == 53)
truth("3 March to 7 May 1845: 65 days", days(D["introduced"], D["leaves"]) == 65)
truth("1 April 1844 to 15 December 1845: 623 days", days(D["Magnus reaches"], D["memoirs read"]) == 623)
truth("7 May 1845 to 15 December 1845: 222 days", days(D["leaves"], D["memoirs read"]) == 222)
truth("20 January 1845 to 3 March 1845: 42 days", days(D["notes presented"], D["introduced"]) == 42)
say("   3 March to 15 March:", days(D["introduced"], D["offers"]), "; 15 March to 7 May:", days(D["offers"], D["leaves"]), "; 3 March to 7 May:", days(D["introduced"], D["leaves"]),
    "; 7 May to 15 December:", days(D["leaves"], D["memoirs read"]), "; 1 April 1844 to 15 December 1845:", days(D["Magnus reaches"], D["memoirs read"]))
near("53 days = 7 weeks 4 days", divmod(53, 7)[0] + divmod(53, 7)[1] / 10, 7.4, 1e-9)
# the first dated letter after 15 March and the others
say("   letters of Thomson: 16 March (Sunday), 30 March (Sunday), 14 April (Monday), 26 April (Saturday); 15 March to 30 March:", days(D["offers"], D["letter 30 Mar"]), "days")
truth("15 to 30 March: 15 days", days(D["offers"], D["letter 30 Mar"]) == 15)
truth("30 March to 7 May: 38 days", days(D["letter 30 Mar"], D["leaves"]) == 38)
# 1851 visit
truth("June to August 1851: 1851 - 1845 = 6 years", 1851 - 1845 == 6)

# weekday proofs by the remainder of the day count modulo 7
for (a, b, n, r, wb) in [("note 13 Dec 1841", "Magnus reaches", 840, 0, "Monday"), ("Izarn first", "Izarn last", 25, 4, "Friday"), ("introduced", "offers", 12, 5, "Saturday"),
                         ("Magnus reaches", "memoirs read", 623, 0, "Monday"), ("leaves", "memoirs read", 222, 5, "Monday"), ("ordinance Legrand", "end Legrand", 3138, 2, "Monday")]:
    truth("%d days: %d weeks and %d" % (n, n // 7, n % 7), days(D[a], D[b]) == n and n % 7 == r and wd(D[b]) == wb)
truth("840 = 120 weeks", 840 == 120 * 7)
truth("623 = 89 weeks", 623 == 89 * 7)
truth("3138 = 448 weeks and 2 days", 3138 == 448 * 7 + 2)
truth("222 = 31 weeks and 5 days", 222 == 31 * 7 + 5)
# the day counts by the calendar sums written in the text
truth("3138 = 8 x 365 + 2 + 216", 8 * 365 + 2 + 216 == 3138 and 13 + 30 + 31 + 31 + 30 + 31 + 30 + 20 == 216)
truth("840 = 730 + 110", 730 + 110 == 840 and 18 + 31 + 29 + 31 + 1 == 110)
truth("623 = 365 + 258", 365 + 258 == 623 and 29 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 15 == 258)
truth("222 = 24 + 30 + 31 + 31 + 30 + 31 + 30 + 15", 24 + 30 + 31 + 31 + 30 + 31 + 30 + 15 == 222)
truth("53 = 16 + 30 + 7", 16 + 30 + 7 == 53)
truth("25 = 9 + 16", 9 + 16 == 25)
truth("the leap days of 1840 and 1844 lie between 18 May 1839 and 20 Dec 1847; 1848 does not", [y for y in range(1839, 1848) if y % 4 == 0] == [1840, 1844])
truth("13 Dec 1841 to 13 Dec 1843 is 730 days (no 29 February inside); 13 Dec 1843 to 1 Apr 1844 holds the 29 February 1844", days(date(1841, 12, 13), date(1843, 12, 13)) == 730 and days(date(1843, 12, 13), date(1844, 4, 1)) == 110)
truth("1 Apr 1844 to 1 Apr 1845 is 365 days; 1 Apr 1845 to 15 Dec 1845 is 258", days(date(1844, 4, 1), date(1845, 4, 1)) == 365 and days(date(1845, 4, 1), date(1845, 12, 15)) == 258)

truth("from 30 April 1843 to 1 April 1844: 337 days; from 1 April 1843: 366 days", days(date(1843, 4, 30), D["Magnus reaches"]) == 337 and days(date(1843, 4, 1), D["Magnus reaches"]) == 366)
# ---------------------------------------------------------------- E. ages (birth dates as in the lives of the chapter: Regnault 21 July 1810, one author for the day; Thomson 26 June 1824)
def age(b, d):
    y = d.year - b.year
    m = d.month - b.month
    dd = d.day - b.day
    if dd < 0:
        m -= 1
        # days of the month before d
        pm = d.month - 1 or 12
        py = d.year if d.month > 1 else d.year - 1
        dim = [31, 29 if (py % 4 == 0 and (py % 100 != 0 or py % 400 == 0)) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][pm - 1]
        dd += dim
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


say("E. Regnault on 1 April 1844:", age(date(1810, 7, 21), D["Magnus reaches"]), "; Regnault on 3 March 1845:", age(date(1810, 7, 21), D["introduced"]),
    "; Thomson on 3 March 1845:", age(date(1824, 6, 26), D["introduced"]), "; Legrand on 18 May 1839 (born 20 January 1791, other texts 22 January):", age(date(1791, 1, 20), D["ordinance Legrand"]))
truth("Regnault on 3 March 1845: 34 years 7 months 10 days", age(date(1810, 7, 21), D["introduced"]) == (34, 7, 10))
truth("Thomson on 3 March 1845: 20 years 8 months 5 days", age(date(1824, 6, 26), D["introduced"]) == (20, 8, 5))
truth("Regnault on 1 April 1844: 33 years 8 months 11 days", age(date(1810, 7, 21), D["Magnus reaches"]) == (33, 8, 11))
truth("the age difference in years: 13 years 11 months", (date(1824, 6, 26) - date(1810, 7, 21)).days // 365 == 13)
truth("Thomson is 13 years 11 months 5 days younger than Regnault", age(date(1810, 7, 21), date(1824, 6, 26)) == (13, 11, 5))
truth("182 days from 22 July 1844 and 157 days from 16 Aug 1844 to 20 Jan 1845", days(D["Izarn first"], D["notes presented"]) == 182 and days(D["Izarn last"], D["notes presented"]) == 157)
near("Thomson is 5089 days younger than Regnault", (date(1824, 6, 26) - date(1810, 7, 21)).days, 5089, 0)

# ---------------------------------------------------------------- B. pressures
ATM = F(760)
say("B. pressures in mm of mercury at 0 degrees; the atmosphere is 760 mm")
truth("28 atmospheres = 21 280 mm", 28 * ATM == 21280)
truth("30 atmospheres = 22 800 mm", 30 * ATM == 22800)
top = F("20926.40")
say("   top row of the table of p. 626 (230 degrees): 20 926,40 mm =", round(float(top / ATM), 3), "atmospheres; below 28 atmospheres by", float(28 * ATM - top), "mm")
near("27,535 atmospheres", top / ATM, 27.535, 5e-4)
truth("353,60 mm below 28 atmospheres", 28 * ATM - top == F("353.60"))
near("1,66 per cent below 28 atmospheres", float((top / (28 * ATM) - 1) * 100), -1.66, 0.01)
near("below 30 atmospheres by 1873,60 mm, 8.2 per cent", float((30 * ATM - top) / (30 * ATM)) * 100, 8.22, 0.01)
r224, r225 = F("18746.07"), F("19097.04")
slope = r225 - r224
say("   rows 224 and 225 degrees of the table:", float(r224), float(r225), "; slope", float(slope), "mm per degree; 17 mm is", round(17 / float(slope), 4), "degree; 0,05 degree is", round(0.05 * float(slope), 2), "mm")
truth("350,97 mm per degree", slope == F("350.97"))
near("17 mm is 0,0484 degree (p. 551: 0,05 degree, 17 mm)", 17 / float(slope), 0.0484, 5e-4)
near("0,05 degree is 17,5 mm", 0.05 * float(slope), 17.55, 0.01)
slope230 = (top - F("19097.04")) / 5
say("   mean slope from 225 to 230 degrees:", round(float(slope230), 3), "mm per degree")
near("mean slope 365,87 mm per degree between 225 and 230", slope230, 365.872, 5e-3)
t28 = 230 + float((28 * ATM - top) / slope230)
say("   linear extrapolation of 28 atmospheres beyond 230 degrees:", round(t28, 2), "degrees (this book; not in the print)")
near("extrapolated 230,97 degrees", t28, 230.97, 0.01)
near("17 mm at the mean slope of 225 to 230 degrees: 0,0465 degree", 17 / float(slope230), 0.0465, 5e-4)
near("17 mm in 21 280 mm: 0,080 per cent", 17 / 21280 * 100, 0.080, 0.001)
# the four determinations at 10 minutes (p. 551, IMG)
n_det, gap_min, said = 4, 10, 40
say("   four determinations 10 minutes apart: first to last =", (n_det - 1) * gap_min, "minutes; the page says", said)
truth("(4 - 1) x 10 = 30, not 40", (n_det - 1) * gap_min == 30 and (n_det - 1) * gap_min != said)
truth("40 minutes = 4 intervals = 5 determinations", said // gap_min == 4 and said // gap_min + 1 == 5)
near("0,05 degree in 40 minutes is 0,075 degree per hour", 0.05 / 40 * 60, 0.075, 1e-9)
near("17 mm in 40 minutes is 25,5 mm per hour", 17 / 40 * 60, 25.5, 1e-9)

# ---------------------------------------------------------------- C. volumes (pp. 539 to 540, IMG)
def cyl(d, h):
    return math.pi * (d / 2) ** 2 * h * 1000          # litres, d and h in m


boiler_out = cyl(0.35, 0.80)
boiler_in = cyl(0.35 - 2 * 0.005, 0.80)
res_out = cyl(0.42, 2.0)
res_in = cyl(0.42 - 2 * 0.013, 2.0)
say("C. boiler, diameter 0,35 m, height 0,80 m:", round(boiler_out, 2), "litres; inner diameter 0,34:", round(boiler_in, 2), "; reservoir B, diameter 0,42, height 2:", round(res_out, 2),
    "(print 280); inner diameter 0,394:", round(res_in, 2))
near("77,0 litres", boiler_out, 77.0, 0.05)
near("72,6 litres", boiler_in, 72.6, 0.05)
near("277,1 litres", res_out, 277.1, 0.05)
near("243,8 litres with the walls of 13 mm taken off", res_in, 243.84, 0.05)
near("the print 'environ 70' is 9.1 per cent below the outer cylinder and 3.6 per cent below the inner", (70 / boiler_out - 1) * 100, -9.1, 0.05)
near("-3.6", (70 / boiler_in - 1) * 100, -3.58, 0.05)
near("280 is 1,05 per cent above 277,1", (280 / res_out - 1) * 100, 1.05, 0.01)
near("280 is 14.8 per cent above the inner volume", (280 / res_in - 1) * 100, 14.8, 0.1)
near("the reservoir is 3,6 times the boiler (277,1 / 77,0)", res_out / boiler_out, 3.60, 0.01)
near("the condenser tube of 30 mm and 1,60 m: 1,13 litres (outer diameter)", cyl(0.030, 1.60), 1.131, 0.001)
near("5 mm wall is 1,43 per cent of the diameter", 5 / 350 * 100, 1.43, 0.005)
near("12 mm cover is 2.4 times the wall", 12 / 5, 2.4, 1e-9)
near("the two thermometer tubes: wall 1 mm on a bore of 10 mm; the air tube: 1,5 mm on 32 mm", 1.5 / 32 * 100, 4.69, 0.01)
near("30 mm / 32 mm: the air thermometer tube bore is 3,2 times the thermometer tube bore", 32 / 10, 3.2, 1e-9)
# the table of the memoir: the cover of 12 mm and the 25 mm bolt
near("area of the bolt of 25 mm: 490,9 mm squared", math.pi * 12.5 ** 2, 490.9, 0.05)

near("range of the word environ: 76,97 - 72,63 = 4,34 litres", boiler_out - boiler_in, 4.34, 0.005)
near("the cylinder of the boiler: 0,076969 m3", math.pi * 0.35 ** 2 / 4 * 0.80, 0.076969, 5e-7)
near("t / r = 5 / 170 = 2,9 per cent", 5 / 170 * 100, 2.94, 0.01)
near("0,05 degree in 30 minutes is 0,10 degree per hour", 0.05 / 30 * 60, 0.10, 1e-9)
truth("5 March to 16 March 1845: 11 days", days(D["letter 5 Mar"], D["letter 16 Mar"]) == 11)
truth("years of the recollections: 1878 - 1843 = 35; 1881 - 1845 = 36; 1910 - 1843 = 67", (1878 - 1843, 1881 - 1845, 1910 - 1843) == (35, 36, 67))

# ---------------------------------------------------------------- D. a thin-wall force balance (this book)
p_s, r_s, t_s, L_s, sig = sp.symbols("p r t L sigma", positive=True)
# half of the cylinder wall, cut along a diameter: the pressure on the projected area 2 r L against the tension of two wall sections t L
eq = sp.Eq(2 * sig * t_s * L_s, p_s * 2 * r_s * L_s)
sol = sp.solve(eq, sig)[0]
truth("SymPy: sigma = p r / t", sp.simplify(sol - p_s * r_s / t_s) == 0)
Fcov = sp.pi * r_s ** 2 * p_s
truth("SymPy: the force on a flat cover is p pi r^2", sp.simplify(Fcov - p_s * sp.pi * r_s ** 2) == 0)
rho_hg = F("13595.93")          # kg per m3, the mean density of mercury of 14.3 times 1000
atm_kgf = rho_hg * F("0.760")   # kgf per m2: weight of a column of 760 mm
say("D. atmosphere as the weight of 760 mm of mercury:", float(atm_kgf), "kgf per m2")
near("13595,93 x 0,760 = 10 332,91 kgf per m2", atm_kgf, 10332.91, 0.01)
near("mercury density of 14.3 (13,59593 g per cm3 x 1000) times 0,760 m", 13595.93 * 0.760, 10332.91, 0.01)
pnet = 27 * float(atm_kgf)      # 28 atmospheres inside, 1 outside
r_in = 0.17
sigma = pnet * r_in / 0.005    # kgf per m2
say("   net pressure 27 atmospheres:", round(pnet, 1), "kgf per m2; hoop stress in a wall of 5 mm, inner radius 0,17 m:", round(sigma / 1e6, 3), "kgf per mm2")
near("hoop stress 9,49 kgf per mm2", sigma / 1e6, 9.49, 0.01)
near("with 28 atmospheres and the mean radius 0,1725: 10,0 kgf per mm2 ", 28 * float(atm_kgf) * 0.175 / 0.005 / 1e6, 10.13, 0.01)
Fc = pnet * math.pi * r_in ** 2
say("   force on the cover (inner radius 0,17 m):", round(Fc, 0), "kgf; if a single bolt of 25 mm took it all:", round(Fc / (math.pi * 12.5 ** 2), 1), "kgf per mm2")
near("net pressure 27 atmospheres: 278 988,5 kgf per m2", pnet, 278988.5, 0.1)
near("force on the cover 25 330 kgf", Fc, 25330, 5)
near("one bolt of 25 mm would carry 51,6 kgf per mm2 if it took the whole force", Fc / (math.pi * 12.5 ** 2), 51.6, 0.1)
near("25 330 / 27 = 938,1 kgf per atmosphere on the cover", Fc / 27, 938.1, 0.1)
near("1 atmosphere on the area of the cover: 938,1 kgf", float(atm_kgf) * math.pi * r_in ** 2, 938.1, 0.1)
near("the axial stress in the wall is half the hoop stress: 4,74 kgf per mm2", (pnet * math.pi * r_in ** 2) / (2 * math.pi * r_in * 0.005) / 1e6, 4.74, 0.01)

for line in OUT:
    print(line)
print("checks:", N)
assert not FAILS, FAILS
print("PASS")
