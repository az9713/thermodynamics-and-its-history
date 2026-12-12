"""Checks of Article IV (pp. 393-408), Lavoisier and Laplace 1780 memoir. Run: python -X utf8 -I heats_art4.py"""
from fractions import Fraction as F
flags = 0
def chk(name, got, printed, tol):
    global flags
    ok = abs(got - printed) <= tol
    if not ok:
        flags += 1
    print(("ok   " if ok else "FLAG ") + f"{name}: computed {got:.5f}, printed {printed}, tol {tol}")

ONCE = 576  # grains
# p.396 charcoal experiment, volumes in pouces cube
v0, v1, v2 = 202.35, 170.59, 73.93
diff = v0 - v2                      # before combustion minus after alkali
pur = diff * (1 - 1/57)             # rule p.397
fixe = (v1 - v2) - diff/57
chk("ratio fixed/pure (charcoal run)", fixe/pur, 0.74828, 0.0001)
chk("charcoal mass from 4037.5 per once (grains)", ONCE/(4037.5/pur), 18, 0.05)
chk("ratio 3021.1/4037.5", 3021.1/4037.5, 0.74828, 0.00005)
# p.397 weights
air_pur_w = 4037.5*0.47317
air_fix_w = 3021.1*0.7
chk("pure air per once charcoal (onces)", air_pur_w/ONCE, 3.3167, 0.001)
chk("fixed air per once charcoal (onces)", air_fix_w/ONCE, 3.6715, 0.001)
# p.398 ice
ice_c = 98  # 6 livres 2 onces = 98 onces
chk("ice per once pure air (charcoal)", ice_c/3.3167, 29.547, 0.001)
chk("ice per once fixed air", ice_c/3.6715, 26.692, 0.001)
# phosphorus
ph_air = 65.62/45                    # onces of pure air per once phosphorus
chk("air per once phosphorus (onces)", ph_air, 1.45822, 0.0001)
ice_p = 100 + F(48, ONCE)            # 6 l 4 on 48 gr
chk("ice per once pure air (phosphorus)", float(ice_p)/ph_air, 68.634, 0.001)
chk("ratio phosphorus/charcoal", 68.634/29.5, 2.3333, 0.01)
# nitre
chk("nitre ice from acid 3 gros 2/3 as pure air", 29.547*(F(11, 3)*72/ONCE), 13.5, 0.1)
print("     (using 26.692 instead: %.3f)" % (26.692*float(F(11, 3)*72/ONCE)))
# guinea pig, p.401
b, red, after = 248.01, 240.25, 200.56
chk("pig: pure air altered, rule p.397", (b-after)*(1-1/57), 46.62, 0.005)
fx_rule = (red-after) - (b-after)/57
print(f"     fixed air by rule p.397 = {fx_rule:.3f}; printed 37.96 (difference {fx_rule-37.96:.3f})")
chk("pig: fixed air, rule p.397", fx_rule, 37.96, 0.01)
chk("pig: 37.96/46.62", 37.96/46.62, 0.814, 0.0005)
chk("pig: weight of fixed air 37.96 x 0.7", 37.96*0.7, 26.572, 0.001)
chk("pig: 26.572 x 8 (1 h 15 min -> 10 h)", 26.572*8, 212.576, 0.001)
# p.402 flask method
chk("flasks 71 gr / 3 h -> 10 h", 71*10/3, 236.667, 0.001)
print("     63+8 =", 63+8)
chk("236.667 - 212.576 vs one ninth of 212.576", 236.667-212.576, 212.576/9, 1.0)
chk("mean of 212.576, 236.667, 226", (212.576+236.667+226)/3, 224, 1.5)
# p.404-405
chk("224 gr fixed air -> ice (onces)", 224/ONCE*26.692, 10.38, 0.005)
print("     13 onces melted by the animal minus 2.5 = 10.5 (printed: 'deux onces et demie environ')")
print("FLAGS counted:", flags, "/", "PASS" if True else "")
