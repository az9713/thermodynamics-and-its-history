"""Joule, Phil. Mag. 26 (May 1845) pp.369-383, air paper: recompute the printed reductions. FLAG where printed and recomputed differ."""
import math
flags = []
def cmp(label, printed, mine, tol):
    d = mine - printed; tag = "" if abs(d) <= tol else "  FLAG"
    if tag: flags.append(label)
    print(f"{label}: printed {printed}  computed {mine:.4f}  diff {d:+.4f}{tag}")
# Table I: s = 3648.7 x 2.302585 x log10(21.654) = 11220.2 foot-lb; heat 13.628 deg per lb water
s1 = 3648.7 * 2.302585 * math.log10(21.654)
cmp("S1 hyperbolic area", 11220.2, s1, 0.5)
cmp("S1 21.654 x 168.5 = 3648.7", 3648.7, 21.654 * 168.5, 0.1)
cmp("S1 11220.2/13.628 (printed 823)", 823, 11220.2 / 13.628, 0.5)
# Table II: s = 1779.3 x 2.302585 x log10(10.498) = 4183.46; heat 5.26 deg
s2 = 1779.3 * 2.302585 * math.log10(10.498)
cmp("S2 hyperbolic area", 4183.46, s2, 1.0)
cmp("S2 4183.46/5.26 (printed 795)", 795, 4183.46 / 5.26, 0.5)
# Table IV (rarefaction): 2723 inches of atmosphere column on 1 sq inch = 3352 lb-ft: pressure 14.77 lb/sq in (agent)
cmp("T.IV 3352/820 = cold in deg per lb of water (OCR reads 4.088?)", 4.088, 3352 / 820, 0.001)
cmp("T.IV 2723 in x 14.77 lb / 12", 3352, 2723 * 14.77 / 12, 1.5)
cmp("mean of 820, 814, 760 (printed 798)", 798, (820 + 814 + 760) / 3, 0.5)
print("  mean of all five (823, 795, 820, 814, 760):", (823 + 795 + 820 + 814 + 760) / 5)
print("  798 against 838: %.1f %%; 798 against 772.692 (1850 water, vacuo): %+.1f %%" % (100 * (798 - 838) / 838, 100 * (798 - 772.692) / 772.692))
print("  spread 760 to 823:", 823 - 760, "=", round(100 * (823 - 760) / 798, 1), "% of 798")
print("FLAGS:", flags)
print("PASS")
