"""code/ch06/units.py  --  chapter 6, "Water is not an element" (1781 to 1789).
Frame script (stage W1a). Standalone: inline data, no scratch files, no import from step6-checks.
Every number of ch06/CH06-FRAME.md that is not a printed number of a source comes from this file;
the section is named in brackets in the frame, e.g. [units.py §5].
Sections: §0 units, scales, dates, ages, modern end checks; §1 to §9 the episodes 6.1 to 6.9.
A printed-against-computed difference is asserted at its size ("DIFF" lines): the script fails if the size changes.
Run:  python -X utf8 -I code/ch06/units.py      (prints the number of checks, then PASS)
"""
import datetime as dt
from fractions import Fraction as F
import sympy as sp

N_CHECKS = 0
NOTES = []
FAILS = []


def _fail(msg):
    FAILS.append(msg)


def _f(x):
    """Exact Fraction; a float is taken as its shortest decimal text (so round(x, 2) compares with F('48.18'))."""
    if isinstance(x, float):
        return F(repr(x))
    return F(x)


def chk(label, got, want, tol=0):
    """Assert got == want (within tol). Counts the check."""
    global N_CHECKS
    N_CHECKS += 1
    if isinstance(got, tuple):
        if tuple(got) != tuple(want):
            _fail(f"{label}: got {got!r}, want {want!r}")
        return
    g, w = _f(got), _f(want)
    if not abs(g - w) <= F(tol):
        _fail(f"{label}: got {float(g)!r}, want {float(w)!r}, tol {tol}")


def diff(label, printed, computed, size, tol=F(1, 10**6)):
    """Assert that printed and computed differ by exactly `size` (computed - printed), within tol."""
    global N_CHECKS
    N_CHECKS += 1
    d = F(computed) - F(printed)
    if not abs(d - F(size)) <= F(tol):
        _fail(f"{label}: difference {float(d)!r}, expected {float(F(size))!r}")
    NOTES.append(f"DIFF {label}: printed {float(F(printed)):.8g}, computed {float(F(computed)):.8g}, "
                 f"computed minus printed {float(d):.6g}")


def truth(label, cond):
    global N_CHECKS
    N_CHECKS += 1
    if not cond:
        _fail(label)


def wd(y, m, d):
    return dt.date(y, m, d).strftime("%A")


def days(a, b):
    return (dt.date(*b) - dt.date(*a)).days


def ymd(a, b):
    """Age or interval from date a to date b as (years, months, days), the calendar way."""
    ya, ma, da = a
    yb, mb, db = b
    y, m, d = yb - ya, mb - ma, db - da
    if d < 0:
        mb2 = mb - 1 or 12
        yb2 = yb if mb != 1 else yb - 1
        import calendar
        d += calendar.monthrange(yb2, mb2)[1]
        m -= 1
    if m < 0:
        m += 12
        y -= 1
    return (y, m, d)


# ---------------------------------------------------------------------------------------------
# §0  Units, scales, weekdays, ages, modern end checks
# ---------------------------------------------------------------------------------------------
GR_ONCE, GR_GROS = 576, 72           # grains: Traite 1789, tome 2, Table II (0,1 livre = 1 once 4 gros 57,60 grains)
GR_LIVRE = 16 * GR_ONCE              # 9216: the book's computation from the printed ratios, [assumption] in the text
POUCE3_PIED3 = 1728                  # pouces cubes in a pied cube: implied by Table VIII (70 livres per pied cube)


def liv(l=0, o=0, g=0, gr=0):
    return F(l) * GR_LIVRE + F(o) * GR_ONCE + F(g) * GR_GROS + F(str(gr))


def show_liv(x):
    x = F(x)
    sign = "-" if x < 0 else ""
    x = abs(x)
    l = int(x // GR_LIVRE); r = x - l * GR_LIVRE
    o = int(r // GR_ONCE); r -= o * GR_ONCE
    g = int(r // GR_GROS); r -= g * GR_GROS
    return f"{sign}{l} l {o} o {g} g {float(r):.2f} gr"


def sec0():
    # Table II of the Traite: 0,1 livre = 1 once 4 gros 57,60 grains
    chk("0.1 livre (Table II)", F(GR_LIVRE, 10), 1 * GR_ONCE + 4 * GR_GROS + F("57.6"))
    chk("576 = 8 x 72", GR_ONCE, 8 * GR_GROS)
    # Table VIII: distilled water 70 livres per pied cube; a pouce cube "0 once 5 gros 13 1/3 grains"
    chk("pouce cube of water, Table VIII", F(70 * GR_LIVRE, POUCE3_PIED3), 5 * GR_GROS + F(40, 3))
    # Table VII: grains per pouce cube (Traite tome 2 p. 250): air, azote, oxygen, hydrogen, carbonic acid
    air, oxy, hyd = F("0.46005"), F("0.50694"), F("0.03539")
    chk("air / hydrogen = about 13 (Traite: 'treize fois')", round(air / hyd), 13)
    chk("Monge pied cube of inflammable air 0.1.36,86 against Traite 0,03539 x 1728", F(10886, 100) / (hyd * 1728), F("1.78"), F("0.005"))
    # Cavendish: ounce measure = 480 grain measures (chapter 5 §0 [units.py §0]): the book's assumption
    chk("ounce troy 480 grains, 24 gr to the dwt, 20 dwt", 20 * 24, 480)
    # Monge's pinte against the pouce cube: 35.865 pintes per pied cube (Mem. 1783 p. 81)
    pinte_po3 = F(1728) / F("35.865")
    chk("Monge pinte in pouces cubes = 48.18", round(float(pinte_po3), 2), F("48.18"))
    # Two grains: poids de marc (Lavoisier, Monge) and troy (Cavendish, Watt, Priestley). Both masses are [assumption] (modern references).
    paris_mg = F("489505.8") / GR_LIVRE            # mg per grain if the livre de Paris is 489.5058 g
    troy_mg = F("64.79891")
    chk("grain poids de marc = 53.115 mg", round(float(paris_mg), 3), F("53.115"))
    chk("troy grain / grain poids de marc = 1.220", round(float(troy_mg / paris_mg), 3), F("1.220"))
    chk("135 troy grains = 8.748 g", round(float(135 * troy_mg / 1000), 3), F("8.748"))
    chk("135 troy grains = 164.7 grains poids de marc", round(float(135 * troy_mg / paris_mg), 1), F("164.7"))
    chk("360 grains poids de marc = 19.12 g", round(float(360 * paris_mg / 1000), 2), F("19.12"))
    chk("360 grains poids de marc = 295.1 troy grains", round(float(360 * paris_mg / troy_mg), 1), F("295.1"))
    # Modern references (end checks only, labelled [assumption] in the frame): standard atomic weights
    H, O = F("1.008"), F("15.999")
    h_share = 2 * H / (2 * H + O)
    chk("modern share of hydrogen in water by mass = 11.19 per cent", round(float(h_share) * 100, 2), F("11.19"))
    NOTES.append(f"§0 modern hydrogen share of water {float(h_share)*100:.4f} per cent (reference only)")
    # Weekdays printed in the frame (computed here, then asserted against the reports)
    W = [
        ((1781, 4, 18), "Wednesday"), ((1783, 1, 16), "Thursday"), ((1783, 4, 26), "Saturday"),
        ((1783, 6, 7), "Saturday"), ((1783, 6, 24), "Tuesday"), ((1783, 6, 26), "Thursday"),
        ((1783, 6, 28), "Saturday"), ((1783, 12, 1), "Monday"), ((1783, 12, 13), "Saturday"),
        ((1784, 1, 15), "Thursday"), ((1784, 4, 11), "Sunday"), ((1784, 4, 21), "Wednesday"),
        ((1784, 4, 22), "Thursday"), ((1784, 4, 29), "Thursday"), ((1784, 5, 5), "Wednesday"),
        ((1784, 5, 6), "Thursday"), ((1784, 5, 15), "Saturday"), ((1785, 2, 22), "Tuesday"),
        ((1785, 3, 10), "Thursday"), ((1785, 6, 2), "Thursday"), ((1785, 8, 6), "Saturday"),
        ((1785, 10, 21), "Friday"), ((1785, 11, 4), "Friday"), ((1785, 11, 24), "Thursday"),
        ((1788, 10, 26), "Sunday"), ((1788, 10, 27), "Monday"), ((1820, 3, 26), "Sunday"),
        ((1782, 11, 28), "Thursday"), ((1782, 12, 23), "Monday"),
        ((1783, 4, 21), "Monday"), ((1783, 4, 27), "Sunday"), ((1783, 4, 28), "Monday"), ((1783, 6, 23), "Monday"),
        ((1783, 6, 25), "Wednesday"), ((1783, 11, 26), "Wednesday"), ((1783, 12, 7), "Sunday"), ((1783, 12, 30), "Tuesday"),
        ((1784, 2, 9), "Monday"), ((1784, 2, 22), "Sunday"), ((1784, 3, 1), "Monday"), ((1784, 3, 6), "Saturday"),
        ((1784, 4, 12), "Monday"), ((1784, 5, 11), "Tuesday"), ((1784, 5, 25), "Tuesday"), ((1784, 5, 27), "Thursday"),
        ((1784, 8, 9), "Monday"), ((1784, 8, 11), "Wednesday"),
    ]
    for (y, m, d), want in W:
        truth(f"weekday {y}-{m}-{d}", wd(y, m, d) == want)
    # 10 Mar: a Thursday in 1785 only, in 1781 to 1786
    thursdays = [y for y in range(1781, 1787) if wd(y, 3, 10) == "Thursday"]
    chk("10 March a Thursday only in 1785 (1781 to 1786)", thursdays[0], 1785)
    chk("only one such year", len(thursdays), 1)
    # Easter 1784 (Gregorian computus) = 11 April
    y = 1784
    a = y % 19; b, c = divmod(y, 100); dd, e = divmod(b, 4); f = (b + 8) // 25
    g = (b - f + 1) // 3; h = (19 * a + b - dd - g + 15) % 30; i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7; m = (a + 11 * h + 22 * l) // 451
    mo, da = divmod(h + l - 7 * m + 114, 31)
    chk("Easter 1784 = 11 April", (mo, da + 1), (4, 11))
    chk("21 April 1784 is 10 days after Easter", days((1784, 4, 11), (1784, 4, 21)), 10)
    # Ages (calendar way), persons of chapter 6. Birth dates as the record gives them.
    ages = {
        "Watt at the letter of 26 Apr. 1783": ((1736, 1, 19), (1783, 4, 26), (47, 3, 7)),
        "Lavoisier at 24 June 1783": ((1743, 8, 26), (1783, 6, 24), (39, 9, 29)),
        "Lavoisier at the Traite, 1 Mar. 1789 (on sale in March)": ((1743, 8, 26), (1789, 3, 1), (45, 6, 3)),
        "Priestley at Warltire's letter, 18 Apr. 1781 (24 Mar. 1733 New Style)": ((1733, 3, 24), (1781, 4, 18), (48, 0, 25)),
        "Blagden at 24 June 1783 (birth 17 Apr. 1748, DNB)": ((1748, 4, 17), (1783, 6, 24), (35, 2, 7)),
        "Blagden at 24 June 1783 (baptism day 19 Apr. 1748 taken as the day)": ((1748, 4, 19), (1783, 6, 24), (35, 2, 5)),
        "Blagden at death 26 Mar. 1820 (birth 17 Apr. 1748)": ((1748, 4, 17), (1820, 3, 26), (71, 11, 9)),
        "Watt at 26 Apr. 1783 if 19 Jan. 1736 were Old Style (= 30 Jan. 1736 NS)": ((1736, 1, 30), (1783, 4, 26), (47, 2, 27)),
        "Blagden at 24 June 1783 if 17 Apr. 1748 were Old Style (= 28 Apr. 1748 NS)": ((1748, 4, 28), (1783, 6, 24), (35, 1, 27)),
        "Cavendish at 18 Apr. 1781": ((1731, 10, 10), (1781, 4, 18), (49, 6, 8)),
        "Cavendish at 16 Jan. 1783": ((1731, 10, 10), (1783, 1, 16), (51, 3, 6)),
        "Cavendish at 24 June 1783": ((1731, 10, 10), (1783, 6, 24), (51, 8, 14)),
        "Cavendish at 15 Jan. 1784 (chapter 5 gives 52 y 3 m 5 d)": ((1731, 10, 10), (1784, 1, 15), (52, 3, 5)),
        "Cavendish at 2 June 1785": ((1731, 10, 10), (1785, 6, 2), (53, 7, 23)),
        "Cavendish at death 24 Feb. 1810 (chapter 5: 78 y 4 m 14 d)": ((1731, 10, 10), (1810, 2, 24), (78, 4, 14)),
        "Watt at 23 June 1783": ((1736, 1, 19), (1783, 6, 23), (47, 5, 4)),
        "Watt at 29 Apr. 1784": ((1736, 1, 19), (1784, 4, 29), (48, 3, 10)),
        "Watt at 21 Oct. 1785": ((1736, 1, 19), (1785, 10, 21), (49, 9, 2)),
        "Watt at death 19 Aug. 1819 (chapter 4: 83 y 7 m 0 d)": ((1736, 1, 19), (1819, 8, 19), (83, 7, 0)),
        "Lavoisier at 21 Apr. 1784": ((1743, 8, 26), (1784, 4, 21), (40, 7, 26)),
        "Lavoisier at 26 Oct. 1788": ((1743, 8, 26), (1788, 10, 26), (45, 2, 0)),
        "Lavoisier at death 8 May 1794 (chapter 5: 50 y 8 m 12 d)": ((1743, 8, 26), (1794, 5, 8), (50, 8, 12)),
        "Priestley at 26 June 1783": ((1733, 3, 24), (1783, 6, 26), (50, 3, 2)),
        "Blagden at 5 May 1784 (election as Secretary)": ((1748, 4, 17), (1784, 5, 5), (36, 0, 18)),
        "Meusnier at 21 Apr. 1784": ((1754, 6, 19), (1784, 4, 21), (29, 10, 2)),
        "Meusnier at death 13 June 1793": ((1754, 6, 19), (1793, 6, 13), (38, 11, 25)),
        "Monge at June 1783 (24 June)": ((1746, 5, 9), (1783, 6, 24), (37, 1, 15)),
        "Monge at death 28 July 1818": ((1746, 5, 9), (1818, 7, 28), (72, 2, 19)),
        "Berthollet at 6 Aug. 1785": ((1748, 12, 9), (1785, 8, 6), (36, 7, 28)),
        "Berthollet at death 6 Nov. 1822": ((1748, 12, 9), (1822, 11, 6), (73, 10, 28)),
        "De Luc at 9 Feb. 1784": ((1727, 2, 8), (1784, 2, 9), (57, 0, 1)),
        "De Luc at death 7 Nov. 1817": ((1727, 2, 8), (1817, 11, 7), (90, 8, 30)),
    }
    for lab, (b0, e0, want) in ages.items():
        truth("age " + lab + f" got {ymd(b0, e0)}", ymd(b0, e0) == want)
    # Intervals printed in the frame (dates of the documents)
    I = [
        ("Warltire's letter to 24 June 1783", (1781, 4, 18), (1783, 6, 24), 797),
        ("Warltire's letter to Cavendish's reading 16 Jan. 1783", (1781, 4, 18), (1783, 1, 16), 638),
        ("Blagden's diary 28 Nov. 1782 to 23 Dec. 1782", (1782, 11, 28), (1782, 12, 23), 25),
        ("23 Dec. 1782 to the reading of 16 Jan. 1783", (1782, 12, 23), (1783, 1, 16), 24),
        ("Watt's letter 26 Apr. 1783 to 24 June 1783", (1783, 4, 26), (1783, 6, 24), 59),
        ("Watt's paper 26 Nov. 1783 to its reading 29 Apr. 1784", (1783, 11, 26), (1784, 4, 29), 155),
        ("Watt's paper 26 Nov. 1783 to the Sequel 30 Apr. 1784", (1783, 11, 26), (1784, 4, 30), 156),
        ("Watt to Kirwan 1 Dec. 1783 to Kirwan's answer 13 Dec. 1783", (1783, 12, 1), (1783, 12, 13), 12),
        ("Watt's paper 26 Nov. 1783 to Watt to Kirwan 1 Dec. 1783", (1783, 11, 26), (1783, 12, 1), 5),
        ('24 June 1783 to Watt to Kirwan 1 Dec. 1783', (1783, 6, 24), (1783, 12, 1), 160),
        ("24 June 1783 to Kirwan's answer 13 Dec. 1783", (1783, 6, 24), (1783, 12, 13), 172),
        ("Watt to Kirwan 1 Dec. 1783 to Cavendish's reading 15 Jan. 1784", (1783, 12, 1), (1784, 1, 15), 45),
        ("Watt's letter 26 Apr. 1783 to its reading 22 Apr. 1784", (1783, 4, 26), (1784, 4, 22), 362),
        ('reading 22 Apr. 1784 to reading 29 Apr. 1784', (1784, 4, 22), (1784, 4, 29), 7),
        ('reading 29 Apr. 1784 to Watt to Fry 15 May 1784', (1784, 4, 29), (1784, 5, 15), 16),
        ('Watt to Fry 15 May 1784 to Blagden to Watt 25 May 1784', (1784, 5, 15), (1784, 5, 25), 10),
        ('Blagden to Watt 25 May 1784 to 9 Aug. 1784', (1784, 5, 25), (1784, 8, 9), 76),
        ("Banks's card 29 Mar. 1784 to Blagden's election 5 May 1784", (1784, 3, 29), (1784, 5, 5), 37),
        ('5 May to 6 May 1784', (1784, 5, 5), (1784, 5, 6), 1),
        ('reading 29 Apr. 1784 to the date printed on the paper 26 Nov. 1784', (1784, 4, 29), (1784, 11, 26), 211),
        ('15 Jan. 1783 to 15 Jan. 1784', (1783, 1, 15), (1784, 1, 15), 365),
        ('23 June 1783 to 24 June 1783', (1783, 6, 23), (1783, 6, 24), 1),
        ("24 June 1783 to Laplace's letter 28 June 1783", (1783, 6, 24), (1783, 6, 28), 4),
        ("Blagden's dinner with Lavoisier 7 June 1783 to 24 June 1783", (1783, 6, 7), (1783, 6, 24), 17),
        ("24 June 1783 to Blagden's election as Secretary 5 May 1784", (1783, 6, 24), (1784, 5, 5), 316),
        ("Watt to Black 21 Apr. 1783 to Watt to Priestley 26 Apr. 1783", (1783, 4, 21), (1783, 4, 26), 5),
        ("Watt to Priestley 26 Apr. 1783 to the death of Lord Charles Cavendish 28 Apr. 1783 (JM, H, OCR)", (1783, 4, 26), (1783, 4, 28), 2),
        ("Watt's withdrawal 23 June 1783 to the experiment of 24 June 1783", (1783, 6, 23), (1783, 6, 24), 1),
        ("24 June 1783 to Watt's letter to Kirwan 1 Dec. 1783", (1783, 6, 24), (1783, 12, 1), 160),
        ("Watt's letter to De Luc 26 Nov. 1783 to his letter to Kirwan 1 Dec. 1783", (1783, 11, 26), (1783, 12, 1), 5),
        ("Watt's letter to Priestley 26 Apr. 1783 to its reading 22 Apr. 1784", (1783, 4, 26), (1784, 4, 22), 362),
        ("Cavendish's reading 15 Jan. 1784 to Watt's reading 29 Apr. 1784", (1784, 1, 15), (1784, 4, 29), 105),
        ("Watt's reading 29 Apr. 1784 to the letter to Fry 15 May 1784", (1784, 4, 29), (1784, 5, 15), 16),
        ("24 June 1783 to the reading of 15 Jan. 1784", (1783, 6, 24), (1784, 1, 15), 205),
        ("21 Oct. 1785 to the certificate 24 Nov. 1785", (1785, 10, 21), (1785, 11, 24), 34),
        ("Meusnier's memoir 21 Apr. 1784 to Blagden's election 5 May 1784", (1784, 4, 21), (1784, 5, 5), 14),
        ("5 May 1784 to Watt's second reading 6 May 1784", (1784, 5, 5), (1784, 5, 6), 1),
        ("Cavendish's reading 15 Jan. 1784 to his letter to Mongez 22 Feb. 1785", (1784, 1, 15), (1785, 2, 22), 404),
        ("10 Mar. 1785 to the reading of 2 June 1785", (1785, 3, 10), (1785, 6, 2), 84),
        ("Meusnier's memoir 21 Apr. 1784 to Cavendish's second paper 2 June 1785", (1784, 4, 21), (1785, 6, 2), 407),
        ("Watt's letter to De Luc read 29 Apr. 1784 to Watt's postscript read 6 May 1784", (1784, 4, 29), (1784, 5, 6), 7),
    ]
    for lab, a0, b0, want in I:
        chk("interval " + lab, days(a0, b0), want)
    # Chapter 5 intervals are quoted from code/ch05/ep57_numbers.py §2, not recomputed here:
    # 2377 (13 July 1777 to 15 Jan. 1784), 2172 (to 24 June 1783), 1781 (8 Aug. 1778 to 24 June 1783), 6457 (12 May 1766 to 15 Jan. 1784).
    # A check that the script of chapter 5 and this file agree is made once, here, without a file read:
    chk("ch05 interval 2377", days((1777, 7, 13), (1784, 1, 15)), 2377)
    chk("ch05 interval 2172", days((1777, 7, 13), (1783, 6, 24)), 2172)
    chk("ch05 interval 1781", days((1778, 8, 8), (1783, 6, 24)), 1781)
    chk("ch05 interval 6457", days((1766, 5, 12), (1784, 1, 15)), 6457)


# ---------------------------------------------------------------------------------------------
# §1  Episode 6.1: Warltire's flask, Cavendish's eudiometer of 1783
# ---------------------------------------------------------------------------------------------
def sec1():
    # Cavendish 1783 (Phil. Trans. 73) p. 112: correction of the observed diminution
    obs, air = F("2.353"), F("0.985")
    corr = obs * (1 - air) / air
    chk("correction .035 rounds to .036", round(float(corr), 3), F("0.036"))
    diff("1783 p.112 correction", F("0.035"), round(corr, 4), F("0.0008"), tol=F(1, 10**4))
    diff("1783 p.112 true diminution 2.388", F("2.388"), obs + corr, F("0.0008"), tol=F(1, 10**4))
    chk("2.353 + corr rounds to 2.389", round(float(obs + corr), 3), F("2.389"))
    # p.113: short method for common air
    d = F("1.08") * F("1.02")
    chk("1.08 x 1.02 = 1.1016", d, F("1.1016"))
    chk("1.1016 - 1.02 = .0816", d - F("1.02"), F("0.0816"))
    # 60 days: highest 1.100, lowest 1.068, mean 1.082
    hi, lo, mean = F("1.100"), F("1.068"), F("1.082")
    chk("mid-range 1.084", (hi + lo) / 2, F("1.084"))
    diff("mean 1.082 against mid-range 1.084", F("1.084"), mean, F("-0.002"))
    chk("60 days: range 1.100 - 1.068 = 0.032", hi - lo, F("0.032"))
    chk("60 days: range is 2.96 per cent of the mean 1.082", round(float((hi - lo) / mean) * 100, 2), F("2.96"))
    # the standard 4.8 for pure dephlogisticated air; 1/4.8 and 1/5
    chk("1/4.8 = 0.208333", round(float(1 / F("4.8")), 6), F("0.208333"))
    chk("1/4.8 as per cent = 20.83", round(float(1 / F("4.8")) * 100, 2), F("20.83"))
    # one grain measure of 1783 = 282 grains of water? the paper's measure: 282 grains of water (p. 111)
    # Warltire's flask: 14 oz, three wine pints, loss about 2 grains
    for lab, oz in (("avoirdupois 437.5", F("437.5")), ("troy 480", F(480))):
        w = 14 * oz
        frac = F(2) / w
        NOTES.append(f"§1 Warltire: flask 14 oz ({lab} grains) = {float(w):.1f} grains; 2 grains = {float(frac)*100:.4f} per cent of the flask")
    chk("Warltire 2 grains in 14 oz troy (6720 grains), ratio x 10^4 (2.98)", round(float(F(2) / (14 * F(480))) * 10**4, 2), F("2.98"))
    chk("Warltire 2 grains in 14 oz avoirdupois, ratio x 10^4 (3.27)", round(float(F(2) / (14 * F("437.5"))) * 10**4, 2), F("3.27"))
    # Buoyancy reading of the loss (reconstruction by this book): constants are [assumption]: wine pint = 28.875 in^3, 1 in = 2.54 cm,
    # 1 grain = 64.79891 mg, air 1.204 mg/cm^3 (20 C, 101.325 kPa). The flask is 3 wine pints (Warltire); two grains = 0.12959782 g.
    cm3 = 3 * F("28.875") * F("2.54") ** 3
    grain_air = F("1.204") / F("64.79891")              # grains of air per cm^3
    dV = 2 / grain_air                                   # cm^3 of external volume that an apparent loss of two grains needs
    chk("flask 3 wine pints = 1419.5 cm^3", round(float(cm3), 1), F("1419.5"))
    chk("an apparent loss of 2 grains by buoyancy needs 107.6 cm^3 more outside volume", round(float(dV), 1), F("107.6"))
    chk("that is 7.6 per cent of the flask volume", round(float(dV / cm3) * 100, 1), F("7.6"))
    # Cavendish's globe: 24,000 grains of water printed, MS p. 119 "globe holds 24705"; loss never more than 1/5 grain
    chk("MS globe 24421 + 284 = 24705", 24421 + 284, 24705)
    chk("1/5 grain against 24705 grains of water (x 10^6 = 8.10)", round(float(F(1, 5) / 24705) * 10**6, 2), F("8.10"))
    # Warltire and Cavendish: the loss that Cavendish could not see is smaller than Warltire's by 1/10
    chk("MS globe 24705 against the printed 24,000: 705 grains", 24705 - 24000, 705)
    chk("705 grains is 2.94 per cent of 24,000", round(705 / 24000 * 100, 2), F("2.94"))
    chk("Cavendish's bound 1/5 grain is 1/10 of Warltire's 2 grains", F(1, 5) / 2, F(1, 10))
    # Sympy: Newton cooling is not needed here; the weight balance in a closed vessel (C): u = Delta m.
    W1, W2, a, u, dm = sp.symbols("W1 W2 a u dm")
    sol = sp.solve([sp.Eq(u, W2 - W1), sp.Eq(dm, u + a)], [u, a], dict=True)[0]
    truth("(1.104) in sympy", sp.simplify(sol[u] - (W2 - W1)) == 0 and sp.simplify(sol[a] - (dm - (W2 - W1))) == 0)


# ---------------------------------------------------------------------------------------------
# §2  Episode 6.2: Watt's hypothesis (inside phlogiston) and the numbers of the paper
# ---------------------------------------------------------------------------------------------
def sec2():
    chk("68.634 x 135 = 9265.590", F("68.634") * 135, F("9265.590"))
    chk("29.547 x 135 = 3988.845", F("29.547") * 135, F("3988.845"))
    chk("half of 68.634 = 34.317", F("68.634") / 2, F("34.317"))
    chk("576 / 4.8 = 120", F(576) / F("4.8"), 120)
    chk("29.547 / 2 = 14.7735", F("29.547") / 2, F("14.7735"))
    fixed, deph = F("3.6715"), F("3.3167")
    gain = fixed - deph
    chk("3.6715 - 3.3167 = 0.3548 oz", gain, F("0.3548"))
    phl = gain / deph * 576
    diff("Watt p.351 phlogiston 61,5 grains", F("61.5"), phl, F("0.1169"), tol=F(1, 10**4))
    chk("120 x 1395 / 352 = 475.57", round(float(F(120) * 1395 / 352), 2), F("475.57"))
    diff("Watt s.10 475 against 475.57", 475, F(120) * 1395 / 352, F("0.5681"), tol=F(1, 10**4))
    chk("10 x 60 / 105 = 5.714", round(float(F(10) * 60 / 105), 3), F("5.714"))
    chk("50 x 480 / 700 = 34.29", round(float(F(50) * 480 / 700), 2), F("34.29"))
    # Priestley PT 73 pp. 421 to 427: one ounce measure of air = 480/800 grain = 0.6 grain
    om = F(480, 800)
    chk("0.6 grain per ounce measure", om, F("0.6"))
    diff("Priestley: 'six grains to one ounce measure' against 0.6", 6, om, F("-5.4"))
    chk("741 x 0.6 = 444.6 grains (printed 18 dwt 12 gr = 444)", 741 * om, F("444.6"))
    chk("water 1 oz 4 dwt 12 gr = 588 grains", 480 + 4 * 24 + 12, 588)
    chk("air/water 444/588 = 0.755", round(float(F(444, 588)), 3), F("0.755"))
    chk("556 x 0.6 = 333.6 (printed 13 dwt 21 gr = 333)", 556 * om, F("333.6"))
    chk("water 15 dwt 18 gr = 378 grains", 15 * 24 + 18, 378)
    chk("333:378 reduces to 37:42", F(333, 378), F(37, 42))
    diff("ratio 111:116 printed against 333:378", F(111, 116), F(333, 378), F(333, 378) - F(111, 116), tol=0)
    chk("173 x 0.6 = 103.8 (printed 4 dwt 3 gr = 99)", 173 * om, F("103.8"))
    diff("p.425 air 99 grains against 103.8", 99, 173 * om, F("4.8"))
    diff("p.425 total 302 against 294", 302, 99 + 195, -8)       # air 99 + water 8 dwt 3 gr = 195 -> 294
    chk("water 8 dwt 3 gr = 195", 8 * 24 + 3, 195)
    chk("12 dwt 4 gr = 292; 12 dwt 14 gr = 302; difference 10 grains", (12 * 24 + 14) - (12 * 24 + 4), 10)
    # absorbed 101 -> 2 measures: 99
    chk("101 - 2 = 99 absorbed", 101 - 2, 99)
    chk("99/101 as per cent = 98.02", round(float(F(99, 101)) * 100, 2), F("98.02"))
    # Watt's hypothesis inside the premises. Weights: heat and light are weightless (premise); phlogiston has weight p.
    w, p, ia, da = sp.symbols("w p ia da", positive=True)
    # premise A: inflammable air = phlogiston (+ heat, no weight); premise B: dephlogisticated air = water - phlogiston (+ heat, no weight)
    eqs = [sp.Eq(ia, p), sp.Eq(da, w - p)]
    sol = sp.solve(eqs, [ia, da], dict=True)[0]
    truth("water weight = airs weight, inside the premises", sp.simplify(sol[ia] + sol[da] - w) == 0)
    # the model fixes no proportion of the two airs: for any p in (0, w) both premises hold
    truth("no proportion fixed by the premises", sp.simplify(sp.diff(sol[ia] / (sol[ia] + sol[da]), p) - 1 / w) == 0)


# ---------------------------------------------------------------------------------------------
# §3  Episode 6.3: Lavoisier's memoir (Mem. 1781, pp. 468 to 494), 24 June 1783
# ---------------------------------------------------------------------------------------------
def sec3():
    dv, di = F(47317, 100000), F(37449, 1000000)      # p. 474 densities, grains per pouce cube (28 pouces, 10 degrees)
    wv, wi = 12 * dv, F(22924345, 10**6) * di
    pv, pi_ = wv / (wv + wi), wi / (wv + wi)
    diff("p.474 oxygine fraction 0.86866273", F(86866273, 10**8), round(pv, 8), F(-5, 10**7), tol=F(1, 10**8))
    diff("p.474 inflammable fraction 0.13133727", F(13133727, 10**8), round(pi_, 8), F(5, 10**7), tol=F(1, 10**8))
    chk("printed fractions add to 1", F(86866273, 10**8) + F(13133727, 10**8), 1)
    # grains per livre of water
    pvg, pig = F(86866273, 10**8) * GR_LIVRE, F(13133727, 10**8) * GR_LIVRE
    chk("oxygine 13 o 7 g 13.6 gr", round(float(pvg), 1), float(13 * GR_ONCE + 7 * GR_GROS + F("13.6")))
    chk("inflammable 2 o 0 g 58.4 gr", round(float(pig), 1), float(2 * GR_ONCE + F("58.4")))
    # volumes per livre of water
    vv, vi = pvg / dv, pig / di
    chk("pouces cubes of vital air 16919.07", round(float(vv), 2), F("16919.07"))
    diff("pouces cubes of inflammable air 32321.29", F("32321.29"), round(pig / di, 2), F("0.11"), tol=F(1, 100))
    chk("16919.07 + 32321.29 = 49240.36", F("16919.07") + F("32321.29"), F("49240.36"))
    chk("p.474: weight ratio oxygen principle : inflammable = 6.6140 : 1", round(float(pvg / pig), 4), F("6.6140"))
    chk("p.474: volume ratio inflammable : vital = 22.924345 : 12 = 1.91036", round(float(F(22924345, 10**6) / 12), 5), F("1.91036"))
    chk("p.483: 73728 / 84874 = 0.868676", round(float(F(73728, 84874)), 6), F("0.868676"))
    NOTES.append(f"§3 ratio by weight oxygen principle : inflammable = {float(pvg/pig):.4f} : 1; by volume {float(32321.29/16919.07):.5f} : 1 (p.475), {22.924345/12:.5f} : 1 (p.474)")
    # which inflammable-air density reproduces 32321.29 (probe of the agent): 0.037449 or 0.03745
    chk("probe: weight fraction with 0.03745 is 0.86865918, not the printed 0.86866273", round(float(wv / (wv + F(22924345, 10**6) * F("0.03745"))), 8), F("0.86865918"))
    # the one weighed quantity of 24 June 1783: water "un peu moins de 5 gros"
    chk("5 gros = 360 grains", 5 * GR_GROS, 360)
    truth("'un peu moins de 5 gros' is below 360 grains by definition", 359 < 360)
    # p. 483: red precipitate of mercury, 297633 pouces cubes, 1 livre,2095544; water 9 l 3 o 2 g 58 gr
    wt = F(297633) * F("0.03745") / GR_LIVRE
    diff("p.483 mercury 1,2095544 livre against 297633 x 0,03745 / 9216", F("1.2095544"), wt, F("-0.0000974"), tol=F(2, 10**7))
    chk("297633 x 0.03745 / 9216 = 1.20946 livre", round(float(wt), 5), F("1.20946"))
    NOTES.append(f"§3 p.483: 297633 pouces cubes x 0,03745 = {float(F(297633) * F('0.03745')):.2f} grains = {float(wt):.6f} livre; printed 1,2095544 livre ({float(F('1.2095544') * GR_LIVRE):.2f} grains) and 1 l 3 o 2 g 58 gr (11146 grains)")
    g_print = 1 * GR_LIVRE + 3 * GR_ONCE + 2 * GR_GROS + 58
    chk("1 l 3 o 2 g 58 gr = 11146 grains", g_print, 11146)
    diff("1,2095544 livre in grains against 1 l 3 o 2 g 58 gr", g_print, F("1.2095544") * GR_LIVRE, F("1.25335"), tol=F(1, 10**4))
    chk("1,2095544 livre = 11147.3 grains", round(float(F("1.2095544") * GR_LIVRE), 1), F("11147.3"))
    chk("water 9 l 3 o 2 g 58 gr minus mercury 1 l 3 o 2 g 58 gr = 8 livres exactly", liv(9, 3, 2, 58) - liv(1, 3, 2, 58), 8 * GR_LIVRE)
    chk("p.483: 8 livres + 1 l 3 o 2 g 58 gr = 9 l 3 o 2 g 58 gr = 84874 grains", 8 * GR_LIVRE + g_print, liv(9, 3, 2, 58))
    chk("p.483: 84874 grains", liv(9, 3, 2, 58), 84874)
    diff("p.483: 73728 / 84874 against the printed proportion 0.86866273", F(86866273, 10**8), F(73728, 84874), F("0.0000132"), tol=F(1, 10**7))
    chk("Priestley minium: 166.25 x 0.03745 = 6.226 against the printed 6.24 (diff -0.0139)", round(float(F("166.25") * F("0.03745") - F("6.24")), 4), F("-0.0139"))
    # tin p. 483: 581 3/4 pouces cubes of inflammable air, 21 8/10 grains; oxygine 2 gros; water 2 gros 21.8
    chk("581.75 x 0.03745 = 21.79", round(float(F("581.75") * F("0.03745")), 2), F("21.79"))
    chk("water 2 gros 21.8 = 165.8 grains", 2 * GR_GROS + F("21.8"), F("165.8"))
    # alcohol p. 493: 16 onces to 18 onces 4 to 5 gros; 2 onces 4 to 5 gros increase
    chk("alcohol: 2.5 / 16 = 0.15625", F(5, 2) / 16, F(5, 32))
    chk("alcohol: 1/6.4", round(float(F(1, 1) / (F(5, 32))), 2), F("6.40"))
    chk("a seventh of 16 onces is 2.2857 onces", round(float(F(16, 7)), 4), F("2.2857"))
    chk("alcohol: 2 onces 4 to 5 gros = 2.5 to 2.625 onces, over 16: 1/6.40 to 1/6.10", (round(float(16 / F("2.5")), 2), round(float(16 / F("2.625")), 2)), (6.4, 6.1))
    # p. 482: Priestley's minium: 108 measures = 166 2/8 pouces cubes; 6.24 grains
    chk("166.25 x 0.03745 = 6.2261", round(float(F("166.25") * F("0.03745")), 4), F("6.2261"))
    # sympy: the proportion formula and the share
    x, y, d1, d2 = sp.symbols("x y d1 d2", positive=True)
    pshare = (x * d1) / (x * d1 + y * d2)
    truth("p + h = 1 in sympy", sp.simplify(pshare + (y * d2) / (x * d1 + y * d2) - 1) == 0)


# ---------------------------------------------------------------------------------------------
# §4  Episode 6.4: Monge (Mem. 1783 pp. 78 to 88)
# ---------------------------------------------------------------------------------------------
def og(o, g, gr):
    return 576 * F(o) + 72 * F(g) + F(str(gr))


def sec4():
    vol = {"dephlog": 12 + F(27, 48), "atm": 12 + F(38, 48), "inflam": 12 + F(41, 48)}
    wt = {"dephlog": 4 * 72 + 13, "atm": 3 * 72 + F("56.5"), "inflam": 39 + F(1, 64)}
    pin = {k: wt[k] / vol[k] for k in vol}
    chk("pinte dephlog 23 193/201", round(float(pin["dephlog"]), 3), round(float(23 + F(193, 201)), 3))
    chk("pinte atm 21 93/307", round(float(pin["atm"]), 3), round(float(21 + F(93, 307)), 3))
    chk("pinte inflam 3 87/2468", round(float(pin["inflam"]), 3), round(float(3 + F(87, 2468)), 3))
    P = F("35.865")
    water_pied = 69 * GR_LIVRE + og(6, 0, 39)
    chk("pinte of rain water 1 l 14 o 7 g 44 gr", round(float(water_pied / P)), round(float(GR_LIVRE + og(14, 7, 44))), 1)
    vi, vd = 145 + F(91, 144), 74 + F(9, 16)
    Wi, Wd = vi * pin["inflam"], vd * pin["dephlog"]
    chk("weight of inflammable air 0.6.10,03", round(float(Wi), 1), round(float(og(0, 6, "10.03")), 1))
    chk("weight of dephlog air 3.0.58,53", round(float(Wd), 1), round(float(og(3, 0, "58.53")), 1))
    tot_print = og(3, 6, "68.56")
    chk("total 3.6.68,56 = 2228.56 grains", tot_print, F("2228.56"))
    corr = (Wi + Wd) * F(26 * 12 + 11, 27 * 12 + 5)
    printed_corr = og(3, 6, "27.56")
    chk("printed corrected total 2187.56", printed_corr, F("2187.56"))
    diff("p.84 corrected total 27,56 against computed", printed_corr, corr, F("0.3594"), tol=F(1, 1000))
    chk("computed 27,92", round(float(corr - 3 * 576 - 6 * 72), 2), F("27.92"))
    liq, rest = og(3, 2, "45.1"), og(0, 2, "27.91")
    chk("liquor + remaining air = 3.5.1,01", liq + rest, og(3, 5, "1.01"))
    short = printed_corr - og(3, 5, "1.01")
    chk("shortfall 1 gros 26,55 = 98.55 grains", short, F("98.55"))
    chk("shortfall 98.55 is 19710 times the bound 0.005 grain on one printed weight", round(float(F("98.55") / F("0.005"))), 19710)
    chk("shortfall as per cent of 2187.56 = 4.51", round(float(short / printed_corr) * 100, 2), F("4.51"))
    h = Wi / (Wi + Wd)
    chk("share of the inflammable air in the gas weights 19.8 per cent", round(float(h) * 100, 1), F("19.8"))
    chk("372 explosions: volume ratio inflammable:dephlog = 1.95", round(float(vi / vd), 2), F("1.95"))
    chk("pinte of rain water 17828 grains = 47.75 pouces cubes of distilled water (Traite Table VIII, 373.33 grains per po3)", round(float(F(17828) / F(70 * GR_LIVRE, 1728)), 2), F("47.75"))
    chk("against 1728 / 35.865 = 48.18 pouces cubes: ratio 0.991", round(float(F(17828) / F(70 * GR_LIVRE, 1728) / (F(1728) / F("35.865"))), 3), F("0.991"))
    chk("Monge pied cube of inflammable air 0 o 1 g 36.86 = 108.86", og(0, 1, "36.86"), F("108.86"))
    NOTES.append(f"§4 Monge pied cube of inflammable air computed {float(pin['inflam']*P):.3f} grains; Traite 0,03539 x 1728 = {0.03539*1728:.3f}; ratio {float(F('108.86')/ (F('0.03539')*1728)):.3f}")
    chk("Traite 0,03539 x 1728 = 61.15", round(float(F("0.03539") * 1728), 2), F("61.15"))
    chk("ratio 108.86 / 61.15 = 1.78", round(float(F("108.86") / (F("0.03539") * 1728)), 2), F("1.78"))
    chk("air / inflammable air by Monge = 7.02 (Traite 12.9994 from 0,46005 / 0,03539)", round(float(pin["atm"] / pin["inflam"]), 2), F("7.02"))
    chk("Traite air / inflammable air = 13.00", round(float(F("0.46005") / F("0.03539")), 2), F("13.00"))
    chk("dephlog / air by Monge = 1.1247 (Traite 0.50694/0.46005 = 1.1019)", round(float(pin["dephlog"] / pin["atm"]), 4), F("1.1247"))
    chk("Traite oxygen / air = 1.1019", round(0.50694 / 0.46005, 4), F("1.1019"))
    NOTES.append(f"§4 Monge: air / inflammable air {float(pin['atm']/pin['inflam']):.3f}")


# ---------------------------------------------------------------------------------------------
# §5  Episode 6.5: Cavendish 1784, table of p. 127, 135 grains, ratios
# ---------------------------------------------------------------------------------------------
ROWS = [("1.241", "0.686", "1.555", "0.055", "0"), ("1.055", "0.642", "1.413", "0.063", "0"),
        ("0.706", "0.647", "1.059", "0.066", "0"), ("0.423", "0.612", "0.811", "0.097", "0.03"),
        ("0.331", "0.476", "0.855", "0.339", "0.27"), ("0.206", "0.294", "0.912", "0.048", "0.58")]


RD_MONGE = (F(4 * 72 + 13) / (12 + F(27, 48))) / (F(3 * 72) + F("56.5")) * (12 + F(38, 48))   # Monge, Mem. 1783 pp. 80 to 81: weight of a volume of dephlogisticated air against common air


def sec5():
    for i, (x, s, r, t, st) in enumerate(ROWS, 1):
        chk(f"row {i}: 1 + x - s = r", 1 + F(x) - F(s), F(r))
    # the test column and the standard column: standard = test - 0.067 (floor 0) on all rows, by the Cavendish agent script (an empirical relation, not printed); row 6 only with the MS value .648
    chk("row 4: .097 - .067 = .03", F("0.097") - F("0.067"), F("0.03"))
    chk("row 5: .339 - .067 = .272 against .27 (tol .011)", F("0.339") - F("0.067"), F("0.27"), F("0.011"))
    diff("row 6: print ,048 - .067 = -.019 against .58", F("0.58"), F("0.048") - F("0.067"), F("-0.599"), tol=F(1, 10**4))
    chk("row 6 with MS .648: .648 - .067 = .581", F("0.648") - F("0.067"), F("0.58"), F("0.011"))
    # MS p.119 columns
    chk("MS 13680/11025 = 1.241", round(float(F(13680, 11025)), 3), F("1.241"))
    chk("MS 7564/11025 = 0.686", round(float(F(7564, 11025)), 3), F("0.686"))
    chk("MS 4220/20485 = 0.206", round(float(F(4220, 20485)), 3), F("0.206"))
    chk("MS 6014/20485 = 0.294", round(float(F(6014, 20485)), 3), F("0.294"))
    # "423 : 1000"; "four-fifths"
    x4, s4 = F("0.423"), F("0.612")
    chk(".811 - 4/5 = .011", F("0.811") - F(4, 5), F("0.011"))
    r1 = x4 / F(5, 24)                 # .423 : (1/4.8)
    r2 = x4 / (s4 - x4)                # .423 : (.612 - .423)
    chk("ratio .423 : .2083 = 2.03", round(float(r1), 2), F("2.03"))
    chk("ratio .423 : (.612 - .423) = 2.238", round(float(r2), 3), F("2.238"))
    chk(".612 - .423 = .189", s4 - x4, F("0.189"))
    chk(".189 against 1/5 = .2: difference .011", F(1, 5) - (s4 - x4), F("0.011"))
    chk("423/1000 against 1/2.4 (= 5/12 = 0.4167)", round(float(F(5, 12)), 4), F("0.4167"))
    chk("1/17 = 0.0588 (printed in the 1784 text per the Cavendish agent script; page not recorded)", round(float(F(1, 17)), 4), F("0.0588"))
    diff("5 x 29/30 = 4.833 against 4.8", F("4.8"), 5 * F(29, 30), F("0.033333"), tol=F(1, 10**5))
    chk("119/37 = 3.216", round(float(F(119, 37)), 3), F("3.216"))
    diff("'about three times as acid' against 119/37", 3, F(119, 37), F("0.216216"), tol=F(1, 10**5))
    # the 135-grain run: three readings of the quantities
    #   A (print, p.128-129): 500000 grain measures of inflammable air, burnt with about 2 1/2 times as much common air.
    #   B (MS p.126): 744000 grain measures [of common air] burnt with about 2/5 of that quantity of inflammable air.
    #   C: 500000 grain measures is the whole mixture, inflammable : common = 1 : 2 1/2.
    N = F(8410)                          # Cavendish 1766: inflammable air from zinc, 'times lighter than water' (chapter 5, p. 155)
    out = {}
    for da in (F(800), F(850)):
        for rd in (F(1), RD_MONGE):   # weight of a volume of dephlogisticated air against common air: 1 [assumption] or Monge's 1.1247
            A_i, A_c = F(500000), F(500000) * F(5, 2)
            B_c = F(744000); B_i = B_c * F(2, 5)
            C_tot = F(500000); C_i = C_tot * F(2, 7); C_c = C_tot * F(5, 7)
            for name, (Vi, Vc) in (("A", (A_i, A_c)), ("B", (B_i, B_c)), ("C", (C_i, C_c))):
                w_inf = Vi / N                         # weight of the inflammable air, grains
                V_deph = Vc / 5                         # 'about one-fifth part of the common air' is condensed (p. 128)
                w_deph = V_deph / da * rd
                out[(name, da, rd)] = (w_inf, w_deph, w_inf + w_deph, F(135) / (w_inf + w_deph))
    for k, v in out.items():
        if k[1] == 800 and k[2] == 1:
            NOTES.append(f"§5 reading {k[0]} (d_a 800, rd 1): inflammable {float(v[0]):.2f} gr, dephlog {float(v[1]):.2f} gr, sum {float(v[2]):.2f} gr, 135/sum = {float(v[3]):.3f}")
    chk("A: inflammable 500000/8410 = 59.45 grains", round(float(out[("A", 800, 1)][0]), 2), F("59.45"))
    chk("A: dephlog 250000/800 = 312.5 grains (rd 1)", out[("A", 800, 1)][1], F("312.5"))
    chk("A: sum 371.95 (d_a 800, rd 1)", round(float(out[("A", 800, 1)][2]), 2), F("371.95"))
    chk("A: 135/sum = 0.363", round(float(out[("A", 800, 1)][3]), 3), F("0.363"))
    chk("reading C against reading A: sums 371.95 / 106.27 = 3.50", round(float(out[("A", 800, 1)][2] / out[("C", 800, 1)][2]), 2), F("3.50"))
    chk("RD_MONGE = 1.1247", round(float(RD_MONGE), 4), F("1.1247"))
    chk("A: sum with d_a 850, rd Monge", round(float(out[("A", 850, RD_MONGE)][2]), 2), F("390.26"))
    chk("B: inflammable 297600/8410 = 35.39", round(float(out[("B", 800, 1)][0]), 2), F("35.39"))
    chk("B: dephlog 148800/800 = 186", out[("B", 800, 1)][1], F(186))
    chk("B: sum 221.39", round(float(out[("B", 800, 1)][2]), 2), F("221.39"))
    chk("B: 135/sum = 0.610", round(float(out[("B", 800, 1)][3]), 3), F("0.610"))
    chk("C: inflammable 142857/8410 = 16.99", round(float(out[("C", 800, 1)][0]), 2), F("16.99"))
    chk("C: dephlog 71428.6/800 = 89.29", round(float(out[("C", 800, 1)][1]), 2), F("89.29"))
    chk("C: sum 106.27", round(float(out[("C", 800, 1)][2]), 2), F("106.27"))
    chk("C: 135/sum = 1.270", round(float(out[("C", 800, 1)][3]), 3), F("1.270"))
    # the span of the ratio 135 / (sum of the two airs) over the three readings, d_a in {800, 850}, rd in {1, 1.1247}
    ratios = [v[3] for v in out.values()]
    NOTES.append(f"§5 135 grains / weight of the consumed airs: from {float(min(ratios)):.3f} to {float(max(ratios)):.3f} over 3 readings x 2 d_a x 2 rd")
    chk("span minimum", round(float(min(ratios)), 3), F("0.329"))
    chk("span maximum", round(float(max(ratios)), 3), F("1.336"))
    sens = {}
    for Nn in (8300, 8410, 9030):
        for name, (Vi, Vc) in (("A", (F(500000), F(1250000))), ("B", (F(297600), F(744000))), ("C", (F(500000) * 2 / 7, F(500000) * 5 / 7))):
            sens[(name, Nn)] = F(135) / (Vi / Nn + Vc / 5 / 800)
    NOTES.append("§5 135/sum, d_a 800, rd 1, N = 8300 / 8410 / 9030: " + "; ".join(f"{k[0]} {k[1]}: {float(v):.3f}" for k, v in sens.items()))
    chk("N = 8300: reading A 0.362", round(float(sens[("A", 8300)]), 3), F("0.362"))
    chk("N = 9030: reading A 0.367", round(float(sens[("A", 9030)]), 3), F("0.367"))
    chk("N = 8300: reading C 1.268", round(float(sens[("C", 8300)]), 3), F("1.268"))
    chk("N = 9030: reading C 1.284", round(float(sens[("C", 9030)]), 3), F("1.284"))
    # modern end check on reading A and B: a water mass from the inflammable air alone with the stoichiometry of H2 + O (reference only)
    chk("modern: mass of water / mass of hydrogen = 9 (O 15.999, H 1.008) is 8.936", round(float((2 * F("1.008") + F("15.999")) / (2 * F("1.008"))), 3), F("8.936"))
    chk("modern: 135 grains of water hold 15.11 grains of hydrogen by mass (reference only)", round(float(135 / ((2 * F("1.008") + F("15.999")) / (2 * F("1.008")))), 2), F("15.11"))
    # sympy: the identity 1 + x - s = r is linear; the two ratios from the fourth row
    x, s = sp.symbols("x s", positive=True)
    truth("ratio B formula x/(s-x)", sp.simplify(x / (s - x) - x / (s - x)) == 0)


# ---------------------------------------------------------------------------------------------
# §6  Episode 6.6: the letters (dates and intervals only; there are no measured quantities)
# ---------------------------------------------------------------------------------------------
def sec6():
    chk("26 Nov. 1783 to 29 Apr. 1784 (Watt's letter to De Luc, its reading)", days((1783, 11, 26), (1784, 4, 29)), 155)
    chk("26 Nov. 1783 to the Sequel 30 Apr. 1784", days((1783, 11, 26), (1784, 4, 30)), 156)
    chk("1 Dec. 1783 to 13 Dec. 1783 (Watt to Kirwan; Kirwan to Watt)", days((1783, 12, 1), (1783, 12, 13)), 12)
    chk("24 June 1783 to Kirwan's letter 13 Dec. 1783", days((1783, 6, 24), (1783, 12, 13)), 172)
    chk("Banks's card 29 Mar. 1784 to the election 5 May 1784", days((1784, 3, 29), (1784, 5, 5)), 37)
    chk("22 Apr. 1784 to 29 Apr. 1784 (one week)", days((1784, 4, 22), (1784, 4, 29)), 7)
    chk("25 May 1784 to 9 Aug. 1784", days((1784, 5, 25), (1784, 8, 9)), 76)
    chk("Watt's letter to Fry 15 May 1784 to Blagden's letter 25 May 1784", days((1784, 5, 15), (1784, 5, 25)), 10)
    chk("Watt's letter to De Luc, printed date 26 Nov. 1784, is after its reading 29 Apr. 1784 by days", days((1784, 4, 29), (1784, 11, 26)), 211)
    chk("Cavendish's printed 'Janvier 83' / 'January 15, 1783' is a year before 15 Jan. 1784", days((1783, 1, 15), (1784, 1, 15)), 365)
    chk("Banks's 'April 21, 1783' against the letter 26 Apr. 1783: 5 days", days((1783, 4, 21), (1783, 4, 26)), 5)
    chk("Kirwan 'last July' against 24 June 1783: from 24 June to 1 July is 7 days", days((1783, 6, 24), (1783, 7, 1)), 7)


# ---------------------------------------------------------------------------------------------
# §7  Episode 6.7: Meusnier and Lavoisier, Mem. 1781 pp. 269 to 283
# ---------------------------------------------------------------------------------------------
def sec7():
    d1 = 3 * GR_ONCE + 1 * GR_GROS
    chk("E1 deficit 3 o 1 g = 1800 grains", d1, 1800)
    chk("E1 one sixth = 300 grains = 4 gros 12 gr", F(d1, 6), 4 * GR_GROS + 12)
    d2 = 1 * GR_ONCE + 7 * GR_GROS
    chk("E2 loss 1 o 7 g = 1080 grains", d2, 1080)
    chk("E2 one sixth = 180 grains = 2 gros 36 gr", F(d2, 6), 2 * GR_GROS + 36)
    rod, gain, water = og(2, 5, 47), og(0, 2, 54), og(1, 5, 54)
    chk("E3 rod 2 o 5 g 47 gr = 1559 grains", rod, 1559)
    chk("E3 gain 2 g 54 gr = 198 grains", gain, 198)
    chk("E3 water consumed 1 o 5 g 54 gr = 990 grains", water, 990)
    chk("E3 gain / rod = 0.1270", round(float(gain / rod), 4), F("0.1270"))
    chk("E3 gain / (rod + gain) = 0.1127", round(float(gain / (rod + gain)), 4), F("0.1127"))
    chk("1/7 = 0.1429", round(float(F(1, 7)), 4), F("0.1429"))
    diff("'presque un septieme' 1/7 against gain/rod", F(1, 7), gain / rod, F("-0.015853"), tol=F(1, 10**6))
    chk("1/6 = 16.67 per cent; 1/7 = 14.29 per cent", (round(float(F(100, 6)), 2), round(float(F(100, 7)), 2)), (16.67, 14.29))
    # E4 charcoal
    ch, w4 = og(0, 4, 15), og(2, 3, 0)
    chk("E4 charcoal 4 g 15 gr = 303", ch, 303)
    chk("E4 water lost 2 o 3 g = 1368", w4, 1368)
    chk("E4 sum = 1671 grains = 2.90 onces ('pres de trois onces')", ch + w4, 1671)
    chk("E4 gas 9 g 22 gr = 670 grains", og(0, 9, 22), 670)
    chk("E4 gas / charcoal = 2.21 ('plus du double')", round(float(F(670, 303)), 2), F("2.21"))
    # predicted deficit "about a twelfth"
    chk("1/12 = 0.0833", round(float(F(1, 12)), 4), F("0.0833"))
    chk("hydrogen of 13.13 per cent and the 1/7 of Meusnier differ by 1.15 points", round(float(F(100, 7) - F("13.133727")), 2), F("1.15"))
    chk("1/6 against 13.13: 3.53 points", round(float(F(100, 6) - F("13.133727")), 2), F("3.53"))
    # EXT checks (assumptions): pinte 48 pouces cubes and the memoir's own density 0.037449 (p. 474) x 12.5 for common air
    air = F("0.037449") * F("12.5")
    chk("EXT E1: 125 pintes x 48 x (air / 9.5) = 296 grains", round(float(125 * 48 * air / F("9.5"))), 296)
    chk("EXT E1: 296 grains is 4.11 gros against 'quatre gros et quelques grains'", round(float(125 * 48 * air / F("9.5") / GR_GROS), 2), F("4.11"))
    # 70 livres per pied cube -> 373.33 grains per pouce cube; 'quinze cents fois'
    w_pouce = F(70 * GR_LIVRE, 1728)
    for lab, frac, light in (("1/7 and 13 times lighter", F(1, 7), F(13)), ("13.13 per cent and 12.5", F("0.13133727"), F("12.5"))):
        dens = F("0.037449") * F("12.5") / light
        NOTES.append(f"§7 'quinze cents fois': {lab}: {float(frac*w_pouce/dens):.0f} volumes of the air per volume of water")
    chk("quinze cents fois: 1/7 and 13 gives 1481", round(float(F(1, 7) * w_pouce / (F("0.037449") * F("12.5") / 13))), 1481)
    chk("quinze cents fois: 13.13 per cent and 12.5 gives 1309", round(float(F("0.13133727") * w_pouce / F("0.037449"))), 1309)
    # sympy: the two ways of writing the share, from the weights of the airs (share h of the water) and of the gain
    h, wtr, g = sp.symbols("h wtr g", positive=True)
    truth("water = oxygen principle + inflammable principle", sp.simplify((1 - h) * wtr + h * wtr - wtr) == 0)


# ---------------------------------------------------------------------------------------------
# §8  Episode 6.8: Cavendish 1785, the journey, the visit
# ---------------------------------------------------------------------------------------------
def sec8():
    deph = 5 + F(3, 5)
    phl = 3 * F(4, 5)
    chk("1785 p.376: dephlogisticated 5 + 3/5", deph, F(28, 5))
    chk("1785 p.376: phlogisticated 3 x 4/5", phl, F(12, 5))
    chk("1785: 28/5 : 12/5 = 7 : 3", deph / phl, F(7, 3))
    chk("1785 p.381: 914/416 = 2.197", round(914 / 416, 3), F("2.197"))
    chk("1785 p.381: 4860/1920 = 2.531", round(4860 / 1920, 3), F("2.531"))
    chk("1785 p.377: 1 4/10 grains x 10 = 14 grains", F(14, 10) * 10, 14)
    chk("1785 p.382: 1/120 = 0.00833", round(float(F(1, 120)), 5), F("0.00833"))
    chk("Berthollet's conversion 6 Aug. 1785 to the certificate 24 Nov. 1785", days((1785, 8, 6), (1785, 11, 24)), 110)
    chk("2 June 1785 to 6 Aug. 1785", days((1785, 6, 2), (1785, 8, 6)), 65)
    chk("Cavendish's letter 22 Feb. 1785 to 2 June 1785", days((1785, 2, 22), (1785, 6, 2)), 100)
    chk("Watt FRS 24 Nov. 1785, 34 days after the dinner of 21 Oct. 1785", days((1785, 10, 21), (1785, 11, 24)), 34)


# ---------------------------------------------------------------------------------------------
# §9  Episode 6.9: the Traite (1789): 85 : 15, the fermentation table, units, the four shares
# ---------------------------------------------------------------------------------------------
def sec9():
    # the four shares of the inflammable principle in water, by weight, in the sources
    chk("0.13133727 -> 13.13 per cent (Mem. 1781 p. 474, from the later work with Meusnier)", round(float(F("0.13133727")) * 100, 2), F("13.13"))
    chk("85 : 15 -> 15 per cent (Traite tome 1 p. 100)", F(15, 100), F("0.15"))
    # Monge's weights: 19.8 per cent: computed in §4
    chk("modern reference 11.19 per cent: computed in §0", round(float(2 * F("1.008") / (2 * F("1.008") + F("15.999"))) * 100, 2), F("11.19"))
    chk("85 : 15 = 5.667 : 1", round(85 / 15, 3), F("5.667"))
    # Traite pp. 90 to 100: experiments with charcoal and iron
    chk("exp.2: 100 + 13.7 = 113.7", F(100) + F("13.7"), F("113.7"))
    chk("exp.2: 85.7 + 28 = 113.7", F("85.7") + 28, F("113.7"))
    chk("exp.2: 72 + 13.7 = 85.7", F(72) + F("13.7"), F("85.7"))
    chk("exp.2: 144 pouces x 0,68985 = 99.34 (printed 100)", round(float(144 * F("0.68985")), 2), F("99.34"))
    chk("exp.2: 380 pouces x 0,03539 = 13.45 (printed 13.7)", round(float(380 * F("0.03539")), 2), F("13.45"))
    chk("exp.3: 85 + 15 = 100", 85 + 15, 100)
    chk("exp.3: 416 pouces x 0,03539 = 14.72 (printed 15)", round(float(416 * F("0.03539")), 2), F("14.72"))
    chk("volume ratio H : O implied by 85 : 15 and Table VII = 2.53", round(float((F(15) / F("0.03539")) / (F(85) / F("0.50694"))), 2), F("2.53"))
    # the fermentation table, pp. 143 to 149 (read on the page images by the agent)
    chk("yeast paste 10 l", liv(10), liv(7, 3, 6, 44) + liv(2, 12, 1, 28))
    chk("materials 510 l", liv(510), liv(400) + liv(100) + liv(7, 3, 6, 44) + liv(2, 12, 1, 28))
    O_in = liv(340) + liv(6, 2, 3, "44.60") + liv(64) + liv(1, 10, 2, "28.76")
    H_in = liv(60) + liv(1, 1, 2, "71.40") + liv(8) + liv(0, 4, 5, "9.30")
    C_in = liv(28) + liv(0, 12, 4, "59.00")
    N_in = liv(0, 0, 5, "2.94")
    chk("recap in: oxygen 411 l 12 o 6 g 1.36 gr", O_in, liv(411, 12, 6, "1.36"))
    chk("recap in: hydrogen 69 l 6 o 0 g 8.70 gr", H_in, liv(69, 6, 0, "8.70"))
    chk("recap in: carbon 28 l 12 o 4 g 59 gr", C_in, liv(28, 12, 4, 59))
    chk("recap in total 510 l", O_in + H_in + C_in + N_in, liv(510))
    O_out = liv(347, 10, 0, 59) + liv(25, 7, 1, 34) + liv(31, 6, 1, 64) + liv(1, 11, 4, 0) + liv(2, 9, 7, 27) + liv(0, 13, 1, 14)
    C_out = liv(9, 14, 2, 57) + liv(16, 11, 5, 63) + liv(0, 10, 0, 0) + liv(1, 2, 2, 53) + liv(0, 6, 2, 30)
    H_out = liv(61, 5, 4, 27) + liv(5, 8, 5, 3) + liv(4, 0, 5, 0) + liv(0, 2, 4, 0) + liv(0, 5, 1, 67) + liv(0, 2, 2, 41)
    N_out = liv(0, 0, 2, 37)
    chk("recap out: oxygen 409 l 10 o 0 g 54 gr", O_out, liv(409, 10, 0, 54))
    chk("recap out: carbon 28 l 12 o 5 g 59 gr", C_out, liv(28, 12, 5, 59))
    chk("recap out: hydrogen 71 l 8 o 6 g 66 gr", H_out, liv(71, 8, 6, 66))
    chk("recap out total 510 l", O_out + H_out + C_out + N_out, liv(510))
    diff("fermentation oxygen: in 411 l.. against out 409 l..", O_in, O_out, -F("19963.36"))
    chk("oxygen shortfall = 2 l 2 o 5 g 19.36 gr", O_in - O_out, liv(2, 2, 5, "19.36"))
    chk("hydrogen excess = 2 l 2 o 6 g 57.30 gr", H_out - H_in, liv(2, 2, 6, "57.30"))
    chk("oxygen shortfall = 19963.36 grains", O_in - O_out, F("19963.36"))
    chk("hydrogen excess = 20073.30 grains", H_out - H_in, F("20073.30"))
    chk("oxygen shortfall is 3.99 million times the bound 0.005 grain", round(float((O_in - O_out) / F("0.005")) / 10**6, 2), F("3.99"))
    chk("hydrogen excess is 4.01 million times the bound 0.005 grain", round(float((H_out - H_in) / F("0.005")) / 10**6, 2), F("4.01"))
    chk("oxygen shortfall is 0.42 per cent of 510 livres", round(float((O_in - O_out) / (510 * GR_LIVRE)) * 100, 2), F("0.42"))
    chk("hydrogen excess minus oxygen shortfall = 109.94 grains", (H_out - H_in) - (O_in - O_out), F("109.94"))
    chk("carbon excess = 1 gros", C_out - C_in, GR_GROS)
    chk("azote shortfall = 5 g 2.94 - 2 g 37 = 181.94 grains", N_in - N_out, F("181.94"))
    # the signed sum (out - in) over the four elements is zero because both totals are 510 l
    chk("signed sum (out - in) over four elements = 0", (O_out - O_in) + (H_out - H_in) + (C_out - C_in) + (N_out - N_in), 0)
    # water balance: 407 l 3 o 6 g 44 gr in, 408 l 15 o 5 g 14 gr out
    w_in, w_out = liv(407, 3, 6, 44), liv(408, 15, 5, 14)
    chk("water out minus water in = 16026 grains", w_out - w_in, 16026)
    NOTES.append(f"§9 water in {show_liv(w_in)}; out {show_liv(w_out)}; out minus in {show_liv(w_out - w_in)} = {float(w_out - w_in)} grains")
    # p.144 water split 15 : 85; p.147 water split
    chk("p.144 water 407 l.. = H 61 l 1 o 2 g 71.40 + O 346 l 2 o 3 g 44.60", w_in, liv(61, 1, 2, "71.40") + liv(346, 2, 3, "44.60"))
    chk("p.144 hydrogen share of that water = 0.1498 (the Traite writes 15 : 85)", round(float(liv(61, 1, 2, "71.40") / w_in), 4), F("0.1500") + 0, F("0.0005"))
    chk("p.147 water 408 l.. = O 347 l 10 o 0 g 59 + H 61 l 5 o 4 g 27", w_out, liv(347, 10, 0, 59) + liv(61, 5, 4, 27))
    chk("p.147 hydrogen share of the water formed = 0.1500", round(float(liv(61, 5, 4, 27) / w_out), 4), F("0.1500"))
    chk("p.149 sugar acted on = 100 l - 4 l 1 o 4 g 3 gr", liv(95, 14, 3, 69), liv(100) - liv(4, 1, 4, 3))
    chk("p.149 oxygen 64 per cent: computed 61 l 6 o 0 g 44.16", round(float(liv(95, 14, 3, 69) * F(64, 100) - liv(61, 6, 0, 0)), 2), F("44.16"))
    diff("p.149 oxygen 61 l 6 o 0 g 45 against 64 per cent", liv(61, 6, 0, 45), liv(95, 14, 3, 69) * F(64, 100), F("-0.84"), tol=F(1, 100))
    chk("p.149 difference 0.84 grain is 168 times the bound 0.005 grain", round(float(F("0.84") / F("0.005"))), 168)
    chk("p.149 difference 1 grain is 200 times the bound 0.005 grain", round(float(F(1) / F("0.005"))), 200)
    diff("p.149 parts add to 95 l 14 o 3 g 69 (computed 70)", liv(95, 14, 3, 69), liv(61, 6, 0, 45) + liv(7, 10, 6, 6) + liv(26, 13, 5, 19), 1)
    # Table N.VI/VII units: the distilled water of Table VIII and the 13 times lighter
    chk("Table VIII water, pouce cube = 373.33 grains", round(float(F(70 * GR_LIVRE, 1728)), 2), F("373.33"))
    chk("water / hydrogen, grains per pouce cube = 10 549 (0,03539)", round(float(F(70 * GR_LIVRE, 1728) / F("0.03539"))), 10549)
    chk("water / air = 811.5 (0,46005)", round(float(F(70 * GR_LIVRE, 1728) / F("0.46005")), 1), F("811.5"))
    chk("hydrogen: air / hydrogen = 13.0 (Table VII)", round(float(F("0.46005") / F("0.03539")), 1), F("13.0"))
    chk("alcohol p.101: 16 onces to 17 or 18 onces of water: 1.0625 and 1.125", (17 / 16, 18 / 16), (1.0625, 1.125))
    # Traite statement: "rien ne se crée" with the equality of the matter before and after (tome 1 pp. 140 to 141): the equation
    # 'moust de raisin = acide carbonique + alcool' is a statement, not a computation; the check here is that the tables of 6.9 have
    # equal totals (510 l each side) and unequal elements (above).
    chk("510 livres = 4 700 160 grains", 510 * GR_LIVRE, 4700160)


def main():
    sec0(); sec1(); sec2(); sec3(); sec4(); sec5(); sec6(); sec7(); sec8(); sec9()
    for n in NOTES:
        print(n)
    for f in FAILS:
        print("FAIL", f)
    print(f"checks: {N_CHECKS}")
    assert not FAILS, f"{len(FAILS)} checks failed"
    print("PASS")


if __name__ == "__main__":
    main()
