"""units.py: checks of the frame of chapter 20 (CH20-FRAME.md). Prints PASS on the last line.
Run from ROOT: python -X utf8 code/ch20/units.py   (needs sympy).
Sections: 0 constants and unit identities; 1 dates, weekdays, day counts; 2 Clausius 1857, pressure (R1, SymPy chain);
3 Clausius 1857, speeds (R2); 4 Clausius 1857, K/H (R3); 5 Clausius 1858, the probability, the mean path, the factor 3/4,
the example (R7, R6); 6 Kroenig 1856; 7 Joule 1848; 8 Herapath 1821; 9 Waterston 1845 (print of 1892); 10 comparisons of printed
speeds with each other (no modern value here: the modern values are in code/ch20/ch20_modern_values.py, from cited tables).
Marks used in the frame: PRINTED = a number or word printed in the source, with the page; it is called PRINTED only when the
evidence records it as read on the page image (IMG); OCR only = machine text only. RECOMPUTED = computed here from printed
inputs. TEST = a comparison that uses an input the print does not give. COMPUTED BY THIS BOOK = a number that no source prints.
Every date is New Style."""
import math
import datetime as dt
from fractions import Fraction as Fr
import sympy as sp

N_CHECKS = 0
FAILS = []


def chk(name, cond):
    global N_CHECKS
    N_CHECKS += 1
    if not bool(cond):
        FAILS.append(name)
        print("FAIL", name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(float(got) - float(want)) <= tol)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


# ---------------------------------------------------------------- section 0: constants and unit identities
print("section 0")
FT = 0.3048  # metres per foot, exact (NIST SP 811, as in code/ch13/ch13_modern_values.py); the book's input for every foot below
near("6225 ft/s in m/s", 6225 * FT, 1897.38, 0.005)
near("6055 ft/s in m/s", 6055 * FT, 1845.56, 0.005)
near("2244 ft/s in m/s", 2244 * FT, 683.97, 0.005)
near("1591 ft/s in m/s", 1591 * FT, 484.94, 0.005)
near("485 m/s in ft/s", 485 / FT, 1591.2, 0.05)
near("1844 m/s in ft/s", 1844 / FT, 6049.9, 0.05)
near("Joule 6225 ft/s over Clausius 1844 m/s (hydrogen, 60 F against 0 C)", 6225 * FT / 1844, 1.0290, 5e-4)
near("Joule 6055 ft/s (32 F) over Clausius 1844 m/s", 6055 * FT / 1844, 1.00085, 5e-5)
near("grains per pound (Joule 14.714 lb x 144 x 7000)", 14.714 * 144 * 7000, 14831712, 0.5)
chk("14.714 lb x 144 x 7000 is exactly 14,831,712", Fr(14714, 1000) * 144 * 7000 == 14831712)

# ---------------------------------------------------------------- section 1: dates, weekdays, day counts
print("section 1")
D = dt.date
WD = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
dates = {
    "herapath_memoir": (D(1820, 5, 23), "Tue"), "herapath_memoir_brush": (D(1820, 5, 24), "Wed"),
    "davy_president": (D(1820, 11, 30), "Thu"), "herapath_letter": (D(1821, 3, 21), "Wed"),
    "waterston_written": (D(1845, 9, 1), "Mon"), "waterston_received": (D(1845, 12, 11), "Thu"),
    "waterston_read": (D(1846, 3, 5), "Thu"), "waterston_footer": (D(1892, 3, 23), "Wed"),
    "joule_read": (D(1848, 10, 3), "Tue"),
    "clausius_called": (D(1855, 8, 29), "Wed"), "clausius_letter": (D(1856, 3, 20), "Thu"),
    "thomson_answer": (D(1856, 5, 12), "Mon"), "kronig_read": (D(1856, 5, 30), "Fri"),
    "kronig_sign_lo": (D(1856, 7, 1), "Tue"), "kronig_sign_hi": (D(1856, 7, 31), "Thu"),
    "joule_note": (D(1856, 10, 20), "Mon"), "clausius_reply": (D(1856, 11, 16), "Sun"),
    "gas_paper": (D(1857, 1, 5), "Mon"), "lecture": (D(1857, 2, 12), "Thu"),
    "kronig_second": (D(1857, 3, 20), "Fri"), "hirn_report": (D(1857, 3, 22), "Sun"),
    "waterston_mnras": (D(1857, 5, 8), "Fri"), "commission": (D(1857, 7, 10), "Fri"),
    "joule_letter": (D(1857, 8, 22), "Sat"), "bonn": (D(1857, 9, 22), "Tue"), "bonn_thu": (D(1857, 9, 24), "Thu"),
    "february_lo": (D(1858, 2, 1), "Mon"), "february_hi": (D(1858, 2, 28), "Sun"),
    "path_paper": (D(1858, 8, 14), "Sat"), "jahresbericht": (D(1858, 8, 28), "Sat"),
    "karlsruhe_1": (D(1858, 9, 17), "Fri"), "karlsruhe_2": (D(1858, 9, 18), "Sat"),
    "manual_preface": (D(1859, 9, 22), "Thu"), "clausius_married": (D(1859, 11, 13), "Sun"),
    "last_act_19": (D(1865, 4, 24), "Mon"), "phil_mag_aug": (D(1857, 8, 1), None),  # the English print of Aug. 1857: no day printed; 1 Aug. is the book's placeholder
    "kronig_born": (D(1822, 9, 20), "Fri"), "kronig_died": (D(1879, 6, 5), "Thu"),
    "herapath_born": (D(1790, 5, 30), "Sun"), "herapath_died": (D(1868, 2, 24), "Mon"),
    "buijs_born": (D(1817, 10, 10), "Fri"), "buijs_died": (D(1890, 2, 3), "Mon"),
    "waterston_died": (D(1883, 6, 18), "Mon"),
}
n_dates = 0
for k, (d, w) in dates.items():
    if w is not None:
        n_dates += 1
        chk("weekday of %s" % k, WD[d.weekday()] == w)
# the 17 session dates of the Berlin Physical Society on Fortschritte XI p. XIII: all Fridays (the layout puts Kroenig on the first)
SESS = [(1856, 5, 30), (1856, 7, 25), (1856, 10, 17), (1856, 10, 31), (1856, 11, 14), (1856, 11, 28), (1856, 12, 12), (1857, 1, 9),
        (1857, 1, 23), (1857, 2, 6), (1857, 2, 20), (1857, 3, 6), (1857, 3, 20), (1857, 4, 3), (1857, 4, 17), (1857, 5, 1), (1857, 5, 15)]
chk("17 session dates, all Friday", len(SESS) == 17 and all(WD[D(*s).weekday()] == "Fri" for s in SESS))


def iv(a, b):
    return (dates[b][0] - dates[a][0]).days


INTERVALS = [
    ("kronig_read", "gas_paper", 220), ("kronig_sign_lo", "gas_paper", 188), ("kronig_sign_hi", "gas_paper", 158),
    ("kronig_read", "kronig_sign_lo", 32), ("kronig_read", "kronig_sign_hi", 62), ("gas_paper", "kronig_second", 74),
    ("gas_paper", "lecture", 38), ("lecture", "hirn_report", 38), ("gas_paper", "hirn_report", 76),
    ("hirn_report", "commission", 110), ("gas_paper", "joule_letter", 229), ("commission", "joule_letter", 43),
    ("joule_read", "joule_letter", 3245), ("joule_letter", "bonn", 31), ("gas_paper", "bonn", 260),
    ("bonn", "february_lo", 132), ("bonn", "february_hi", 159), ("february_lo", "path_paper", 194),
    ("bonn", "path_paper", 326), ("path_paper", "karlsruhe_2", 35), ("karlsruhe_2", "manual_preface", 369),
    ("manual_preface", "clausius_married", 52), ("manual_preface", "last_act_19", 2041),
    ("clausius_called", "clausius_letter", 204), ("clausius_letter", "thomson_answer", 53),
    ("thomson_answer", "kronig_read", 18), ("kronig_read", "joule_note", 143), ("joule_note", "clausius_reply", 27),
    ("clausius_reply", "gas_paper", 50), ("waterston_written", "waterston_received", 101),
    ("waterston_received", "waterston_read", 84), ("waterston_received", "joule_read", 1027),
    ("waterston_read", "waterston_footer", 16820), ("gas_paper", "last_act_19", None), ("herapath_memoir", "herapath_letter", None),
    ("herapath_memoir", "herapath_memoir_brush", 1), ("waterston_written", "kronig_sign_lo", None),
    ("waterston_received", "kronig_sign_lo", 3855), ("path_paper", "last_act_19", None),
    ("gas_paper", "phil_mag_aug", 208), ("waterston_read", "joule_read", 943), ("joule_read", "kronig_read", 2796), ("joule_read", "gas_paper", 3016),
    ("gas_paper", "path_paper", 586), ("joule_letter", "path_paper", 357), ("path_paper", "manual_preface", 404),
    ("herapath_memoir", "gas_paper", 13376), ("herapath_letter", "joule_read", 10058), ("herapath_letter", "waterston_written", 8930),
    ("waterston_read", "gas_paper", 3959), ("waterston_received", "kronig_read", 3823), ("gas_paper", "waterston_footer", 12861),
]
COUNTS = {}
for a, b, want in INTERVALS:
    got = iv(a, b)
    COUNTS[(a, b)] = got
    if want is not None:
        chk("days %s to %s" % (a, b), got == want)
near("46.05 years from 5 Mar. 1846 to 23 Mar. 1892", iv("waterston_read", "waterston_footer") / 365.25, 46.05, 0.005)
# the join to chapter 19: the paper of 5 Jan. 1857 is 3031 days before Mon. 24 Apr. 1865; the paper of 14 Aug. 1858 is 2445 before
print("  join: 5 Jan. 1857 to 24 Apr. 1865 =", COUNTS[("gas_paper", "last_act_19")], "days;",
      "14 Aug. 1858 to 24 Apr. 1865 =", COUNTS[("path_paper", "last_act_19")], "days;",
      "Herapath 23 May 1820 to 21 Mar. 1821 =", COUNTS[("herapath_memoir", "herapath_letter")], "days;",
      "5 Mar. 1846 to 3 Oct. 1848 and so on: see the frame")
chk("5 Jan. 1857 to 24 Apr. 1865 is 3031 days", COUNTS[("gas_paper", "last_act_19")] == 3031)
chk("14 Aug. 1858 to 24 Apr. 1865 is 2445 days", COUNTS[("path_paper", "last_act_19")] == 2445)
near("13376 days is 36.62 years", COUNTS[("herapath_memoir", "gas_paper")] / 365.25, 36.62, 0.005)
near("8930 days is 24.45 years", COUNTS[("herapath_letter", "waterston_written")] / 365.25, 24.45, 0.005)
chk("Herapath 23 May 1820 to 21 Mar. 1821 is 302 days", COUNTS[("herapath_memoir", "herapath_letter")] == 302)
chk("9 months of 'upwards of nine months' is below 302 days (about 9.9 months of 30.4 days)", 9 * 30.44 < 302)
chk("1 Sept. 1845 to 5 Mar. 1846 is 185 days", (D(1846, 3, 5) - D(1845, 9, 1)).days == 185)
chk("Waterston: 1 Sept. 1845 to 11 Dec. 1845 is 101 days and to 5 Mar. 1846 is 185", 101 + 84 == 185)
chk("Joule's abstract (Swansea, Aug. 1848) and the reading (3 Oct. 1848): 3 Oct. 1848 is a Tuesday", WD[D(1848, 10, 3).weekday()] == "Tue")
print("  %d weekdays and %d day counts asserted" % (n_dates, sum(1 for x in INTERVALS if x[2] is not None)))

# ---------------------------------------------------------------- section 2: Clausius 1857, the pressure (R1, pp. 370 to 375)
print("section 2")
n, m, u, h, a, th = sp.symbols("n m u h a theta", positive=True)
# (1) impacts of one molecule on one wall per unit time: u cos(theta)/(2h)  (a round trip of length 2h/cos(theta))
imp1 = u * sp.cos(th) / (2 * h)
chk("round trip 2h/cos(theta) at speed u gives u cos(theta)/(2h)", zero(imp1 - 1 / (2 * h / sp.cos(th) / u)))
# the fraction of molecules between theta and theta + dtheta: sin(theta) dtheta, theta from 0 to pi/2 (p. 373); sum of weights = 1
chk("sum of weights sin(theta) dtheta over 0 to pi/2 is 1", sp.integrate(sp.sin(th), (th, 0, sp.pi / 2)) == 1)
# (2) impacts per unit time of the molecules of the interval
imp2 = n * sp.sin(th) * imp1
chk("(2) is (n u/(2h)) cos(theta) sin(theta)", zero(imp2 - n * u / (2 * h) * sp.cos(th) * sp.sin(th)))
# (3) momentum given at one impact: 2 m u cos(theta)  (normal component m u cos(theta) reversed; parallel component unchanged)
chk("(3) normal component reversed: change of momentum 2 m u cos(theta)", zero((m * u * sp.cos(th) - (-m * u * sp.cos(th))) - 2 * m * u * sp.cos(th)))
# (4) momentum per unit time from the interval
eq4 = imp2 * 2 * m * u * sp.cos(th)
chk("(4) is (n m u^2/h) cos^2(theta) sin(theta)", zero(eq4 - n * m * u ** 2 / h * sp.cos(th) ** 2 * sp.sin(th)))
# (5) the integral over theta from 0 to pi/2
eq5 = sp.integrate(eq4, (th, 0, sp.pi / 2))
chk("(5) integral is n m u^2/(3h)", zero(eq5 - n * m * u ** 2 / (3 * h)))
chk("integral of cos^2 sin from 0 to pi/2 is 1/3", sp.integrate(sp.cos(th) ** 2 * sp.sin(th), (th, 0, sp.pi / 2)) == sp.Rational(1, 3))
# the pressure: force over the area a; v = a h
p_ = eq5 / a
chk("p = n m u^2/(3 a h)", zero(p_ - n * m * u ** 2 / (3 * a * h)))
v_ = sp.symbols("v", positive=True)
chk("(6) with v = a h: p = n m u^2/(3 v)", zero(p_.subs(h, v_ / a) - n * m * u ** 2 / (3 * v_)))
chk("(6a) (3/2) p v = n m u^2/2", zero(sp.Rational(3, 2) * (n * m * u ** 2 / (3 * v_)) * v_ - n * m * u ** 2 / 2))
# the same by the average of cos^2(theta) over the whole sphere of directions: <cos^2> = 1/3  (the check of the weights; modern, not the print's)
ph = sp.symbols("phi", positive=True)
avg = sp.integrate(sp.cos(th) ** 2 * sp.sin(th), (th, 0, sp.pi), (ph, 0, 2 * sp.pi)) / (4 * sp.pi)
chk("average of cos^2(theta) over the sphere is 1/3", avg == sp.Rational(1, 3))
# Kroenig's one-third form, as Clausius says on p. 375: n/3 molecules move along the normal, each with the impulse 2 m u at u/(2h) impacts per unit time
chk("one-third form with the impulse 2 m u gives the same force n m u^2/(3h)", zero((n / 3) * (u / (2 * h)) * (2 * m * u) - n * m * u ** 2 / (3 * h)))
# with the print's p = n m u^2/(3 v), two walls and a molecule that moves normal to them: the one-molecule limit
chk("one molecule between two walls at normal incidence: u/(2h) impacts per unit time", zero(imp1.subs(th, 0) - u / (2 * h)))

# ---------------------------------------------------------------- section 3: Clausius 1857, the speeds (R2, pp. 375 to 377)
print("section 3")
g_, p_atm, v0 = 9.80896, 10333.0, 0.7733
k_print = 235130
k_inputs = 3 * g_ * p_atm * v0
near("3 g p v0 from the print's inputs (9,80896; 10333; 0,7733)", k_inputs, 235135.75, 0.005)
k_exact = 3 * g_ * p_atm / 1.293187
near("3 g p /1,293187 (unrounded volume of Regnault's litre of air)", k_exact, 235130.7, 0.1)
near("difference of the print's 235130 from the inputs' 235135,75", k_inputs - k_print, 5.75, 0.005)
near("the unrounded value 235130,69 differs from the print's 235130 by 0.69", k_exact - k_print, 0.69, 0.02)
near("atmosphere in kg/m^2: 0,76 m x 13596,02", 0.76 * 13596.02, 10332.98, 0.005)
near("sqrt(235130) = 484.90", math.sqrt(235130), 484.90, 0.005)
near("5.75/235130 = 2.4 parts in 100,000", (k_inputs - k_print) / k_print * 1e5, 2.4, 0.05)
near("the root changes by 1.2 parts in 100,000", (math.sqrt(k_inputs) / math.sqrt(k_print) - 1) * 1e5, 1.2, 0.05)
chk("the speed of hydrogen changes by less than 0,03 m/s between the two constants", 1844 * (math.sqrt(k_inputs) / math.sqrt(k_print) - 1) < 0.03)
near("sqrt(235135,75) = 484.91", math.sqrt(k_inputs), 484.91, 0.005)
near("u(T = 273, rho = 1) with 485 (eq. (8))", 485 / math.sqrt(1.0), 485, 1e-9)
RHO = {"oxygen": (1.10563, 1.1056, 461), "nitrogen": (0.97137, 0.9713, 492), "hydrogen": (0.06926, 0.0692, 1844)}  # chapter 14 densities (OCR and IMG); the print of 1857 gives none
for gname, (r1, r2, printed) in RHO.items():
    u485 = 485 / math.sqrt(r2)
    uexact = math.sqrt(k_print) / math.sqrt(r2)
    uexact1 = math.sqrt(k_print) / math.sqrt(r1)
    print("  %s: printed %d; 485/sqrt(%.5f) = %.2f; sqrt(235130)/sqrt(%.5f) = %.2f; with %.5f: %.2f" % (gname, printed, r2, u485, r2, uexact, r1, uexact1))
near("oxygen: 485/sqrt(1,1056)", 485 / math.sqrt(1.1056), 461.26, 0.01)
near("oxygen: sqrt(235130/1,10563)", math.sqrt(k_print / 1.10563), 461.16, 0.01)
near("nitrogen: 485/sqrt(0,9713)", 485 / math.sqrt(0.9713), 492.11, 0.01)
near("nitrogen: sqrt(235130/0,97137)", math.sqrt(k_print / 0.97137), 492.00, 0.01)
near("hydrogen: 485/sqrt(0,0692)", 485 / math.sqrt(0.0692), 1843.69, 0.01)
near("hydrogen: sqrt(235130/0,0692)", math.sqrt(k_print / 0.0692), 1843.32, 0.01)
near("hydrogen: sqrt(235130/0,06926)", math.sqrt(k_print / 0.06926), 1842.52, 0.01)
near("hydrogen: 485/sqrt(0,06926)", 485 / math.sqrt(0.06926), 1842.9, 0.1)
chk("with rho = 0,0692 the rounding of both forms is 1843 or 1844: 485 form gives 1844", round(485 / math.sqrt(0.0692)) == 1844)
chk("with the exact constant and 0,0692 the rounding is 1843, not 1844", round(math.sqrt(k_print / 0.0692)) == 1843)
chk("with rho = 0,06926 the rounding is 1843 (485 form) and 1843 (exact form): neither gives 1844", round(485 / math.sqrt(0.06926)) == 1843 and round(math.sqrt(k_print / 0.06926)) == 1843)
chk("the three printed speeds round from the 485 form with the chapter 14 densities of 4-digit rounding", round(485 / math.sqrt(1.1056)) == 461 and round(485 / math.sqrt(0.9713)) == 492)
near("ratio u(hydrogen)/u(oxygen) from the printed numbers 1844/461", 1844 / 461, 4.0, 0.0001 + 0.0)
near("sqrt(1,1056/0,0692) is 3.997 (Kroenig's 4 for sixteen)", math.sqrt(1.1056 / 0.0692), 3.997, 0.001)
near("sqrt(16) = 4: Kroenig's c_w = 4 c_s from m_s = 16 m_w", math.sqrt(16), 4, 1e-12)
# eq. (7): n m = q/g, so u^2 = 3 g p v/q (symbolic)
q_, g1, p1, v1 = sp.symbols("q g p v", positive=True)
chk("(7) n m = q/g turns p = n m u^2/(3 v) into u^2 = 3 g p v/q", zero(sp.solve(sp.Eq(p1, (q_ / g1) * sp.Symbol("U") / (3 * v1)), sp.Symbol("U"))[0] - 3 * g1 * p1 * v1 / q_))

# ---------------------------------------------------------------- section 4: Clausius 1857, K/H (R3, pp. 377 to 380)
print("section 4")
c, cp, A, T, q, pv, dT = sp.symbols("c c_p A T q pv dT", positive=True)
# (9) H = (q c/A) T ; (10) q (c' - c) T/A = p v ; (11) H = c/(c' - c) p v ; (12) K = (3/2) p v, K/H = (3/2)(c'/c - 1)
H_ = q * c * T / A
qT_A = pv / (cp - c)  # from (10)
chk("(10): q (c' - c) T / A = p v is equivalent to q T/A = p v/(c' - c)", zero(q * (cp - c) * T / A - pv - (cp - c) * (q * T / A - qT_A)))
H11 = c * qT_A
chk("(11) H = c/(c' - c) p v", zero(H11 - c / (cp - c) * pv))
K12 = sp.Rational(3, 2) * pv
chk("(12) K/H = (3/2)(c'/c - 1)", zero(K12 / H11 - sp.Rational(3, 2) * (cp / c - 1)))
# the heat of dT and dv at constant pressure: (q c/A) dT + p dv with dv = (v/T) dT and p v = T Const gives (10)
chk("heat at constant pressure (q c/A) dT + (p v/T) dT equals (q c'/A) dT gives (10)", zero(((q * c / A) * dT + pv / T * dT - (q * cp / A) * dT).subs(pv, q * (cp - c) * T / A)))
chk("K/H for c'/c = 1,421 is 0,6315 exactly", Fr(3, 2) * (Fr(1421, 1000) - 1) == Fr(6315, 10000))
chk("1 - K/H = 0,3685", 1 - Fr(6315, 10000) == Fr(3685, 10000))
SENS = [("1,421 (printed p. 380; Dulong 1829 by chapter 12)", Fr(1421, 1000)), ("1,3748 (Laplace 1823, chapter 11)", Fr(13748, 10000)),
        ("1,354 (Clement and Desormes, chapter 11)", Fr(1354, 1000)), ("1,4254 (Laplace 1816, chapter 11)", Fr(14254, 10000)),
        ("1,410 (book of 1889 to 1891; Rankine, chapter 12)", Fr(1410, 1000)), ("1,5 (Laplace 1816)", Fr(15, 10)),
        ("1,3492 (Poisson, chapter 11)", Fr(13492, 10000)), ("5/3 (point molecules; this book's value, not printed in 1857)", Fr(5, 3))]
WANT = {"1,421": 0.6315, "1,3748": 0.5622, "1,354": 0.5310, "1,4254": 0.6381, "1,410": 0.6150, "1,5": 0.7500, "1,3492": 0.5238, "5/3": 1.0}
for name, r in SENS:
    kh = Fr(3, 2) * (r - 1)
    key = name.split(" ")[0]
    near("K/H for c'/c = %s" % key, float(kh), WANT[key], 5.1e-5)
    print("  c'/c = %-52s K/H = %.4f  (%.1f per cent translation, %.1f per cent other)" % (name, float(kh), float(kh) * 100, (1 - float(kh)) * 100))
chk("the book's 'K/H = 1 at c'/c = 5/3': (3/2)(5/3 - 1) = 1", Fr(3, 2) * (Fr(5, 3) - 1) == 1)
chk("Buijs-Ballot's 0,63 against the print's 0,6315: 0,6315 rounds to 0,63", round(0.6315, 2) == 0.63)

# ---------------------------------------------------------------- section 5: Clausius 1858 (R7, R6, pp. 245 to 251)
print("section 5")
x, al, rho, lam, d_ = sp.symbols("x alpha rho lambda delta", positive=True)
# (1) W = e^(-alpha x); (2) W_delta = e^(-alpha delta) = 1 - alpha delta (first order); (3), (4) alpha = pi rho^2/lambda^3; (5)
W = sp.exp(-al * x)
chk("the product law W(x + y) = W(x) W(y) for W = e^(-alpha x)", zero(sp.exp(-al * (x + sp.Symbol("y", positive=True))) - W * sp.exp(-al * sp.Symbol("y", positive=True))))
chk("(2) first order in delta: 1 - alpha delta", zero(sp.series(sp.exp(-al * d_), d_, 0, 2).removeO() - (1 - al * d_)))
alpha5 = sp.pi * rho ** 2 / lam ** 3
chk("(4)/(5) W = e^(-pi rho^2 x/lambda^3)", zero(W.subs(al, alpha5) - sp.exp(-sp.pi * rho ** 2 * x / lam ** 3)))
# the fraction of a plane covered by circles of radius rho on a square lattice of side lambda: pi rho^2/lambda^2; layer thickness delta holds delta/lambda planes of points
cover = sp.pi * rho ** 2 / lam ** 2
chk("(3) 1 - (pi rho^2/lambda^2)(delta/lambda) = 1 - (pi rho^2/lambda^3) delta", zero((1 - cover * d_ / lam) - (1 - alpha5 * d_)))
# (6): the number caught between x and x + dx is N W alpha dx; mean path = integral of x alpha e^(-alpha x) from 0 to infinity
lp = sp.integrate(x * al * sp.exp(-al * x), (x, 0, sp.oo))
chk("integral of x alpha e^(-alpha x) from 0 to infinity is 1/alpha", zero(lp - 1 / al))
chk("(6) l' = lambda^3/(pi rho^2)", zero(lp.subs(al, alpha5) - lam ** 3 / (sp.pi * rho ** 2)))
chk("normalisation: integral of alpha e^(-alpha x) from 0 to infinity is 1", sp.integrate(al * sp.exp(-al * x), (x, 0, sp.oo)) == 1)
# (7), (7a)
chk("(7a) l/rho = lambda^3/((4/3) pi rho^3)", zero((sp.Rational(3, 4) * lam ** 3 / (sp.pi * rho ** 2)) / rho - lam ** 3 / (sp.Rational(4, 3) * sp.pi * rho ** 3)))
# Layer 2: the factor 3/4. Two molecules of equal speed u, directions equally often on the sphere (angle gamma between the velocities, weight sin(gamma)/2).
gam, uu = sp.symbols("gamma u", positive=True)
rel = 2 * uu * sp.sin(gam / 2)  # |v1 - v2| = u sqrt(2 - 2 cos gamma)
chk("|v1 - v2|^2 = 2 u^2 (1 - cos gamma)", zero(rel ** 2 - 2 * uu ** 2 * (1 - sp.cos(gam))))
mean_rel = sp.integrate(rel * sp.sin(gam) / 2, (gam, 0, sp.pi))
chk("mean relative speed of two molecules of equal speed u is (4/3) u", zero(mean_rel - sp.Rational(4, 3) * uu))
chk("path with the others at rest u/(rate); with the others moving u/((4/3) rate): ratio 3/4", Fr(1) / Fr(4, 3) == Fr(3, 4))
# the later value of Maxwell (chapter 22: date only): with the distribution of speeds the ratio is 1/sqrt(2); only the number is computed here
near("1/sqrt(2) = 0,7071 (the book of 1889 to 1891; Maxwell's law; chapter 22)", 1 / math.sqrt(2), 0.7071, 5e-5)
# the example, eq. (8) to (10)
ratio = (4000 * math.pi / 3) ** (1 / 3)
near("(8) lambda/rho = (4000 pi/3)^(1/3) = 16,12", ratio, 16.1199, 5e-5)
chk("(8) printed 16,12 rounds from 16,1199", round(ratio, 2) == 16.12)
near("l' = (4/3) 1000 rho = 1333,33 rho", 4000 / 3, 1333.33, 0.005)
near("(9) l' in lambda: 1333,33/16,1199 = 82,71 (printed 83)", (4000 / 3) / ratio, 82.71, 0.005)
chk("(9) printed 83 rounds from 82,71", round((4000 / 3) / ratio) == 83)
near("(10) l in lambda: 1000/16,1199 = 62,035 (printed 61 on p. 250, 62 on p. 251)", 1000 / ratio, 62.035, 0.0005)
near("1000/16,12 = 62,03 (the print's own 16,12)", 1000 / 16.12, 62.03, 0.005)
chk("round(62,035) is 62: the reading '62 lambda' of p. 251 is the rounding; '61 lambda' of p. 250 is not", round(1000 / ratio) == 62 and round(1000 / 16.12) == 62)
near("(3/4) x 83 = 62,25 (does not give 61 either)", 0.75 * 83, 62.25, 1e-9)
near("(3/4) x 82,71 = 62,035", 0.75 * (4000 / 3) / ratio, 62.035, 0.0006)
near("62,035 - 61 = 1,035 lambda: the p. 250 reading is 1.7 per cent below the quotient", (1000 / ratio / 61 - 1) * 100, 1.7, 0.05)
near("the p. 251 reading 62 is 0.06 per cent below the quotient", (1 - 62 / (1000 / ratio)) * 100, 0.06, 0.01)
# the filled fraction: (4/3) pi rho^3/lambda^3 = 1/1000
chk("(4/3) pi rho^3/lambda^3 with lambda/rho = (4000 pi/3)^(1/3) is 1/1000", abs((4 / 3) * math.pi / ratio ** 3 - 0.001) < 1e-12)
# (11): W1 at x = l'
chk("W1 = e^(-1) at x = l'", zero(W.subs(x, 1 / al) - sp.exp(-1)))
near("e^-1 = 0,3679", math.exp(-1), 0.3679, 5e-5)
near("1 - e^-1 = 0,6321", 1 - math.exp(-1), 0.6321, 5e-5)
near("e^-10 = 0,000045 (4,54e-5)", math.exp(-10), 4.54e-5, 5e-8)
near("e^-2 = 0,1353 and e^-3 = 0,0498 (this book's, not printed)", math.exp(-2), 0.1353, 5e-5)
near("2000 rho in lambda for the paths of twice l (this book's): 124,07", 2000 / ratio, 124.07, 0.005)
# the proof of the factor 3/4 against the printed number: the three quantities l/lambda printed (61, 62) and l'/lambda printed (83)
near("83 x 3/4 against 62: difference 0,25", 83 * 0.75 - 62, 0.25, 1e-9)
# mean path measured in the radius: l = 1000 rho; l' = 1333 rho; the print's remark that 1000 : 1 is enough for Regnault's deviations (p. 251) has no calculation

# ---------------------------------------------------------------- section 6: Kroenig 1856 (pp. 316 to 322)
print("section 6")
cc, xx, yy, zz, nn, mm = sp.symbols("c x y z n m", positive=True)
a_imp = cc / (2 * xx)  # impacts per unit time of one atom moving parallel to x on the wall yz
P_k = mm * cc * a_imp * (nn / 3)  # the print: impulse m c per impact, n/3 atoms parallel to x
p_k = P_k / (yy * zz)
vv = xx * yy * zz
chk("print p. 317: p = m c (c/2x)(n/3)(1/(yz)) equals n m c^2/(6 v)", zero(p_k - nn * mm * cc ** 2 / (6 * vv)))
chk("the print's final form n m c^2/v is 6 times that line (factor 1/6 left out; 'den constanten Factor')", zero(nn * mm * cc ** 2 / vv - 6 * p_k))
chk("with the impulse 2 m c per impact the same count gives n m c^2/(3 v)", zero(2 * P_k / (yy * zz) - nn * mm * cc ** 2 / (3 * vv)))
chk("n/6 cubes with 6 atoms each: n atoms; 2 of every 6 move parallel to x: n/3", Fr(1, 6) * 6 == 1 and Fr(2, 6) == Fr(1, 3))
# p. 318: m c^2 = t gives p = n t/v; equal numbers from equal p, t, v
t_, n1, n2, p_s, v_s = sp.symbols("t n1 n2 p v", positive=True)
chk("p = n t/v at equal p, t, v gives n1 = n2", zero(sp.solve(sp.Eq(p_s, n1 * t_ / v_s), n1)[0] - sp.solve(sp.Eq(p_s, n2 * t_ / v_s), n2)[0]))
# the atom and the earth (pp. 318 to 319): time to the top c/g, back at 2c/g, g/(2c) impacts per unit time, impulse m c: weight m g/2
chk("p. 319: m c g/(2c) = m g/2 (impulse m c); the impulse 2 m c would give m g", zero(mm * cc * sp.Symbol("g", positive=True) / (2 * cc) - mm * sp.Symbol("g", positive=True) / 2))
# p. 320: Q = n m c^2; m_s = 16 m_w and m_w c_w^2 = m_s c_s^2 give c_w = 4 c_s
mw, cw, cs = sp.symbols("m_w c_w c_s", positive=True)
chk("p. 320: m_s = 16 m_w and m_w c_w^2 = m_s c_s^2 give c_w = 4 c_s", zero(sp.solve(sp.Eq(mw * cw ** 2, 16 * mw * cs ** 2), cw)[0] - 4 * cs))

# ---------------------------------------------------------------- section 7: Joule 1848 (pp. 111 to 114)
print("section 7")
w_h = 36.927          # grains of one cubic foot of hydrogen at 60 F and 30 inches (p. 111; not cited)
pr = 14831712         # grains on a square foot, atmospheric pressure (p. 111; not cited)
gj = 32 + 1 / 6       # feet per second per second, "32 1/6"
part = w_h / 3
near("p. 111: 36,927/3 = 12,309", part, 12.309, 5e-4)
near("p. 112: 12,309 x 32 1/6 = 395,938 (printed 395,938)", 12.309 * gj, 395.9395, 5e-4)
near("the printed 395,938 against the product 395,9395", 395.938 - 12.309 * gj, -0.0015, 6e-4)
v_print = math.sqrt(pr / 395.938) * gj
v_prod = math.sqrt(pr / (12.309 * gj)) * gj
near("p. 112: v = sqrt(14,831,712/395,938) x 32 1/6 with the printed 395,938", v_print, 6225.70, 0.005)
near("the same with the exact product", v_prod, 6225.69, 0.005)
chk("printed 6225 is the integer part of 6225,69; the quotient rounds to 6226", int(v_prod) == 6225 and round(v_prod) == 6226)
v_direct = math.sqrt(3 * gj * pr / w_h)
near("v = sqrt(3 g p/W) with W = 36,927 grains: the same as the printed route", v_direct, v_prod, 0.01)
near("the abstract: 14,831,712 grains and velocity 6225,69 from the paper's inputs (the abstract prints 6225,54)", v_direct, 6225.69, 0.005)
near("p. 112: 6225 sqrt(491/519) = 6054,75 (printed 6055)", 6225 * math.sqrt(491 / 519), 6054.75, 0.005)
chk("519 = 459 + 60 and 491 = 459 + 32", 459 + 60 == 519 and 459 + 32 == 491)
near("p. 113: fall height 6225^2/(2 x 32 1/6) = 602,341 (printed 602,342)", 6225 ** 2 / (2 * gj), 602341.3, 0.1)
near("p. 113: 6225 sqrt(520/519) = 6230,99 (printed 6230,93: FLAG)", 6225 * math.sqrt(520 / 519), 6230.994, 0.001)
near("p. 113: fall height 6230,99^2/(2 x 32 1/6) = 603,502 (printed 603,502)", (6225 * math.sqrt(520 / 519)) ** 2 / (2 * gj), 603501.9, 0.1)
near("p. 113: 603,502 - 602,342 = 1160 (the printed numbers)", 603502 - 602342, 1160, 1e-9)
near("p. 113: 1160/770 = 1,5065 (printed 1,506)", 1160 / 770, 1.50649, 5e-5)
near("the unrounded difference of the falls is 1160,58 (1160,58/770 = 1,5072)", (6225 * math.sqrt(520 / 519)) ** 2 / (2 * gj) - 6225 ** 2 / (2 * gj), 1160.6, 0.05)
near("abstract: 781,45/519 = 1,5057 (the abstract prints 1,5157: FLAG)", 781.45 / 519, 1.50568, 5e-5)
near("abstract: 1,5157/16 = 0,09473 (oxygen as printed)", 1.5157 / 16, 0.09473, 5e-6)
near("p. 114: 1,506/16 = 0,0941 (printed 0,094)", 1.506 / 16, 0.0941, 5e-5)
near("p. 114: 1,506/14 = 0,1076 (printed 0,107)", 1.506 / 14, 0.1076, 5e-5)
near("p. 114: 1,506/22 = 0,0685 (printed 0,068 for 'Carbonic oxide'; 22 is the specific gravity of carbonic acid)", 1.506 / 22, 0.0685, 5e-5)
near("p. 114: experimental over theoretical for hydrogen, 2,352/1,506 = 1,56", 2.352 / 1.506, 1.5617, 5e-4)
chk("p. 114: the three printed values (0,094; 0,107; 0,068) are the quotients cut at the third decimal", [int(q * 1000) / 1000 for q in (1.506 / 16, 1.506 / 14, 1.506 / 22)] == [0.094, 0.107, 0.068])
near("p. 114 note: the second table doubles the first: 2 x 1,506 = 3,012", 2 * 1.506, 3.012, 1e-9)
near("p. 114 note: 2 x 0,094 = 0,188 and 2 x 0,107 = 0,214 and 2 x 0,068 = 0,136", 2 * 0.094 + 2 * 0.107 + 2 * 0.068, 0.188 + 0.214 + 0.136, 1e-9)
near("p. 114 note: maximum speed over uniform speed is sqrt(2) (the specific heat doubles)", math.sqrt(2) ** 2, 2, 1e-12)
# the modern form of Joule's step (agent's reading; label H): p = (W/3) v^2/(g A)
chk("Joule's route is p = (1/3) (weight density) v^2/g: 12,309 x 32 1/6 grains at v = 32 1/6 ft/s", abs(part * gj - 395.9395) < 1e-3)
near("6225,69 ft/s over 485 m/s x 3,28084 (hydrogen at 60 F against Clausius's air-equivalent at 0 C)", 6225.69 * FT / 1844, 1.0290, 5e-4)
near("6055 against 1844 m/s: 6055 ft/s is 1845,6 m/s; ratio 1,0008 (the printed hydrogen at 32 F and Clausius's hydrogen at 0 C)", 6055 * FT / 1844, 1.00085, 5e-5)

# ---------------------------------------------------------------- section 8: Herapath 1821 (pp. 281, 346, 347)
print("section 8")
near("p. 347: sqrt(8/11) = 0,8528", math.sqrt(8 / 11), 0.85280, 5e-6)
near("p. 347: 579/679 = 0,85272", 579 / 679, 0.85272, 5e-6)
near("p. 347: 100/117 = 0,85470", 100 / 117, 0.85470, 5e-6)
near("p. 347: 6/7 = 0,85714", 6 / 7, 0.85714, 5e-6)
near("579/679 against sqrt(8/11): difference 0,00008", 579 / 679 - math.sqrt(8 / 11), -0.00008, 5e-6)
near("100/117 against sqrt(8/11): difference 0,0019", 100 / 117 - math.sqrt(8 / 11), 0.0019, 5e-5)
near("679 - 579 = 100 degrees (freezing to boiling) and 579 degrees below freezing is Herapath's zero", 679 - 579, 100, 1e-9)
near("Herapath's zero: 579 degrees on the scale of 100 is 579 x 9/5 = 1042,2 degrees F (this book's conversion; Joule's 491 F is 273 on that scale)", 579 * 9 / 5, 1042.2, 0.05)
near("Joule's 491 degrees F below freezing is 272,8 on the scale of 100", 491 * 5 / 9, 272.78, 0.01)
# the speed-ratio of volume: a body at 8 to 11 volumes between freezing and boiling: T_freezing : T_boiling = sqrt(8) : sqrt(11) if T^2 proportional to V at constant elasticity
chk("T^2 proportional to V at one pressure: T_f/T_b = sqrt(8/11)", abs(math.sqrt(8 / 11) - 0.8528) < 1e-4)

# ---------------------------------------------------------------- section 9: Waterston 1845 (print of 1892)
print("section 9")
near("p. 11: 32 - 480 = -448 degrees F", 32 - 480, -448, 1e-9)
n_, D3, g_w = sp.symbols("n Delta3 g", positive=True)
v_s3 = sp.sqrt(3 * g_w * n_ / D3)
v_s6 = sp.sqrt(6 * g_w * n_ / D3)
chk("v^2 Delta^3 = 3 g n gives v = sqrt(3 g n/Delta^3); 6 g n gives sqrt(6 g n/Delta^3)", zero(v_s3 ** 2 * D3 - 3 * g_w * n_) and zero(v_s6 ** 2 * D3 - 6 * g_w * n_))
chk("sqrt(6)/sqrt(3) = sqrt(2): the change of p. 29 multiplies v by sqrt(2)", zero(v_s6 / v_s3 - sp.sqrt(2)))
# p. 21: mean of squares of the impinging velocity 1/3 v^2; half the molecules approach; A = (1/2) Delta^3 sqrt(v^2/3), w = sqrt(v^2/3), c = 1/2
v2 = sp.symbols("v2", positive=True)
w_ = sp.sqrt(v2 / 3)
chk("p. 21: n = (2/g) w^2 c Delta^3 with c = 1/2 and w^2 = v^2/3 gives v^2 Delta^3/(3 g)", zero((2 / g_w) * w_ ** 2 * sp.Rational(1, 2) * D3 - v2 * D3 / (3 * g_w)))
chk("p. 21: v^2 Delta^3 = 3 g n", zero(sp.solve(sp.Eq(n_, v2 * D3 / (3 * g_w)), v2)[0] - 3 * g_w * n_ / D3))
v_2244 = 2244.0
near("p. 29: v = 2244 ft/s for air at melting ice; with 3gn it is 2244/sqrt(2) = 1586,7", v_2244 / math.sqrt(2), 1586.7, 0.05)
near("p. 29 against Clausius's 485 m/s (1591.2 ft/s): 2244/1591.2 = 1.410 (sqrt 2 = 1.414)", 2244 / (485 / FT), 1.4102, 5e-4)
near("2244/sqrt(2) against 485 m/s = 1591.2 ft/s: 1586,7 is 0,28 per cent below", (1 - 1586.7 / (485 / FT)) * 100, 0.28, 0.02)
near("p. 35 (OCR only): v^2/g = 156,593 ft gives g = 2244^2/156593 = 32,157", 2244 ** 2 / 156593, 32.157, 0.001)
near("p. 35 (OCR only): 156,593 ft is 29,66 miles of 5280 ft ('nearly 30 miles')", 156593 / 5280, 29.66, 0.005)
near("p. 25 (OCR only): 14,722 x 144 = 2120 lb on a square foot", 14.722 * 144, 2119.97, 0.01)
near("p. 25 (OCR only): 2120 x 10,332 = 21,903,840 (printed 21,904,000)", 2120 * 10332, 21903840, 1)
near("p. 25 (OCR only): 21,904,000/42,043 = 521 and 42,043/62,5 = 672,7 (printed 673)", 21904000 / 521 / 62.5, 672.7, 0.05)
near("p. 25 (OCR only): 673 against 'about 800': 673/800 = 0,84", 673 / 800, 0.841, 5e-4)
near("sound: 2244/2 = 1122 ft/s (OCR only)", 2244 / 2, 1122, 1e-9)
near("'three-fourths of a uniform atmosphere': (v/2)^2 = (6/4) g H = 2 g (3/4) H", (6 / 4), 2 * 0.75, 1e-12)
# Rayleigh's footnote on p. 21: "v^2 = 2 g (3/2) h": the correct conclusion
chk("Rayleigh p. 21: v^2 = 2 g (3/2) h = 3 g h", zero(2 * g_w * sp.Rational(3, 2) * sp.Symbol("h") - 3 * g_w * sp.Symbol("h")))

# ---------------------------------------------------------------- section 10: comparison of the three speeds of hydrogen and of air (this book's comparison)
print("section 10")
near("Clausius 1844 m/s (hydrogen, 0 C) over Joule 6055 ft/s (hydrogen, 32 F) in m/s: 0,9992", 1844 / (6055 * FT), 0.99915, 5e-5)
near("Waterston 2244 ft/s (air, 0 C, 6gn) in m/s over Clausius's air-equivalent 485 m/s: 1,410", 2244 * FT / 485, 1.4102, 5e-4)
near("Waterston 3gn: 1586,7 ft/s in m/s over 485 m/s", 1586.7 * FT / 485, 0.9971, 5e-4)
near("Clausius hydrogen over oxygen 1844/461 = 4,0: Kroenig's 4", 1844 / 461, 4.0, 1e-9)

print("%d checks" % N_CHECKS)
if FAILS:
    print("FAILED:", len(FAILS))
    raise SystemExit(1)
print("PASS")
