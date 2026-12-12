# code/ch05/units.py -- every number that ch05/CH05-FRAME.md fixes and that is not a printed number of a
# source, checked by assertion. Exact arithmetic with fractions.Fraction where the sources print
# fractions; SymPy where the frame fixes a derivation; float only for logarithms-free ratios shown
# in per cent (marked) and for modern constants (marked [assumption]).
# Data are typed inline from EVIDENCE.md Part 10 (REPORT 10.1 Cavendish, 10.2 Lavoisier sealed tin,
# 10.3 the new air, 10.4 lives) and LEDGER.md (chapter 5: tables from line 4890, 5209, 5538, 5571).
# The step 6 scripts (code/ch05/step6-checks/) were read; their data are retyped here, nothing is imported.
# Decimal comma: Lavoisier prints "0,27"; this script and the frame write the decimal point in the working.
# Run from ROOT:  python -X utf8 code/ch05/units.py      (prints PASS at the end)
import datetime
from datetime import date
from fractions import Fraction as F

import sympy as sp

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


def fr(x):
    return float(x)


def section(title):
    print("\n== " + title + " ==")


D = date


def age(b, d):
    """completed years, months, days from b to d"""
    y = d.year - b.year
    m = d.month - b.month
    dd = d.day - b.day
    if dd < 0:
        m -= 1
        # days in the month before d's month
        prev_end = d.replace(day=1) - datetime.timedelta(days=1)
        dd += prev_end.day
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


def weekday(d):
    return d.strftime("%A")


def easter(y):
    """Gregorian Easter (anonymous algorithm)"""
    a = y % 19
    b, c = divmod(y, 100)
    dd, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - dd - g + 15) % 30
    i, k = divmod(c, 4)
    l_ = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l_) // 451
    month, day = divmod(h + l_ - 7 * m + 114, 31)
    return date(y, month, day + 1)


# =====================================================================================
section("0. Units, scales and modern end checks [assumption] where marked")
# Troy: 1 oz = 480 grains (chapter 1 (1.101): the book's [assumption]; Cavendish p. 143 defines the measures by it).
OZ_TROY = 480
# Cavendish p. 143 (IMG): "ounce measure" = the volume of one ounce Troy of water; "grain measure" = of one grain.
OM = 480                      # grain measures in an ounce measure
check(OM == OZ_TROY, "1 ounce measure = 480 grain measures (the volume of 480 grains of water)")
# Yields per ounce of metal (p. 144): 356, 412, 202 ounce measures per ounce of metal (480 grains)
# = the same numbers of grain measures per grain of metal.
for name, om_per_oz in (("zinc", 356), ("iron", 412), ("tin", 202)):
    check(F(om_per_oz * OM, OZ_TROY) == om_per_oz, "%s: %d ounce measures per ounce = %d grain measures per grain" % (name, om_per_oz, om_per_oz))
# Poids de marc: 1 once = 8 gros, 1 gros = 72 grains (implied by the printed carries; not printed). 1 once = 576 grains.
GROS = 72
ONCE = 8 * GROS
check(ONCE == 576, "1 once = 8 gros = 576 grains (poids de marc) [assumption: implied by carries, tested in section 4]")
LIVRE = 16 * ONCE            # [assumption] 1 livre = 16 onces; not printed in the sources used
check(LIVRE == 9216, "1 livre = 16 onces = 9216 grains [assumption: poids de marc; the sources of the chapter print no livre ratio]")
# Rey 1630 (reprint 1777): tin 2 livres 6 onces gains to 2 livres 13 onces: the livre of 16 onces is the book's assumption.
rey_before = 2 * 16 + 6
rey_after = 2 * 16 + 13
check(rey_before == 38 and rey_after == 45 and rey_after - rey_before == 7, "Rey: 38 onces to 45 onces, gain 7 onces")
check(close(F(7, 38), 0.1842, 0.0001), "Rey: 7/38 = 0.1842 (open vessel; not a sealed weighing)")
# Modern values [assumption], each with its reference. Used only for end checks, never for a printed value.
PIED_ROI_MM = F("324.8394")                 # pied du roi, 12 pouces [assumption: modern metrology reference]
POUCE_MM = PIED_ROI_MM / 12                 # 27.07 mm
LIVRE_PARIS_G = F("489.5058")               # livre de Paris, poids de marc [assumption]
GRAIN_PARIS_MG = LIVRE_PARIS_G * 1000 / LIVRE   # 53.12 mg
GRAIN_TROY_MG = F("64.79891")               # troy grain [assumption: 1959 international pound definitions]
POUCE3_CM3 = (POUCE_MM / 10) ** 3
print("pouce = %.3f mm; pouce cube = %.3f cm3; grain de Paris = %.3f mg; troy grain = %.3f mg [assumption]"
      % (fr(POUCE_MM), fr(POUCE3_CM3), fr(GRAIN_PARIS_MG), fr(GRAIN_TROY_MG)))
check(close(POUCE_MM, 27.07, 0.001), "1 pouce = 27.07 mm")
check(close(GRAIN_PARIS_MG, 53.12, 0.01), "1 grain of the poids de marc = 53.12 mg (53.115)")
check(close(GRAIN_TROY_MG / GRAIN_PARIS_MG, 1.2198, 0.0005), "troy grain / Paris grain = 1.220")
# Modern weight of a cubic pouce of dry air at 0 C and 101.325 kPa: 1.2929 kg/m3 ; at 20 C: 1.2041 kg/m3 [assumption]
for T, rho in (("0 C", F("1.2929")), ("20 C", F("1.2041"))):
    gr_per_po3 = rho / 1000 * POUCE3_CM3 / (GRAIN_PARIS_MG / 1000)    # kg/m3 = g/L = 1e-3 g/cm3
    print("air at %s: %.4f grain de Paris per pouce cube [assumption: %s kg/m3]" % (T, fr(gr_per_po3), rho))
    if T == "0 C":
        check(close(gr_per_po3, 0.4829, 0.0005), "modern air at 0 C: 0.4829 grain per pouce cube (Lavoisier prints 0,48)")
    else:
        check(close(gr_per_po3, 0.4496, 0.0005), "modern air at 20 C: 0.4496 grain per pouce cube")
RHO_AIR_0C_PER_PO3 = F("1.2929") / 1000 * POUCE3_CM3 / (GRAIN_PARIS_MG / 1000)
# Modern molar masses [assumption] for the ratio of gas weights at equal volume (ideal gas, equal T and p).
M_AIR, M_H2, M_CO2 = F("28.9647"), F("2.016"), F("44.01")
print("modern: air/H2 = %.2f; CO2/air = %.3f [assumption: molar masses 28.9647, 2.016, 44.01]" % (fr(M_AIR / M_H2), fr(M_CO2 / M_AIR)))
check(close(M_AIR / M_H2, 14.37, 0.01), "modern: H2 is 14.37 times lighter than air")
check(close(M_CO2 / M_AIR, 1.5194, 0.0005), "modern: CO2 is 1.519 times heavier than air")
# Calendar: Old Style is 11 days behind New Style from 1 March 1700 to 13 September 1752 (Gregorian from 14 September 1752 in England).
OS_TO_NS = datetime.timedelta(days=11)
check(date(1733, 3, 13) + OS_TO_NS == date(1733, 3, 24), "13 March 1733 OS = 24 March 1733 NS (Priestley's birth)")
check(date(1749, 11, 24) + OS_TO_NS == date(1749, 12, 5), "24 November 1749 OS = 5 December 1749 NS (Cavendish's admission at Peterhouse)")

# =====================================================================================
section("1. Episode 5.1: Cavendish 1766, Part I (inflammable air)")
# 1a. Bladder (pp. 151 to 152): 80 ounce measures; the emptied bladder is heavier than the full one by Delta_b grains.
Vb = 80 * OM
check(Vb == 38400, "80 ounce measures = 38 400 grain measures")
bl = [F(40) + F(3, 4), F(40) + F(1, 2), F(41) + F(1, 2), F(41)]
bl_mean = sum(bl) / 4
check(bl_mean == F(655, 16) and close(bl_mean, 40.9375, 1e-12), "bladder mean of four trials = 655/16 = 40.9375 (printed '41')")
# measurement equation, SymPy: w_g = w_a - Delta_b ; w_a = V/d ; N = V/w_g ; Nc = w_a/w_g
Vs, ds, Db, wg, wa, Ns = sp.symbols("V d_a Delta_b w_g w_a N", positive=True)
sol = sp.solve([sp.Eq(wa, Vs / ds), sp.Eq(wg, wa - Db)], [wg, wa], dict=True)[0]
check(sp.simplify(sol[wg] - (Vs / ds - Db)) == 0, "w_g = V/d_a - Delta_b")
N_expr = Vs / sol[wg]
Nc_expr = sol[wa] / sol[wg]
check(sp.simplify(Nc_expr - N_expr / ds) == 0, "N_c = N/d_a")
sens = sp.simplify(sp.diff(sp.log(N_expr), Db))
check(sp.simplify(sens - 1 / (Vs / ds - Db)) == 0, "d ln N / d Delta_b = 1 / w_g")


def bladder(V, d, Delta_b):
    wa_ = F(V) / d
    wg_ = wa_ - Delta_b
    return wa_, wg_, F(V) / wg_, wa_ / wg_


for d_air, Nprint, Ncprint in ((F(800), 5490, F(7)), (F(850), 9200, F(108, 10))):
    wa_, wg_, N_, Nc_ = bladder(Vb, d_air, F(41))
    print("d_a = %s: w_a = %.4f, w_g = %.4f, N = %.2f, N_c = %.3f (printed %s and %s)" % (d_air, fr(wa_), fr(wg_), fr(N_), fr(Nc_), Nprint, Ncprint))
wa8, wg8, N8, Nc8 = bladder(Vb, F(800), F(41))
check(wa8 == 48 and wg8 == 7 and close(N8, 5485.71, 0.01) and close(Nc8, 6.857, 0.001), "d = 800: 48 - 41 = 7 grains; N = 5485.71; N_c = 6.857")
wa85, wg85, N85, Nc85 = bladder(Vb, F(850), F(41))
check(close(wa85, 45.1765, 0.0001) and close(wg85, 4.1765, 0.0001) and close(N85, 9194.37, 0.01) and close(Nc85, 10.8169, 0.0001), "d = 850: 45.1765 - 41 = 4.1765; N = 9194.4; N_c = 10.817")
check(round(float(N8), -1) == 5490 and round(float(N85), -2) == 9200, "printed 5490 and 9200 are N rounded to 10 and 100")
check(close(1 / wg8, 0.14286, 0.00001) and close(1 / wg85, 0.23944, 0.00001), "one grain of Delta_b moves N by 14.3 per cent (d = 800) and 23.9 per cent (d = 850)")
check(close(N85 / N8, 1.6760, 0.0005), "N at d = 850 over N at d = 800 = 1.676")
_, wgm, Nm, _ = bladder(Vb, F(800), bl_mean)
check(close(wgm, 7.0625, 1e-9) and close(Nm, 5437.0, 0.5), "with the mean 40.9375 instead of 41: w_g = 7.0625, N = 5437.0 (0.9 per cent below 5485.7)")
check(close((N8 - Nm) / N8, 0.00884, 0.0001), "difference 0.88 per cent")
# method (b): scatter of the four printed bladder gains (modern estimate from the reported values)
import math
sd_bl = math.sqrt(float(sum((x - bl_mean) ** 2 for x in bl) / 3))
se_bl = sd_bl / 2
print("bladder gains: SD = %.4f, SE of the mean = %.4f grain; SE/w_g = %.4f" % (sd_bl, se_bl, se_bl / float(wg8)))
check(close(sd_bl, 0.4270, 0.0005) and close(se_bl, 0.2135, 0.0005), "four bladder gains: SD 0.427, SE of the mean 0.2135 grain")
check(close(se_bl / float(wg8), 0.0305, 0.0001), "SE of the mean moves w_g (7.0 grains) by 3.05 per cent, so N by 3.05 per cent at d = 800")
# method (d) on the bladder: half of the last printed unit (1/4 grain on 40 3/4; 1/2 grain on 41, 40 1/2 and 41 1/2 are halves: 1/4)
check(bl_mean - F(1, 4) < 41 < bl_mean + F(1, 4), "the printed mean 41 lies within 1/4 grain of 40.9375")
# 1b. Common air density rule d_a(T, B) (p. 151 footnote: 800 at 50 deg and 29 3/4 in.; expansion 1/500 per degree, p. 152):
#     the rule d = 800 (B0/B) (1 + (T - 50)/500) reproduces the 826 of p. 180 (62 deg, 29 1/2 in.).  Reconstruction by this book.
def d_air(T, B):
    return F(800) * (F(119, 4) / B) * (1 + F(T - 50, 500))


check(close(d_air(62, F(59, 2)), 826.1, 0.05), "d_a(62 deg, 29 1/2 in) = 826.1 (printed 826)")
check(d_air(50, F(119, 4)) == 800, "d_a(50 deg, 29 3/4 in) = 800")
# 1c. Loss of weight of a closed apparatus (Fig. 4, pp. 153 to 155). Bookkeeping, SymPy.
B0, Ve, ell, G, Nn, da = sp.symbols("B_0 V_e ell G N d_a", positive=True)
before = B0 + Ve / da          # solids and liquids plus common air in the empty space
after = B0 - G + Ve / Nn       # the gas G left the solids; V_e/N of it stays in the empty space
check(sp.simplify(sp.solve(sp.Eq(before - after, ell), G)[0] - (ell - Ve * (1 / da - 1 / Nn))) == 0, "G = ell - V_e (1/d_a - 1/N)")


def space_corr(Ve_, N_, d_=F(800)):
    return F(Ve_) * (1 / d_ - 1 / F(N_))


# (metal, grains of metal m, yield y per grain, loss ell, space V_e, printed correction, printed G, printed N)
trials = [
    ("zinc 1", F(254), 356, F(47, 4), 980, F(1), F(43, 4), F(8410)),
    ("zinc 2 (spirit of salt)", F(244), 356, F(43, 4), 914, F(1), F(39, 4), F(8910)),
    ("iron", F(501, 2), 412, F(13), 1420, F(13) - F(91, 8), F(91, 8), F(8973)),
    ("tin", F(607), 202, F(59, 4), 873, F(1), F(55, 4), F(8918)),
]
Nbar = F(8760)
for nm, m, y, ell_, Ve_, corr_pr, G_pr, N_pr in trials:
    eps = space_corr(Ve_, Nbar)
    Gc = G_pr
    Ncomp = m * y / Gc
    print("%-24s eps = %.4f (printed %s); G = %s; m y = %s; N = %.2f (printed %s); N_c = %.3f; metal/G = %.2f"
          % (nm, fr(eps), corr_pr, Gc, m * y, fr(Ncomp), N_pr, fr(Ncomp / 800), fr(m / Gc)))
    check(abs(float(eps) - float(corr_pr)) <= 0.125 + 1e-9, "%s: computed correction within 1/8 grain of the printed one" % nm)
    check(ell_ - corr_pr == G_pr, "%s: loss less printed correction = printed G" % nm)
check(254 * 356 == 90424, "254 x 356 = 90 424 (printed 90427)")
check(F(90424) / F(43, 4) == F(90424 * 4, 43) and close(F(90424, 1) / F(43, 4), 8411.53, 0.01), "zinc 1: 90 424 / 10.75 = 8411.53 (printed 'about 8410')")
check(close(F(90427) / F(43, 4), 8411.81, 0.01), "with the printed 90 427: 8411.81")
check(close(F(90424) / F(43, 4) / 800, 10.514, 0.001), "N_c = 10.514 ('10 1/2')")
check(close(F(244 * 356) / F(39, 4), 8909.13, 0.01), "zinc 2: 244 x 356 / 9.75 = 8909.13 (printed 8910)")
check(close(F(501, 2) * 412 / F(91, 8), 9073.05, 0.005) and F(501, 2) * 412 == 103206, "iron: 250.5 x 412 = 103 206; / 11.375 = 9073.05 (printed 8973; the ledger row prints 9072.7)")
check(close(F(607 * 202) / F(55, 4), 8917.4, 0.05) and 607 * 202 == 122614, "tin: 607 x 202 = 122 614; / 13.75 = 8917.4 (printed 8918)")
check(close(F(254) / F(43, 4), 23.628, 0.001) and close(F(501, 2) / F(91, 8), 22.022, 0.001) and close(F(607) / F(55, 4), 44.145, 0.001), "metal per air: 23.63, 22.02, 44.15 (printed 1/23 or 1/24, 1/22, 1/44)")
check(close(F(980, 1) * (F(1, 800) - F(1, 8760)), 1.1129, 0.0005), "zinc 1: empty-space correction 980 (1/800 - 1/8760) = 1.113 (printed 1)")
check(close(space_corr(914, 8760), 1.0378, 0.0005) and close(space_corr(1420, 8760), 1.6129, 0.0005) and close(space_corr(873, 8760), 0.9915, 0.0005), "other corrections: 1.038, 1.613, 0.992 (printed 1, 1 5/8, 1)")
printed_N = [8410, 8300, 8910, 9030, 8973, 8918]
mean6 = F(sum(printed_N), 6)
check(close(mean6, 8756.83, 0.01), "mean of the six printed densities = 8756.83 (printed 8760)")
mean6b = F(sum(printed_N) - 8973 + 9073, 6)
check(close(mean6b, 8773.5, 0.01), "with 9073 for the iron: 8773.5")
spread = F(max(printed_N) - min(printed_N))
check(spread == 730 and close(spread / mean6, 0.0834, 0.0001), "spread of the six: 8300 to 9030 = 730 = 8.34 per cent of the mean")
sd6 = math.sqrt(float(sum((F(x) - mean6) ** 2 for x in printed_N) / 5))
print("six densities: SD = %.2f, SE of the mean = %.2f (%.2f per cent of the mean)" % (sd6, sd6 / math.sqrt(6), 100 * sd6 / math.sqrt(6) / float(mean6)))
check(close(sd6, 316.16, 0.01) and close(sd6 / math.sqrt(6), 129.07, 0.01), "six printed densities: SD 316.16, SE of the mean 129.07 (1.47 per cent)")
check(close(F(sum(printed_N), 6) / 800, 10.946, 0.001), "N_c of the mean: 10.95 (printed 'eleven')")
# Moisture trial (p. 157): 192 ounce measures of air through pearl ashes; cylinder space 248 gm; gain of the cylinder 1 grain.
V192 = 192 * OM
check(V192 == 92160, "192 ounce measures = 92 160 grain measures")
moist = F(1) + F(248) * (F(1, 800) - F(1, 7840)) / 1    # 1 grain gained + the 1/4 grain of the space (printed 'real moisture 1 1/4')
print("moisture: 1 + 248 (1/800 - 1/7840) = %.4f (printed 1 1/4)" % fr(moist))
check(close(moist, 1.2784, 0.0005) and abs(float(moist) - 1.25) < 0.05, "moisture = 1.278, printed 1 1/4")
check(close(F(92160) / F(47, 4), 7843.4, 0.1), "92 160 / 11.75 = 7843 (printed 7840)")
check(close(F(92160) / F(8760) + F(5, 4), 11.77, 0.01), "92 160 / 8760 + 1.25 = 11.77 (printed 11 3/4)")
check(close(F(5, 4) / F(47, 4), 0.10638, 0.00001) and close(F(47, 4) / F(5, 4), 9.4, 0.01), "moisture fraction 1/9.4 (printed 'near 1/9')")
# Premise 1/800: Cavendish p. 151 note: ball weighed in a vacuum 'little more than 50 grains' of air; no ball weights printed.
# Peru academicians: 798 at 45 degrees (printed). Hawksbee 850 (cited, p. 151 footnote).
# Dates of the paper
rec, read1, read2, read3 = D(1766, 5, 12), D(1766, 5, 29), D(1766, 11, 6), D(1766, 11, 13)
check((read1 - rec).days == 17, "12 May to 29 May 1766: 17 days")
check((read2 - read1).days == 161 and (read3 - read2).days == 7, "29 May to 6 Nov 1766: 161 days; 6 Nov to 13 Nov: 7 days")
print("12 May 1766:", weekday(rec), "; 29 May 1766:", weekday(read1), "; 6 Nov 1766:", weekday(read2), "; 13 Nov 1766:", weekday(read3))
# Life of Cavendish
cav_b, cav_d = D(1731, 10, 10), D(1810, 2, 24)
check(age(cav_b, cav_d) == (78, 4, 14), "Cavendish 10 Oct 1731 to 24 Feb 1810: 78 y 4 m 14 d (in the 79th year)")
check(age(D(1731, 10, 10), D(1766, 5, 12)) == (34, 7, 2), "Cavendish at receipt of the paper: 34 y 7 m 2 d")
check(age(D(1731, 10, 10), D(1749, 12, 5)) == (18, 1, 25), "Cavendish at Peterhouse entry, 24 Nov 1749 OS = 5 Dec 1749 NS: 18 y 1 m 25 d")
check(age(D(1749, 12, 5), D(1753, 2, 23)) == (3, 2, 18), "Peterhouse: 5 Dec 1749 NS to 23 Feb 1753: 3 y 2 m 18 d")
check(age(D(1731, 10, 10), D(1749, 11, 24)) == (18, 1, 14) and age(D(1749, 11, 24), D(1753, 2, 23)) == (3, 2, 30), "if the printed 24 Nov 1749 were NS: 18 y 1 m 14 d and 3 y 2 m 30 d")
print("12 Apr 1757 (father's thermometer note):", weekday(D(1757, 4, 12)), "; Cavendish at that date:", age(cav_b, D(1757, 4, 12)))
# Paper pages: article XIX pp. 141 to 184 = 44 pages (printed); manuscript L&P/4/334 has 33 pages
check(184 - 141 + 1 == 44, "article XIX: pp. 141 to 184 = 44 pages (the manuscript of the archive: 33 pages)")

# =====================================================================================
section("2. Episode 5.2: Cavendish 1766, Parts II and III (fixed air)")
# Table 1 (p. 163): water each, air each, whole water, whole air, remaining
T1 = [(F("0.322"), F("0.374"), F("0.322"), F("0.374"), F("0.626")),
      (F("0.481"), F("0.485"), F("0.803"), F("0.859"), F("0.141")),
      (F("0.082"), F("0.048"), F("0.885"), F("0.907"), F("0.093")),
      (F("0.145"), F("0.079"), F("1.030"), F("0.986"), F("0.014"))]
T2 = [(F("0.207"), F("0.453"), F("0.207"), F("0.453"), F("0.547")),
      (F("0.146"), F("0.274"), F("0.353"), F("0.727"), F("0.273")),
      (F("0.074"), F("0.103"), F("0.427"), F("0.830"), F("0.170")),
      (F("0.046"), F("0.030"), F("0.473"), F("0.860"), F("0.140"))]


def table_check(T):
    sw = sa = 0
    bad = []
    for i, (we, ae, ww, wa_, rem) in enumerate(T):
        sw += we
        sa += ae
        if sw != ww:
            bad.append(("water", i + 1, sw, ww))
        if sa != wa_:
            bad.append(("air", i + 1, sa, wa_))
        if 1 - wa_ != rem:
            bad.append(("rem", i + 1, 1 - wa_, rem))
    return bad


check(table_check(T1) == [] and table_check(T2) == [], "Tables 1 and 2: all cumulative sums and remainders agree (12 + 12 sums, 4 + 4 remainders per table)")
check(close(F("0.374") / F("0.322"), 1.1615, 0.0001) and close(F("0.485") / F("0.481"), 1.0083, 0.0001) and close(F("0.048") / F("0.082"), 0.5854, 0.0001) and close(F("0.079") / F("0.145"), 0.5448, 0.0001), "Table 1 ratios air/water: 1.16, 1.01, 0.59, 0.54")
check(close(F("0.453") / F("0.207"), 2.1884, 0.0001), "Table 2 first row 0.453/0.207 = 2.19 (printed 'near 2 1/4')")
# Table 3 (p. 179), per 1000: sugar block and marble block
T3s = [(375, 517, 375, 517, 483), (143, 164, 518, 681, 319), (153, 164, 673, 845, 154), (82, 103, 755, 948, 52)]
T3m = [(391, 473, 391, 473, 527), (143, 133, 534, 606, 394), (284, 115, 818, 811, 189), (194, 80, 1012, 891, 109)]


def table3_bad(T):
    sw = sa = 0
    out = []
    for i, (we, ae, ww, wa_, rem) in enumerate(T):
        sw += we
        sa += ae
        if sw != ww:
            out.append(("whole water", i + 1, sw, ww))
        if sa != wa_:
            out.append(("whole air", i + 1, sa, wa_))
        if 1000 - wa_ != rem:
            out.append(("remaining", i + 1, 1000 - wa_, rem))
    return out


bs, bm = table3_bad(T3s), table3_bad(T3m)
print("Table 3 sugar:", bs)
print("Table 3 marble:", bm)
check(bs == [("whole water", 3, 671, 673), ("remaining", 3, 155, 154), ("whole water", 4, 753, 755)], "Table 3, sugar block: sums 671 and 753 against printed 673 and 755; remaining 155 against 154")
check(bm == [("whole air", 3, 721, 811), ("whole air", 4, 801, 891)], "Table 3, marble block: whole air 721 and 801 against printed 811 and 891")
check(811 - 721 == 90 and 891 - 801 == 90, "the marble 'whole air' entries are 90 above the sums")
check(287 - 52 == 235 and 194 - 109 == 85, "summer remittance: 287 - 52 = 235 and 194 - 109 = 85")
# Fixed air density (Exp. VIII, p. 165): bladder 100 ounce measures; loses 34 grains on emptying (the full bladder weighs more): Delta_b = -34
V100 = 100 * OM
wa_, wg_, N_, Nc_ = bladder(V100, F(800), F(-34))
check(wa_ == 60 and wg_ == 94 and close(N_, 510.64, 0.01) and close(Nc_, 60 / F(94), 1e-12), "fixed air at d = 800: w_g = 60 + 34 = 94 grains, N = 510.64, N_c = 60/94")
check(close(F(94, 60), 1.5667, 0.0001) and close(F(800, 511), 1.5656, 0.0001), "94/60 = 1.5667 and 800/511 = 1.5656 (printed 1 57/100)")
check(close(wg_ / wa_, 1.5667, 0.0001), "fixed air weighs 1.567 times common air (heavier: N_c < 1)")
# Fixed air from sugar (Exp. IV, p. 180): 102 ounce measures, 29 1/8 grains, 62 deg, 29 1/2 in.: d = 826.1
V102 = 102 * OM
check(V102 == 48960, "102 ounce measures = 48 960 grain measures")
d62 = d_air(62, F(59, 2))
wa_s, wg_s, N_s, Nc_s = bladder(V102, d62, F(-233, 8))
check(close(wa_s, 59.2634, 0.0001) and close(wg_s, 88.3884, 0.0001) and close(N_s, 553.919, 0.001), "sugar air: 59.263 + 29.125 = 88.388; N = 553.92 (printed 554)")
check(F(6, 55) * F(55, 6) == 1 and F(55, 6) == F(9) + F(1, 6) and close(F(6, 55), 0.10909, 0.00001), "candle: 6/55 = 1/(9 1/6) = 0.1091 (printed '6/55 or 1/9 1/6')")
check(F(1, 20) == F("0.05") and F(3, 40) == F("0.075") and F(1, 10) == F("0.1"), "candle fractions 1/20, 3/40, 1/10 = 0.05, 0.075, 0.10")
# fixed air N, method (d): half of the last printed unit of 34 grains
lo2d = F(Vb * 100 // 80, 1) / (F(60) + F(34) + F(1, 2))
hi2d = F(Vb * 100 // 80, 1) / (F(60) + F(34) - F(1, 2))
print("fixed air N, method (d): %.2f to %.2f" % (fr(lo2d), fr(hi2d)))
check(close(lo2d, 508.0, 0.1) and close(hi2d, 513.4, 0.1), "fixed air at d = 800, 34 +- 1/2 grain: N from 508.0 to 513.4")
check(close(F(563, 511), 1.1018, 0.0001), "the second trial of fixed air (563 at 65 deg) is 1.102 times the first (511 at 45 deg)")
# Part II loss-of-weight trials
marble_air = F(125) + F(1, 2) + F(7, 4)
check(marble_air == F(509, 4) and close(marble_air, 127.25, 1e-12), "marble: 125 1/2 + 1 3/4 = 127 1/4")
check(close(marble_air / F(623, 2), 0.40850, 0.00001), "127.25 / 311.5 = 0.40850 (printed 407/1000)")
check(close(F("0.407") + F("0.408"), 0.815, 1e-12) and close((F("0.407") + F("0.408")) / 2, 0.4075, 1e-12), "mean of 407 and 408 = 407 1/2")
check(close(F(2700) * (F(1, 511) - F(1, 800)), 1.9088, 0.001), "excess weight of 2700 gm of fixed air over common air: 2700 (1/511 - 1/800) = 1.909 (printed 1 3/4)")
check(F(7, 4) - F(3, 4) == 1 and close(F(1160) * (F(1, 511) - F(1, 800)), 0.8201, 0.001) and close(F(1, 1) / marble_air, 0.007859, 0.000001), "moisture: 1 3/4 - 3/4 = 1 grain; 1/127.25 of the air")
check(close(F(134, 254), 0.52756, 0.00001) and F(528 + 538, 2) == 533 and F(1680 + 1643, 2) == F(3323, 2), "sal ammoniac: 134/254 = 0.5276; mean (528 + 538)/2 = 533; (1680 + 1643)/2 = 1661.5")
check(close(F(1661) * F("0.533"), 885.3, 0.05) and close(F(885) / F("407.5"), 2.1718, 0.0001), "1661 x 0.533 = 885.3; 885/407.5 = 2.172 (printed 217 to 100)")
check(close(F(90) + F(7, 2), 93.5, 1e-12) and close(F("93.5") / F("328.25"), 0.28484, 0.00001) and close(F("8.5") * F("0.4075"), 3.4638, 0.0001), "pearl ashes: 93.5/328.25 = 0.2848; 8.5 x 0.4075 = 3.46 (printed 284/1000, 3 1/2)")
check(close(F("0.2855") * 1558 / F("407.5"), 1.0916, 0.0001), "pearl ashes against marble: 0.2855 x 1558 / 407.5 = 1.092 (printed 109 to 100)")
check(close(F("0.423") * 2035 / F("407.5"), 2.1124, 0.0001), "crystals: 0.423 x 2035 / 407.5 = 2.112 (printed 211 to 100)")
# Part III
check(close(F(931) * (1 - F("0.228")), 718.73, 0.01) and close(F(931) * (1 - F("0.232")), 715.0, 0.01), "dry sugar: 931 x 0.772 = 718.73; 931 x 0.768 = 715.01 (printed 715)")
check(close(F(412, 715), 0.5762, 0.0001) and close(F(412) / F("718.73"), 0.5732, 0.0001), "412/715 = 0.576; 412/718.7 = 0.573 (printed 57/100)")
check(close(F(7060, 7), 1008.57, 0.01) and close(F(384, 1009), 0.38058, 0.00001), "apple juice: 7060/7 = 1008.57; 384/1009 = 0.3806 (printed 381)")
check(F(6280 - 1100) == 5180 and close(F(5180, 1100), 4.7091, 0.0001), "gravy: (6280 - 1100)/1100 = 4.709 (printed 4 7/10)")
check(close(F(109) * F("4.7") / F("5.7"), 89.87, 0.01) and close(F(297) * F("4.7") / F("5.7"), 244.89, 0.01) and close(F(5500) * F("4.7") / F("5.7"), 4535.1, 0.1), "gravy mixtures: 89.9, 244.9, 4535 (printed 90, 245, 4540)")
check(close(F(4540) / F(7840), 0.5791, 0.0001) and close(F(4540) / F(800), 5.675, 0.001), "gut: 4540/7840 = 0.579 (printed 58/100); 4540/800 = 5.675 (printed 5 7/10)")
check(close(F(5500, 800) - (F(4540, 7840) + F(960, 800)), 5.0959, 0.001), "expected increase of the gut for the zinc-air mixture: 5500/800 - (0.579 + 960/800) = 5.096 (printed 4 3/4; the paper does not compute it)")
check(F(23, 2) - 1 == F(21, 2) and close(F(23, 2) / 7640, 0.001505, 0.000001), "gravy: loss 11.5 less about 1 grain of inflammable air = 10.5 grains of other substance; 11.5/7640 = 0.15 per cent")
# Modern ratios for fixed air: CO2 / air = 1.519 [assumption]; Cavendish 1.567 at d = 800 (1.57 printed)
check(close(F(94, 60) / (M_CO2 / M_AIR), 1.0313, 0.0005), "Cavendish 1.567 is 1.031 times the modern ideal-gas ratio 1.519 [assumption]")

# =====================================================================================
section("3. Episode 5.3: Lavoisier before 1774")
lav_b, lav_d = D(1743, 8, 26), D(1794, 5, 8)
check(age(lav_b, lav_d) == (50, 8, 12), "Lavoisier 26 Aug 1743 to 8 May 1794: 50 y 8 m 12 d")
check(weekday(lav_d) == "Thursday" and weekday(D(1772, 11, 1)) == "Sunday", "8 May 1794 a Thursday; 1 Nov 1772 a Sunday")
check(age(lav_b, D(1771, 12, 16)) == (28, 3, 20), "Lavoisier at his marriage 16 Dec 1771: 28 y 3 m 20 d")
check(age(lav_b, D(1768, 5, 18)) == (24, 8, 22), "Lavoisier at the Académie 18 May 1768: 24 y 8 m 22 d")
check(age(lav_b, D(1774, 11, 12)) == (31, 2, 17), "Lavoisier at the reading of 12 Nov 1774: 31 y 2 m 17 d")
check(weekday(D(1763, 9, 6)) == "Tuesday", "6 Sept 1763 (bachelor of law) was a Tuesday")
print("14 July 1772:", weekday(D(1772, 7, 14)), "; 16 Dec 1771:", weekday(D(1771, 12, 16)), "; 18 May 1768:", weekday(D(1768, 5, 18)),
      "; 7 Dec 1773:", weekday(D(1773, 12, 7)), "; 8 Dec 1773:", weekday(D(1773, 12, 8)))
check((D(1774, 2, 14) - D(1772, 11, 1)).days == 470, "1 Nov 1772 (sealed note) to 14 Feb 1774 (first sealed tin): 470 days")
check((D(1774, 4, 14) - D(1773, 12, 8)).days == 127, "8 Dec 1773 (commissioners' certificate) to 14 Apr 1774 (Fouchy's initials): 127 days")
check((D(1774, 11, 12) - D(1774, 2, 14)).days == 271, "14 Feb 1774 to 12 Nov 1774: 271 days")
# Opuscules, Ch. VI Exp. IV (p. 290): lead 3 gros over mercury; 3 3/4 pouces cubes of 75 absorbed; gain 2 1/2 grains; 2/3 grain per pouce cube.
check(F(15, 4) / 75 == F(1, 20), "3 3/4 of 75 = 1/20 ('un vingtième')")
check(F(5, 2) / F(15, 4) == F(2, 3), "2 1/2 grains / 3 3/4 pouces cubes = 2/3 grain per pouce cube (exact)")
lo3 = (F(5, 2) - F(1, 4)) / (F(15, 4) + F(1, 8))
hi3 = (F(5, 2) + F(1, 4)) / (F(15, 4) - F(1, 8))
print("lead over mercury, method (d): grain per pouce cube from %.4f to %.4f (printed 2/3 = 0.6667)" % (fr(lo3), fr(hi3)))
check(close(lo3, 0.5806, 0.0001) and close(hi3, 0.7586, 0.0001), "Opuscules Exp. IV, method (d): 2 1/2 +- 1/4 grain over 3 3/4 +- 1/8 pouce: 0.581 to 0.759")
check(3 * GROS == 216 and close(F(5, 2) / 216, 0.011574, 0.000001), "lead: 3 gros = 216 grains; gain 2.5 grains = 1.157 per cent")
# Opuscules, Ch. VI Exp. II (p. 285): tin, 2 gros, gain about 1/8 grain
check(2 * GROS == 144 and close(F(1, 8) / 144, 0.000868, 0.000001), "tin: 2 gros = 144 grains; gain 1/8 grain = 0.087 per cent")
# Predicted by the closed-vessel statement (p. 294): W2 - W1 = 0 -- see section 4.
# Boyle 1673 comparison data (chapter 1 (1.100)): 0.469 to 1.25 per cent, tin and lead, seven sealed trials.
BOYLE_LO, BOYLE_HI = F("0.00469"), F("0.0125")
tin8 = 8 * ONCE
check(tin8 == 4608, "8 onces of tin = 8 x 576 = 4608 grains")
# Trudaine's lens: 'plus de quinze mille livres' (Oeuvres II p. 423) -- no computation.

# =====================================================================================
section("4. Episode 5.4: the sealed tin, Mem. 1774 pp. 351 to 367")


def w_(oz, gros, gr):
    return oz * ONCE + gros * GROS + F(str(gr))


# 4a. printed carries imply 72 grains to the gros: p. 355, 362, 359 sums
check(w_(13, 1, "68.75") + w_(13, 1, "69.00") == w_(26, 3, "65.75"), "p. 355: 13.1.68,75 + 13.1.69,00 = 26.3.65,75 (needs 72 grains to the gros)")
check(w_(20, 6, "61.50") + w_(20, 6, "62.12") == w_(41, 5, "51.62"), "p. 362: 20.6.61,50 + 20.6.62,12 = 41.5.51,62")
check(w_(7, 6, "37.50") + w_(7, 6, "37.25") == w_(15, 5, "2.75"), "p. 359: 7.6.37,50 + 7.6.37,25 = 15.5.2,75")
# the same sums with 60 grains to the gros do not close:
def w60(oz, gros, gr):
    return oz * 8 * 60 + gros * 60 + F(str(gr))


check(w60(13, 1, "68.75") + w60(13, 1, "69.00") != w60(26, 3, "65.75"), "with 60 grains to the gros the sum of p. 355 does not close")
# 4b. Experiment 1 (retort about 43 pouces cubes; 14 Feb 1774)
tin = w_(8, 0, 0)
retort1 = w_(5, 2, "2.50")
open_before1 = w_(13, 2, "2.50")
check(tin + retort1 == open_before1, "Exp. 1: tin 8.0.0 + retort 5.2.2,50 = 13.2.2,50")
sealed_before1 = w_(13, 1, "68.87")
sealed_after1 = w_(13, 1, "68.60")
after_open1 = w_(13, 2, "5.63")
check(open_before1 - sealed_before1 == F("5.63"), "Exp. 1: air driven out by the heat = 5,63")
check(sealed_after1 - sealed_before1 == F("-0.27"), "Exp. 1: W2 - W1 = -0,27 (sealed after minus sealed before)")
check(after_open1 - open_before1 == F("3.13"), "Exp. 1: gain on opening = 3,13")
check(after_open1 - sealed_after1 == F("9.03"), "Exp. 1: gain of weight when the sealed vessel is opened = 9,03 grains")
check(F("3.13") + F("5.63") + F("0.27") == F("9.03"), "identity: 9.03 = 3.13 + 5.63 + 0.27")
tincalx1 = w_(8, 0, "3.12")
dm1 = tincalx1 - tin
check(dm1 == F("3.12"), "Exp. 1: Delta m = 3,12 (tin plus calx separated)")
proof1 = w_(13, 2, "5.62")
check(proof1 - open_before1 == F("3.12") and proof1 - after_open1 == F("-0.01"), "Exp. 1: proof total gain 3,12; 0,01 below the whole after opening")
# (1.104): W2 - W1 = u ; Delta m = u + a   (chapter 1, assumption (C))
u_, a_, W1, W2, dm_ = sp.symbols("u a W_1 W_2 Delta_m", real=True)
sol104 = sp.solve([sp.Eq(W2 - W1, u_), sp.Eq(dm_, u_ + a_)], [u_, a_], dict=True)[0]
check(sp.simplify(sol104[u_] - (W2 - W1)) == 0 and sp.simplify(sol104[a_] - (dm_ - (W2 - W1))) == 0, "(1.104): u = W2 - W1, a = Delta m - (W2 - W1)")
u1 = sealed_after1 - sealed_before1
a1 = dm1 - u1
check(u1 == F("-0.27") and a1 == F("3.39"), "Exp. 1 by (1.104): u = -0.27 grain, a = 3.12 + 0.27 = 3.39 grains (with 3,13: 3.40)")
check(F("3.13") + F("0.27") == F("3.40"), "with the opening gain 3,13 in place of 3,12 the value is 3.40 (the frame uses 3,12, the separated metal)")
# the two predictions
check(dm1 - 0 == F("3.12") and abs(u1 - 0) == F("0.27") and abs(u1 - dm1) == F("3.39"), "Exp. 1: observed u is 0.27 from the 'fixation' prediction (0) and 3.39 from the 'fire matter' prediction (3.12)")
# 4c. Experiment 2 (retort about 250 pouces cubes)
retort2 = w_(12, 6, "51.75")
open_before2 = w_(20, 6, "51.75")
check(tin + retort2 == open_before2, "Exp. 2: tin + retort = 20.6.51,75")
sealed_before2 = w_(20, 6, "16.88")
hot2 = w_(20, 6, "15.88")
next2 = w_(20, 6, "18.50")
open2 = w_(20, 6, "61.81")
check(open_before2 - sealed_before2 == F("34.87"), "Exp. 2: air driven out = 34,87")
check(hot2 - sealed_before2 == F("-1.00") and next2 - sealed_before2 == F("1.62"), "Exp. 2: W2 - W1 = -1,00 (hot) and +1,62 (next day)")
check(open2 - open_before2 == F("10.06"), "Exp. 2: gain on opening = 10,06")
tincalx2 = w_(2, 7, "2.75") + w_(5, 1, "7.25")
check(tincalx2 == w_(8, 0, "10.00") and tincalx2 - tin == F("10.00"), "Exp. 2: calx 2.7.2,75 + tin 5.1.7,25 = 8.0.10,00; Delta m = 10,00")
proof2 = w_(12, 6, "51.62") + tincalx2
check(proof2 == w_(20, 6, "61.62") and proof2 - open_before2 == F("9.87"), "Exp. 2: proof total 20.6.61,62; gain 9,87")
for lbl, u2 in (("hot", F("-1.00")), ("next day", F("1.62"))):
    print("Exp. 2 %s: u = %s, a = %s" % (lbl, u2, F("10.00") - u2))
check(F("10.00") - F("-1.00") == F("11.00") and F("10.00") - F("1.62") == F("8.38"), "Exp. 2 by (1.104): a = 11.00 (hot) or 8.38 (next day)")
check(close(F("10.06") / F("1.62"), 6.21, 0.01) and close(F("3.13") / F("0.27"), 11.59, 0.01), "ratios of the opening gain to the sealed change: 6.2 (Exp. 2, +1.62) and 11.6 (Exp. 1)")
# 4d. air in the retort (rho_a = 0.48 grain per pouce cube, p. 364)
RHO = F("0.48")
air1, air2 = 43 * RHO, 250 * RHO
check(air1 == F("20.64") and air2 == 120, "air in the retort: 43 x 0.48 = 20.64 ('environ 21'); 250 x 0.48 = 120")
check(120 - F("34.87") == F("85.13"), "Exp. 2: 120 - 34.87 = 85.13 (printed)")
check(F(21) - F("5.63") == F("15.37") and F(21) - F(17, 3) == F(46, 3) and air1 - F("5.63") == F("15.01"), "Exp. 1: 21 - 5.63 = 15.37; 21 - 5 2/3 = 15 1/3 (printed); 20.64 - 5.63 = 15.01")
f1_a, f1_b, f1_c = F("3.12") / F(46, 3), F("3.12") / F("15.01"), F("3.12") / F("15.37")
print("Exp. 1 fraction absorbed: %.4f (15 1/3), %.4f (15.01), %.4f (15.37) against 'un cinquieme' = 0.2" % (fr(f1_a), fr(f1_b), fr(f1_c)))
check(close(f1_a, 0.2035, 0.0001) and close(f1_b, 0.2079, 0.0001) and close(f1_c, 0.2030, 0.0001), "Exp. 1: f = 0.2035 (15 1/3), 0.2079 (15.01), 0.2030 (15.37)")
check(close(F("10.00") / F("85.13"), 0.11747, 0.00001) and close(F("9.87") / F("85.13"), 0.11594, 0.00001) and close(F("10.06") / F("85.13"), 0.11817, 0.00001), "Exp. 2: f = 0.1175 (10,00), 0.1159 (9,87), 0.1182 (10,06)")
check(F(1, 9) < F("9.87") / F("85.13") < F(1, 8) and F(1, 9) < F("10.00") / F("85.13") < F(1, 8), "Exp. 2: f lies between 1/9 and 1/8 ('entre un huitieme & un neuvieme')")
check(close(F(12, 43), 0.27907, 0.00001) and close(F(2, 7), 0.28571, 0.00001) and close(F("5.63") / F("20.64"), 0.27277, 0.00001), "fraction of the air driven out: 12/43 = 0.279; 2/7 = 0.286; 5.63/20.64 = 0.273")
# 4e. comparison with Boyle (chapter 1, (1.100)): per cent of the weight of the tin
g1, g2 = F("3.12") / tin8, F("10.00") / tin8
check(close(g1 * 100, 0.06771, 0.00001) and close(g2 * 100, 0.21701, 0.00001), "Lavoisier: gain/tin = 0.0677 per cent (Exp. 1) and 0.2170 per cent (Exp. 2)")
check(close(BOYLE_LO / g2, 2.161, 0.001) and close(BOYLE_HI / g2, 5.760, 0.001) and close(BOYLE_LO / g1, 6.927, 0.001), "Boyle's lowest gain 0.469 per cent is 2.16 times Exp. 2 and 6.93 times Exp. 1")
# 4f. pan-to-pan differences printed in the tables (two weighings of one load, one in each pan; the printed weight is their mean)
pans = [("Exp.1 p.355 sealed before, pans", w_(13, 1, "67.0"), w_(13, 1, "70.50")),
        ("Exp.1 p.355 sealed before, pans", w_(13, 1, "68.00"), w_(13, 1, "70.00")),
        ("Exp.1 p.357 sealed after", w_(13, 1, "66.90"), w_(13, 1, "70.30")),
        ("Exp.1 p.358 after opening", w_(13, 2, "6.75"), w_(13, 2, "4.50")),
        ("Exp.1 p.359 tin", w_(7, 6, "37.75"), w_(7, 6, "37.25")),
        ("Exp.1 p.359 tin", w_(7, 6, "37.50"), w_(7, 6, "37.00")),
        ("Exp.2 p.360 retort and tin, open", w_(20, 6, "56.00"), w_(20, 6, "47.50")),
        ("Exp.2 p.360 sealed before", w_(20, 6, "16.50"), w_(20, 6, "17.25")),
        ("Exp.2 p.361 sealed, hot", w_(20, 6, "16.25"), w_(20, 6, "15.50")),
        ("Exp.2 p.361 sealed, next day", w_(20, 6, "19.50"), w_(20, 6, "17.50")),
        ("Exp.2 p.362 after opening", w_(20, 6, "62.00"), w_(20, 6, "61.00")),
        ("Exp.2 p.362 after opening", w_(20, 6, "63.00"), w_(20, 6, "61.25")),
        ("Exp.2 p.363 fragments", w_(12, 6, "49.75"), w_(12, 6, "53.50"))]
diffs = [abs(x - y) for _, x, y in pans]
for (nm, x, y), dd in zip(pans, diffs):
    print("   %-36s pans differ by %.2f grains" % (nm, fr(dd)))
check(min(diffs) == F("0.50") and max(diffs) == F("8.50") and len(pans) == 13, "13 printed pan pairs: the difference of the two pans is from 0.50 to 8.50 grains (the pair of p. 360, 56,00 and 47,50, is 8.50)")
check(sum(1 for dd in diffs if dd > F("0.27")) == 13, "every printed pan difference exceeds the sealed change 0,27")
# 4g. method (b): scatter of the repeated double weighings (two double weighings of one load; each printed weight is the mean of the two pans).
#     The three repeats: p. 355 sealed before (68,75 and 69,00), p. 359 tin (37,50 and 37,25), p. 362 after opening (61,50 and 62,12).
#     The pan difference itself is not scatter (an unequal arm gives a fixed difference); the repeat is.
repeats = [(F("68.75"), F("69.00")), (F("37.50"), F("37.25")), (F("61.50"), F("62.12"))]
var_dw = sum((x - y) ** 2 / 2 for x, y in repeats) / len(repeats)       # variance of one double weighing
import math
sd_dw = math.sqrt(float(var_dw))
se_u1 = math.sqrt(float(var_dw) / 2 + float(var_dw))                      # W1 = mean of two double weighings; W2 = one
se_u2 = math.sqrt(2 * float(var_dw))                                      # Exp. 2: each of W1 and W2 is one double weighing
print("method (b): SD of one double weighing = %.4f grain (3 repeats); SE of u, Exp. 1 = %.4f; Exp. 2 = %.4f" % (sd_dw, se_u1, se_u2))
check(close(sd_dw, 0.2914, 0.0001), "SD of one double weighing from the three repeats = 0.291 grain")
check(close(se_u1, 0.3570, 0.0005) and close(se_u2, 0.4121, 0.0005), "SE of W2 - W1: 0.357 (Exp. 1) and 0.412 (Exp. 2)")
check(close(0.27 / se_u1, 0.756, 0.002) and close((3.12 + 0.27) / se_u1, 9.50, 0.02), "Exp. 1: u = -0.27 lies 0.76 SE from 0 and 9.5 SE from 3.12")
check(close(1.00 / se_u2, 2.43, 0.01) and close(1.62 / se_u2, 3.93, 0.01), "Exp. 2: -1.00 and +1.62 lie 2.4 and 3.9 SE from 0 (3 repeats only: a crude scale)")
# 4h. buoyancy of the air displaced by the vessel [reconstruction by this book; Lavoisier does not mention it in the record].
#     The vessel weighs less in air by the weight of the air it displaces; the displaced volume is at least the retort's capacity.
for V_, nm in ((43, "Exp. 1"), (250, "Exp. 2")):
    per_cent = V_ * RHO / 100
    print("%s: the weight of the air displaced by at least %d pouces cubes is at least %.4f grain per 1 per cent of air density" % (nm, V_, fr(per_cent)))
check(43 * RHO / 100 == F("0.2064") and 250 * RHO / 100 == F("1.2"), "buoyancy: 0.206 grain (Exp. 1) and 1.20 grains (Exp. 2) per 1 per cent change of the density of the air [reconstruction]")
check(close(F("0.27") / (43 * RHO / 100), 1.308, 0.001) and close(F("1.62") / (250 * RHO / 100), 1.35, 0.001) and close(F("1.00") / (250 * RHO / 100), 0.8333, 0.001), "the sealed changes are 1.3 per cent (0,27), 0.83 per cent (-1,00), 1.35 per cent (+1,62) of the air displaced at the capacity")
# balance load and sensitivity from Rozier's extract: 'a moins d'un grain', load 3 or 4 livres (livre = 16 onces [assumption])
check(close(F(1, 3 * LIVRE), 3.617e-5, 1e-8) and close(F(1, 4 * LIVRE), 2.713e-5, 1e-8), "1 grain on 3 or 4 livres of load = 3.6e-5 or 2.7e-5 of the load [assumption: livre = 16 onces]")
load1, load2 = open_before1, open_before2
check(close(load1 / LIVRE, 0.8284, 0.0005) and close(load2 / LIVRE, 1.3025, 0.0005), "the loads of the two sealed vessels are 0.83 and 1.30 livres, less than the 3 or 4 livres of Rozier's sentence")
check(close(F("0.27") / sealed_before1, 3.539e-5, 1e-8), "0,27 grain on the sealed weight of Exp. 1 = 3.5e-5 of the load")
# modern value of the weight of a pouce cube of air, from section 0
print("rho_a 0,48 against the modern value at 0 C: %.4f (ratio %.4f)" % (fr(RHO_AIR_0C_PER_PO3), fr(RHO / RHO_AIR_0C_PER_PO3)))
check(close(RHO / RHO_AIR_0C_PER_PO3, 0.9940, 0.0005), "0,48 is 0.994 times the modern weight of a pouce cube of air at 0 C [assumption]")
# dates
check(weekday(D(1774, 11, 12)) == "Saturday" and weekday(D(1774, 11, 11)) == "Friday", "12 Nov 1774 a Saturday; 11 Nov 1774 a Friday")
print("14 Feb 1774:", weekday(D(1774, 2, 14)), "; 14 Apr 1774:", weekday(D(1774, 4, 14)), "; 10 May 1777:", weekday(D(1777, 5, 10)), "; 12 Dec 1774:", weekday(D(1774, 12, 12)))
check((D(1777, 5, 10) - D(1774, 11, 12)).days == 910, "12 Nov 1774 to 10 May 1777 ('remis'): 910 days")
check(easter(1774) == D(1774, 4, 3), "Easter 1774 = 3 April 1774")

# =====================================================================================
section("5. Episode 5.5: Priestley, the nitrous test, the visit")
check(F(1) / F(9, 2) == F(2, 9), "Priestley p. 45: 4 1/2 to 3 1/2 is a diminution of 1 in 4 1/2 = 2/9")
check((F(9, 2) - F(7, 2)) / F(9, 2) == F(2, 9), "diminution (4 1/2 - 3 1/2)/(4 1/2) = 2/9")
lo5 = 1 - (F(7, 2) + F(1, 4)) / (F(9, 2) - F(1, 4))
hi5 = 1 - (F(7, 2) - F(1, 4)) / (F(9, 2) + F(1, 4))
print("nitrous test, method (d): phi from %.4f to %.4f (printed 2/9 = 0.2222)" % (fr(lo5), fr(hi5)))
check(close(lo5, 0.1176, 0.0001) and close(hi5, 0.3158, 0.0001), "nitrous test, method (d): phi between 0.118 and 0.316 if each reading moves by 1/4 of a measure")
check(F(5, 2) == F("2.5") and F(5, 2) / F(1, 2) == 5, "p. 48: 5 measures of nitrous air per 2 measures: 2.5 per measure; common air takes 1/2 of its bulk (p. 41, one measure to two, OCR): ratio 5")
# Dates
check((D(1775, 4, 26) - D(1774, 8, 1)).days == 268, "1 Aug 1774 to 26 Apr 1775: 268 days")
check((D(1775, 3, 15) - D(1775, 3, 1)).days == 14, "1 Mar 1775 to 15 Mar 1775: 14 days")
check((D(1775, 5, 25) - D(1775, 3, 15)).days == 71, "15 Mar 1775 to 25 May 1775 (read): 71 days")
check((D(1775, 5, 25) - D(1775, 4, 26)).days == 29, "26 Apr 1775 to 25 May 1775: 29 days")
check((D(1775, 4, 26) - D(1775, 3, 31)).days == 26 and (D(1775, 3, 31) - D(1775, 2, 28)).days == 31, "28 Feb to 31 Mar 1775: 31 days; 31 Mar to 26 Apr: 26 days")
check((D(1774, 10, 1) - D(1774, 8, 1)).days == 61 and (D(1774, 11, 12) - D(1774, 10, 1)).days == 42, "1 Aug to 1 Oct 1774: 61 days; 1 Oct to 12 Nov 1774: 42 days")
check((D(1775, 3, 1) - D(1774, 11, 19)).days == 102, "19 Nov 1774 (Priestley's candle in Cadet's air) to 1 Mar 1775: 102 days")
check(easter(1775) == D(1775, 4, 16) and weekday(easter(1775)) == "Sunday", "Easter 1775 = 16 April 1775")
print("1 Mar 1775:", weekday(D(1775, 3, 1)), "; 15 Mar 1775:", weekday(D(1775, 3, 15)), "; 31 Mar 1775:", weekday(D(1775, 3, 31)), "; 26 Apr 1775:", weekday(D(1775, 4, 26)), "; 1 Aug 1774:", weekday(D(1774, 8, 1)), "; 25 May 1775:", weekday(D(1775, 5, 25)), "; 28 Feb 1775:", weekday(D(1775, 2, 28)))
pr_b_os, pr_b_ns, pr_d = D(1733, 3, 13), D(1733, 3, 24), D(1804, 2, 6)
check(age(pr_b_ns, pr_d) == (70, 10, 13) and age(pr_b_os, pr_d) == (70, 10, 24), "Priestley died 6 Feb 1804 aged 70 y 10 m 13 d (from 24 Mar 1733 NS); 70 y 10 m 24 d if 13 Mar is counted as printed")
check(weekday(pr_d) == "Monday" and weekday(D(1791, 7, 14)) == "Thursday", "6 Feb 1804 a Monday; 14 July 1791 a Thursday")
check(age(pr_b_ns, D(1774, 8, 1)) == (41, 4, 8), "Priestley on 1 Aug 1774: 41 y 4 m 8 d")
check(age(pr_b_ns, D(1774, 10, 1)) == (41, 6, 7), "Priestley on 1 Oct 1774: 41 y 6 m 7 d")
check(pr_b_ns - pr_b_os == OS_TO_NS, "Old Style to New Style: 11 days in 1733")

# =====================================================================================
section("6. Episode 5.6: the memoir of 1775, the same weights as Bayen")
out_gr = 7 * GROS + 18
check(out_gr == 522 and ONCE - out_gr == 54, "1 once less 7 gros 18 grains = 576 - 522 = 54 grains (needs 72 and 576)")
loss, vol = F(54), F(78)
check(loss / vol == F(9, 13) and close(F(9, 13), 0.69231, 0.00001), "54/78 = 9/13 = 0.6923 grain per pouce cube")
check(close(F(9, 13) / F(2, 3), 1.0385, 0.0001), "9/13 is 1.0385 times 2/3 (printed 'un peu moins de deux tiers')")
lo6 = (loss - F(1, 2)) / (vol + F(1, 2))
check(close(lo6, 0.6815, 0.0001) and lo6 > F(2, 3), "54 +- 1/2 over 78 +- 1/2: the smallest value is 0.6815, still above 2/3")
check(F(2, 3) * vol == 52 and close(F(54) / F(2, 3), 81.0, 1e-9), "the loss that gives exactly 2/3 per pouce cube: 52 grains; the volume that gives 2/3 with 54 grains: 81 pouces cubes")
# Test of the causes (i) units, (ii) loss, (iii) looseness: which loss would give 'un peu moins' than 2/3, e.g. 0.65 to 0.66
check(close(F("0.65") * 78, 50.7, 1e-9) and close(F("0.66") * 78, 51.48, 1e-9), "a value 'a little under 2/3' (0.65 to 0.66) needs a loss of 50.7 to 51.5 grains")
# (i) other ratios of units: with troy 480/oz and 60/drachm the loss would be 480 - (7 x 60 + 18) = 42 (not 2/3 either)
loss_troy = 480 - (7 * 60 + 18)
check(loss_troy == 42 and close(F(42, 78), 0.5385, 0.0001), "if the units were apothecary (480 grains to the ounce, 60 to the drachm): loss 42 grains, 42/78 = 0.538")
check(F(54, 78) != F(2, 3) and F(42, 78) != F(2, 3), "neither assumption of units gives 2/3")
check(close(F(54) / F(78) / RHO, 1.4423, 0.0001), "54/78 over the 0,48 of the memoir of 1774 = 1.442 (a comparison of two printed numbers of different conditions)")
# Bayen 1775 p. 156: 43 onces of water displaced; 'onces' = poids de marc [assumption]; water 1 g/cm3 [assumption]
water_gr = 43 * ONCE
water_cm3 = F(water_gr) * GRAIN_PARIS_MG / 1000
print("43 onces of water = %d grains = %.1f cm3 = %.2f pouces cubes (Lavoisier 78) [assumption: 1 g/cm3, grain 53.12 mg]" % (water_gr, fr(water_cm3), fr(water_cm3 / POUCE3_CM3)))
check(water_gr == 24768 and close(water_cm3 / POUCE3_CM3, 66.32, 0.01), "Bayen's 43 onces of water = 66.3 pouces cubes [assumption] against 78: ratio 0.850")
check(close(F(78) * POUCE3_CM3 / water_cm3, 1.1761, 0.0005), "78 pouces cubes is 1.176 times the water volume of Bayen's 43 onces [assumption]")
# Bayen 1774 (Rozier III p. 284): fluid 15 grains for 13 onces 6 gros of water
w1774 = (13 * 8 + 6) * GROS
check(w1774 == 7920 and close(F(w1774, 15), 528.0, 1e-9), "Bayen 1774: 13 onces 6 gros = 7920 grains of water; 15 grains of the fluid: 1/528")
# Lavoisier memoir (a) p. 431: 1 once calx with 48 grains of charcoal gives 64 pouces of fixed air
check(F(48, 576) == F(1, 12), "48 grains of charcoal are 1/12 of the once of calx")
# The principle: fraction of mercury in the calx by the printed weights, against modern HgO [assumption: Hg 200.59, O 15.999]
hg_frac = F(out_gr, ONCE)
HG, OX = F("200.59"), F("15.999")
hg_modern = HG / (HG + OX)
check(hg_frac == F(29, 32) and close(hg_frac, 0.90625, 1e-12), "printed: 522/576 = 29/32 = 0.90625 of the calx is mercury")
check(close(hg_modern, 0.92613, 0.00002) and close(hg_modern - hg_frac, 0.01988, 0.0001), "modern HgO: Hg fraction 0.9261 [assumption]; difference from the printed 0.0199")
check(close(1 - hg_frac, 0.09375, 1e-12) and close(1 - hg_modern, 0.07387, 0.00002), "weight lost by the calx: 9.375 per cent (printed) against 7.387 per cent (modern HgO)")
# Dates of the memoir
check(weekday(D(1775, 4, 26)) == "Wednesday" and weekday(D(1775, 3, 31)) == "Friday" and weekday(D(1775, 2, 28)) == "Tuesday", "26 Apr 1775 a Wednesday; 31 Mar 1775 a Friday; 28 Feb 1775 a Tuesday")
check((D(1778, 8, 8) - D(1775, 4, 26)).days == 1200, "26 Apr 1775 to 8 Aug 1778 (read again): 1200 days")
print("8 Aug 1778:", weekday(D(1778, 8, 8)), "; 30 Mar 1775:", weekday(D(1775, 3, 30)), "; 30 June 1775:", weekday(D(1775, 6, 30)))
bay_b, bay_d = D(1725, 2, 7), D(1798, 2, 15)
check(age(bay_b, bay_d) == (73, 0, 8), "Bayen 7 Feb 1725 to 15 Feb 1798: 73 y 0 m 8 d")
check(age(bay_b, D(1775, 2, 15)) == (50, 0, 8), "Bayen in Feb 1775: 50 years (the day of the month is not printed)")

# =====================================================================================
section("7. Episode 5.7: Scheele, Bergman, names")
sch_b, sch_d = D(1742, 12, 9), D(1786, 5, 21)
check(age(sch_b, sch_d) == (43, 5, 12), "Scheele 9 Dec 1742 to 21 May 1786: 43 y 5 m 12 d")
check(weekday(D(1774, 9, 30)) == "Friday", "30 Sept 1774 a Friday")
check((D(1777, 7, 13) - D(1774, 9, 30)).days == 1017, "30 Sept 1774 to 13 July 1777: 1017 days")
check(D(1777, 7, 13) - datetime.timedelta(days=730) == D(1775, 7, 14), "730 days before 13 July 1777 = 14 July 1775")
check((D(1775, 7, 14) - D(1774, 9, 30)).days == 287, "30 Sept 1774 to 14 July 1775: 287 days (the letter precedes the 'almost two years')")
check(age(sch_b, D(1774, 9, 30)) == (31, 9, 21), "Scheele at the letter: 31 y 9 m 21 d")
check(age(sch_b, D(1777, 7, 13)) == (34, 7, 4), "Scheele at Bergman's Vorbericht: 34 y 7 m 4 d")
print("13 July 1777:", weekday(D(1777, 7, 13)), "; 16 Apr 1777:", weekday(D(1777, 4, 16)), "; 8 May 1777:", weekday(D(1777, 5, 8)), "; 26 June 1777:", weekday(D(1777, 6, 26)), "; 9 May 1777:", weekday(D(1777, 5, 9)))
check((D(1777, 5, 8) - D(1777, 4, 16)).days == 22, "16 Apr 1777 to 8 May 1777: 22 days")
check((D(1780, 12, 31) - D(1777, 12, 31)).days == 1096, "the volume for 1777 printed in 1780: three years after its year")
# Scheele p. 38: 1 ounce of saltpetre; the air fills the space of 50 Unzen of water (OCR trap '30')
# End: the persons' ages at the death of the other
check(age(cav_b, D(1774, 11, 12)) == (43, 1, 2), "Cavendish at the reading of 12 Nov 1774: 43 y 1 m 2 d")
# Frame doubts: the style of Cavendish's birth date, and the rounding of the empty-space correction of zinc 1
check(age(D(1731, 10, 21), D(1810, 2, 24)) == (78, 4, 3), "if 10 Oct 1731 were Old Style (21 Oct NS): age at death 78 y 4 m 3 d [assumption: 11 days]")
check(close((space_corr(980, Nbar) - 1) / F(43, 4), 0.01052, 0.00005), "zinc 1: the rounding of the correction (0.113 grain) is 1.05 per cent of G = 10.75")

print("\nchecks run: %d" % N_CHECKS)
print("PASS")
