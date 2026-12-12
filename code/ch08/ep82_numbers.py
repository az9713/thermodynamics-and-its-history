"""Episode 8.2 (chapter 8): numbers of the text of ch08/ep82.md (Rumford, Phil. Trans. 88, pp. 80 to 102).
Run from ROOT:  python -X utf8 -I code/ch08/ep82_numbers.py
Sections: A unit of heat and units of the time; B the mixture trial of p. 82; C the cylinder; D Experiment 1 (heat, dust, cooling);
E the loss as a sensitivity; F Experiment 3 (readings, heat count); G the wax chain; H the dust and the rate of Experiment 3;
I work and heat (a reconstruction; not Rumford's); J dates and ages.
A bound is a corner range over the half-unit of each printed raw datum. A range over a premise (mu, a radius, a rule) is a
SENSITIVITY and is never called a bound. Constants marked [assumption] are the book's, not the source's.
Standalone: standard library only (the SymPy checks are in ep82_sympy.py)."""
import itertools
import math
from datetime import date
from fractions import Fraction as F

n_chk = 0


def chk(name, got, want, tol=0):
    global n_chk
    n_chk += 1
    assert abs(F(got) - F(want)) <= F(tol), f"{name}: got {float(F(got))}, want {float(F(want))}, tol {tol}"


def truth(name, cond):
    global n_chk
    n_chk += 1
    assert cond, name


def corners(fn, centers, halves):
    """range of fn over the corners of the box of half-units of its raw data"""
    vals = [fn(*[c + s * h for c, s, h in zip(centers, sg, halves)]) for sg in itertools.product([-1, 1], repeat=len(centers))
            for s in [1]]
    return min(vals), max(vals)


def corners2(fn, centers, halves):
    vals = []
    for sg in itertools.product([-1, 1], repeat=len(centers)):
        vals.append(fn(*[c + s * h for c, s, h in zip(centers, sg, halves)]))
    return min(vals), max(vals)


GR_AV_LB = 7000          # [assumption] grains in the pound avoirdupois
GR_TROY_LB, GR_TROY_OZ = 5760, 480   # [assumption]
WINE_GAL_IN3 = 231       # [assumption]
LB_WATER_FT3 = F("62.4")  # [assumption]

# ---------------------------------------------------------------- A. unit of heat and units
chk("A boiling minus freezing, Fahrenheit", 212 - 32, 180)
chk("A Munich boiling printed 210, start 60: 150 degrees", 210 - 60, 150)
chk("A 150/180 = 5/6", F(150, 180), F(5, 6))
chk("A 31 lb 7 oz Troy = 181920 grains", 31 * GR_TROY_LB + 7 * GR_TROY_OZ, 181920)
chk("A 37 lb 7 oz Troy = 216480 grains (the printed words)", 37 * GR_TROY_LB + 7 * GR_TROY_OZ, 216480)
gal = F("18.77") / LB_WATER_FT3 * 1728 / WINE_GAL_IN3
chk("A 18.77 lb of water = 2.250 wine gallons", gal, F("2.250"), F("5e-4"))
truth("A within the half-unit 1/8 of the printed 2 1/4 gallons", abs(gal - F(9, 4)) <= F(1, 8))

# ---------------------------------------------------------------- B. the mixture trial of p. 82
mw, tw, ms, ts, tf = F(4590), F(119, 2), F(1016) + F(1, 8), F(210), F(63)


def cmix(mw_, tw_, ms_, ts_, tf_):
    return mw_ * (tf_ - tw_) / (ms_ * (ts_ - tf_))


c0 = cmix(mw, tw, ms, ts, tf)
chk("B plain mixture c = 0.107551", c0, F("0.107551"), F("1e-6"))
lo, hi = corners2(cmix, [mw, tw, ms, ts, tf], [F(1, 2), F(1, 4), F(1, 16), F(1, 2), F(1, 2)])
chk("B data bound lower 0.0839", lo, F("0.0839"), F("5e-5"))
chk("B data bound upper 0.1315", hi, F("0.1315"), F("5e-5"))
chk("B data half-width 0.0238", (hi - lo) / 2, F("0.0238"), F("5e-5"))
chk("B data half-width as a share of c = 22 per cent", (hi - lo) / 2 / c0, F("0.221"), F("0.001"))
truth("B the printed 0.1100 lies inside the data bound", lo <= F("0.1100") <= hi)
chk("B printed minus plain = 0.002449", F("0.1100") - c0, F("0.002449"), F("1e-6"))
chk("B rise of the water, 63 - 59 1/2 = 3 1/2 degrees", tf - tw, F(7, 2))
chk("B half-unit of that rise is 3/4 degree (1/2 + 1/4)", F(1, 2) + F(1, 4), F(3, 4))
# the test of p. 82 (chips against slips): same water, same 210, same weights; two readings, each printed 63
def ratio(t1, t2):
    return ((t1 - tw) / (t2 - tw)) * ((ts - t2) / (ts - t1))


rl, rh = corners2(ratio, [F(63), F(63)], [F(1, 2), F(1, 2)])
chk("B c(chips)/c(slips), lowest corner 0.745", rl, F("0.7452"), F("5e-4"))
chk("B c(chips)/c(slips), highest corner 1.342", rh, F("1.3424"), F("5e-4"))
truth("B the ratio 1 (no change) lies inside", rl <= 1 <= rh)

# ---------------------------------------------------------------- C. the cylinder
def vol(d, L, b, l):
    return F(math.pi) * (d * d / 4 * L - b * b / 4 * l)


V0 = vol(F("7.75"), F("9.8"), F("3.7"), F("7.2"))
chk("C volume of metal = 384.88 cubic inches", V0, F("384.88"), F("0.005"))
vl, vh = corners2(vol, [F("7.75"), F("9.8"), F("3.7"), F("7.2")], [F(1, 8), F("0.05"), F("0.05"), F("0.05")])
chk("C data half-width of the volume 19.9", (vh - vl) / 2, F("19.9"), F("0.1"))
truth("C the printed 385 3/4 lies inside the data bound", vl <= F("385.75") <= vh)
chk("C printed minus computed volume = 0.87", F("385.75") - V0, F("0.87"), F("0.005"))
chk("C bottom 9.8 - 7.2 = 2.6 inches", F("9.8") - F("7.2"), F("2.6"))
chk("C 32 turns a minute x 30 minutes = 960", 32 * 30, 960)

# ---------------------------------------------------------------- D. Experiment 1
M1, c1 = F("113.13"), F("0.1100")
Q1 = M1 * c1 * 70
chk("D Q1 = 871.101 lb-degrees (the cylinder alone)", Q1, F("871.101"))
chk("D Q1/180 = 4.83945 lb of ice-cold water (printed: 'near 5 lb', and '5 lb' on p. 96)", Q1 / 180, F("4.83945"))
chk("D 6 1/2 lb of ice needs 134.0155 degrees per lb of ice (not printed)", Q1 / F(13, 2), F("134.0155"), F("5e-4"))
chk("D Q1 a minute (30 minutes) = 29.04 lb-degrees", Q1 / 30, F("29.0367"), F("5e-4"))
ratio_dust = M1 * GR_AV_LB / 837
chk("D 113.13 x 7000/837 = 946.129", ratio_dust, F("946.129"), F("5e-4"))
dust_half = ratio_dust * (F(1, 2) / 837 + F("0.005") / M1)
chk("D data half-width of 946.129 = 0.607", dust_half, F("0.607"), F("5e-4"))
chk("D printed 948 minus computed = 1.871", 948 - ratio_dust, F("1.871"), F("5e-4"))
truth("D the printed 948 lies outside the data bound", abs(948 - ratio_dust) > dust_half)
chk("D grains to the pound that reproduce 948 = 7013.84 (a comparison, not a datum)", F(948) * 837 / M1, F("7013.84"), F("0.005"))
chk("D 948 x 70 = 66360 (printed)", 948 * 70, 66360)
chk("D 946.129 x 70 = 66229.0", ratio_dust * 70, F("66229.03"), F("0.005"))
# the 948 rests on the premise that the dust has the capacity of the cylinder (c is one number for both): 1/948 needs no c
chk("D the cooling table: 130 to 110 is a fall of 20 degrees in 41 minutes", 130 - 110, 20)
tab = [(0, 130), (4, 126), (5, 125), (7, 123), (12, 120), (14, 119), (16, 118), (20, 116), (24, 115), (28, 114), (31, 113),
       (34, 112), (F(75, 2), 111), (41, 110)]
chk("D 14 readings, 13 intervals", len(tab) - 1, 13)
rates = [F(a[1] - b[1]) / (b[0] - a[0]) for a, b in zip(tab, tab[1:])]
chk("D first rate 1.0 degree a minute", rates[0], 1)
chk("D last rate 2/7 = 0.2857", rates[-1], F(2, 7))
chk("D mean rate 20/41 = 0.4878", F(20, 41), F("0.4878"), F("5e-5"))

chk("D the weight that gives 948 with 837 grains: 948 x 837/7000 = 113.35 lb (a comparison; the page prints 'above 113lb.')",
    F(948) * 837 / GR_AV_LB, F("113.3537"), F("5e-4"))
truth("D 113.35 is 0.22 lb above the printed 113.13", F("0.21") < F(948) * 837 / GR_AV_LB - M1 < F("0.23"))
# if the dust had a capacity that differs from the metal's by what the test of p. 82 cannot exclude (section B), the ratio moves:
chk("D ratio 946.129 at the lowest corner of the test of p. 82 = 704.79", ratio_dust * rl, F("704.79"), F("0.05"))
chk("D ratio 946.129 at the highest corner of the test of p. 82 = 1270.4", ratio_dust * rh, F("1270.4"), F("0.5"))
chk("D half-width of the volume as a share of 384.88 = 5.2 per cent", (vh - vl) / 2 / V0, F("0.0517"), F("5e-4"))
# ---------------------------------------------------------------- E. the loss, a sensitivity (Newton's rule, air at 60 [assumption])
k = F(1, 68)
chk("E k from the first four minutes: 1.0 per minute at the mean excess (130+126)/2 - 60 = 68", F(1) / (F(130 + 126, 2) - 60), k)
loss_deg = k * F(130 - 60, 2) * 30
chk("E loss over 30 minutes, 15.44 degrees of the cylinder", loss_deg, F("15.4412"), F("5e-4"))
Ql = M1 * c1 * loss_deg
chk("E loss 192.1 lb-degrees", Ql, F("192.1"), F("0.1"))
chk("E loss as a share of Q1 = 22.05 per cent", Ql / Q1, F("0.2205"), F("0.0005"))

# ---------------------------------------------------------------- F. Experiment 3
pts = [(0, 60), (60, 107), (90, 142), (120, 178), (140, 200), (150, 210)]
rr = [F(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(pts, pts[1:])]
chk("F mean rate 0 to 60 minutes 47/60 = 0.7833", rr[0], F(47, 60))
chk("F 60 to 90: 35/30 = 1.1667", rr[1], F(35, 30))
chk("F 90 to 120: 36/30 = 1.2", rr[2], F(36, 30))
chk("F 120 to 140: 22/20 = 1.1", rr[3], F(22, 20))
chk("F 140 to 150: 1.0", rr[4], 1)
chk("F 60 to 210 in 150 minutes, 1.0 a minute", F(210 - 60, 150), 1)
r1_a = F(75, 4) * 150 / 180
r1_b = F("18.77") * 150 / 180
chk("F 18 3/4 x 150/180 = 15.625", r1_a, F("15.625"))
chk("F 18.77 x 150/180 = 15.6417", r1_b, F("15.6417"), F("5e-5"))
chk("F printed 15.2 minus 15.625 = -0.425", F("15.2") - r1_a, F("-0.425"))
# data bound of row 1: weight 18 3/4 +- 1/8, temperatures 60 and 210 each +- 1/2 (150 +- 1)
r1l, r1h = corners2(lambda m, d: m * d / 180, [F(75, 4), F(150)], [F(1, 8), F(1)])
chk("F row 1 data range, lowest 15.417", r1l, F("15.417"), F("5e-4"))
chk("F row 1 data range, highest 15.834", r1h, F("15.834"), F("5e-4"))
truth("F the printed 15.2 lies below the data range of row 1", F("15.2") < r1l)
chk("F 15.2 lies 0.217 below the lowest corner", r1l - F("15.2"), F("0.217"), F("5e-4"))
r2 = M1 * c1 * 150 / 180
chk("F row 2: 113.13 x 0.11 x 150/180 = 10.37025", r2, F("10.37025"), F("5e-6"))
truth("F row 2 agrees with the printed 10.37 inside its half-unit 0.005", abs(r2 - F("10.37")) <= F("0.005"))
chk("F row 2 uses 12.4443 lb of water; the print has 12 1/2", M1 * c1, F("12.4443"), F("5e-5"))
truth("F 12 1/2 is inside the half-unit 1/4 of the printed fraction", abs(F(25, 2) - M1 * c1) <= F(1, 4))
r3 = F("1.21") * 150 / 180
chk("F row 3: 1.21 x 150/180 = 1.00833", r3, F("1.00833"), F("5e-6"))
truth("F row 3 agrees with the printed 1.01 inside 0.005", abs(r3 - F("1.01")) <= F("0.005"))
chk("F printed rows 15.2 + 10.37 + 1.01 = 26.58", F("15.2") + F("10.37") + F("1.01"), F("26.58"))
chk("F with 15.625: 27.005", F("15.625") + F("10.37") + F("1.01"), F("27.005"))
chk("F rows in full: 27.0036", r1_a + r2 + r3, F("27.00358"), F("5e-6"))
chk("F 27.005 minus 26.58 = 0.425", F("27.005") - F("26.58"), F("0.425"))
tl, th = corners2(lambda a, b, c: a + b + c, [F("15.2"), F("10.37"), F("1.01")], [F("0.05"), F("0.005"), F("0.005")])
chk("F half-unit of the printed total 26.58, from the three printed rows: 0.06", (th - tl) / 2, F("0.06"))
truth("F 27.005 lies outside the half-unit range of the printed rows", F("27.005") > th)
tot_lo, tot_hi = corners2(lambda m1, M, c, m3, dd: (m1 + M * c + m3) * dd / 180,
                          [F(75, 4), M1, c1, F("1.21"), F(150)], [F(1, 8), F("0.005"), F("0.00005"), F("0.005"), F(1)])
chk("F count from the printed data, lowest corner 26.711", tot_lo, F("26.711"), F("5e-4"))
chk("F count from the printed data, highest corner 27.298", tot_hi, F("27.298"), F("5e-4"))
chk("F half-width of the count 0.294", (tot_hi - tot_lo) / 2, F("0.2935"), F("5e-4"))
truth("F the printed 26.58 lies below the data range of the count", F("26.58") < tot_lo)
chk("F the printed 26.58 lies 0.131 below the lowest corner", tot_lo - F("26.58"), F("0.131"), F("5e-4"))
truth("F 27.005 lies inside the data range of the count", tot_lo <= F("27.005") <= tot_hi)
r2l, r2h = corners2(lambda M, c, dd: M * c * dd / 180, [M1, c1, F(150)], [F("0.005"), F("0.00005"), F(1)])
truth("F the printed 10.37 lies inside the data range of row 2 (10.296 to 10.445)", r2l <= F("10.37") <= r2h)
chk("F 26.58 x 180 = 4784.4 lb-degrees", F("26.58") * 180, F("4784.4"))
chk("F 27.005 x 180 = 4860.9", F("27.005") * 180, F("4860.9"))
chk("F rate 4784.4/150 = 31.896 lb-degrees a minute", F("4784.4") / 150, F("31.896"))
chk("F 26.58 / 4.83945 = 5.49: Experiment 3 count against Experiment 1 count (150 against 30 minutes: 5 times)",
    F("26.58") / (Q1 / 180), F("5.4926"), F("5e-4"))

# ---------------------------------------------------------------- G. the wax chain (p. 94 and p. 95)
chk("G 181920 x 2 1/10 = 382032", 181920 * F(21, 10), 382032)
chk("G 382032/26 = 14693 14/26", F(382032, 26), 14693 + F(14, 26))
chk("G (14693 14/26)/180 = 81.6308", (14693 + F(14, 26)) / 180, F("81.6308"), F("5e-5"))
truth("G agrees with the printed 81.631 inside the half-unit 0.0005", abs((14693 + F(14, 26)) / 180 - F("81.631")) <= F("0.0005"))
chk("G 14693/180 = 81.6278 (the printed fraction 14693/180 with the 14/26 dropped)", F(14693, 180), F("81.6278"), F("5e-5"))
chk("G 26.58 x 7000 = 186060 grains", F("26.58") * GR_AV_LB, 186060)
chk("G printed 188060 minus 186060 = 2000", 188060 - 186060, 2000)
chk("G data half-width of 26.58 x 7000, from 26.58 to 0.01 lb = 35 grains", F("0.005") * GR_AV_LB, 35)
w1 = F(188060) / F("81.631")
chk("G 188060/81.631 = 2303.8", w1, F("2303.8"), F("0.05"))
w2 = F(186060) / F("81.631")
chk("G 186060/81.631 = 2279.28", w2, F("2279.28"), F("0.005"))
w3 = F("27.005") * GR_AV_LB / F("81.631")
chk("G 27.005 x 7000/81.631 = 2315.7", w3, F("2315.7"), F("0.05"))
chk("G 2303.8 grains in ounces Troy = 4.7996 (printed 4 8/10)", F("2303.8") / GR_TROY_OZ, F("4.7996"), F("5e-5"))
chk("G 49 x 5 = 245 grains a candle in 150 minutes (printed)", 49 * 5, 245)
chk("G nine candles: 9 x 245 = 2205 (printed)", 9 * 245, 2205)
chk("G half-unit of 49 grains: 0.5 x 5 x 9 = 22.5 grains", F(1, 2) * 5 * 9, F("22.5"))
for nm, w in (("2279.28", w2), ("2303.8", F("2303.8")), ("2315.7", w3)):
    truth(f"G wax needed {nm} exceeds 2205 + 22.5", w > 2205 + F("22.5"))
chk("G candles needed 2303.8/245 = 9.403", F("2303.8") / 245, F("9.4033"), F("5e-5"))
chk("G candles needed 2279.28/245 = 9.303", w2 / 245, F("9.3032"), F("5e-5"))
chk("G 2303.8/2205 = 1.0448", F("2303.8") / 2205, F("1.0448"), F("5e-5"))
chk("G 2279.28/2205 = 1.0337", w2 / 2205, F("1.0337"), F("5e-5"))

# ---------------------------------------------------------------- H. the dust and the rate of Experiment 3 (p. 96)
chk("H 4145 grains in ounces Troy = 8.635 (printed 'about 8 2/3')", F(4145, 480), F("8.6354"), F("5e-5"))
truth("H 8 2/3 oz is 4160 grains; 4145 differs by 15 grains, inside the half-unit 1/6 oz = 80 grains",
      abs(F(26, 3) * 480 - 4145) <= F(1, 6) * 480)
rl2, rh2 = corners2(lambda m, t: m * F(1, 2) / t, [F(4145), F(5, 2)], [F(1, 2), F(1, 4)])
chk("H 4145 grains in 2 1/2 hours: per half hour from 753.5 to 921.2 (half-units 1/2 grain and 1/4 hour)", rl2, F("753.55"), F("0.05"))
chk("H highest corner", rh2, F("921.22"), F("0.05"))
truth("H the printed 824 and the computed 829 both lie inside that range", rl2 <= 824 <= rh2 and rl2 <= 829 <= rh2)
chk("H 4145/5 = 829 grains in half an hour (printed 824)", F(4145, 5), 829)
chk("H 829 - 824 = 5 grains", 829 - 824, 5)
chk("H 4145 x 2/5 ... 2 1/2 hours = 5 half hours", F(5, 2) * 2, 5)
chk("H 26.58/5 = 5.316 (printed 5.31)", F("26.58") / 5, F("5.316"))
chk("H Experiment 1: 4.83945 lb in half an hour (printed '5 lb')", Q1 / 180, F("4.83945"))
chk("H 837/829 = 1.00965", F(837, 829), F("1.00965"), F("5e-5"))
chk("H the two rates, 5.316/4.83945 = 1.0985 (printed 5.31 against 5)", F("5.316") / (Q1 / 180), F("1.0985"), F("5e-4"))

# ---------------------------------------------------------------- I. work and heat, a reconstruction (not Rumford's)
Wmu = 2 * F(math.pi) * 10000 * F(7, 8) * 960 / 12
chk("I work per unit mu_f = 1.4e6 pi = 4,398,229.7 foot-pounds ([assumption]: r = 0.875 inch)", Wmu, F("4398229.7"), F("0.1"))
chk("I 1.4e6 x pi", F(1400000) * F(math.pi), F("4398229.7"), F("0.1"))
chk("I per lb-degree: 5049.05 mu_f", Wmu / Q1, F("5049.05"), F("0.01"))
chk("I mu_f that gives 778 (a modern value; sensitivity) = 0.15409", F(778) / (Wmu / Q1), F("0.15409"), F("5e-5"))
chk("I r = 1.75 inch doubles the ratio: 10098.09", 2 * Wmu / Q1, F("10098.09"), F("0.01"))
chk("I Watt's horse, 33000 foot-pounds a minute, in 150 minutes", 33000 * 150, 4950000)

# ---------------------------------------------------------------- J. dates and ages
truth("J 25 Jan 1798 is a Thursday", date(1798, 1, 25).strftime("%A") == "Thursday")
chk("J 4 May 1797 to 25 Jan 1798", (date(1798, 1, 25) - date(1797, 5, 4)).days, 266)
chk("J 26 March 1753 to 25 Jan 1798, in days", (date(1798, 1, 25) - date(1753, 3, 26)).days, 16376)
# 26 March 1753 + 44 years = 26 March 1797; + 9 months = 26 Dec 1797; + 30 days = 25 Jan 1798: 44 y 9 m 30 d
chk("J 26 Dec 1797 to 25 Jan 1798 = 30 days", (date(1798, 1, 25) - date(1797, 12, 26)).days, 30)
chk("J 26 March 1797 to 26 Dec 1797 = 9 months (275 days)", (date(1797, 12, 26) - date(1797, 3, 26)).days, 275)
print("checks:", n_chk)
print("PASS")
