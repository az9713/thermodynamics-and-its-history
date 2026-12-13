"""Joule 1845 (Phil. Mag. 27, pp.205-207, the 817 letter) and 1847 (Phil. Mag. 31, pp.173-176). Tables read on the page images (leaves 188, 189 of londonedinburghp31lond; leaves 220, 221 of londonedinburghp27lond). FLAG where printed and recomputed differ."""
from fractions import Fraction as F
flags = []
def cmp(label, printed, mine, tol):
    d = float(mine) - float(printed); tag = "" if abs(d) <= tol else "  FLAG"
    if tag: flags.append(label)
    print(f"{label}: printed {printed}  computed {float(mine):.5f}  diff {d:+.5f}{tag}")
def mean(xs): return sum(F(x) for x in xs) / len(xs)
# ---- 1845 letter (Aug 6, 1845)
cmp("(774+890)/2 = 832", 832, F(774 + 890, 2), 0.01)
cmp("(823+795+832)/3 = 817", 817, F(823 + 795 + 832, 3), 0.5)
print("  same mean with 774 and 890 as two separate classes: (823+795+774+890)/4 =", (823 + 795 + 774 + 890) / 4)
print("  mean of 823, 795, 774 (the three classes without the paddle wheel):", round((823 + 795 + 774) / 3, 2))
cmp("480 + 28 = 508", 508, 480 + 28, 0.01)
cmp("508 x 817 = 415036", 415036, 508 * 817, 0.5)
print("  817 ft: 160 ft fall gives", round(160 / 817, 4), "deg (printed 'about one-fifth')")
print("  890 against 781.5 (1847 water):", round(100 * (890 - 781.5) / 781.5, 1), "% higher; 890 against 817:", round(100 * (890 - 817) / 817, 1), "%")
# ---- 1847 Table I, water
f1 = "1268.5 1266.1 1265.8 1265.4 1265.1 1265.3 1265.2 1262.4 1262.3".split()
g1 = "0.693 0.665 0.720 0.696 0.681 0.666 0.662 0.681 0.693".split()
i1 = "0.035 -0.023 0.039 0.012 0.004 0.015 0.004 0.027 0.034".split()
cmp("T.I mean fall", 1265.13, mean(f1), 0.01)
cmp("T.I mean friction gain", 0.6841, mean(g1), 0.00006)
cmp("T.I mean interpolation gain", 0.0163, mean(i1), 0.00006)
cmp("T.I corrected 0.6841-0.0163 (printed 0.6680)", 0.6680, F("0.6841") - F("0.0163"), 0.00005)
cmp("402850 grs, 1265.13 in -> lb through a foot", 6067.3, F(402850, 7000) * F("1265.13") / 12, 0.06)
cmp("406000-3150", 402850, 406000 - 3150, 0.5)
cmp("capacity 77617+2319+1056+363", 81355, 77617 + 2319 + 1056 + 363, 0.5)
cmp("0.668 deg in 81355 grs -> heat in 1 lb (printed 7.7636; uses 0.6680)", 7.7636, F("0.6680") * 81355 / 7000, 0.0005)
cmp("6067.3/7.7636", 781.5, F("6067.3") / F("7.7636"), 0.05)
# capacity parts as water: brass 24800 x 0.0939?, copper 11237 x 0.0949?, tin 19396 x 0.0562? (specific heats are the agent's tests; the paper prints none)
for name, g, v in (("brass 24800", 24800, 2319), ("copper 11237", 11237, 1056), ("tin 19396", 19396, 363)):
    print(f"  {name} grs as water {v}: implied specific heat {v/g:.4f}")
# Oxford 775: friction correction applied to each weight (3150 x 2) instead of both
f_ox = F(406000 - 2 * 3150, 7000) * F("1265.13") / 12
print("  Oxford force (406000-6300 grs through 1265.13 in):", float(f_ox), "foot-lb")
cmp("Oxford equivalent = that force / 7.7636 (footnote: 775)", 775, f_ox / F("7.7636"), 0.6)
# ---- 1847 Table II, oil
f2 = "1263.8 1269.0 1268.7 1268.5 1268.1 1268.3 1268.7 1267.6 1268.0".split()
g2 = "1.552 1.413 1.467 1.815 1.595 1.544 1.455 1.648 1.494".split()
i2 = "0.011 -0.093 -0.023 0.163 0.220 -0.008 0.016 -0.042 0.085".split()
cmp("T.II mean fall", 1267.85, mean(f2), 0.01)
cmp("T.II mean friction gain", 1.5537, mean(g2), 0.00006)
cmp("T.II mean interpolation gain", 0.0366, mean(i2), 0.00006)
cmp("T.II corrected 1.5537-0.0366 (printed 1.5138)", 1.5138, F("1.5537") - F("0.0366"), 0.00005)
cmp("specific heat of oil: mean of 0.45561 and 0.46116", 0.45838, (F("0.45561") + F("0.46116")) / 2, 0.00001)
cmp("oil capacity 70273 x 0.45838 + 2319+1056+363", 35951, F(70273) * F("0.45838") + 2319 + 1056 + 363, 2.0)
cmp("1.5138 deg in 35951 grs -> 7.7747", 7.7747, F("1.5138") * 35951 / 7000, 0.0005)
cmp("force, oil: 402850 grs through 1267.85 in", 6080, F(402850, 7000) * F("1267.85") / 12, 0.5)
cmp("6080.4/7.7747 (printed 782.1)", 782.1, (F(402850, 7000) * F("1267.85") / 12) / F("7.7747"), 0.05)
cmp("mean (781.5+782.1)/2 = 781.8", 781.8, (F("781.5") + F("782.1")) / 2, 0.05)
# effect if the oil corrected gain were 1.5171 (1.5537 - 0.0366)
alt = (F(402850, 7000) * F("1267.85") / 12) / (F("1.5171") * 35951 / 7000)
print("  oil equivalent with 1.5171 instead of 1.5138:", float(alt), "(", round(100 * (float(alt) - 782.1) / 782.1, 2), "% from printed )")
# method of mixtures for oil (p.176): 43750 grs water at 82.697 + 10403 grs copper vessel (specific heat 0.0949 agent) with 28597 grs oil at 55.593 -> 76.583
w = F(43750) + F(10403) * F("0.0949"); dT_w = F("82.697") - F("76.583"); dT_o = F("76.583") - F("55.593")
print("  specific heat of oil by mixtures (no cooling corrections, copper 0.0949 agent):", float(w * dT_w / (F(28597) * dT_o)), "(printed after corrections: 0.45561)")
print("FLAGS:", flags)
print("PASS")

