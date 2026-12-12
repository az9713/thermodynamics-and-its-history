"""Episode 10.7 (Avogadro's second memoir, Journal de physique 78, Feb. 1814; Berzelius's table, Annals of Philosophy, May 1814):
every number of ch10/ep107.md. Run from ROOT:
    python -X utf8 -I code/ch10/ep107_numbers.py
Standalone (inline data, Fractions only). Precision rule: a bound comes from the half-unit of EVERY printed input (a printed whole
number has a half-unit box too, 0.5); a definition or a count has half-width 0 (here: the unit 'hydrogen = 1', 'oxygen = 100', the
counts 58 + 42 = 100 are NOT counts: 58 and 42 are printed analyses and keep their box). Flags of a printed number against a
computed one: H = inside the half-unit of the printed digits, U = inside one unit but outside it, D = inside the data bound; none
of the three = a real difference. Last line: PASS."""
import itertools
import calendar
from fractions import Fraction as F
from datetime import date

N = [0]
FAILS = []
FLAGS = {}


def chk(label, got, want, tol=0):
    N[0] += 1
    if isinstance(got, (tuple, list)) or isinstance(want, (tuple, list)):
        try:
            ok = len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want))
        except (TypeError, ValueError):
            ok = list(got) == list(want)
    else:
        ok = abs(F(got) - F(want)) <= F(tol)
    if not ok:
        FAILS.append(label)
        print("FAIL", label, got, want)


def truth(label, cond):
    N[0] += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def D(s):
    return F(str(s).replace(",", "."))


def hw(s):
    s = str(s).replace(",", ".")
    return F(1, 2) * F(1, 10 ** (len(s.split(".")[1]) if "." in s else 0))


def bound(fn, ins):
    vals, halves = [], []
    for x in ins:
        if isinstance(x, tuple):
            vals.append(F(x[0])); halves.append(F(x[1]))
        else:
            vals.append(D(x)); halves.append(hw(x))
    free = [i for i, h in enumerate(halves) if h != 0]
    c = fn(*vals)
    lo = hi = c
    for s in itertools.product([-1, 1], repeat=len(free)):
        v = list(vals)
        for i, sg in zip(free, s):
            v[i] = vals[i] + sg * halves[i]
        r = fn(*v)
        lo, hi = min(lo, r), max(hi, r)
    return c, lo, hi


def prec_all(label, printed, fn, ins, expect):
    c, lo, hi = bound(fn, ins)
    p, hp = D(printed), hw(printed)
    d = c - p
    got = "H" if abs(d) <= hp else ("U" if abs(d) <= 2 * hp else "")
    if lo <= p <= hi:
        got += "D"
    N[0] += 1
    if got != expect:
        FAILS.append(label)
        print("FAIL prec_all", label, repr(got), repr(expect), float(d), float(lo), float(hi))
    return c, lo, hi


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def add_ym(d, years, months):
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add_ym(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add_ym(d1, y, months)).days


def days(a, b):
    return (date(*b) - date(*a)).days


# ---- section 0 (§0): dates, weekdays, intervals, ages -------------------------------------------------------------------
for ymd_, w in {(1813, 9, 30): "Thursday", (1813, 11, 4): "Thursday", (1814, 9, 3): "Saturday", (1814, 10, 8): "Saturday",
                (1814, 4, 30): "Saturday", (1819, 4, 12): "Monday", (1821, 2, 14): "Wednesday", (1810, 9, 28): "Friday"}.items():
    chk("weekday %s" % (ymd_,), wd(*ymd_) == w, True)
chk("Avogadro on 30 Sept. 1813", ymd(date(1776, 8, 9), date(1813, 9, 30)), (37, 1, 21))
chk("Berzelius on 30 Sept. 1813", ymd(date(1779, 8, 20), date(1813, 9, 30)), (34, 1, 10))
chk("Reflexions (30 Sept. 1813) to Wollaston's reading (4 Nov. 1813), days", days((1813, 9, 30), (1813, 11, 4)), 35)
chk("Ampere to Pictet (3 Sept. 1814) to Berzelius to Gilbert (8 Oct. 1814), days", days((1814, 9, 3), (1814, 10, 8)), 35)
chk("memoir communicated Jan. 1814 and printed Feb. 1814: gap range (days)",
    (days((1814, 1, 31), (1814, 2, 1)), days((1814, 1, 1), (1814, 2, 28))), (1, 58))
chk("Berzelius's essay: Dec. 1813 to May 1814, months from first to last number", (1814 - 1813) * 12 + 5 - 12, 5)
chk("Berzelius to Gilbert (8 Oct. 1814) to the reading at Turin (14 Feb. 1821), days", days((1814, 10, 8), (1821, 2, 14)), 2321)
chk("the essay of July 1811 to the memoir of Jan. 1814, months (range of whole months)", (1814 - 1811) * 12 + 1 - 7, 30)

# ---- section 1 (§1): the arithmetic of the memoir (63 comparisons of the ported script) ---------------------------------------
O = F("15.074"); Cl = F("33.74"); Sx = F("30.542"); C = F("11.364"); H = F(1)
air_per_H = F(1) / F("0.07321")


def chk_a(label, printed, value, tol=F(5, 1000)):
    N[0] += 1
    dev = abs(float(value) - printed) / abs(printed)
    CMP.append(label)
    if dev > float(tol):
        FLAGS.setdefault("av1814", []).append(label)


CMP = []
chk_a("S from H2S 1.1912", 2.2360, 2 * F("1.1912") - 2 * F("0.07321"))
chk_a("S from SO2 2.226", 2.244, 2 * (F("2.226") - F("1.10359")))
chk_a("S in H=1", 30.542, F("2.2360") * air_per_H)
chk_a("SO2 sulfur fraction", 0.50325, (Sx / 2) / (Sx / 2 + O))
chk_a("H2SO4 sulfur fraction", 0.40312, Sx / (Sx + 3 * O))
chk_a("H2SO4 oxygen per sulfur", 1.48065, 3 * O / Sx)
chk_a("S/O", 2.0, Sx / O, F(3, 100))
chk_a("CS2 density", 2.652, ((C + 2 * Sx) / 2) / air_per_H)
chk_a("CS2 carbon per cent", 0.157, C / (C + 2 * Sx))
chk_a("ethylene density", 0.978, (C + 2 * H) / air_per_H)
chk_a("ethylene carbon", 0.8503, C / (C + 2 * H))
chk_a("ethylene hydrogen", 0.1497, 2 * H / (C + 2 * H))
chk_a("phosgene density", 3.438, ((C + O) / 2 + Cl) / air_per_H)
chk_a("P = 4/3 O", 20, F(4, 3) * O, F(1, 100))
chk_a("P in air units", 1.47, F(4, 3) * O / air_per_H)
chk_a("PH3-type", 0.87, (F(20) + 4) / 2 / air_per_H, F(2, 100))
chk_a("PH2", 0.805, (F(20) + 2) / 2 / air_per_H, F(2, 100))
chk_a("fluorium", 10, 2 * F("20.08") - 2 * O, F(1, 100))
chk_a("fluoric acid vs oxygen", 1.33, F(20) / O)
chk_a("fluorium radical in O units 10/15.074", 0.66, F(10) / O)
chk_a("boron", 60, 2 * O / F("0.5"), F(1, 100))
chk_a("fluoboric", 33, F("2.435") * air_per_H, F(1, 100))
chk_a("boracic acid gas", 46, 2 * F(33) - 20, F(1, 1000))
chk_a("boron 2*46 - 2*O", 62, 2 * F(46) - 2 * O)
chk_a("mercury from calomel", 370, 2 * Cl * 100 / F("18.24"))
chk_a("mercury in air units", 27, F(370) / air_per_H, F(1, 100))
chk_a("iron", 106.5, 2 * O / F("0.283"))
chk_a("manganese", 107.6, O / F("0.14"), F(1, 1000))
chk_a("silver from AgCl", 206.36, 2 * Cl * 100 / F("32.7"), F(5, 10000))
chk_a("silver oxide O per 100 Ag", 7.303, O * 100 / F("206.36"), F(1, 1000))
chk_a("silver sulfide S per 100 Ag", 14.8, Sx * 100 / F("206.36"))
chk_a("gold", 374, 3 * O / F("0.12077"))
chk_a("lead 1 vol", 195.0, O / F("0.077"), F(1, 100))
chk_a("lead 2 vol", 391.5, 2 * O / F("0.077"), F(1, 1000))
chk_a("lead sulfide", 13.5, 100 * 2 * Sx / (2 * Sx + F("391.5")))
chk_a("copper", 123, O / F("0.1228"))
chk_a("tin", 221.6, 4 * O / F("0.272"), F(1, 1000))
chk_a("antimony", 162, 4 * O / F("0.372"), F(2, 1000))
chk_a("antimony sulfide", 37.5, 100 * 2 * Sx / 162, F(1, 100))
chk_a("arsenic from sulfide 58/42", 89, 2 * Sx * 58 / 42)
chk_a("arsenic oxygen per 100 with As=89", 35.7, 100 * 2 * O / 89)
chk_a("arsenic oxygen per 100 with As=84.4", 35.7, 100 * 2 * O / (2 * Sx * 58 / 42))
chk_a("arsenic Berzelius 34.3", 88, 2 * O / F("0.343"))
chk_a("potassium", 74, O * 83 / 17, F(1, 100))
chk_a("sulfate rule", 75.764, Sx + 3 * O, F(5, 10000))
chk_a("sulfate rule O fraction", 0.199, O / (Sx + 3 * O), F(2, 1000))
chk_a("potash O per 100", 17.1, 100 * F("46.214") * F("0.2") / F("53.786"))
chk_a("muriate factor", 1.288, Cl / (Cl - F("7.54")), F(1, 1000))
chk_a("muriate of potash", 47.10, F("36.566") * F("1.288"), F(1, 1000))
chk_a("potassium from muriate", 75.78, 2 * Cl * F("52.90") / F("47.10"), F(1, 1000))
chk_a("sodium", 90, 2 * O * 75 / 25)
chk_a("sodium from NaCl", 90, 4 * Cl * 40 / 60)
chk_a("calcium from CaCl2", 79.4, 4 * Cl * F("37.04") / F("62.96"), F(2, 1000))
chk_a("calcium from lime", 77.3, 2 * O * 100 / 39, F(2, 1000))
chk_a("magnesium", 47, 2 * O / (F(39) / 61), F(1, 100))
chk_a("barium from BaCl2", 264.6, 4 * Cl * F("66.22") / F("33.78"), F(1, 1000))
chk_a("barium from baryta", 257.6, 2 * O / F("0.117"), F(2, 1000))
chk_a("strontium", 201, 2 * O * F("86.98") / F("13.02"))
chk_a("aluminium", 34.28, 2 * O / (F("46.8") / (100 - F("46.8"))), F(2, 1000))
chk_a("silicon fluosilicic", 48.82, F("3.574") * air_per_H, F(1, 1000))
chk_a("silica gas", 28.74, F("48.82") - F("20.08"), F(1, 1000))
chk_a("silicon 2*28.74 - 2*O", 27.33, 2 * F("28.74") - 2 * O, F(2, 1000))
chk_a("silica silicon per cent", 0.475, F("27.33") / (F("27.33") + 2 * O))
chk("63 comparisons of the ported script", len(CMP), 63)
chk("3 differ by more than the tolerance set for each", FLAGS["av1814"],
    ["fluorium radical in O units 10/15.074", "arsenic from sulfide 58/42", "arsenic oxygen per 100 with As=89"])
chk("nitrous acid gas: half of 4,21267", float(F("4.21267") / 2), 2.106335, 0.000001)
prec_all("nitrous acid gas density, half of 4,21267 (printed 2,10633)", "2.10633", lambda a: a / 2, ["4.21267"], "H")

# the method by one example: sulphur from hydrogen sulphide (volume of the compound double that of the sulphur gas)
prec_all("sulphur in air = 1: 2 x 1,1912 - 2 x 0,07321 (printed 2,2360)", "2.2360", lambda g, h: 2 * g - 2 * h, ["1.1912", "0.07321"], "HD")
prec_all("sulphur on hydrogen = 1: 2,2360 / 0,07321 (printed 30,542)", "30.542", lambda s, h: s / h, ["2.2360", "0.07321"], "HD")
prec_all("sulphur from SO2: 2 x (2,226 - 1,10359) (printed 2,244)", "2.244", lambda s, o: 2 * (s - o), ["2.226", "1.10359"], "UD")

# ---- section 2 (§2): arsenic and the fluorium radical, by the half-unit method -------------------------------------------------
c, lo, hi = prec_all("arsenic 2 x 30,542 x 58 / 42 (printed 'environ 89')", "89", lambda s, a, b: 2 * s * a / b, ["30.542", "58", "42"], "")
chk("arsenic computed", float(c), 84.354, 0.001)
chk("arsenic data bound (lower, upper)", (float(lo), float(hi)), (82.64, 86.11), 0.01)
truth("84,354 lies inside its own data bound and 89 outside it", lo <= c <= hi and not (lo <= 89 <= hi))
chk("89 above 84,354 (per cent)", float((F(89) / c - 1) * 100), 5.5, 0.05)
prec_all("arsenic from Berzelius's 34,3 (printed 88)", "88", lambda o, b: 2 * o / b, ["15.074", "0.343"], "HD")
prec_all("oxygen per 100 arsenic with 84,354 (printed 35,7)", "35.7", lambda o, s, a, b: 100 * 2 * o / (2 * s * a / b), ["15.074", "30.542", "58", "42"], "HD")
c, lo, hi = prec_all("oxygen per 100 arsenic with 89 (printed 35,7)", "35.7", lambda o, a: 100 * 2 * o / a, ["15.074", "89"], "")
chk("with 89 the oxygen is", float(c), 33.874, 0.001)
prec_all("fluorium radical, 2 x 20,08 - 2 x 15,074 (printed 'environ 10')", "10", lambda a, o: 2 * a - 2 * o, ["20.08", "15.074"], "H")
prec_all("fluorium radical in oxygen units 10 / 15,074 (printed 0,66)", "0.66", lambda f_, o: f_ / o, ["10", "15.074"], "HD")

# ---- section 3 (§3): the bodies, and the numbers of Davy that Avogadro lists (p. 155) ------------------------------------------
chk("bodies of the memoir by section: 4 + 5 + 10 + 8", 4 + 5 + 10 + 8, 27)
chk("bodies besides hydrogen, oxygen, azote, chlorine", 27 - 4, 23)
sec2 = ["carbon", "sulphur", "phosphorus", "fluorium", "boron"]
sec3 = ["mercury", "iron", "manganese", "silver", "gold", "lead", "copper", "tin", "antimony", "arsenic"]
sec4 = ["potassium", "sodium", "calcium", "magnesium", "barium", "strontium", "aluminium", "silicium"]
chk("section II 5, section III 10, section IV 8", (len(sec2), len(sec3), len(sec4)), (5, 10, 8))
chk("a count that stops at magnesium", len(sec2 + sec3 + sec4[:4]), 19)
chk("the four bodies after magnesium", len(sec4[4:]), 4)
new14 = ["fluorium", "boron", "manganese", "gold", "tin", "antimony", "arsenic", "sodium", "calcium", "magnesium", "barium", "strontium", "aluminium", "silicium"]
chk("bodies that the memoir presents as new", len(new14), 14)
for name, dv, av in (("oxygen", "15", "15.074"), ("carbon", "11.4", "11.364"), ("potassium", "75", "74"), ("lead", "398", "391.5"),
                     ("iron", "103", "106.5"), ("manganese", "113", "107.6")):
    c, lo, hi = bound(lambda d_, a_: (d_ / a_ - 1) * 100, [dv, av])
    want_inside = name in ("oxygen", "carbon", "potassium")
    truth("Davy over Avogadro, %s: zero %s its data bound" % (name, "inside" if want_inside else "outside"), (lo <= 0 <= hi) == want_inside)
    chk("Davy over Avogadro, %s, per cent" % name, float(c), {"oxygen": -0.49, "carbon": 0.32, "potassium": 1.35, "lead": 1.66, "iron": -3.29, "manganese": 5.02}[name], 0.006)
chk("Avogadro's 15,074 over Davy's 15 (per cent)", float((D("15.074") / 15 - 1) * 100), 0.49, 0.005)
c, lo, hi = bound(lambda a_, d_: (a_ / d_ - 1) * 100, ["15.074", "15"])
chk("Avogadro over Davy, oxygen: bound (lower, upper)", (round(float(lo), 2), round(float(hi), 2)), (-2.75, 3.96), 0.005)

# ---- section 4 (§4): Berzelius's table (oxygen = 100) against Avogadro (hydrogen = 1) ---------------------------------------------
k = F(100) / D("15.074")
chk("rescaling factor 100 / 15,074", float(k), 6.6339, 0.0001)
B = {"H": "6.636", "C": "75.1", "S": "201.00", "Hg": "2531.6", "Fe": "693.64", "P": "167.512"}
A = {"H": (1, 0), "C": "11.364", "S": "30.542", "Hg": "370", "Fe": "106.5", "P": "20"}
want = {"H": (1.00031, 1.00020, 1.00042), "C": (0.99618, 0.99544, 0.99692), "S": (0.99204, 0.99196, 0.99211),
        "Hg": (1.03139, 1.02994, 1.03284), "Fe": (0.98178, 0.98128, 0.98228), "P": (1.26254, 1.2317, 1.29496)}
for b in B:
    c, lo, hi = bound(lambda bz, av, o: bz / (av * 100 / o), [B[b], A[b], "15.074"])
    chk("Berzelius over Avogadro, %s (centre, lower, upper)" % b, (float(c), float(lo), float(hi)), want[b], 0.00006)
    truth("1 lies outside the data bound for %s" % b, not (lo <= 1 <= hi))
r = {b: D(B[b]) / (D(A[b]) * k if not isinstance(A[b], tuple) else k) for b in B}
chk("five of the six within 3.15 per cent", sum(1 for b in r if abs(float(r[b]) - 1) <= 0.0315), 5)
chk("the sixth is phosphorus", [b for b in r if abs(float(r[b]) - 1) > 0.0315], ["P"])
chk("phosphorus over by (per cent)", float((r["P"] - 1) * 100), 26.25, 0.01)
chk("hydrogen over by (per cent)", float((r["H"] - 1) * 100), 0.031, 0.001)
chk("mercury over by (per cent)", float((r["Hg"] - 1) * 100), 3.139, 0.001)
# the two bodies that are not the gases of Avogadro
chk("nitric radicle 79,54 against azote 13,238 on the oxygen = 100 scale", float(D("79.54") / (D("13.238") * k)), 0.9057, 0.0001)
chk("muriatic radicle 139,56 against chlorine 33,74", float(D("139.56") / (D("33.74") * k)), 0.6235, 0.0001)
chk("water: 2 H + O on oxygen = 100", float(2 * D("6.636") + 100), 113.272, 0.0005)
chk("Berzelius's oxygen on hydrogen = 1", float(100 / D("6.636")), 15.0693, 0.0001)
c, lo, hi = bound(lambda h_: 100 / h_, ["6.636"])
chk("that, bound (lower, upper)", (round(float(lo), 3), round(float(hi), 3)), (15.0681, 15.0705), 0.0005)
truth("15,074 lies outside the bound of 100 / 6,636", not (lo <= D("15.074") <= hi))
chk("15,074 above 15,0693 (per cent)", float((D("15.074") / (100 / D("6.636")) - 1) * 100), 0.0313, 0.001)
ROWS = ['Oxygen', 'Sulphur', 'Phosphorus', 'Muriatic radicle', 'Fluoric radicle', 'Boron', 'Carbon', 'Nitric radicle', 'Hydrogen', 'Arsenic', 'Molybdenum', 'Chromium', 'Tungsten', 'Antimony', 'Tellurium', 'Columbium', 'Titanium', 'Zirconium', 'Silicium', 'Osmium', 'Iridium', 'Rhodium', 'Platinum', 'Gold', 'Palladium', 'Silver', 'Mercury', 'Copper', 'Nickel', 'Cobalt', 'Bismuth', 'Lead', 'Tin', 'Iron', 'Zinc', 'Manganese', 'Uranium', 'Cerium', 'Yttrium', 'Glucinum', 'Aluminum', 'Magnesium', 'Strontium', 'Barytium', 'Calcium', 'Sodium', 'Potassium']
EMPTY = ['Columbium', 'Zirconium', 'Osmium', 'Iridium', 'Uranium', 'Glucinum']
chk("rows of Berzelius's table (pp. 362 to 363)", len(ROWS), 47)
chk("rows with no number in the first column", len(EMPTY), 6)
chk("rows with a number in the first column", len([r_ for r_ in ROWS if r_ not in EMPTY]), 41)
chk("Wollaston's hydrogen: 10 x 11,714 / 88,286", float(10 * D("11.714") / D("88.286")), 1.3268, 0.0001)

if FAILS:
    print("FAILED:", FAILS)
    raise SystemExit(1)
print("ep107: %d checks" % N[0])
print("PASS")
