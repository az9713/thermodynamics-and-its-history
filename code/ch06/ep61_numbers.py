"""Episode 6.1 (chapter 6): numbers of the text of ch06/ep61.md.
Run from ROOT:  python -X utf8 -I code/ch06/ep61_numbers.py
Sections: A Warltire's flask; B Cavendish's globe; C the eudiometer correction (1783 p. 112);
D the short method (p. 113); E the 60 days (pp. 126 to 128); F the standard and the fit (pp. 130 to 131);
G dates, weekdays, ages. Every printed number of the episode that is not a quotation is computed here.
Constants marked [assumption] are the book's, not the source's."""
from fractions import Fraction as F
from datetime import date

n_chk = 0


def chk(name, got, want, tol=0.0):
    """assert |got - want| <= tol; count the check"""
    global n_chk
    n_chk += 1
    assert abs(float(got) - float(want)) <= tol, f"{name}: got {got}, want {want}, tol {tol}"


# ---------------------------------------------------------------- A. Warltire
GR_MG = 64.79891          # 1 troy grain in mg [assumption]
OZ_AV = F(4375, 10)       # avoirdupois ounce in grains [assumption]
OZ_TR = F(480)            # troy ounce in grains [assumption]
flask_av, flask_tr = 14 * OZ_AV, 14 * OZ_TR
chk("14 oz av", flask_av, 6125)
chk("14 oz troy", flask_tr, 6720)
chk("2 gr / 6125", F(2) / flask_av, 3.27e-4, 0.005e-4)
chk("2 gr / 6720", F(2) / flask_tr, 2.98e-4, 0.005e-4)
IN3_CM3 = 2.54 ** 3       # cubic inch in cm3
pint = 28.875 * IN3_CM3   # wine pint [assumption]
chk("pint cm3", pint, 473.176, 0.001)
chk("3 pints cm3", 3 * pint, 1419.53, 0.01)
RHO_AIR = 1.204           # mg per cm3 at 20 C [assumption]
dV = 2 * GR_MG / RHO_AIR  # volume change that would move the reading by 2 grains
chk("buoyancy dV cm3", dV, 107.64, 0.01)
chk("buoyancy dV / 3 pints", dV / (3 * pint), 0.0758, 0.0001)

# ---------------------------------------------------------------- B. Cavendish's globe
globe_ms = 24421 + 284
chk("globe MS", globe_ms, 24705)
chk("24705 - 24000", globe_ms - 24000, 705)
chk("705 / 24000", F(705, 24000), 0.029375, 1e-9)
chk("1/5 grain / 24705", F(1, 5) / globe_ms, 8.10e-6, 0.005e-6)
chk("(1/5) / 2", F(1, 5) / 2, F(1, 10))

# ---------------------------------------------------------------- C. eudiometer correction
d_o, kappa = F(2353, 1000), F(985, 1000)
frac_printed = F(15, 1000)                       # p. 112: "15/1000 of the whole"
assert 1 - kappa == frac_printed
eps_rule = d_o * frac_printed                    # Cavendish's rule: add 15/1000 of the observed diminution
chk("eps rule", eps_rule, 0.035295, 1e-9)
chk("eps rule rounds to .035", round(float(eps_rule), 3), 0.035, 1e-12)
chk("d_t rule", d_o + eps_rule, 2.388295, 1e-9)
chk("d_t rule rounds to 2.388", round(float(d_o + eps_rule), 3), 2.388, 1e-12)
d_t_exact = d_o / kappa                          # Layer 2: observed = kappa * true, so true = observed / kappa
chk("d_t exact", d_t_exact, 2.388832, 5e-7)
chk("eps exact", d_t_exact - d_o, 0.035832, 5e-7)
chk("rule vs exact", (d_t_exact - d_o) - eps_rule, 0.000537, 5e-7)
chk("rule vs exact = d_o(1-k)^2/k", d_o * (1 - kappa) ** 2 / kappa, float((d_t_exact - d_o) - eps_rule), 1e-12)
chk("exact eps rounds to .036", round(float(d_t_exact - d_o), 3), 0.036, 1e-12)
chk("exact d_t rounds to 2.389", round(float(d_t_exact), 3), 2.389, 1e-12)
chk("half last digit", 0.0005, 0.0005)

# ---------------------------------------------------------------- D. the short method, p. 113
d, c = F(108, 100), F(102, 100)
chk("1.08 x 1.02/1.00", d * c / 1, 1.1016, 1e-12)
chk("1.1016 - 1.02", d * c - c, 0.0816, 1e-12)
chk("c(d-1)", c * (d - 1), 0.0816, 1e-12)
chk("error (c-1)(d-1)", c * (d - 1) - (d - 1), 0.0016, 1e-12)
chk("relative error = c-1", (c * (d - 1) - (d - 1)) / (d - 1), 0.02, 1e-12)
chk("1/500", F(1, 500), 0.002, 1e-12)
chk("measure A grains", 282, 282)

# ---------------------------------------------------------------- E. the 60 days
hi, lo, mean = F(1100, 1000), F(1068, 1000), F(1082, 1000)
chk("range", hi - lo, 0.032, 1e-12)
chk("mid-range", (hi + lo) / 2, 1.084, 1e-12)
chk("range / mean", (hi - lo) / mean, 0.02957, 0.00001)
chk("mean - mid", mean - (hi + lo) / 2, -0.002, 1e-12)
chk("two means .025", F(25, 1000), 0.025)
chk(".013 / mean", F(13, 1000) / mean, 0.01201, 0.00001)

# ---------------------------------------------------------------- F. the standard, pp. 130 to 131
chk("1/4.8", 1 / F(48, 10), 0.208333, 1e-6)
# table of p. 131, "first method": (standard, test)
tab = [(F(48, 10), F(502, 100)), (F(361, 100), F(372, 100)), (F(239, 100), F(255, 100)),
       (F(239, 100), F(245, 100)), (F(1), F(111, 100)), (F(1), F(108, 100)),
       (F(75, 100), F(81, 100)), (F(5, 10), F(57, 100)), (F(25, 100), F(32, 100)), (F(0), F(7, 100))]
n = len(tab)
sx = sum(x for x, _ in tab)
sy = sum(y for _, y in tab)
sxx = sum(x * x for x, _ in tab)
sxy = sum(x * y for x, y in tab)
slope = (n * sxy - sx * sy) / (n * sxx - sx * sx)
icpt = (sy - slope * sx) / n
res = [float(y - (icpt + slope * x)) for x, y in tab]
chk("fit slope", slope, 1.0258, 0.0005)
chk("fit intercept", icpt, 0.0580, 0.0005)
chk("max |residual|", max(abs(r) for r in res), 0.0596, 0.0005)
RMAX = max(abs(r) for r in res)
diffs = [float(y - x) for x, y in tab]
chk("test minus standard at 4.8", diffs[0], 0.22, 1e-9)
chk("test minus standard at 0", diffs[-1], 0.07, 1e-9)
# test at standard 1 (common air) by first method: 1.08 and 1.11 (middle bottle), mean of the 60 days 1.082
chk("1.082 vs 1.08 (least bottle)", 1.082 - 1.08, 0.002, 1e-12)

# ---------------------------------------------------------------- G. dates, weekdays, ages
def days(a, b):
    return (b - a).days


def age(born, on):
    y, m = on.year - born.year, on.month - born.month
    dd = on.day - born.day
    if dd < 0:
        m -= 1
        pm_year, pm = (on.year, on.month - 1) if on.month > 1 else (on.year - 1, 12)
        dim = (date(pm_year + (pm == 12), pm % 12 + 1, 1) - date(pm_year, pm, 1)).days
        dd += dim
    if m < 0:
        y -= 1
        m += 12
    return (y, m, dd)


WD = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
w_letter = date(1781, 4, 18)
e_read = date(1783, 1, 16)
june24 = date(1783, 6, 24)
d_28nov, d_23dec = date(1782, 11, 28), date(1782, 12, 23)
d_9mar = date(1782, 3, 9)
d_26apr = date(1783, 4, 26)
d_lord = date(1783, 4, 28)
d_7june = date(1783, 6, 7)
chk("Warltire -> eudiometer read", days(w_letter, e_read), 638)
chk("Warltire -> 24 June 1783", days(w_letter, june24), 797)
chk("28 Nov -> 23 Dec 1782", days(d_28nov, d_23dec), 25)
chk("23 Dec 1782 -> 16 Jan 1783", days(d_23dec, e_read), 24)
chk("16 Jan -> 26 Apr 1783", days(e_read, d_26apr), 100)
chk("26 Apr -> 24 June 1783", days(d_26apr, june24), 59)
chk("7 June -> 24 June 1783", days(d_7june, june24), 17)
assert WD[w_letter.weekday()] == "Wednesday"
assert WD[e_read.weekday()] == "Thursday"
assert WD[d_28nov.weekday()] == "Thursday"
assert WD[d_23dec.weekday()] == "Monday"
assert WD[d_9mar.weekday()] == "Saturday"
assert WD[d_26apr.weekday()] == "Saturday"
assert WD[d_lord.weekday()] == "Monday"
assert WD[d_7june.weekday()] == "Saturday"
n_chk += 8
cav, pri = date(1731, 10, 10), date(1733, 3, 24)   # Priestley: 13 March 1733 Old Style = 24 March New Style
assert age(cav, w_letter) == (49, 6, 8)
assert age(cav, e_read) == (51, 3, 6)
assert age(pri, w_letter) == (48, 0, 25)
assert age(cav, d_28nov) == (51, 1, 18)
n_chk += 4
assert age(cav, d_lord) == (51, 6, 18)
n_chk += 1

chk("16 Jan -> 7 June 1783", days(e_read, d_7june), 142)
chk("16 Jan -> 28 Apr 1783", days(e_read, d_lord), 102)
chk("26 Apr -> 7 June 1783", days(d_26apr, d_7june), 42)
chk("error .0016 / range .032", F(16, 10000) / F(32, 1000), 0.05, 1e-12)
chk("error .0016 / .013", F(16, 10000) / F(13, 1000), 0.1231, 0.0001)
if __name__ == "__main__":
    print("fit: test = %.4f + %.4f x standard; max |residual| = %.4f" % (icpt, slope, RMAX))
    print("residuals", [round(r, 4) for r in res])
    print("age Cav 28 Nov 1782", age(cav, d_28nov), "age Cav 28 Apr 1783", age(cav, d_lord))
    print("checks:", n_chk)
    print("PASS")
