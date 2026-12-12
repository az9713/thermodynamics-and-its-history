# code/ch05/ep51_numbers.py -- every number printed in episode 5.1 (Cavendish 1766, Part I) that is not a printed number of a source.
# Data are typed inline from EVIDENCE.md REPORT 10.1 (page map pp. 141 to 159) and LEDGER.md (L-C5, L-V5-31); exact fractions where the
# source prints fractions. Run from ROOT:  python -X utf8 code/ch05/ep51_numbers.py     (prints PASS at the end)
# Sections: A units and the dates; B the bladder; C the loss of weight; D the premise on d_a; E the join with chapter 4; F the life.
import datetime
import math
from datetime import date
from fractions import Fraction as F

N_CHECKS = 0


FAILS = []


def check(cond, label):
    global N_CHECKS
    if not cond:
        FAILS.append(label)
        print("FAILED: " + label)
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def section(t):
    print("\n== " + t + " ==")


def age(b, d):
    y = d.year - b.year
    m = d.month - b.month
    dd = d.day - b.day
    if dd < 0:
        m -= 1
        dd += (d.replace(day=1) - datetime.timedelta(days=1)).day
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


def wd(d):
    return d.strftime("%A")


D = date

# ------------------------------------------------------------------------------------------------ A
section("A. Units and the dates of the paper (5.19)")
OM = 480                                            # grain measures in an ounce measure (p. 143: the volume of 480 grains Troy of water)
check(80 * OM == 38400 and 100 * OM == 48000 and 192 * OM == 92160, "80, 100, 192 ounce measures = 38 400, 48 000, 92 160 grain measures")
# yields (p. 144 to 145): per ounce of metal (480 grains) 356, 412, 202 ounce measures = per grain 356, 412, 202 grain measures
for nm, om in (("zinc", 356), ("iron", 412), ("tin", 202)):
    check(F(om * OM, 480) == om, "%s: %d grain measures per grain" % (nm, om))
print("254 grains of zinc yield 254 x 356 =", 254 * 356, "grain measures =", F(254 * 356, 480), "ounce measures = %.2f" % (254 * 356 / 480))
check(254 * 356 == 90424, "254 x 356 = 90 424 (printed 90427)")
rec, r1, r2, r3 = D(1766, 5, 12), D(1766, 5, 29), D(1766, 11, 6), D(1766, 11, 13)
print("weekdays: receipt %s; readings %s, %s, %s" % (wd(rec), wd(r1), wd(r2), wd(r3)))
check([wd(rec), wd(r1), wd(r2), wd(r3)] == ["Monday", "Thursday", "Thursday", "Thursday"], "12 May 1766 Monday; 29 May, 6 Nov., 13 Nov. Thursdays")
check((r1 - rec).days == 17 and (r2 - r1).days == 161 and (r3 - r2).days == 7, "17, 161 and 7 days between the dates")
check((r3 - rec).days == 185, "12 May to 13 Nov. 1766 = 185 days")
check(184 - 141 + 1 == 44, "pp. 141 to 184 = 44 printed pages (the manuscript L&P/4/334: 33 pages)")
check(D(1766, 5, 21).strftime("%A") == "Wednesday", "21 May 1766 (the receipt of article XX) was a Wednesday")

# ------------------------------------------------------------------------------------------------ B
section("B. The bladder (5.1) to (5.7)")
V = 80 * OM
gains = [F(40) + F(3, 4), F(40) + F(1, 2), F(41) + F(1, 2), F(41)]
mean = sum(gains) / 4
check(mean == F(655, 16), "mean of the four gains = 655/16 = 40.9375")
print("four gains:", [float(x) for x in gains], "mean", float(mean))


def bl(V_, d_, db):
    wa = F(V_) / d_
    wg = wa - db
    return wa, wg, F(V_) / wg, wa / wg


for d_, Np, Ncp in ((F(800), 5490, "near 7"), (F(850), 9200, "10 8/10")):
    wa, wg, N, Nc = bl(V, d_, F(41))
    print("d_a = %s: w_a = %.4f  w_g = %.4f  N = %.2f (printed %s)  N_c = %.3f (printed %s)" % (d_, float(wa), float(wg), float(N), Np, float(Nc), Ncp))
wa8, wg8, N8, Nc8 = bl(V, F(800), F(41))
wa85, wg85, N85, Nc85 = bl(V, F(850), F(41))
check(wa8 == 48 and wg8 == 7 and close(N8, 5485.71, 0.005) and close(Nc8, 6.857, 0.0005), "d = 800 results")
check(close(wa85, 45.1765, 5e-5) and close(wg85, 4.1765, 5e-5) and close(N85, 9194.37, 0.005) and close(Nc85, 10.817, 0.0005), "d = 850 results")
check(round(float(N8), -1) == 5490 and round(float(N85), -2) == 9200, "printed values are N rounded to 10 and to 100")
check(close(N85 / N8, 1.676, 0.0005), "ratio of the two N is 1.676")
# a change of 6.25 per cent in d_a gives 67.6 per cent in N; elasticities N_c
check(close(N85 / N8 - 1, 0.676, 0.0005), "N rises by 67.6 per cent for d_a +6.25 per cent")
print("sensitivities: 1/w_g = %.4f (d=800), %.4f (d=850); elasticity N_c = %.3f, %.3f" % (float(1 / wg8), float(1 / wg85), float(Nc8), float(Nc85)))
check(close(1 / wg8, 0.14286, 1e-5) and close(1 / wg85, 0.23944, 1e-5), "one grain of Delta_b moves N by 14.3 and 23.9 per cent")
_, wgm, Nm, Ncm = bl(V, F(800), mean)
check(close(wgm, 7.0625, 1e-9) and close(Nm, 5437.17, 0.005) and close((N8 - Nm) / N8, 0.00885, 5e-5), "with the mean 40.9375: w_g = 7.0625, N = 5437.17, 0.88 per cent below")
print("with the mean: N = %.2f, N_c = %.3f" % (float(Nm), float(Ncm)))
sd = math.sqrt(float(sum((x - mean) ** 2 for x in gains) / 3))
se = sd / 2
print("method (b): SD = %.4f, SE = %.4f, SE/w_g = %.4f" % (sd, se, se / 7))
check(close(sd, 0.4270, 5e-5) and close(se, 0.2135, 5e-5) and close(se / 7, 0.0305, 5e-5), "SD 0.4270, SE 0.2135, SE over w_g 3.05 per cent")
# N bounds from the SE: Delta_b = 40.9375 +- 0.2135
lo = V / (48 - (float(mean) - se))
hi = V / (48 - (float(mean) + se))
print("N from Delta_b = mean +- SE: %.1f to %.1f" % (lo, hi))
check(lo < Nm < hi and close(lo, 5277.6, 0.1) and close(hi, 5606.6, 0.1), "N from 5277.6 to 5606.6 for Delta_b = 40.9375 +- 0.2135")
# method (d): the printed 41 within 1/4 grain of the mean (halves and quarters printed)
check(abs(mean - 41) < F(1, 4), "the printed 41 lies within 1/4 grain of the mean")
# the largest and smallest gain
check(max(gains) - min(gains) == 1, "the four gains span 1 grain (40 1/2 to 41 1/2)")
for g in (min(gains), max(gains)):
    print("Delta_b = %s: N = %.1f" % (g, float(bl(V, F(800), g)[2])))
# air weight 48 grains: 38 400 gm of common air at 1/800 of water
check(F(38400, 800) == 48, "38 400 / 800 = 48")
# the bladder weighs 41 grains of a total whose size is not printed: a bladder of 100 ounce measures

# ------------------------------------------------------------------------------------------------ C
section("C. The loss of weight (5.8) to (5.14), (5.18)")
Nbar = F(8760)
trials = [  # name, metal grains, yield per grain, loss, empty space, printed correction, printed G, printed N
    ("zinc 1", F(254), 356, F(47, 4), 980, F(1), F(43, 4), 8410),
    ("zinc 2 (spirit of salt)", F(244), 356, F(43, 4), 914, F(1), F(39, 4), 8910),
    ("iron", F(501, 2), 412, F(13), 1420, F(13) - F(91, 8), F(91, 8), 8973),
    ("tin", F(607), 202, F(59, 4), 873, F(1), F(55, 4), 8918),
]
out = {}
for nm, m0, y, ell, Ve, cp, Gp, Np in trials:
    eps = F(Ve) * (F(1, 800) - 1 / Nbar)
    my = m0 * y
    Nc = my / Gp
    out[nm] = (eps, my, Nc)
    print("%-24s m0 y = %-8s eps = %.4f (printed %s)  G = %s  N = %.2f (printed %d)  N_c = %.3f  metal/G = %.2f"
          % (nm, my, float(eps), cp, Gp, float(Nc), Np, float(Nc / 800), float(m0 / Gp)))
    check(ell - cp == Gp, nm + ": printed loss less printed correction is the printed G")
check(close(out["zinc 1"][2], 8411.53, 0.005) and close(F(90427) / F(43, 4), 8411.81, 0.005), "zinc 1: 8411.53 (with 90427: 8411.81)")
check(close(out["zinc 1"][2] / 800, 10.514, 0.0005), "N_c of zinc 1 = 10.514")
check(close(out["zinc 2 (spirit of salt)"][2], 8909.13, 0.005), "zinc 2: 8909.13")
check(close(out["iron"][2], 9073.05, 0.005) and out["iron"][1] == 103206, "iron: 103 206 / 11.375 = 9073.05")
check(close(out["tin"][2], 8917.38, 0.005) and out["tin"][1] == 122614, "tin: 122 614 / 13.75 = 8917.38")
check([round(float(out[k][0]), 3) for k in out] == [1.113, 1.038, 1.613, 0.992], "corrections 1.113, 1.038, 1.613, 0.992")
check(close(F(254) / F(43, 4), 23.628, 5e-4) and close(F(501, 2) / F(91, 8), 22.022, 5e-4) and close(F(607) / F(55, 4), 44.145, 5e-4), "metal per air 23.63, 22.02, 44.15")
check(close(out["zinc 1"][0] - 1, 0.113, 5e-4), "zinc 1: the printed 1 grain is 0.113 grain below the computed correction")
check(close((out["zinc 1"][0] - 1) / F(43, 4), 0.0105, 5e-5), "0.113 grain is 1.05 per cent of 10.75")
# the correction computed with N = 8411 (Cavendish's own check) gives 1.11
check(close(980 * (F(1, 800) - F(1, 8410)), 1.1085, 5e-4), "980 (1/800 - 1/8410) = 1.1085")
printed = [8410, 8300, 8910, 9030, 8973, 8918]
m6 = F(sum(printed), 6)
m6b = F(sum(printed) - 8973 + 9073, 6)
check(close(m6, 8756.83, 0.005) and close(m6b, 8773.5, 0.005), "means 8756.83 and 8773.50")
sd6 = math.sqrt(float(sum((F(x) - m6) ** 2 for x in printed) / 5))
print("six: SD %.2f, SE %.2f (%.2f per cent), spread %d = %.2f per cent, N_c of the mean %.3f" % (sd6, sd6 / math.sqrt(6), 100 * sd6 / math.sqrt(6) / float(m6), max(printed) - min(printed), 100 * 730 / float(m6), float(m6) / 800))
check(close(sd6, 316.16, 0.005) and close(sd6 / math.sqrt(6), 129.07, 0.005) and close(730 / m6, 0.0834, 5e-5), "SD 316.16, SE 129.07, spread 8.34 per cent")
check(close(m6 / 800, 10.946, 5e-4) and close(8760 / 800, 10.95, 5e-3), "N_c of the mean 10.95 and of 8760 is 10.95")
sd5 = math.sqrt(float(sum((F(x) - F(sum(printed) - 8973, 5)) ** 2 for x in printed if x != 8973) / 4))
print("five without the iron: mean %.2f SD %.2f" % (float(F(sum(printed) - 8973, 5)), sd5))
# range of the yield state: 356 per grain at 50 deg and 30 in. (p. 145); the bladder day was 29 3/4 in.
print("30 / 29.75 = %.5f  (volume correction if the loss trial was at 29 3/4 in.)" % (30 / 29.75))
check(close(F(30) / F(119, 4), 1.00840, 5e-5), "30 / 29 3/4 = 1.0084")
# the metal weights over the air: phlogiston reading (5.17)
print("fractions of the metal weight that the air has: zinc %.4f  iron %.4f  tin %.4f" % (10.75 / 254, 11.375 / 250.5, 13.75 / 607))
check(close(10.75 / 254, 0.04232, 5e-6) and close(11.375 / 250.5, 0.04541, 5e-6) and close(13.75 / 607, 0.02265, 5e-6), "air over metal 0.0423, 0.0454, 0.0227")
# moisture trial (p. 157)
moist = 1 + 248 * (F(1, 800) - F(1, 7840))
check(close(moist, 1.2784, 5e-5), "moisture 1 + 248 (1/800 - 1/7840) = 1.278 (printed 1 1/4)")
check(close(F(92160) / F(47, 4), 7843.4, 0.05) and close(F(92160) / 8760 + F(5, 4), 11.77, 0.005), "92160/11.75 = 7843; 92160/8760 + 1.25 = 11.77")
check(close(F(5, 4) / F(47, 4), 0.10638, 5e-6) and close(F(47, 4) / F(5, 4), 9.4, 0.005), "moisture fraction 1/9.4")
check(close(F(5, 4) / 92160, 1.3563e-5, 5e-9), "moisture per grain measure 1.356e-5 grain")
check(close(F(21, 2) + F(5, 4), 11.75, 1e-12), "10 1/2 + 1 1/4 = 11 3/4")

# ------------------------------------------------------------------------------------------------ D
section("C2. The two methods against each other (5.20) and the bounds of the loss trial (5.13)")
# (5.20): the d_a at which the bladder gives the result of the loss method: N = V d/(V - Delta d)  =>  d = N V/(V + Delta N)
Nloss = F(90424) / F(43, 4)
d_star = Nloss * V / (V + 41 * Nloss)
print("d_a that makes the bladder agree with the zinc loss trial: %.3f ; N_c = %.3f" % (float(d_star), float(Nloss / d_star)))
wa_s, wg_s, N_s, Nc_s = bl(V, d_star, F(41))
check(close(N_s, Nloss, 1e-6), "the bladder at d_star gives N = 8411.53")
check(close(d_star, 842.749, 5e-3) and close(Nloss / d_star, 9.981, 5e-3), "d_star = 842.75 (between 800 and 850); N_c = 9.98")
print("d_star = %.4f" % float(d_star))
# method (d) on the loss: the printed unit is 1/4 grain, so G = 10 3/4 +- 1/8
lo_G = F(90424) / (F(43, 4) + F(1, 8))
hi_G = F(90424) / (F(43, 4) - F(1, 8))
print("loss method, G = 10 3/4 +- 1/8: N from %.1f to %.1f ; relative %.4f" % (float(lo_G), float(hi_G), float(F(1, 8) / F(43, 4))))
check(close(F(1, 8) / F(43, 4), 0.011628, 5e-7) and close(lo_G, 8314.9, 0.1) and close(hi_G, 8510.5, 0.1), "N from 8314.9 to 8510.5 for G +- 1/8 grain (1.16 per cent)")
check(close(F(47, 4) / 11930, 0.00098491, 5e-9) and close(F(1, 4) / 11930, 2.0955e-5, 5e-9), "the loss is 0.098 per cent of the 11 930 grains; the printed 1/4 grain is 2.1 parts in 100 000 of the load")
check(close(F(1, 4) / F(47, 4), 0.021277, 5e-7), "a quarter of a grain is 2.1 per cent of the loss 11 3/4")
check(close(F(90424) / (F(43, 4) + 1), 7695.7, 0.1), "one more grain in the correction would give 7695.7")
check(close(F(30) / F(119, 4) * Nloss - Nloss, 70.69, 0.05), "if the volume were at 29 3/4 in. instead of 30 in., N would rise by 70.7")
print("N bladder(800)/N loss = %.4f ; N bladder(850)/N loss = %.4f" % (float(N8 / Nloss), float(N85 / Nloss)))
check(close(N8 / Nloss, 0.6522, 5e-4) and close(N85 / Nloss, 1.0931, 5e-4), "5485.7 is 0.652 of 8411.5; 9194.4 is 1.093 of it")

# the numbers of the prose of 5.1 that the sections above do not print
check(close(F(980, 800), 1.225, 1e-9) and close(F(980) / Nloss, 0.1165, 5e-5), "V_e/d_a = 1.225 and V_e/N = 0.1165 for the zinc trial")
check(close(F(103206) / F(23, 2), 8974.4, 0.05), "iron with 11 1/2 grains: 8974.4")
check(close(1 - N8 / Nloss, 0.3478, 5e-5) and close((1 - N8 / Nloss) / F(305, 10000), 11.4, 0.05), "the bladder result at 800 is 34.8 per cent below the loss result")
check(close((1 - N8 / Nloss) / (F(1, 8) / F(43, 4)), 29.9, 0.1), "34.8 per cent is 30 times 1.16 per cent")
check(close(d_star / 800, 1.0534, 5e-5), "d_star is 5.3 per cent above 800")
check(close(F(90424) / (F(43, 4) + 1) / Nloss, 0.9149, 5e-5), "without the correction N = 7695.7 is 8.5 per cent below 8411.53")
check(close(F(103206) / F(91, 8) - F(8973), 100.05, 5e-3) and close(m6b - m6, 16.67, 5e-3), "iron 100.05 above the print; the mean 16.67 above")
check(1789 - 1766 == 23, "the letter to Darwin is 23 years after the paper")
check(close(F(119, 4) / F(59, 2), 1.008475, 5e-7) and close(F(119, 4) / F(59, 2) * F(1024, 1000) * 800, 826.14, 0.005), "29 3/4 over 29 1/2 = 1.008475; 800 x 1.008475 x 1.024 = 826.14")
check(close(F(798) - F(800) / (1 + F(5, 500)), 5.92, 5e-3) and close((F(798) - F(800) / (1 + F(5, 500))) / (F(800) / (1 + F(5, 500))), 0.00747, 5e-6), "798 less 792.08 = 5.92, 0.75 per cent")
check(close(F(800) * F(15, 14) / 850, 1.0084, 5e-5), "857.14 over 850 = 1.0084")
check(close(F(8410, 1800), 4.672, 5e-4), "inflammable air by the loss, 8410, over steam, 1800: 4.67")

check(close(248 * (F(1, 800) - F(1, 7840)), 0.2784, 5e-5) and close(F(92160, 8760), 10.52, 5e-3), "moisture trial: 248 (1/800 - 1/7840) = 0.2784; 92160/8760 = 10.52")
check(round(float(F(38400, 850)), 2) == 45.18 and round(float(F(38400, 850) - 41), 2) == 4.18 and round(float(N85)) == 9194, "45.18, 4.18 and 9194 are the rounded values of section B")
check(close(F(800) * F(15, 14) / 850 - 1, 0.0084, 5e-5), "857.14 is 0.84 per cent above 850")

section("D. The premise d_a (5.15), (5.16)")
d62 = F(800) * F(119, 4) / F(59, 2) * (1 + F(12, 500))
check(close(d62, 826.1424, 5e-4), "d_a(62, 29 1/2) = 826.142")
check(close(F(800) / (1 + F(5, 500)), 792.08, 0.005), "800 moved to 45 deg by 1/500 per degree: 792.08 (the printed Peru figure is 798)")
check(close(F(800) * F(15, 14), 857.14, 0.005), "800 x 15/14 = 857.14")
print("Hawksbee 850 over 800 = %.4f; the footnote's 857 against 850: %.4f" % (850 / 800, 857.14 / 850))
check(close(F(850, 800), 1.0625, 1e-12), "850/800 = 1.0625")
# mean of N_c of the printed pair: 10.817 / 6.857 = 1.577
check(close(Nc85 / Nc8, 1.5775, 5e-4), "N_c at 850 over N_c at 800 = 1.577")
# the weight of the exhausted air is little more than 50 grains: at 800, a volume of 50 grains of air = 40 000 gm of water
check(50 * 800 == 40000, "50 grains of air at 1/800 fill 40 000 grain measures")

# ------------------------------------------------------------------------------------------------ E
section("E. The join with chapter 4: numbers of the same kind")
check(close(F(8410, 1800), 4.672, 5e-4), "8410 / 1800 = 4.672")
check(close(F(1800, 800), 2.25, 1e-12), "1800 / 800 = 2.25")
check(close(F(8410) / F(5490), 1.5319, 5e-5), "the two methods: 8410 / 5490 = 1.532")
check(close(F(9200) / F(8410), 1.0939, 5e-5), "9200 / 8410 = 1.094")
print("8410/5490 = %.3f; 9200/8410 = %.3f; 5486/8412 = %.3f" % (8410 / 5490, 9200 / 8410, 5485.71 / 8411.53))
check(close(F(38400, 7) / (F(90424) / F(43, 4)), 0.6521, 5e-4), "N(bladder, 800) over N(loss, zinc) = 0.652")

# ------------------------------------------------------------------------------------------------ F
section("F. The life of Cavendish (ages, weekdays)")
b = D(1731, 10, 10)
d_end = D(1810, 2, 24)
# 24 Nov 1749 is an English date before 14 Sep 1752: Old Style (Wilson prints no style); New Style it is 5 Dec 1749 (11 days later)
check(D(1749, 11, 24) + datetime.timedelta(days=11) == D(1749, 12, 5), "24 Nov 1749 OS = 5 Dec 1749 NS")
rows = [("Peterhouse entry 24 Nov 1749 OS = 5 Dec 1749 NS", D(1749, 12, 5), (18, 1, 25)),
        ("Peterhouse exit 23 Feb 1753", D(1753, 2, 23), (21, 4, 13)),
        ("thermometer note 12 Apr 1757", D(1757, 4, 12), (25, 6, 2)),
        ("receipt 12 May 1766", rec, (34, 7, 2)),
        ("reading 29 May 1766", r1, None), ("reading 6 Nov 1766", r2, None), ("reading 13 Nov 1766", r3, None),
        ("death 24 Feb 1810", d_end, (78, 4, 14))]
for nm, dt, exp in rows:
    a = age(b, dt)
    print("%-32s %-10s age %s" % (nm, wd(dt), a))
    if exp:
        check(a == exp, nm + " age " + str(exp))
check(age(D(1749, 12, 5), D(1753, 2, 23)) == (3, 2, 18), "Peterhouse residence from 5 Dec 1749 NS: 3 y 2 m 18 d")
check(wd(D(1749, 12, 5)) == "Friday", "5 Dec 1749 NS was a Friday")
# if the printed 24 Nov 1749 were New Style (the value of the text in brackets)
check(age(D(1749, 11, 24), D(1753, 2, 23)) == (3, 2, 30), "if NS: Peterhouse residence 3 y 2 m 30 d")
check(age(b, D(1749, 11, 24)) == (18, 1, 14) and wd(D(1749, 11, 24)) == "Monday", "if NS: age 18 y 1 m 14 d, a Monday")
check(wd(D(1757, 4, 12)) == "Tuesday", "12 Apr 1757 was a Tuesday")
check(wd(d_end) == "Saturday", "24 Feb 1810 was a Saturday")
check(age(b, D(1766, 11, 13)) == (35, 1, 3), "age at 13 Nov 1766: 35 y 1 m 3 d")
check(1810 - 1731 == 79 and (1766 - 1731) == 35, "the 79th year; 35 years from birth year to paper year")
check(1766 - 1760 == 6 and 1783 - 1766 == 17, "6 years from the Royal Society to the paper; 17 years from the paper to the father's death")
# the 10-year blank of Wilson p. 18: 1753 to 1763
check(1763 - 1753 == 10, "Wilson: a blank for the next ten years, 1753 to 1763")
# Old Style note: 10 Oct 1731 printed with no style; if Old Style it is 21 Oct New Style and the age at death is 78 y 4 m 3 d
check(age(D(1731, 10, 21), d_end) == (78, 4, 3), "if OS: age at death 78 y 4 m 3 d")
check(D(1731, 10, 10) + datetime.timedelta(days=11) == D(1731, 10, 21), "11 days")

print("\nep51_numbers.py: %d checks" % N_CHECKS)
assert not FAILS, FAILS
print("PASS")
