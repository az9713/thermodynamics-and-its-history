"""Episode 7.2 (Glasgow, London, Stockholm, 1777 to 1781): numbers of ep72.md. Run from ROOT:  python -X utf8 -I code/ch07/ep72_numbers.py
Standalone (Fractions only). Every printed number of the episode that is not a quotation is checked here.
Precision rule: a bound comes from the printed precision of the source. prec() compares a printed number with a computed one:
 H = inside the half-unit of the printed digits (the print is a rounding), U = inside one unit (a truncation), D = inside the
 data bound (the raw data allow the difference). The script fails if a flag changes.
Last line: PASS."""
from fractions import Fraction as F

N = 0
FAILS = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    if abs(F(got) - F(want)) > F(tol):
        FAILS.append(label)
        print("FAIL", label, float(F(got)), float(F(want)))


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)
        print("FAIL", label)


def decimals(s):
    s = str(s)
    return len(s.split(".")[1]) if "." in s else 0


def prec(label, printed, computed, expect, data=None):
    """printed: the string as printed. expect: the flags that must hold (any of 'H','U','D')."""
    global N
    N += 1
    p = F(printed)
    hu = F(1, 2) * F(1, 10 ** decimals(printed))
    d = F(computed) - p
    got = ""
    if abs(d) <= hu:
        got += "H"
    elif abs(d) <= 2 * hu:
        got += "U"
    if data is not None and abs(d) <= F(data):
        got += "D"
    if got != expect:
        FAILS.append(label)
        print("FAIL prec", label, "flags", got, "expected", expect, "diff", float(d))
    return d


# ---------------------------------------------------------------- A. Crawford 1779 (pp. 38, 50 to 53, 69 to 72)
def secA():
    # p. 38: Experiment 1, the air of the room
    chk("A p38 17 x 862/16 = 915.875 (printed 'nearly as 915')", F(17 * 862, 16), F("915.875"))
    prec("A p38 915.875 against the printed 915", "915", F(17 * 862, 16), "U")
    r = F(915, 49)
    prec("A p38 915/49 = 18.6735 against the printed 18.6", "18.6", r, "U")
    chk("A p38 size of 915/49 - 18.6", r - F("18.6"), F("0.0734694"), F("1e-6"))
    # p. 52: the specific gravity 1 to 852 from 862 and Priestley's 187 to 185
    prec("A p52 862 x 185/187 = 852.78 against the printed 852", "852", F(862 * 185, 187), "U")
    chk("A p52 15 against 10 is one half greater, not one third", F(15, 10) - 1, F(1, 2))
    chk("A p52 852 x 15/10 = 1278 (printed)", 852 * F(15, 10), 1278)
    chk("A p52 852 x 4/3 = 1136 (what 'one third greater' would give)", 852 * F(4, 3), 1136)
    truth("A p52 the printed 1278 is not the one-third value", 852 * F(4, 3) != 1278)
    chk("A p52 16 x 852/10 = 1363.2", F(16 * 852, 10), F("1363.2"))
    prec("A p53 1363.2 against the printed 1363", "1363", F("1363.2"), "H")
    chk("A p53 1363 x 3/47 = 87 exactly", F(1363) * F(3, 47), 87)
    prec("A p53 1363.2 x 3/47 = 87.0128 against the printed 87", "87", F("1363.2") * F(3, 47), "H")
    # the datum: rise 54 - 51 = 3, fall 101 - 54 = 47
    chk("A rise 54 - 51", 54 - 51, 3)
    chk("A fall 101 - 54", 101 - 54, 47)
    chk("A sensitivity 1363/47 = 29 per degree of the rise", F(1363, 47), 29)
    chk("A the allowance of 1/4 degree moves the result by 29/4 = 7.25", F(1363, 47) / 4, F("7.25"))
    chk("A sensitivity to the fall 87/47 = 1.851 per degree", F(87, 47), F("1.8511"), F("1e-4"))
    # whole-degree readings: half-unit 1/2 each, so a difference of two readings has bound 1
    hi = F(1363) * 4 / 46
    lo = F(1363) * 2 / 48
    chk("A upper value of 87 with rise 4 and fall 46", hi, F("118.5217"), F("1e-4"))
    chk("A lower value of 87 with rise 2 and fall 48", lo, F("56.7917"), F("1e-4"))
    truth("A 87 lies between the bounds", lo < 87 < hi)
    chk("A the printed 3 changes by 1/3 of itself", F(1, 3), F("0.3333"), F("1e-4"))
    # p. 53 and p. 50
    prec("A p53 87/18.6 = 4.6774 against the printed 4.6", "4.6", F(87) / F("18.6"), "U")
    chk("A p53 size 87/18.6 - 4.6", F(87) / F("18.6") - F("4.6"), F("0.0774194"), F("1e-6"))
    prec("A p53 87/(915/49) = 4.659 against the printed 4.6", "4.6", F(87) / F(915, 49), "U")
    chk("A p50 78/20 = 3.9", F(78, 20), F("3.9"))
    chk("A p50 27 to 25 is 1 2/25 (1.08)", F(27, 25), F("1.08"))
    chk("A p50 the page prints 1 2/27 = 29/27", 1 + F(2, 27), F(29, 27))
    chk("A p50 27/25 - 29/27 = 4/675", F(27, 25) - F(29, 27), F(4, 675))
    f1 = F(27, 25) / F("3.9")
    f2 = F(29, 27) / F("3.9")
    prec("A p50 water to fixed air with 27/25: 3.611 against the printed 3.6", "3.6", 1 / f1, "H")
    prec("A p50 water to fixed air with 29/27: 3.631 against the printed 3.6", "3.6", 1 / f2, "H")
    chk("A p50 fixed air to water with 27/25 = 0.2769", f1, F("0.276923"), F("1e-6"))
    prec("A p51 18.6 x 3.6 = 66.96 against the printed 67", "67", F("18.6") * F("3.6"), "H")
    prec("A p51 (915/49) x 3.611 = 67.4 against the printed 67", "67", F(915, 49) / f1, "H")
    chk("A p51 Experiment X: the air in the room 52, the water 51, the final 54: the final is 2 above the room", 54 - 52, 2)
    chk("A p52 1 degree in 20 minutes is 1/4 degree in 5 minutes", F(1, 20) * 5, F(1, 4))
    # pp. 13 to 15 (OCR): antimony and ice
    chk("A p13 ice 32 to 26 = 6, antimony 20 to 26 = 6", F(32 - 26), F(26 - 20))
    chk("A p13 c_ice/c_antimony = 3 x 6/6 = 3", F(3 * 6, 6), 3)
    chk("A p14 ice 32 to 27 = 5, antimony 12 to 27 = 15", F(15, 5), 3)
    chk("A p13 mixture temperature with c_ice = 3 c_a: (3 x 20 + 3 x 32)/6 = 26", F(3 * 20 + 3 * 32, 6), 26)
    chk("A p14 mixture temperature (12 + 3 x 32)/4 = 27", F(12 + 3 * 32, 4), 27)
    # pp. 69 to 72: respiration
    chk("A p69 11 1/2 to 10 is 115 to 100", F("11.5") / 10, F(115, 100))
    chk("A p71 115 to 100 is 23 to 20", F(115, 100), F(23, 20))
    chk("A p71 100 to 115 is 20 to 23", F(100, 115), F(20, 23))
    chk("A p71 230 x 20/23 = 200", F(230 * 20, 23), 200)
    chk("A p72 230 - 200 = 30", 230 - 200, 30)
    chk("A p72 96 - 30 = 66", 96 - 30, 66)
    chk("A p71 200 x 67 = 13400", 200 * 67, 13400)
    chk("A p71 13400/1050 = 12.76", F(13400, 1050), F("12.7619"), F("1e-4"))
    truth("A p71 13400/1050 is more than 12 (the page: 'more than 12 times')", F(13400, 1050) > 12)
    prec("A p69 and p71: 1.0300/0.8928 (1788) against 11 1/2 to 10 = 1.15", "1.15", F("1.0300") / F("0.8928"), "H")
    chk("A Magellan N 413: 69 x 200 = 13800", 69 * 200, 13800)


# ---------------------------------------------------------------- B. Crawford 1788 (pp. 264, 332, 489 to 491)
def secB():
    chk("B 87/4.7490 = 18.32", F(87) / F("4.7490"), F("18.3196"), F("1e-4"))
    chk("B 18.6/1.79 = 10.39", F("18.6") / F("1.79"), F("10.3911"), F("1e-4"))
    chk("B 4.7490/1.79 = 2.653 (1788) against 87/18.6 = 4.677 (1779)", F("4.7490") / F("1.79"), F("2.6531"), F("1e-4"))
    chk("B arterial/venous 1.0300/.8928 = 1.1537", F("1.0300") / F(".8928"), F("1.153674"), F("1e-6"))
    chk("B 1/3.6 = 0.2778 against fixed air 1.0454", F(10, 36), F("0.27778"), F("1e-5"))
    chk("B 1.0454 / 0.2778 = 3.76", F("1.0454") / F("0.27778"), F("3.763"), F("1e-3"))
    prec("B chalk .2564 (1788 p. 490) against 20/78 (1779 p. 50)", ".2564", F(20, 78), "H")
    truth("B C3: Oats .4160 stands before Vitriolic acid .4290 in a table in descending order", F(".4160") < F(".4290"))
    chk("B p264 (OCR) 1333/6.11 = 218.17", F(1333) / F("6.11"), F("218.1669"), F("1e-4"))
    prec("B p264 1333/6.11 against the printed 218", "218", F(1333) / F("6.11"), "H")
    chk("B p264 1333 + 218 = 1551", 1333 + 218, 1551)
    chk("B p332 13/10.3 = 1.262", F(13) / F("10.3"), F("1.26214"), F("1e-5"))
    # the metals, pp. 490 and 491 (IMG), against Kirwan (Magellan p. 177) and Wilcke (p. 70)
    kir = {"iron": "0.125", "tin": "0.068", "lead": "0.050", "antimony": "0.086"}
    wil = {"iron": "0.126", "tin": "0.060", "lead": "0.042", "antimony": "0.063"}
    cra = {"iron": ".1269", "tin": ".0704", "lead": ".0352", "antimony": ".0645"}
    want = {"iron": "0.985", "tin": "0.966", "lead": "1.420", "antimony": "1.333"}
    for k in kir:
        chk("B Kirwan/Crawford " + k, F(kir[k]) / F(cra[k]), F(want[k]), F("1e-3"))
    chk("B Wilcke/Crawford lead 0.042/.0352 = 1.19", F(wil["lead"]) / F(cra["lead"]), F("1.193"), F("1e-3"))
    chk("B Wilcke/Crawford antimony 0.063/.0645 = 0.977", F(wil["antimony"]) / F(cra["antimony"]), F("0.977"), F("1e-3"))


# ---------------------------------------------------------------- C. Wilcke 1781 (pp. 57 to 62, 70, 74)
GOLD = [("73", "3.5", "19.857"), ("62.5", "3", "19.833"), ("53", "2.5", "20.500"), ("48", "2.25", "20.333"),
        ("39.5", "2", "18.750"), ("35", "1.75", "19.000")]
LEAD = [("86", "3.5", "23.571"), ("83", "3.25", "24.538"), ("74", "3", "23.666"), ("73", "3", "23.333"),
        ("58", "2.5", "22.200"), ("55", "2.25", "24.777"), ("52.5", "2.25", "22.333"), ("42", "1.75", "23.000"),
        ("34.5", "1.5", "22.000")]
SILVER = [("89", "6.5", "12.692"), ("78", "6", "12.000"), ("70", "5.5", "11.727"), ("63", "4.75", "12.263"),
          ("56", "4.25", "12.176"), ("50", "4", "11.500"), ("44.5", "3.5", "11.714")]


def kw(a, b):
    return (F(a) - F(b)) / F(b)


def secC():
    # the mixing equation with equal weights: s (A - N) = N, so s = 1/K and K = (A - N)/N
    chk("C K for A = 73 and N = 3 1/2", kw("73", "3.5"), F(139, 7))
    chk("C D column: 73/(19.040 + 1) = 3.642 (printed 3.642)", F(73) / F("20.040"), F("3.6427"), F("1e-4"))
    # data bound: N is printed in quarter degrees (half-unit 1/8), A in whole or half degrees
    chk("C dK/dN x 1/8 at gold row 1 = 73/3.5^2/8 = 0.745", F(73) / F("3.5") ** 2 / 8, F("0.7449"), F("1e-3"))
    chk("C dK/dN x 1/8 at gold row 3 = 53/2.5^2/8 = 1.06", F(53) / F("2.5") ** 2 / 8, F("1.06"))
    chk("C dK/dA x 1/2 at gold row 1 = 1/3.5/2 = 0.143", F(1) / F("3.5") / 2, F("0.1429"), F("1e-4"))
    chk("C dK/dA x 1/2 at gold row 3 = 1/2.5/2 = 0.2", F(1) / F("2.5") / 2, F("0.2"))
    chk("C sum of the two bounds at gold row 3 = 1.26", F(53) / F("2.5") ** 2 / 8 + F(1) / F("2.5") / 2, F("1.26"))
    # gold rows of p. 61
    for a, b, e in GOLD:
        db = F(a) / F(b) ** 2 / 8
        if e == "20.500":
            d = prec("C gold row 3 K(53; 2 1/2) = 20.200 against the printed 20.500", e, kw(a, b), "D", data=db)
            chk("C gold row 3 size -0.3", d, F("-0.3"))
        else:
            prec("C gold K(%s; %s) against the printed %s" % (a, b, e), e, kw(a, b), "HD", data=db)
    chk("C gold row 3: A that gives 20.500 with N = 2 1/2 is 53.75", F("20.5") * F("2.5") + F("2.5"), F("53.75"))
    chk("C gold row 3: N that gives 20.500 with A = 53 is 2.465 (not a quarter)", F(53) / F("21.5"), F("2.46512"), F("1e-5"))
    gm = sum(F(e) for _, _, e in GOLD) / 6
    prec("C gold mean of the six printed K against the printed 19.712", "19.712", gm, "H")
    gm2 = sum(kw(a, b) for a, b, _ in GOLD) / 6
    chk("C gold mean with K of row 3 computed = 19.6623", gm2, F("19.6623"), F("1e-4"))
    s_mean = 1 / gm
    s_inv = sum(1 / F(e) for _, _, e in GOLD) / 6
    chk("C 1/mean(K) = 0.050730", s_mean, F("0.050730"), F("1e-6"))
    chk("C mean(1/K) = 0.050785", s_inv, F("0.050785"), F("1e-6"))
    truth("C both round down to the printed 0.050", int(s_mean * 1000) == 50 and int(s_inv * 1000) == 50)
    # lead rows of p. 62
    bad = []
    for i, (a, b, e) in enumerate(LEAD, 1):
        d = kw(a, b) - F(e)
        if abs(d) > F("0.0011"):
            bad.append((i, float(d)))
    truth("C lead: only row 6 differs from its printed K by more than the last digit", [r for r, _ in bad] == [6])
    chk("C lead row 6: K(55; 2 1/4) = 23.444 against printed 24.777, size", kw("55", "2.25") - F("24.777"), F("-1.3326"), F("1e-4"))
    truth("C lead row 6 is inside the data bound 55/2.25^2/8 = 1.358", abs(kw("55", "2.25") - F("24.777")) <= F(55) / F("2.25") ** 2 / 8)
    chk("C lead row 6: A that gives 24.777 with N = 2 1/4 is 58", F("24.777") * F("2.25") + F("2.25"), F(58), F("1e-2"))
    prec("C lead row 3: (74 - 3)/3 = 23.667 against 23.666 (truncation)", "23.666", kw("74", "3"), "U")
    lm = sum(F(e) for _, _, e in LEAD) / 9
    d = prec("C flag a: lead mean of the nine printed K = 23.2687 against the printed 23.515", "23.515", lm, "")
    chk("C flag a: size", d, F("-0.2463"), F("1e-4"))
    chk("C flag a: sum of the nine printed K = 209.418", sum(F(e) for _, _, e in LEAD), F("209.418"))
    chk("C flag a: the printed mean times 9 = 211.635", F("23.515") * 9, F("211.635"))
    # silver rows of p. 62
    for a, b, e in SILVER:
        prec("C silver K(%s; %s) against %s" % (a, b, e), e, kw(a, b), "H")
    sm = sum(F(e) for _, _, e in SILVER) / 7
    prec("C silver mean of the seven printed K against the printed 12.010", "12.010", sm, "H")
    prec("C copper mean of the seven printed K against the printed 8.750", "8.750",
         sum(F(x) for x in ["9.171", "9.064", "9.000", "8.920", "8.565", "8.302", "8.230"]) / 7, "H")
    d = prec("C bismuth mean of the three printed K = 23.0627 against the printed 23.082 (blurred print)", "23.082",
             sum(F(x) for x in ["23.285", "23.303", "22.600"]) / 3, "")
    chk("C bismuth size", d, F("-0.0193"), F("1e-4"))
    # the 12 rows of p. 70 (g, d, specific heat, relative heat, expected flags)
    tab = [
        ("Gull", "19.040", "19.712", "0.050", "0.966", "U", "H"), ("Bly", "11.456", "23.515", "0.042", "0.487", "U", "H"),
        ("Silfver", "10.001", "12.010", "0.082", "0.833", "", "H"), ("Vismuth", "9.861", "23.082", "0.043", "0.427", "H", "H"),
        ("Koppar", "8.784", "8.750", "0.114", "1.027", "H", ""), ("Messing", "8.356", "8.604", "0.116", "0.971", "H", "H"),
        ("Jarn", "7.876", "7.933", "0.126", "0.993", "H", "H"), ("Tenn", "7.380", "16.621", "0.060", "0.444", "H", "H"),
        ("Zinck", "7.154", "9.730", "0.102", "0.735", "U", "H"), ("Antimonium", "6.107", "15.818", "0.063", "0.390", "H", ""),
        ("Agath", "2.648", "5.114", "0.195", "0.517", "U", "U"), ("Glas", "2.386", "5.326", "0.187", "0.448", "U", "H"),
    ]
    for name, g, dv, sh, rel, e1, e2 in tab:
        prec("C p70 %s specific heat 1/%s against %s" % (name, dv, sh), sh, 1 / F(dv), e1)
        prec("C p70 %s relative heat %s/%s against %s" % (name, g, dv, rel), rel, F(g) / F(dv), e2)
    trunc = [int(1 / F(dv) * 1000) / F(1000) == F(sh) for _, g, dv, sh, rel, e1, e2 in tab]
    chk("C the print of the specific heat is the truncation to 3 decimals in 11 of 12 rows", sum(trunc), 11)
    truth("C the row that is not a truncation is Silfver", [r[0] for r, t in zip(tab, trunc) if not t] == ["Silfver"])
    rnd = [round(1 / F(dv), 3) == F(sh) for _, g, dv, sh, rel, e1, e2 in tab]
    chk("C the print of the specific heat is the rounding to 3 decimals in 6 of 12 rows", sum(rnd), 6)
    rel_h = [abs(F(g) / F(dv) - F(rel)) <= F("0.0005") for _, g, dv, sh, rel, e1, e2 in tab]
    chk("C the printed relative heat is a rounding in 9 rows", sum(rel_h), 9)
    chk("C flag c: silver 1/12.010 = 0.0833", 1 / F("12.010"), F("0.0832639"), F("1e-6"))
    chk("C flag c: silver 0.082 x 10.001 = 0.820 against the printed 0.833", F("0.082") * F("10.001"), F("0.820082"), F("1e-6"))
    chk("C flag c: silver 0.0833 x 10.001 = 0.833", F("0.0833") * F("10.001"), F("0.8330833"), F("1e-6"))
    chk("C flag d: copper 8.784/8.750 = 1.0039", F("8.784") / F("8.750"), F("1.003886"), F("1e-6"))
    chk("C flag d: copper printed 1.027 minus computed 1.0039 = 0.0231", F("1.027") - F("8.784") / F("8.750"), F("0.023114"), F("1e-6"))
    chk("C flag e: antimony 6.107/15.818 = 0.3861", F("6.107") / F("15.818"), F("0.386079"), F("1e-6"))
    prec("C flag e: with 6.170 (OCR of the header of the trial): 0.3901 against 0.390", "0.390", F("6.170") / F("15.818"), "H")
    chk("C Robison 1803: 1/19 against 1/19.712", F(1, 19) - 1 / F("19.712"), F("0.0019011"), F("1e-6"))
    chk("C Robison 1/19 = 0.0526", F(1, 19), F("0.0526316"), F("1e-6"))


# ---------------------------------------------------------------- D. Magellan 1780 (pp. 165, 176, 177)
def secD():
    chk("D N401 (OCR): 72 x 9/5 = 129.6 Fahrenheit (the print: 100 to 180)", 72 * F(9, 5), F("129.6"))
    chk("D N400: 162 - 32 = 130", 162 - 32, 130)
    chk("D N408: 10 x 129.6 = 1296", 10 * F("129.6"), 1296)
    chk("D N408: 9 x 129.6 = 1166.4", 9 * F("129.6"), F("1166.4"))
    chk("D N408: 1.000/0.900 = 10 to 9", F("1.000") / F("0.900"), F(10, 9))
    chk("D N408 A: 10 x 140 = 1400", 10 * 140, 1400)
    chk("D N408 A: 1400 x 9/10 = 1260", 1400 * F(9, 10), 1260)
    chk("D N408 A: 10 x 147 = 1470", 10 * 147, 1470)
    chk("D N408 A: 9 x 147 = 1323", 9 * 147, 1323)
    chk("D N408 A: 1470 x 9/10 = 1323", 1470 * F(9, 10), 1323)
    chk("D Black's 147 against Wilcke's 130: 17 degrees", 147 - 130, 17)
    chk("D N413: 1867/27 = 69.15 (printed 69)", F(1867, 27), F("69.148"), F("1e-3"))
    prec("D N413: 1867/27 against the printed 69", "69", F(1867, 27), "H")
    chk("D p177 18,670/0,270 = 69.148", F("18.670") / F("0.270"), F("69.148"), F("1e-3"))
    chk("D p177 18,670 is 915/49 = 18.6735 to two decimals", round(F(915, 49), 2), F("18.67"))
    truth("D p177 18,670 is within 0.005 of 915/49 (a rounding to two decimals)", abs(F(915, 49) - F("18.670")) <= F("0.005"))
    chk("D p177 mercury 1/0,033 = 30.3", 1 / F("0.033"), F("30.303"), F("1e-3"))
    chk("D p177 fixed air 0,270 against Crawford's 0.2769 (1779): 0.0069", F("0.2769") - F("0.270"), F("0.0069"), F("1e-4"))
    chk("D the table has 23 rows on the left and 20 on the right", 23 + 20, 43)
    chk("D p177 Kirwan's ice 0,900 is 9/10 of water", F("0.900"), F(9, 10))
    chk("D p177 87,000 is Crawford's 87", F("87.000"), 87)


# ---------------------------------------------------------------- E. years and counts (differences of printed years)
def secE():
    chk("E Crawford 1795 - 1748 = 47 years (difference of years)", 1795 - 1748, 47)
    chk("E Wilcke 1796 - 1732 = 64 years", 1796 - 1732, 64)
    chk("E Kirwan 1812 - 1733 = 79 years", 1812 - 1733, 79)
    chk("E Magellan 1790 - 1722 = 68 years", 1790 - 1722, 68)
    chk("E Crawford: experiments 1777, book 1779: 2 years", 1779 - 1777, 2)
    chk("E Crawford: second edition 1788, 9 years after the first", 1788 - 1779, 9)
    chk("E Magellan announces the second edition in 1780; it is printed 8 years later", 1788 - 1780, 8)
    chk("E Wilcke 1781 against his paper of 1772: 9 years", 1781 - 1772, 9)
    chk("E Magellan 1780 to Wilcke Jan.-Mar. 1781: one year", 1781 - 1780, 1)
    chk("E Wilcke pp. 49 to 78 are 30 pages", 78 - 49 + 1, 30)
    chk("E Wilcke pp. 57 to 60 are 4 pages", 60 - 57 + 1, 4)
    chk("E Crawford 1788 table pp. 489 to 491 are 3 pages", 491 - 489 + 1, 3)
    chk("E p. 70 lists water and 12 bodies: 13 lines", 1 + 12, 13)
    chk("E p. 74 lists water and 13 lines of bodies (Zinck twice, 0.735 and 0.727): 14 lines", 1 + 13, 14)
    truth("E the second Zinck of p. 74 (0.727) differs from the first (0.735) by 0.008", F("0.735") - F("0.727") == F("0.008"))
    chk("E Magellan pp. 165 to 177 are 13 pages", 177 - 165 + 1, 13)


def main():
    secA(); secB(); secC(); secD(); secE()
    print("checks:", N)
    if FAILS:
        print("FAILS:", FAILS)
        raise SystemExit(1)
    print("PASS")


main()
