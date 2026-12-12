"""Episode 10.3 (chapter 10): numbers of ch10/ep103.md (Dalton, A New System of Chemical Philosophy, Part II, 1810: Tables 1 and 2 of p. 560 and
the passage of pp. 555 to 559 on Gay-Lussac's volumes).
Run from ROOT:  python -X utf8 code/ch10/ep103_numbers.py
Sections: A dates; B Table 1 (three columns checked against the others); C the arithmetic of the passage; D Table 2 (the 11 pairs of measures);
E the number 1.97 against 2 and against the paper of 1805.
Exactness model (as in ep101_numbers.py): every printed decimal and every printed whole number that is a measured quantity has the half-unit of its last digit;
the atom weight of hydrogen, 1, is the definition of the unit (half-width 0); the volume ratios of Gay-Lussac that Dalton uses (1 azote : 3 hydrogen, condensed to
2 volumes; 2 hydrogen : 1 oxygen in water) are statements of the theory under test and have half-width 0 in the step that tests them; the weight of 100 cubic inches
of air, 31 grains, is shown both ways (definition; printed whole number)."""
from datetime import date
from fractions import Fraction as F

from ep10_lib import chk, truth, prec_all, bound, wd, days, D, hw, finish

T1 = {  # name: (atom weight P, weight of 100 cubic inches in grains, specific gravity air = 1, diameter, atoms in a given volume), p. 560
    "hydrogen": ("1", "2.5", ".08", "1.000", "1000"), "oxygen": ("7", "34", "1.10", ".794", "2000"), "azote": ("5", "30.2", ".97", ".747", "2400"),
    "muriatic acid": ("22", "39.5", "1.24", "1.12", "700"), "ammonia": ("6", "18.6", ".60", ".909", "1330"), "oxymur. acid": ("29", "76", "2.46", ".981", "1060"),
    "nitrous gas": ("12", "32.2", "1.04", ".980", "1060"), "nitrous oxide": ("17", "50", "1.60", ".947", "1180"), "carbonic oxide": ("12.4", "29", ".94", "1.020", "940"),
    "carbonic acid": ("19.4", "47", "1.52", "1.00", "1000"), "sulphurous acid": ("27", "71", "2.30", ".95", "1170"), "olefiant gas": ("6.4", "29.5", ".95", ".81", "1890"),
    "carburetted hyd.": ("7.4", "18.6", ".60", "1.00", "1000"), "sulphureted hyd.": ("14", "36", "1.16", "1.00", "1000"), "phosphur. hyd.": ("10", "26", ".84", "1.00", "1000"),
    "superfluate of silex": ("75", "130", "4.20", "1.15", "658")}


def flags(printed, c, lo, hi):
    p = D(printed)
    hp = hw(printed)
    d = c - p
    g = ""
    if abs(d) <= hp:
        g += "H"
    elif abs(d) <= 2 * hp:
        g += "U"
    if lo <= p <= hi:
        g += "D"
    return g


def sec_a():
    for (y, m, d), w in {(1810, 9, 28): "Friday", (1809, 11, 13): "Monday", (1808, 12, 31): "Saturday", (1809, 12, 11): "Monday"}.items():
        chk("A weekday %d-%02d-%02d" % (y, m, d), wd(y, m, d) == w, True)
    chk("A the preface 'Nov. 1810' is 34 to 63 days after 28 Sept. 1810", (days(date(1810, 9, 28), date(1810, 11, 1)), days(date(1810, 9, 28), date(1810, 11, 30))), (34, 63))
    chk("A the preface is 669 to 698 days after the reading of 31 Dec. 1808",
        (days(date(1808, 12, 31), date(1810, 11, 1)), days(date(1808, 12, 31), date(1810, 11, 30))), (670, 699))
    chk("A the preface is 325 to 354 days after Dalton's letter of 11 Dec. 1809 (the days run 11 Dec. 1809 to 1 and 30 Nov. 1810)",
        (days(date(1809, 12, 11), date(1810, 11, 1)), days(date(1809, 12, 11), date(1810, 11, 30))), (325, 354))


def sec_b():
    # (a) the weight of 100 cubic inches against 31 grains x specific gravity
    out_def, out_box = [], []
    for k, (aw, w, sg, dia, n) in T1.items():
        c, lo, hi = bound(lambda a, s: a * s, [(31, 0), sg])
        g = flags(w, c, lo, hi)
        if "D" not in g:
            out_def.append(k)
        c, lo, hi = bound(lambda a, s: a * s, ["31", sg])
        if "D" not in flags(w, c, lo, hi):
            out_box.append(k)
    chk("B (a) rows whose weight lies outside the bound of 31 x specific gravity, 31 a definition", out_def,
        ["muriatic acid", "oxymur. acid", "nitrous oxide", "sulphurous acid", "superfluate of silex"])
    chk("B (a) rows outside the bound, 31 a printed whole number (half-unit 0.5)", out_box, ["muriatic acid"])
    c, lo, hi = bound(lambda a, s: a * s, ["31", "1.24"])
    chk("B (a) muriatic acid: centre and bound with 31 boxed", (float(F(31) * F("1.24")), round(float(lo), 2), round(float(hi), 2)), (38.44, 37.67, 39.22), 0.005)
    c, lo, hi = bound(lambda a, s: a * s, [(31, 0), "1.24"])
    chk("B (a) muriatic acid: bound with 31 a definition", (round(float(lo), 3), round(float(hi), 3)), (38.285, 38.595), 0.0005)
    chk("B (a) muriatic acid 39.5 is above 38.44 by (per cent)", float((F("39.5") / (31 * F("1.24")) - 1) * 100), 2.76, 0.005)
    # (b) atoms in a given volume from specific gravity and atom weight, hydrogen = 1000
    outside, near = [], {}
    for k, (aw, w, sg, dia, n) in T1.items():
        a_in = (D(aw), 0) if k == "hydrogen" else aw
        c, lo, hi = bound(lambda s, a, sh: 1000 * (s / a) / sh, [sg, a_in, ".08"])
        g = flags(n, c, lo, hi)
        near[k] = float((c / D(n) - 1) * 100)
        if "D" not in g:
            outside.append(k)
    chk("B (b) rows whose atom count lies outside the bound of 1000 x (specific gravity / atom weight) / (the same for hydrogen)", outside, ["sulphurous acid"])
    chk("B (b) sulphurous acid: computed against printed 1170 (per cent)", near["sulphurous acid"], -9.0, 0.05)
    chk("B (b) ammonia: computed against printed 1330 (per cent)", near["ammonia"], -6.0, 0.05)
    chk("B (b) oxymuriatic acid: computed against printed 1060 (per cent)", near["oxymur. acid"], 0.0, 0.05)
    chk("B (b) the largest of the other 14 differences, in absolute per cent", max(abs(v) for k, v in near.items() if k not in ("sulphurous acid", "ammonia", "hydrogen")), 6.4, 0.05)
    prec_all("B (b) sulphurous acid, 1000 x (2.30 / 27) / (.08 / 1)", "1170", lambda s, a, sh: 1000 * (s / a) / sh, ["2.30", "27", ".08"], "")
    c, lo, hi = bound(lambda s, a, sh: 1000 * (s / a) / sh, ["2.30", "27", ".08"])
    chk("B (b) sulphurous acid, bound", (round(float(lo)), round(float(hi))), (982, 1160), 1)
    # (c) the diameter from the number of atoms in a given volume
    kinds = {}
    for k, (aw, w, sg, dia, n) in T1.items():
        c, lo, hi = bound(lambda n_: F(1000) / n_, [n])
        c3, lo3, hi3 = float(c) ** (1 / 3), float(lo) ** (1 / 3), float(hi) ** (1 / 3)
        kinds[k] = flags(dia, F(c3), F(lo3), F(hi3))
    chk("B (c) rows with the flag H on the diameter", sorted(k for k, g in kinds.items() if "H" in g), sorted(
        ["hydrogen", "oxygen", "azote", "ammonia", "oxymur. acid", "carbonic acid", "sulphurous acid", "olefiant gas", "carburetted hyd.", "sulphureted hyd.",
         "phosphur. hyd.", "superfluate of silex"]))
    chk("B (c) rows with the flag U on the diameter", sorted(k for k, g in kinds.items() if "U" in g), ["carbonic oxide", "muriatic acid", "nitrous gas", "nitrous oxide"])
    chk("B (c) rows with no flag on the diameter", [k for k, g in kinds.items() if g == ""], [])
    chk("B (c) muriatic acid: 1.12 printed against (1000 / 700)^(1/3)", float((F(1000) / 700) ** (1 / 3)), 1.1262, 0.00005)
    chk("B Table 1 has 16 rows", len(T1), 16)
    chk("B hydrogen row: atoms 1000 and diameter 1.000 follow from the unit", (D(T1["hydrogen"][4]), D(T1["hydrogen"][3])), (1000, 1))
    chk("B oxygen to hydrogen, atoms in a given volume", F(T1["oxygen"][4]) / F(T1["hydrogen"][4]), 2)
    chk("B weights of atoms: hydrogen 1, oxygen 7, azote 5", tuple(D(T1[k][0]) for k in ("hydrogen", "oxygen", "azote")), (1, 7, 5))
    # the weights as sums: nitrous gas 12 = 5 + 7, nitrous oxide 17 = 2 x 5 + 7, ammonia 6 = 5 + 1, carbonic acid 19.4 = 5.4 + 2 x 7, sulphurous acid 27 = 13 + 2 x 7
    chk("B atom weights as sums: nitrous gas, nitrous oxide, ammonia, carbonic acid, sulphurous acid",
        (5 + 7, 2 * 5 + 7, 5 + 1, F("5.4") + 14, 13 + 14), (12, 17, 6, F("19.4"), 27))


def sec_c():
    chk("C 85.7 + 14.3", F("85.7") + F("14.3"), 100)
    chk("C 87.4 + 12.6", F("87.4") + F("12.6"), 100)
    prec_all("C 85.662 : 14.338 rounded by Dalton to 85.7", "85.7", lambda a: a, ["85.662"], "H")
    prec_all("C 14.338 rounded to 14.3", "14.3", lambda a: a, ["14.338"], "H")
    prec_all("C 87.41 rounded to 87.4", "87.4", lambda a: a, ["87.41"], "H")
    prec_all("C 12.59 rounded to 12.6", "12.6", lambda a: a, ["12.59"], "H")
    c, lo, hi = prec_all("C 87.4 / 12.6 ('nearly 7 to 1')", "6.94", lambda a, b: a / b, ["87.4", "12.6"], "HD")
    chk("C 87.4 / 12.6 bound", (round(float(lo), 3), round(float(hi), 3)), (6.905, 6.968), 0.0005)
    chk("C 2 x 87.4 / 12.6 ('nearly 14 times')", float(2 * F("87.4") / F("12.6")), 13.87, 0.005)
    chk("C 85 / 15 = 5 2/3 and 2 x 85 / 15 = 11 1/3", (F(85, 15), 2 * F(85, 15)), (F(17, 3), F(34, 3)))
    # step 6: Henry's 120 and the volumes of Gay-Lussac
    chk("C 100 ammonia = 50 azote + 150 hydrogen by Gay-Lussac (1 : 3 condensed to 2 volumes)", (F(100, 2) * 1, F(100, 2) * 3), (50, 150))
    chk("C 150 hydrogen need 75 oxygen (2 : 1)", F(150, 2), 75)
    c, lo, hi = prec_all("C 100 x 75 / 120 (printed 62.5)", "62.5", lambda h: 100 * 75 / h, ["120"], "HD")
    chk("C 62.5 bound (120 at its half-unit)", (round(float(lo), 2), round(float(hi), 2)), (62.24, 62.76), 0.005)
    truth("C 50 lies outside the bound", not (lo <= 50 <= hi))
    chk("C 62.5 is above 50 by (per cent of 50)", float((F("62.5") / 50 - 1) * 100), 25.0)
    # step 8: 250 hydrogen need 125 oxygen against 120
    chk("C 250 hydrogen need 125 oxygen", F(250, 2), 125)
    chk("C 125 - 120 = 5, 4.0 per cent of 125", (125 - 120, float(F(5, 125) * 100)), (5, 4.0), 1e-9)
    c, lo, hi = bound(lambda h, b: h / 2 - b, ["250", "120"])
    chk("C the difference 250/2 - 120 with both printed numbers at their half-unit", (float(lo), float(hi)), (4.25, 5.75))
    chk("C that difference in per cent of 125", (round(float(lo) / 125 * 100, 1), round(float(hi) / 125 * 100, 1)), (3.4, 4.6))
    # step 5: Davy's weights converted by Dalton (112) and by the memoir's densities
    conv = lambda wn, wo, o, n: 100 * (wo / o) / (wn / n)
    c, lo, hi = prec_all("C 112 with Dalton's densities 1.10 and 0.97", "112", conv, ["44.05", "55.95", "1.10", "0.97"], "HD")
    chk("C 112.00 and bound", (round(float(c), 3), round(float(lo), 3), round(float(hi), 3)), (112.004, 110.900, 113.118), 0.001)
    c, lo, hi = prec_all("C 111.54 with the memoir's densities, against Dalton's 112", "112", conv, ["44.05", "55.95", "1.10359", "0.96913"], "H")
    chk("C 111.539 and bound", (round(float(c), 3), round(float(lo), 3), round(float(hi), 3)), (111.539, 111.516, 111.563), 0.001)
    truth("C 108.9 lies below both bounds", F("108.9") < bound(conv, ["44.05", "55.95", "1.10", "0.97"])[1])
    chk("C 112 is 12 per cent above 100 (Dalton's 'overrated 12 per cent')", float(F(112, 100) - 1) * 100, 12.0, 1e-9)
    chk("C 112 against 108.9 (per cent of 108.9)", float((F(112) / F("108.9") - 1) * 100), 2.85, 0.005)
    chk("C the ratio of oxygen to azote densities in Dalton's Table 1", float(F("1.10") / F("0.97")), 1.1340, 0.0001)
    chk("C 100 azote with 112 oxygen is 1 : 1.12; with 120 (Dalton's own nitrous gas, p. 331) 1 : 1.2", (F(112, 100), F(120, 100)), (F("1.12"), F("1.2")))
    # steps 1 to 2 of the passage: the numbers of Gay-Lussac for nitric and nitrous acid against Dalton's own range
    chk("C Gay-Lussac: 1 oxygen to 2 nitrous gas (nitric acid), to 3 (nitrous acid); Dalton: 1 oxygen to 1.3 up to 3.5 of nitrous gas", (2, 3, F("1.3"), F("3.5")), (2, 3, F("1.3"), F("3.5")))
    chk("C 2 and 3 lie between 1.3 and 3.5", all(F("1.3") < x < F("3.5") for x in (2, 3)), True)


def sec_d():
    pairs = [("ammonia gas (azote : hydrogen)", "52", "133"), ("water (oxygen : hydrogen)", "100", "200"), ("nitrous gas (azote : oxygen)", "46", "55"),
             ("nitrous oxide (azote : oxygen)", "99", "58"), ("nitric acid (nitrous gas : oxygen)", "180", "100"), ("nitrous acid (nitrous gas : oxygen)", "360", "100"),
             ("oxymuriatic acid (muriatic acid : oxygen)", "150", "50"), ("sulphuric acid (sulphurous acid : oxygen)", "100", "50"),
             ("muriate of ammonia (muriatic acid : ammonia gas)", "100", "100"), ("carbonate of ammonia (carbonic acid : ammonia gas)", "100", "80"),
             ("subcarbonate of ammonia (carbonic acid : ammonia gas)", "100", "160")]
    simple = sorted({F(k, m) for k in range(1, 4) for m in range(1, 4)})
    chk("D pairs of Table 2", len(pairs), 11)
    exact, dev, inbox = [], {}, []
    for name, a, b in pairs:
        r = D(b) / D(a)
        s = min(simple, key=lambda x: abs(r - x) / x)
        dv = float((r / s - 1) * 100)
        lo_r = (D(b) - hw(b)) / (D(a) + hw(a))
        hi_r = (D(b) + hw(b)) / (D(a) - hw(a))
        if r == s:
            exact.append(name.split(" (")[0])
        else:
            dev[name.split(" (")[0]] = (dv, str(s))
            if lo_r <= s <= hi_r:
                inbox.append(name.split(" (")[0])
    chk("D pairs with an exact simple ratio", exact, ["water", "oxymuriatic acid", "sulphuric acid", "muriate of ammonia"])
    chk("D pairs with a deviation", len(dev), 7)
    chk("D deviations (per cent)", {k: round(v[0], 1) for k, v in dev.items()},
        {"ammonia gas": -14.7, "nitrous gas": 19.6, "nitrous oxide": -12.1, "nitric acid": 11.1, "nitrous acid": -16.7, "carbonate of ammonia": 20.0,
         "subcarbonate of ammonia": 6.7}, 0.05)
    chk("D nearest simple ratio of the 7 (as the fraction second : first)", {k: v[1] for k, v in dev.items()},
        {"ammonia gas": "3", "nitrous gas": "1", "nitrous oxide": "2/3", "nitric acid": "1/2", "nitrous acid": "1/3", "carbonate of ammonia": "2/3",
         "subcarbonate of ammonia": "3/2"})
    chk("D pairs whose simple ratio lies inside the half-unit box of the two printed numbers", inbox, [])
    chk("D carbonate of ammonia is a tie: 0.8 against 1 and against 2/3 are both 20.0 per cent", (float(F("0.8") / 1 - 1) * 100, float(F("0.8") / F(2, 3) - 1) * 100), (-20.0, 20.0), 1e-9)
    chk("D the range of the 7 deviations in absolute per cent", (min(abs(v[0]) for v in dev.values()), max(abs(v[0]) for v in dev.values())), (6.7, 20.0), 0.05)
    chk("D 4 + 7 = 11", len(exact) + len(dev), 11)
    chk("D water: the footnote 197 (the number that Dalton thinks nearer the truth) is 1.5 per cent below 200", float((F(197, 200) - 1) * 100), -1.5, 1e-9)
    chk("D Table 2 prints for water 87 and 12.5, which sum to 99.5", F(87) + F("12.5"), F("99.5"))


def sec_e():
    # the number 1.97 hydrogen to 1 oxygen, p. 559
    c, lo, hi = bound(lambda x: x, ["1.97"])
    chk("E 1.97 at its half-unit, per 100 of oxygen", (float(lo) * 100, float(hi) * 100), (196.5, 197.5), 1e-9)
    chk("E 1.97 is below 2 by (per cent)", float((F("1.97") / 2 - 1) * 100), -1.5, 1e-9)
    chk("E the deviation from 2, bound (per cent)", (float((lo / 2 - 1) * 100), float((hi / 2 - 1) * 100)), (-1.75, -1.25), 1e-9)
    chk("E 196.5 to 197.5 lies below both bounds of the paper of 1805 (199.749 and 199.632)", 197.5 < 199.632, True)
    chk("E 199.89 below 200 (per cent)", float((200 - F("199.89")) / 200 * 100), 0.055, 0.0005)
    chk("E the ratio of the two deviations 1.5 / 0.055", 1.5 / 0.055, 27.3, 0.05)
    # the ratio with only the printed digits of 1.97 and 199.89 in their half-units
    c, lo, hi = bound(lambda a, b: (1 - a / 2) / ((200 - b) / 200), ["1.97", "199.89"])
    chk("E the ratio of the deviations, from the printed digits of 1.97 and 199.89 only", (round(float(lo), 1), round(float(c), 1), round(float(hi), 1)), (21.7, 27.3, 33.3), 0.05)
    # with the bound of the paper of 1805 (199.749 to 200.050) the deviation of 199.89 can be zero: the ratio has no finite upper limit
    chk("E 200 lies inside the bound 199.749 to 200.050 of the paper of 1805 (the deviation can be 0)", 199.749 <= 200 <= 200.050, True)
    chk("E 2 - 1.97 and 100 x 0.03 / 2", (F(2) - F("1.97"), float(F("0.03") / 2 * 100)), (F("0.03"), 1.5), 1e-9)
    chk("E Dalton's 1.97 as hydrogen per oxygen means oxygen per hydrogen 0.5076", float(1 / F("1.97")), 0.5076, 0.0001)
    chk("E the weights of water by Dalton's atoms: 7 : 1 (one of oxygen with one of hydrogen), and by the paper's 87.4 : 12.6", (F(7), float(F("87.4") / F("12.6"))), (7, 6.937), 0.0005)


sec_a(); sec_b(); sec_c(); sec_d(); sec_e()
finish("ep103_numbers")
