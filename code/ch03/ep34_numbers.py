# code/ch03/ep34_numbers.py -- every number printed in episode 3.4 (Martine, Essays Medical and Philosophical, 1740).
# Each section is cited in the text as <!-- code: code/ch03/ep34_numbers.py §n -->.
#   §1  the four tables as typed from the page images (EVIDENCE.md REPORT 8.2; code/ch03/step6-checks/thermo/martine1740.py)
#   §2  the cooling constants (3.71) and their ratios (3.72); the residuals of the fit
#   §3  uncertainty: (b) the row constants; (d) corners with half of the last printed unit; (3.73); sensitivity to t_a
#   §4  the heating tables (3.74): first intervals; fits of a lumped model; comparison with the cooling constants
#   §5  the proportions (3.75), the weights, and the modern values (3.76)
# Run from ROOT:  python -X utf8 code/ch03/ep34_numbers.py      (prints PASS at the end)
import math
from fractions import Fraction as F

import numpy as np
from scipy.optimize import curve_fit

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


# ----------------------------------------------------------------------------------------------
section("§1 The four tables (typed from the page images; 93- and 93+ are entered as 93)")
h, q, tq = F(1, 2), F(1, 4), F(3, 4)
heat1_t = list(range(0, 61, 3))
heat1_w = [46, 51, 57, 62, 66, 70, 73, 76, 77 + h, 79, 80, 80 + h, 81, 82, 84, 85, 87, 87 + h, 88, 88 + h, 89]
heat1_m = [46, 56, 66, 73, 78, 82, 84, 86, 86 + h, 87, 87, 87, 87, 88, 90, 92, 93, 93, 93, 93, 93]
cool1_t = list(range(0, 34, 3))
air1 = 52
cool1_w = [89, 85 + h, 82, 79, 76, 73 + h, 70 + h, 68, 66, 64 + h, 63, 62]
cool1_m = [89, 81 + h, 76, 72, 68, 65, 61 + h, 59 + h, 58, 57, 56, 55 + h]
heat2_t = list(range(0, 61, 4))
heat2_w = [48, 52, 57 + h, 63, 68, 72 + h, 77, 80, 83, 85, 87, 89, 91, 92 + h, 93 + h, 94]
heat2_m = [48, 58, 69, 78, 84 + h, 89 + h, 92 + h, 95, 96 + h, 97, 98, 99, 100, 100, 100, 99 + h]
cool2_t = list(range(0, 69, 4))
air2 = 51
cool2_w = [92, 88, 85, 82, 79 + h, 77, 75, 73, 71 + q, 69 + h, 68, 66 + tq, 65 + h, 64 + h, 63 + tq, 62 + tq, 61 + tq, 61]
cool2_m = [92, 85 + h, 80 + h, 76, 72 + h, 69 + h, 67, 64 + h, 62 + h, 61, 59 + h, 58 + q, 57, 56 + q, 55 + q, 54 + h, 54, 53 + h]
TABLES = {"1 heating": (heat1_t, heat1_w, heat1_m), "2 cooling": (cool1_t, cool1_w, cool1_m),
          "3 heating": (heat2_t, heat2_w, heat2_m), "4 cooling": (cool2_t, cool2_w, cool2_m)}
for k, (t, w, m) in TABLES.items():
    check(len(t) == len(w) == len(m), "table %s: equal lengths" % k)
    print("table %s: %d readings, t from %d to %d min; water %s to %s, mercury %s to %s"
          % (k, len(t), t[0], t[-1], w[0], w[-1], m[0], m[-1]))
check((len(heat1_t), len(cool1_t), len(heat2_t), len(cool2_t)) == (21, 12, 16, 18), "row counts 21, 12, 16, 18")
check(sum(len(t) for t, _, _ in TABLES.values()) * 2 == 134, "134 readings in all (67 pairs)")
check(heat1_w[0] == heat1_m[0] == 46 and cool1_w[0] == cool1_m[0] == 89 and heat2_w[0] == heat2_m[0] == 48 and cool2_w[0] == cool2_m[0] == 92,
      "both vessels start at the same reading in each table")
check(heat1_w[-1] == 89 and heat1_m[-1] == 93, "table 1 after 60 minutes: water 89, mercury 93")
check(heat2_w[-1] == 94 and max(heat2_m) == 100 and heat2_m[-1] == 99 + h, "table 3: water ends at 94; mercury peaks at 100 and ends at 99.5")


# ----------------------------------------------------------------------------------------------
section("§2 Cooling constants (3.71), ratios (3.72), residuals")
def excess_log(t, y, air, e0=None):
    e0 = (y[0] - air) if e0 is None else e0
    return [math.log(float(e0) / float(yi - air)) for yi in y[1:]]


def k_fit(t, y, air, e0=None):
    """(3.71) least squares through the origin of y_i = ln(e0/e_i) on tau_i: k = sum(tau y)/sum(tau^2)"""
    xs = [float(a) for a in t[1:]]
    ys = excess_log(t, y, air, e0)
    return sum(a * b for a, b in zip(xs, ys)) / sum(a * a for a in xs)


def k_rows(t, y, air):
    return [a / float(ti) for a, ti in zip(excess_log(t, y, air), t[1:])]


kw1, km1 = k_fit(cool1_t, cool1_w, air1), k_fit(cool1_t, cool1_m, air1)
kw2, km2 = k_fit(cool2_t, cool2_w, air2), k_fit(cool2_t, cool2_m, air2)
print("cooling 1 (air 52): water %.4f  mercury %.4f  ratio %.3f" % (kw1, km1, km1 / kw1))
print("cooling 2 (air 51): water %.4f  mercury %.4f  ratio %.3f" % (kw2, km2, km2 / kw2))
check([round(x, 4) for x in (kw1, km1, kw2, km2)] == [0.0395, 0.0735, 0.0213, 0.0403], "(3.71) 0.0395, 0.0735, 0.0213, 0.0403")
check([round(x, 3) for x in (km1 / kw1, km2 / kw2)] == [1.860, 1.891], "(3.72) 1.860 and 1.891")
# the end-point constant of the script of step 6 (a different estimator): k = ln(e0/e_end)/t_end
for nm, t, y, air in [("cool1 water", cool1_t, cool1_w, 52), ("cool1 Hg", cool1_t, cool1_m, 52),
                      ("cool2 water", cool2_t, cool2_w, 51), ("cool2 Hg", cool2_t, cool2_m, 51)]:
    kend = math.log(float(y[0] - air) / float(y[-1] - air)) / t[-1]
    print("  end-point estimate %s: %.4f" % (nm, kend))
# residuals of ln(e0/e) about the fit: rms, and the sign of the mean
def resid(t, y, air):
    k = k_fit(t, y, air)
    r = [yy - k * float(ti) for ti, yy in zip(t[1:], excess_log(t, y, air))]
    return r, math.sqrt(sum(x * x for x in r) / len(r))


for nm, t, y, air in [("cool1 water", cool1_t, cool1_w, 52), ("cool1 Hg", cool1_t, cool1_m, 52),
                      ("cool2 water", cool2_t, cool2_w, 51), ("cool2 Hg", cool2_t, cool2_m, 51)]:
    r, rms = resid(t, y, air)
    signs = "".join("+" if x > 0 else "-" for x in r)
    print("  residual of ln(e0/e), %s: rms %.4f, signs %s" % (nm, rms, signs))
# row constants run along the table: does k_i fall with time? (a curved ln-excess)
for nm, t, y, air in [("cool1 water", cool1_t, cool1_w, 52), ("cool1 Hg", cool1_t, cool1_m, 52),
                      ("cool2 water", cool2_t, cool2_w, 51), ("cool2 Hg", cool2_t, cool2_m, 51)]:
    rows = k_rows(t, y, air)
    print("  row constants %s: first %.4f, last %.4f" % (nm, rows[0], rows[-1]))
# the excess at the end, as a fraction of the start: the signal left for the last readings
for nm, y, air in [("cool1 water", cool1_w, 52), ("cool1 Hg", cool1_m, 52), ("cool2 water", cool2_w, 51), ("cool2 Hg", cool2_m, 51)]:
    print("  excess at the end / excess at the start, %s: %s / %s = %.3f" % (nm, y[-1] - air, y[0] - air, float((y[-1] - air) / (y[0] - air))))
check(F(62 - 52) == 10 and F(89 - 52) == 37 and F(F(111, 2) - 52) == F(7, 2) and F(37) == 37, "excesses at the ends of the two cooling tables (62-52, 89-52, 55.5-52)")
check(F(61 - 51) == 10 and F(92 - 51) == 41 and F(F(107, 2) - 51) == F(5, 2), "excesses of table 4 (61-51, 92-51, 53.5-51)")


lost = [1 - float((y[-1] - air) / (y[0] - air)) for y, air in ((cool1_m, 52), (cool2_m, 51), (cool1_w, 52), (cool2_w, 51))]
check([round(100 * x, 1) for x in lost] == [90.5, 93.9, 73.0, 75.6], "share of the starting excess lost at the last reading: Hg 90.5 % and 93.9 %, water 73.0 % and 75.6 %")
check(close(km1 / kw1 / 2, 0.930, 5e-4) and close(km2 / kw2 / 2, 0.946, 5e-4), "(3.72) ratios are 0.930 and 0.946 of 2")
check(0.13 <= (km1 / kw1) / 14 and (km2 / kw2) / 13 <= 0.146, "ratios are 0.13 to 0.15 of the 13 to 14 of the common theory")
print("(3.72) ratio / 2: %.3f %.3f; ratio / 14: %.4f %.4f; ratio / 13: %.4f %.4f" % (km1 / kw1 / 2, km2 / kw2 / 2, km1 / kw1 / 14, km2 / kw2 / 14, km1 / kw1 / 13, km2 / kw2 / 13))
check(max(abs(a - b) for a, b in zip((0.0396, 0.0715, 0.0207, 0.0411), (kw1, km1, kw2, km2))) < 0.0021, "end-point estimates differ from (3.71) by at most 0.0020")

# ----------------------------------------------------------------------------------------------
section("§3 Uncertainty: (b) row constants, (d) corners, sensitivity to the air reading")
rowsets = {"cool1 water": k_rows(cool1_t, cool1_w, 52), "cool1 Hg": k_rows(cool1_t, cool1_m, 52),
           "cool2 water": k_rows(cool2_t, cool2_w, 51), "cool2 Hg": k_rows(cool2_t, cool2_m, 51)}
span = {k: (round(min(v), 4), round(max(v), 4)) for k, v in rowsets.items()}
print("(b) row constants:", span)
check(list(span.values()) == [(0.0331, 0.0405), (0.0684, 0.0760), (0.0207, 0.0257), (0.0392, 0.0432)],
      "(3.73) row constants 0.0331 to 0.0405; 0.0684 to 0.0760; 0.0207 to 0.0257; 0.0392 to 0.0432")


def half_unit(x):
    """half of the last printed unit: 1/2 for an integer, 1/4 for a half, 1/8 for a quarter"""
    x = F(x)
    for u in (F(1), F(1, 2), F(1, 4)):
        if (x / u).denominator == 1:
            return u / 2
    raise ValueError(x)


# Monotonicity that fixes the corners. k = S/sum(tau^2) with S = sum tau_i ln(e0/e_i). dk/de0 = sum(tau_i)/(e0 sum tau^2) > 0,
# dk/de_i = -tau_i / (e_i sum tau^2) < 0. So k is largest when e0 is largest and every e_i smallest.
def k_gen(t, y0, ys, air):
    xs = [float(a) for a in t[1:]]
    S = sum(a * math.log(float(y0 - air) / float(yi - air)) for a, yi in zip(xs, ys))
    return S / sum(a * a for a in xs)


t_, w_, m_ = cool1_t, cool1_w, cool1_m
base = k_gen(t_, w_[0], w_[1:], 52)
check(close(base, kw1, 1e-12), "k_gen reproduces the fit")
check(k_gen(t_, w_[0] + F(1, 2), w_[1:], 52) > base and k_gen(t_, w_[0] - F(1, 2), w_[1:], 52) < base, "k grows with e0")
check(all(k_gen(t_, w_[0], w_[1:i] + [w_[i] + F(1, 2)] + w_[i + 1:], 52) < base for i in range(1, len(w_))), "k falls when any e_i grows")


def corners(t, w, m, air, move_start):
    """ratio k_Hg/k_w at its two corners. Every reading i >= 1 moves by +/- its half unit; the start reading moves too when move_start;
    the air reading is held."""
    out = []
    for sign in (+1, -1):                              # sign +1: water readings up (k_w small), mercury readings down (k_Hg large)
        wy = [w[0] + (sign * half_unit(w[0]) * (-1) if move_start else 0)] + [wi + sign * half_unit(wi) for wi in w[1:]]
        my = [m[0] + (sign * half_unit(m[0]) if move_start else 0)] + [mi - sign * half_unit(mi) for mi in m[1:]]
        out.append(k_gen(t, my[0], my[1:], air) / k_gen(t, wy[0], wy[1:], air))
    return out


b1 = corners(cool1_t, cool1_w, cool1_m, 52, False)
b2 = corners(cool2_t, cool2_w, cool2_m, 51, False)
print("(d) corners, start reading and air held: cooling 1 %.3f to %.3f; cooling 2 %.3f to %.3f" % (min(b1), max(b1), min(b2), max(b2)))
check([round(x, 3) for x in (min(b1), max(b1), min(b2), max(b2))] == [1.730, 2.003, 1.802, 1.989], "(3.73) corner bounds 1.730 to 2.003 and 1.802 to 1.989")
check(min(b1) < km1 / kw1 < max(b1) and min(b2) < km2 / kw2 < max(b2), "the printed ratios lie inside the corners")
# The start reading moved as well (water start reading up, mercury start reading down for the high corner): the interval widens.
c1 = corners(cool1_t, cool1_w, cool1_m, 52, True)
c2 = corners(cool2_t, cool2_w, cool2_m, 51, True)
print("    start reading moved too: cooling 1 %.3f to %.3f; cooling 2 %.3f to %.3f" % (min(c1), max(c1), min(c2), max(c2)))
# The air reading (an integer, 52 and 51): move it by 1/2 and by 1 for both vessels at once
for da in (F(-1), F(-1, 2), F(1, 2), F(1)):
    r1 = k_gen(cool1_t, cool1_m[0], cool1_m[1:], 52 + da) / k_gen(cool1_t, cool1_w[0], cool1_w[1:], 52 + da)
    r2 = k_gen(cool2_t, cool2_m[0], cool2_m[1:], 51 + da) / k_gen(cool2_t, cool2_w[0], cool2_w[1:], 51 + da)
    print("    air reading shifted by %+s: ratios %.3f and %.3f" % (da, r1, r2))
# (c)-type fact: the water in table 4 ends 10 above the air, so a half-unit is 1/20 of the last excess; for the last mercury row 1/5
check(F(1, 2) / F(F(107, 2) - 51) == F(1, 5), "half a unit is 1/5 of the last mercury excess in table 4 (2.5)")
check(F(1, 2) / (F(61) - 51) == F(1, 20), "half a unit is 1/20 of the last water excess in table 4 (10)")
# both ratios against 'about twice so slow': distance of Martine's 2 from the interval
check(max(b1) > 2.0 > min(b1) and max(b2) < 2.0, "2 lies inside the interval of cooling 1 and above the interval of cooling 2")
print("    2 against the intervals: cooling 1 [%.3f, %.3f], cooling 2 [%.3f, %.3f]" % (min(b1), max(b1), min(b2), max(b2)))


# ----------------------------------------------------------------------------------------------
section("§4 Heating tables (3.74) and a lumped model")
check((heat1_w[1] - heat1_w[0], heat1_m[1] - heat1_m[0]) == (5, 10) and (heat2_w[1] - heat2_w[0], heat2_m[1] - heat2_m[0]) == (4, 10),
      "first intervals: water 5 and mercury 10 in 3 min; water 4 and mercury 10 in 4 min")
cap1, cap2 = F(heat1_w[1] - heat1_w[0], heat1_m[1] - heat1_m[0]), F(heat2_w[1] - heat2_w[0], heat2_m[1] - heat2_m[0])
check((cap1, cap2) == (F(1, 2), F(2, 5)), "(3.74) capacity of the mercury vessel / of the water vessel = 1/2 and 2/5 if the heat received is equal")
print("(3.74) capacity ratio on equal heat received: %s and %s" % (cap1, cap2))
# the rounding band of the first interval: each reading moves by half a unit
band = lambda dw, dm: (F(dw) - 1, F(dw) + 1, F(dm) - 1, F(dm) + 1)
for dw, dm in ((5, 10), (4, 10)):
    wlo, whi, mlo, mhi = band(dw, dm)
    print("    first interval %d and %d: ratio between %s and %s with each rise uncertain by +/-1 unit"
          % (dw, dm, F(wlo) / F(mhi), F(whi) / F(mlo)))
check(F(4) / F(11) < F(1, 2) < F(6) / F(9), "ratio 1/2 inside its +/-1-unit band (4/11 to 2/3)")
check(F(3) / F(11) < F(2, 5) < F(5) / F(9), "ratio 2/5 inside its +/-1-unit band (3/11 to 5/9)")


# lumped model of the heating: C dt/dtau = q - h (t - t_a)  =>  t(tau) = t_eq - (t_eq - t_0) exp(-K tau), K = h/C, t_eq = t_a + q/h
def model(tau, t_eq, K, t0):
    return t_eq - (t_eq - t0) * np.exp(-K * tau)


def fit_heat(tt, y):
    tau = np.array(tt, dtype=float)
    yy = np.array([float(a) for a in y])
    t0 = yy[0]
    popt, _ = curve_fit(lambda x, te, K: model(x, te, K, t0), tau, yy, p0=[yy[-1] + 5, 0.05], maxfev=20000)
    res = yy - model(tau, popt[0], popt[1], t0)
    return popt, math.sqrt(float(np.mean(res ** 2))), res


fits = {}
for nm, tt, y in [("table 1 water", heat1_t, heat1_w), ("table 1 mercury", heat1_t, heat1_m),
                  ("table 3 water", heat2_t, heat2_w), ("table 3 mercury", heat2_t, heat2_m)]:
    (te, K), rms, res = fit_heat(tt, y)
    fits[nm] = (te, K, rms)
    print("  %s: t_eq %.2f  K %.4f per min  rms residual %.2f  largest |residual| %.2f" % (nm, te, K, rms, float(np.max(np.abs(res)))))
check(all(fits[k][2] < 3.0 for k in fits), "every fit has an rms residual below 3 degrees")
print("  ratios K_Hg / K_water from the heating fits: table 1 %.2f, table 3 %.2f" % (fits["table 1 mercury"][1] / fits["table 1 water"][1],
                                                                                     fits["table 3 mercury"][1] / fits["table 3 water"][1]))
print("  the same ratio from the cooling fits (3.72): %.3f and %.3f" % (km1 / kw1, km2 / kw2))
# heating constant K against the cooling constant kappa of the same vessel (the lumped model has K = kappa = h/C)
for nm, kap in (("table 1 water", kw1), ("table 1 mercury", km1), ("table 3 water", kw2), ("table 3 mercury", km2)):
    print("  K (heating) / kappa (cooling), %s: %.3f / %.4f = %.2f" % (nm, fits[nm][1], kap, fits[nm][1] / kap))
check(close(fits["table 1 water"][1] / kw1, 1.25, 0.01) and close(fits["table 3 water"][1] / kw2, 1.25, 0.01)
      and close(fits["table 1 mercury"][1] / km1, 1.28, 0.01) and close(fits["table 3 mercury"][1] / km2, 1.72, 0.01), "K / kappa: 1.25, 1.28, 1.25, 1.72")
check(close(fits["table 1 mercury"][1] / fits["table 1 water"][1], 1.92, 0.01) and close(fits["table 3 mercury"][1] / fits["table 3 water"][1], 2.59, 0.01), "K ratios 1.92 and 2.59")
# in the lumped model the initial slope is q/C = K (t_eq - t_0): its ratio mercury/water is the model's own value of 'twice as fast'
for tab, (a, b) in (("1", ("table 1 mercury", "table 1 water")), ("3", ("table 3 mercury", "table 3 water"))):
    s_m = fits[a][1] * (fits[a][0] - (46 if tab == "1" else 48))
    s_w = fits[b][1] * (fits[b][0] - (46 if tab == "1" else 48))
    print("  initial slope of the fit, table %s: mercury %.2f, water %.2f per min, ratio %.2f" % (tab, s_m, s_w, s_m / s_w))
# a monotone model cannot follow table 3 mercury after its peak: 100, 100, 100, 99.5
check(heat2_m[-1] < max(heat2_m), "table 3 mercury falls after its maximum: a monotone relaxation cannot follow it")
check(max(heat2_m) - heat2_m[-1] == F(1, 2), "the fall is 1/2 of a degree")
# the three-minute rise of the mercury (table 1) against the equilibrium reading: how far it is from 93 at the end
check(heat1_m[-1] == heat1_m[-2] == heat1_m[-3] == heat1_m[-4] == 93, "table 1 mercury stays at 93 for the last four readings (from 51 to 60 min)")


# ----------------------------------------------------------------------------------------------
section("§5 The proportions (3.75), the weights, the modern values (3.76)")
check(F(48) / F(7, 2) == F(96, 7) and close(F(96, 7), 13.714, 0.0005) and F(96, 7) - F(27, 2) == F(3, 14), "(3.75) 48 / 3.5 = 96/7 = 13.714; printed 13 1/2; difference 3/14")
check(close(F(15) / 14, 1.0714, 0.0001), "(3.75) 15 oz / 14 = 1.071 oz of water")
RHO_HG, RHO_W20 = F("13.546"), F("0.9982")           # g/cm3 at 20 C [assumption]
C_HG, C_W = F("0.1395"), F("4.1855")                  # kJ/(kg K) [assumption]
kappa = RHO_HG * C_HG / (C_W * 1)                       # per volume, water density taken as 1 g/cm3 for the ratio of the frame
check(close(kappa, 0.4515, 0.0005), "(3.76) volume capacity ratio 0.4515 (water density 1 g/cm3)")
print("(3.76) volume heat capacity of mercury / of water = %.4f (water density 1 g/cm3), %.4f (0.9982 g/cm3)"
      % (float(kappa), float(RHO_HG * C_HG / (C_W * RHO_W20))))
# are the volumes "pretty equal"? volume of the water / volume of the mercury, from the weights [assumption: 13.546 and 0.9982 g/cm3 at 20 C]
vr1 = (F(15, 14) / RHO_W20) / (F(15) / RHO_HG)
vr2 = (F(7, 2) / RHO_W20) / (F(48) / RHO_HG)
check(close(vr1, 0.9693, 5e-5) and close(vr2, 0.9895, 5e-5), "volume of water / volume of mercury: 0.9693 and 0.9895")
print("    volume of the water / volume of the mercury: %.4f (15 oz) and %.4f (48 oz) [assumption: 13.546 and 0.9982 g/cm3]" % (float(vr1), float(vr2)))
# per vessel, by mass: mercury 15 oz, water 15/14 oz (and 48 oz, 3.5 oz): heat capacity of the liquids without the glass
for mhg, mw in ((F(15), F(15, 14)), (F(48), F(7, 2))):
    c_ratio = mhg * C_HG / (mw * C_W)
    print("    liquids only, %s oz of mercury against %s oz of water: capacity ratio %.4f, so 1/ratio = %.3f" % (mhg, mw, float(c_ratio), 1 / float(c_ratio)))
cr1, cr2 = F(15) * C_HG / (F(15, 14) * C_W), F(48) * C_HG / (F(7, 2) * C_W)
check(close(cr1, 0.4666, 0.00005) and close(cr2, 0.4571, 0.00005), "capacity ratios of the vessels' liquids 0.4666 and 0.4571")
check(close(1 / cr1, 2.143, 0.0005) and close(1 / cr2, 2.188, 0.0005), "1/ratio: 2.143 and 2.188")
# what the cooling ratios imply for the glass, if h is equal for both vessels (an assumption): (C_w + g)/(C_Hg + g) = r  =>  g = (r C_Hg - C_w)/(1 - r)
for nm, r, cr in (("cooling 1", km1 / kw1, float(cr1)), ("cooling 2", km2 / kw2, float(cr2))):
    g = (r * cr - 1) / (1 - r)            # in units of the water heat capacity
    print("    %s: if h is equal, glass heat capacity = %.3f of the water's" % (nm, g))
    check(g > 0, "implied glass capacity is positive")
# water in vessel 1: 15/14 oz = 30.4 g; 4.1855 J/(g K) -> heat capacity
cw_J = float(F(15, 14) * F("28.3495") * C_W)
print("    heat capacity of the water of vessel 1: %.1f J/K; glass share implied by cooling 1: %.1f J/K" % (cw_J, cw_J * ((km1 / kw1) * float(cr1) - 1) / (1 - km1 / kw1)))
# a glass of heat capacity 0.84 J/(g K) [assumption: soda-lime glass] -> the mass of glass that this would be
g_J = cw_J * ((km1 / kw1) * float(cr1) - 1) / (1 - km1 / kw1)
print("    that is %.0f g of glass at 0.84 J/(g K) [assumption]" % (g_J / 0.84))
print("\nPASS  ep34_numbers.py  (%d checks)" % N_CHECKS)
