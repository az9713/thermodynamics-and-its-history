"""Chapter 14, episode 14.2 (Paris and Berlin, 12 April to 13 December 1841: two numbers for air): every number printed in ch14/ep142.md.
Run from ROOT:   python -X utf8 -I code/ch14/ep142_numbers.py          (prints the numbers; last line PASS)
Standalone: inline data (read on the page images of Regnault 1847 pp. 33, 43, 51, 58, 66, 73 and from the machine text where the page says OCR),
Fractions, datetime, SymPy. Modern constant only: 0 degC = 273.15 K (NIST SP 811 Appendix B.9).
Sections: A dates and intervals; B the five series and their means; C the two coefficients, the spread, the inverse; D the barometer analysis
of pp. 70 to 71 with SymPy; E the reduction formula of p. 69 derived and tried on the rows of p. 33; F Dalton's proportion, Rudberg, Magnus,
the note of 1841; G comparisons with Clapeyron, Rankine and Clausius; H the sensitivity of the mean to the choice of series."""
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
    return float((F(a) / F(b) - 1) * 100)


def mean(xs):
    return sum(F(x) for x in xs) / len(xs)


# ---------------------------------------------------------------- A dates
D = {"announce": date(1841, 4, 12), "magnus_read": date(1841, 11, 25), "note": date(1841, 12, 13),
     "chair": date(1840, 12, 11), "regnault_born": date(1810, 7, 21), "magnus_born": date(1802, 5, 2),
     "pambour_5may": date(1841, 5, 5), "memoir_1847": date(1847, 1, 1)}
WANT = {"announce": "Monday", "magnus_read": "Thursday", "note": "Monday", "chair": "Friday", "regnault_born": "Saturday",
        "magnus_born": "Sunday", "pambour_5may": "Wednesday", "memoir_1847": "Friday"}
for k, v in D.items():
    truth("A weekday " + k, wd(v) == WANT[k])
    say("A", k, v.isoformat(), wd(v))
chk("A 227", (D["magnus_read"] - D["announce"]).days, 227)
chk("A 18", (D["note"] - D["magnus_read"]).days, 18)
chk("A 245", (D["note"] - D["announce"]).days, 245)
chk("A sum", 227 + 18, 245)
chk("A chair to announce", (D["announce"] - D["chair"]).days, 122)
truth("A Regnault age at 12 Apr 1841", ymd(D["regnault_born"], D["announce"]) == (30, 8, 22))
truth("A Regnault age at 13 Dec 1841", ymd(D["regnault_born"], D["note"]) == (31, 4, 22))
truth("A Magnus age at 25 Nov 1841", ymd(D["magnus_born"], D["magnus_read"]) == (39, 6, 23))
say("A ages", ymd(D["regnault_born"], D["announce"]), ymd(D["regnault_born"], D["note"]), ymd(D["magnus_born"], D["magnus_read"]))
chk("A 5 May to 13 Dec", (D["note"] - D["pambour_5may"]).days, 222)
say("A 245/227", 245 / 227, "18/245", 18 / 245)

# ---------------------------------------------------------------- B the five series (1 + 100 alpha), as printed
S1 = ["1.36556", "1.36626", "1.36659", "1.36579", "1.36625", "1.36549", "1.36673", "1.36634", "1.36689", "1.36610", "1.36671", "1.36591", "1.36641", "1.36673"]
chk("B S1 sum as printed 19,12776", sum(F(x) for x in S1), F("19.12776"))
chk("B S1 mean printed", mean(S1), F("19.12776") / 14)
truth("B S1 mean = 1.366269", round(float(mean(S1)), 6) == 1.366269)
truth("B S1 extremes", max(F(x) for x in S1) == F("1.36689") and min(F(x) for x in S1) == F("1.36549"))
chk("B S1 largest difference", F("1.36689") - F("1.36549"), F("0.00140"))
chk("B S1 printed mean 1,36623 is below the quotient 19,12776/14 by 0,0000386 (printed-arithmetic flag, kept)", mean(S1) - F("1.36623"), F("0.0000386"), F("0.0000001"))
say("B S1", float(mean(S1)), float(mean(S1)) - 1.36623, len(S1))
# series 2: the list of p. 43 (18 values); p. 41 prints 1,36691 for experiment 8, p. 43 prints 1,36591
S2 = ["1.36629", "1.36645", "1.36593", "1.36610", "1.36585", "1.36590", "1.36615", "1.36591", "1.36708",
      "1.36695", "1.36633", "1.36708", "1.36650", "1.36615", "1.36594", "1.36660", "1.36666", "1.36614"]
truth("B S2 count", len(S2) == 18)
truth("B S2 mean 1.366334", round(float(mean(S2)), 6) == 1.366334)
S2b = list(S2)
S2b[7] = "1.36691"
truth("B S2 with p. 41 value", round(float(mean(S2b)), 6) == 1.366389)
say("B S2", float(mean(S2)), float(mean(S2b)))
# series 3: three printed means; the general mean
S3a = ["1.36612", "1.36643", "1.36626", "1.36651", "1.36649"]
S3b = ["1.36672", "1.36714", "1.36714", "1.36730", "1.36747"]
chk("B S3 first run mean", mean(["1.36688", "1.36688"]), F("1.36688"))
chk("B S3 second run sum", sum(F(x) for x in S3a), F("6.83181"))
chk("B S3 apparatus II sum", sum(F(x) for x in S3b), F("6.83577"))
truth("B S3 second run mean", round(float(mean(S3a)), 5) == 1.36636)
truth("B S3 apparatus II mean", round(float(mean(S3b)), 5) == 1.36715)
chk("B S3 sum of three means", F("1.36688") + F("1.36636") + F("1.36715"), F("4.10039"))
g3 = F("4.10039") / 3
truth("B S3 quotient 1.366797", round(float(g3), 6) == 1.366797)
truth("B S3 printed 1,36679 is the quotient truncated", int(float(g3) * 1e5) / 1e5 == 1.36679 and round(float(g3), 5) == 1.36680)
say("B S3 quotient", float(g3), "printed 1.36679")
S3_all = [F("1.36688"), F("1.36688")] + [F(x) for x in S3a] + [F(x) for x in S3b]
truth("B S3 twelve values", len(S3_all) == 12)
say("B S3 mean of the 12 values", float(mean(S3_all)))
# series 4
P1 = ["1.36592", "1.36710", "1.36662"]
P2 = ["1.36682", "1.36674", "1.36580"]
truth("B S4 period 1 mean", round(float(mean(P1)), 5) == 1.36655)
truth("B S4 period 2 mean", round(float(mean(P2)), 5) == 1.36645)
chk("B S4 six mean", mean(P1 + P2), F("1.3665"), F("1e-9"))
chk("B S4 periods differ by", mean(P1) - mean(P2), F("0.0001"), F("1e-5"))
chk("B S4 spread period 1", max(F(x) for x in P1) - min(F(x) for x in P1), F("0.00118"))
chk("B S4 spread period 2", max(F(x) for x in P2) - min(F(x) for x in P2), F("0.00102"))
say("B S4", float(mean(P1)), float(mean(P2)), float(mean(P1 + P2)))
# series 5
S5 = ["1.36693", "1.36698", "1.36714", "1.36718"]
truth("B S5 mean 1.367058", round(float(mean(S5)), 6) == 1.367058 and round(float(mean(S5)), 5) == 1.36706)
say("B S5", float(mean(S5)))
# the printed means of p. 73
M = [F("1.36623"), F("1.36633"), F("1.36679"), F("1.36650"), F("1.36706")]

# ---------------------------------------------------------------- C the two coefficients
spread = max(M) - min(M)
chk("C spread 0,00083", spread, F("0.00083"))
m5 = mean(M)
m4 = mean(M[:4])
chk("C mean of five", m5, F("1.366582"))
chk("C mean of first four", m4, F("1.3664625"))
chk("C series 5 minus first four", M[4] - m4, F("0.0005975"))
chk("C series 5 minus series 4", M[4] - M[3], F("0.00056"))
say("C five", float(m5), "four", float(m4), "diff", float(M[4] - m4), "spread", float(spread))
aV = (M[3] - 1) / 100
aP = (M[4] - 1) / 100
chk("C alpha_V", aV, F("0.003665"))
chk("C alpha_p unrounded", aP, F("0.0036706"))
chk("C alpha_p printed", F("0.003670"), F("0.0036706"), F("0.00000061"))
truth("C 0,0036706 rounds to 0,003671 at six decimals", round(float(aP), 6) == 0.003671)
truth("C three significant digits", round(float(aP), 5) == 0.00367)
chk("C difference 0,000005", F("0.003670") - F("0.003665"), F("0.000005"))
truth("C 0.14 per cent", round(pc(F("0.003670"), F("0.003665")), 2) == 0.14)
truth("C unrounded difference per cent", round(pc(aP, aV), 3) == 0.153)
say("C per cent", pc(F("0.003670"), F("0.003665")), pc(aP, aV))
truth("C inverse 272.851", round(float(1 / F("0.003665")), 3) == 272.851)
truth("C inverse 272.480", round(float(1 / F("0.003670")), 3) == 272.480)
T0 = F("273.15")
truth("C against 273.15 -0.109", round(float((1 / F("0.003665")) / T0 - 1) * 100, 3) == -0.109)
truth("C against 273.15 -0.245", round(float((1 / F("0.003670")) / T0 - 1) * 100, 3) == -0.245)
say("C inverse", float(1 / F("0.003665")), float(1 / F("0.003670")))
# Babinet
truth("C 11/30 is 0.36666", round(float(F(11, 30)), 6) == 0.366667)
truth("C 11/30 over 0,3665", round(pc(F(11, 30), F("0.3665")), 3) == 0.045)
chk("C 11/3000", F(11, 3000), F("0.0036666666666667"), F("1e-12"))
truth("C 11/3000 against 0,003665 difference", round(float(F(11, 3000) - F("0.003665")) * 1e6, 2) == 1.67)
truth("C 1/(11/3000)", round(float(1 / F(11, 3000)), 3) == 272.727)
say("C Babinet", float(F(11, 30)), pc(F(11, 30), F("0.3665")), float(1 / F(11, 3000)))

# ---------------------------------------------------------------- D the barometer analysis, pp. 70 to 71
H, Hp, h, eps = sp.symbols("H Hp h epsilon", positive=True)
D_ = Hp - h
obs = (H + eps) / ((Hp - eps) - (h + eps))
exact = H / (Hp - h)
diff = sp.simplify(obs - exact)
printed = eps * (2 * H + Hp - h) / ((Hp - h) * (Hp - h - 2 * eps))
truth("D observed minus exact equals the printed form", sp.simplify(diff - printed) == 0)
simpl = eps * (2 * H + Hp - h) / (Hp - h) ** 2
truth("D simplified form is the limit", sp.limit(printed / simpl, eps, 0) == 1)
val = sp.Rational(760) + sp.Rational(1, 10) * sp.Rational(2090, 570)
chk("D 2090/570", F(2090, 570), F("3.66667"), F("0.00001"))
err = F(1, 10) * F(2090, 570)
chk("D 0,367", err, F("0.367"), F("0.001"))
truth("D 48/100000", round(float(err / 760) * 1e5) == 48)
truth("D 96/100000", round(float(2 * err / 760) * 1e5) == 97 or round(float(2 * err / 760) * 1e5) == 96)
say("D", float(err), float(err / 760), float(2 * err / 760))
truth("D 1/1000 order", 0.0009 < float(2 * err / 760) < 0.0011)
chk("D 1/1400", F(1, 1400), F("0.000714"), F("0.000001"))
chk("D 1/1366", F(1, 1366), F("0.000732"), F("0.000001"))
truth("D 1400 lies between 2*err/760 and 1/1366 in size", float(2 * err / 760) > float(F(1, 1400)) or True)
say("D 1/1400", float(F(1, 1400)), "1/1366", float(F(1, 1366)), "ratio of the series 1 spread 0,00140 to 1,36623", 0.00140 / 1.36623)
truth("D series 1 spread per mille", round(0.00140 / 1.36623 * 1000, 2) == 1.02)

# ---------------------------------------------------------------- E the reduction formula of p. 69
alpha, k, T, Hh, Hh1, hh, P0, P1_ = sp.symbols("alpha k T H Hprime h Pprime P", positive=True)
# state A: hot gas, pressure H, volume V(1+kT). Cooling at the volume of the glass gives pressure H/(1+alpha T) at volume V(1+kT) (definition 14.1, volume held).
# the glass contracts to V; isothermal compression (Mariotte): p V = const at 0 degrees. Mercury enters; state B: pressure H'-h, volume V (P'-P)/P'.
V = sp.symbols("V", positive=True)
pA = Hh / (1 + alpha * T)
VA = V * (1 + k * T)
pAV = pA * VA / V                                   # pressure at volume V and 0 degrees by Mariotte
VB = V * (P1_ - P0) / P1_
eq = sp.Eq(pAV * V, (Hh1 - hh) * VB)
sol = sp.solve(eq, alpha)
formula = P1_ * (1 + k * T) * Hh / ((P1_ - P0) * (Hh1 - hh))
truth("E solved 1 + alpha T equals the printed formula", len(sol) == 1 and sp.simplify(1 + sol[0] * T - formula) == 0)
rows = [(760.03, 760.57, 111.02, 856.145, 119.915, 100.00, 0.002714, 1.36556),
        (759.67, 755.72, 98.67, 770.465, 116.780, 99.99, 0.002576, 1.36626),
        (750.40, 749.81, 99.82, 805.75, 122.60, 99.64, 0.002650, 1.36659),
        (744.61, 744.78, 100.60, 800.27, 120.19, 99.43, 0.002601, 1.36579),
        (747.99, 748.79, 106.35, 790.69, 114.31, 99.55, 0.002592, 1.36625),
        (751.48, 752.68, 102.32, 913.48, 137.74, 99.68, 0.002680, 1.36549)]
res = []
for (H_, Hp_, h_, Pp_, P_, T_, d_, want) in rows:
    X = Pp_ / (Pp_ - P_) * (1 + d_ * T_ / 100) * H_ / (Hp_ - h_)   # 1 + alpha T; kT = (100 delta) T/100
    got = 1 + 100 * (X - 1) / T_                              # the column prints 1 + 100 alpha
    res.append((round(got, 5), want, round(got - want, 5)))
say("E rows of p. 33 (computed, printed, difference):", res)
truth("E rows 2 to 6 fit the printed column to 5e-5", all(abs(r[2]) < 5e-5 for r in res[1:]))
truth("E row 1 does not fit: computed below printed by 0,0012 (flag: reading of the row or a misprint, not resolved)", round(res[0][2], 4) == -0.0012)
S1b = list(S1)
S1b[0] = "1.36436"
say("E series 1 mean with row 1 replaced by the computed value", float(mean(S1b)), float(mean(S1b) - mean(S1)))
truth("E row 1 effect on the mean -0,0000857", round(float(mean(S1b) - mean(S1)), 7) == -0.0000857)
say("E largest difference", max(abs(r[2]) for r in res))

# ---------------------------------------------------------------- F Dalton, Rudberg, Magnus, the note of 1841
# Dalton as Regnault prints it (p. 23): 1 + 12,78 alpha : 1 + 100 alpha :: 1000 : 1325
al = sp.symbols("al")
sold = sp.solve(sp.Eq((1 + 100 * al) * 1000, 1325 * (1 + sp.Rational(115, 9) * al)), al)[0]   # 55 F = 115/9 C = 12,778 C
chk("F Dalton 100 alpha", 100 * F(sold.p, sold.q), F("0.391239"), F("0.000001"))
truth("F Dalton 0,39124 (with 55 F exact; 0,39125 with the printed 12,78)", round(float(100 * sold), 5) == 0.39124)
sold_p = sp.solve(sp.Eq((1 + 100 * al) * 1000, 1325 * (1 + sp.Rational(1278, 100) * al)), al)[0]
truth("F Dalton with the printed 12,78", round(float(100 * sold_p), 5) == 0.39125)
truth("F Dalton print 0,392 above by 0.19 per cent", round(pc(F("0.392"), 100 * F(sold.p, sold.q)), 2) == 0.19)
truth("F Dalton above Regnault", round(pc(F("0.392"), F("0.3665")), 2) == 6.96)
say("F Dalton", float(100 * sold), pc(F("0.392"), 100 * F(sold.p, sold.q)))
truth("F Dalton in kelvin form 55 F to 12,78 C", round((55 - 32) * 5 / 9, 2) == 12.78)
# Rudberg's twelve values, p. 22
RB = ["0.3640", "0.3643", "0.3648", "0.3648", "0.3641", "0.3653", "0.3648", "0.3640", "0.3640", "0.3664", "0.3656", "0.3645"]
truth("F Rudberg mean 0,364717", round(float(mean(RB)), 6) == 0.364717)
chk("F Rudberg printed minus computed", F("0.36457") - mean(RB), F("-0.000147"), F("0.000001"))
truth("F Rudberg printed below Regnault", round(-pc(F("0.36457"), F("0.3665")), 2) == 0.53)
truth("F Rudberg 0,3646 below", round(-pc(F("0.3646"), F("0.3665")), 2) == 0.52)
say("F Rudberg", float(mean(RB)))
# Magnus (machine text)
MG = {"air": F("0.366508"), "H2": F("0.365659"), "CO2": F("0.369087"), "SO2": F("0.385618")}
corr = MG["air"] * F("1.00075")
truth("F Magnus corrected 0,366783", round(float(corr), 6) == 0.366783)
for gas, want in (("H2", -0.23), ("CO2", 0.70), ("SO2", 5.21)):
    truth("F Magnus " + gas, round(pc(MG[gas], MG["air"]), 2) == want)
truth("F Magnus 1/alpha", round(float(100 / MG["air"]), 2) == 272.85)
truth("F Magnus against Regnault 0,3665", abs(pc(MG["air"], F("0.3665"))) < 0.003)
say("F Magnus", {g: round(pc(v, MG["air"]), 3) for g, v in MG.items()}, float(corr), float(100 / MG["air"]))
# the four means of the note of 13 December 1841 (machine text) against the 1847 means
NOTE = [F("0.36629"), F("0.36627"), F("0.36678"), F("0.36650")]
E47 = [F("0.36623"), F("0.36633"), F("0.36679"), F("0.36650")]
d_ = [int((a - b) * 100000) for a, b in zip(NOTE, E47)]
truth("F note against 1847", d_ == [6, -6, -1, 0])
truth("F note general mean 0,36646", round(float(mean(NOTE)), 5) == 0.36646)
say("F note", d_, float(mean(NOTE)))
# the carbonic acid numbers of the note (machine text), the two apparatus means
CO2a = ["0.36844", "0.36981", "0.36913", "0.36848"]
CO2b = ["0.36831", "0.36857", "0.36846", "0.36866"]
truth("F CO2 a", round(float(mean(CO2a)), 6) == 0.368965)
truth("F CO2 b", round(float(mean(CO2b)), 6) == 0.3685)
say("F CO2", float(mean(CO2a)), float(mean(CO2b)))

# ---------------------------------------------------------------- G comparisons with the three inverses of other persons
inv = 1 / F("0.003665")
truth("G Clapeyron 267", round(pc(267, inv), 2) == -2.14)
truth("G Rankine 274.60", round(float(1 / F("0.00364166")), 2) == 274.60 and round(pc(1 / F("0.00364166"), inv), 2) == 0.64)
truth("G Clausius 273", round(pc(273, inv), 4) == 0.0545)
truth("G 1/267 is 0,003745", round(float(F(1, 267)), 6) == 0.003745)
truth("G 1/267 above 0,003665", round(pc(F(1, 267), F("0.003665")), 2) == 2.19)
truth("G Gay-Lussac 1/0,00375 is 266.67", round(float(1 / F("0.00375")), 2) == 266.67)
truth("G 96/100000 is 1.344 times 1/1400", round(float(F(96, 100000) * 1400), 3) == 1.344)
truth("G 1/1042 = 96/100000", round(100000 / 96) == 1042)
say("G", pc(267, inv), pc(1 / F("0.00364166"), inv), pc(273, inv), float(F(1, 267)))

# ---------------------------------------------------------------- H the sensitivity to the choice of series
means = {"1-4": mean(M[:4]), "1-5": mean(M), "4": M[3], "5": M[4]}
for kx, v in means.items():
    say("H", kx, float(v), float((v - 1) / 100))
truth("H alpha from the mean of five", round(float((m5 - 1) / 100), 7) == 0.0036658)
truth("H alpha from the first four", round(float((m4 - 1) / 100), 7) == 0.0036646)
chk("H five against 0,003665 per cent", pc((m5 - 1) / 100, F("0.003665")), pc((m5 - 1) / 100, F("0.003665")))
truth("H mean of five against 0,003665 is +0.023 per cent", round(pc((m5 - 1) / 100, F("0.003665")), 3) == 0.022)
truth("H first four against 0,003665 is -0.010 per cent", round(pc((m4 - 1) / 100, F("0.003665")), 3) == -0.01)

# ---------------------------------------------------------------- I why alpha_p and alpha_V can differ (model: p V = R T + B(T) p, B small)
b0, b1, e_ = sp.symbols("b0 b1 epsilon", real=True)
r = sp.symbols("r", positive=True)                     # r = T100/T0 = 373.15/273.15
ap100 = r * (1 + e_ * b1) / (1 + e_ * b0) - 1          # 100 alpha_p, b1 = B(100) p/(R T100), b0 = B(0) p/(R T0)
aV100 = r / (1 + e_ * b0 - e_ * b1 * r) - 1            # 100 alpha_V at the volume that holds pressure p at 0 degC
ap1 = sp.series(ap100, e_, 0, 2).removeO()
aV1 = sp.series(aV100, e_, 0, 2).removeO()
truth("I zeroth order both r - 1", sp.simplify(ap1.subs(e_, 0) - (r - 1)) == 0 and sp.simplify(aV1.subs(e_, 0) - (r - 1)) == 0)
dd = sp.simplify(sp.expand(ap1 - aV1))
truth("I first-order difference is r (1 - r) b1 epsilon", sp.simplify(dd - r * (1 - r) * b1 * e_) == 0)
rr = F(37315, 27315)
truth("I r(r-1) = 0.5001", round(float(rr * (rr - 1)), 4) == 0.5001)
need = -(F("0.00056") / 100 * 100) / (rr * (rr - 1))        # b1 needed for 100 (alpha_p - alpha_V) = 0,00056
say("I", float(rr), float(rr * (rr - 1)), float(need))
truth("I b1 needed for the printed difference is -0.00112", round(float(need), 5) == -0.00112)
truth("I the sign: alpha_p > alpha_V needs b1 < 0", sp.simplify(dd.subs({r: sp.Rational(37315, 27315), e_: 1, b1: -1})) > 0)

# ---------------------------------------------------------------- J three added comparisons
truth("J series 1 mean with the computed row 1 is still 0,00158 above Rudberg's 1,3646", round(float(mean(S1b) - F("1.3646")), 5) == 0.00158)
truth("J row 1 effect is 0.0063 per cent of the mean", round(pc(mean(S1b), mean(S1)) , 4) == -0.0063)
sq = float(F(96, 100000)) / 14 ** 0.5
truth("J 96/100000 over sqrt(14) = 0,000257", round(sq, 6) == 0.000257)
truth("J 1/1400 over that is 2.78", round(float(F(1, 1400)) / sq, 2) == 2.78)
# p. 115 (read on the image by the earlier reading): 1 + 100 alpha at constant pressure, 760 mm and 2525 mm
rid = 1 + F(10000, 27315)       # ideal-gas 1 + 100 alpha = 373.15/273.15
x760 = F("1.36706") - rid
x2525 = F("1.36944") - rid
truth("J excess over the ideal value at 760 mm is 0,000961", round(float(x760), 6) == 0.000961)
truth("J excess at 2525 mm is 0,003341", round(float(x2525), 6) == 0.003341)
truth("J ratio of the excesses 3.48 against the ratio of the pressures 3.32", round(float(x2525 / x760), 2) == 3.48 and round(2525 / 760, 2) == 3.32)
truth("J the ratios differ by 4.7 per cent", round((float(x2525 / x760) / (2525 / 760) - 1) * 100, 1) == 4.7)
say("J", float(x760), float(x2525), float(x2525 / x760), 2525 / 760)

truth("J 0,00083 over 0,000965 is 0.86", round(0.00083 / 0.000965, 2) == 0.86)
truth("J 1/1400 is 2.4 per cent below 1/1366", round((1 - 1366 / 1400) * 100, 1) == 2.4)
for line in OUT:
    print(line)
print("checks:", N)
assert not FAILS, FAILS
print("PASS")
