# Opuscules physiques et chimiques (1774), Part 2 Ch. VI, Exp. IV (lead under a crystal vessel on mercury), pp. 288-290.
# Printed values read from the page images (leaves 328-330). Exact fractions.
import math
from fractions import Fraction as F
bad = 0
def chk(name, got, want, tol=F(0)):
    global bad
    ok = abs(F(got) - F(want)) <= tol
    bad += not ok
    print(("OK  " if ok else "DIFF"), name, got, "printed/expected", want)

G = 72                                   # grains per gros (implied in Mem. 1774; see recompute_1774.py)
lead0 = 3 * G                            # "3 gros de plomb" (p. 288)
lead1 = 3 * G + 1 + F(3, 4)              # "pefer 3 gros 1 grain 3/4" (p. 290)
vap = F(3, 4)                            # "3/4 de grain environ" the yellow vapours on the glass (p. 290)
gain = lead1 - lead0 + vap
chk("total gain, grains", gain, F(5, 2))                   # printed "2 grains 1/2 environ"
absorbed = F(15, 4)                                        # printed "3 pouces cubiques 3/4"
chk("gain per cubic inch", gain / absorbed, F(2, 3))       # printed "2/3 de grain par chaque pouce d'air"
chk("absorbed = 1/20 of 75 in3", F(75, 20), absorbed)      # printed "75 pouces cubiques ... precisement d'un vingtieme"
# cylinder check: diameter 4 8/10 pouces, rise 2 lignes 1/2 (12 lignes per pouce)
vol = math.pi * (4.8 / 2) ** 2 * (2.5 / 12)
print("cylinder volume in3", round(vol, 3), "printed 3 3/4 =", float(absorbed))
chk("cylinder within 0.05 in3 of 3 3/4", F(vol).limit_denominator(1000), absorbed, F(5, 100))
# comparison with the weight of ordinary air given in Mem. 1774 p. 364 (0,48 grain per in3)
print("gain per in3 / 0,48 =", F(2, 3) / F(48, 100), "=", float(F(2, 3) / F(48, 100)))
# Exp. II tin, 2 gros, gain "un huitieme de grain environ" (p. 285)
print("Exp II tin gain fraction", F(1, 8) / (2 * G), "=", float(F(1, 8) / (2 * G) * 100), "percent")
print("Exp IV lead gain fraction", gain / lead0, "=", float(gain / lead0 * 100), "percent")
print("PASS" if not bad else "FAIL")
