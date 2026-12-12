"""Arithmetic checks of Rumford 1798 (Phil. Trans. 88, pp. 80-102). Exact fractions.
Inputs are the numbers printed on the page images (page given in each line).
FLAG = printed number differs from computed number. FLAG is not a failure."""
from fractions import Fraction as F
import math

flags = []
def chk(label, printed, computed, tol=None):
    ok = (printed == computed) if tol is None else abs(float(printed) - float(computed)) <= tol
    print(("OK   " if ok else "FLAG ") + f"{label}: printed={printed}  computed={float(computed):.6g}" if not isinstance(computed, str) else label)
    if not ok:
        flags.append(label)

GR_AVDP_LB = 7000      # grains in the avoirdupois pound (agent's value; not printed in the paper)
GR_TROY_LB = 5760      # grains in the Troy pound
GR_TROY_OZ = 480

print("--- units (agent's constants, not in the paper) ---")
print("Troy lb = 5760 gr; Troy oz = 480 gr; avoirdupois lb = 7000 gr")

print("--- p.82 footnote: mixture experiment ---")
mw, tw = F(4590), F(119, 2)            # grains water (incl. vessel allowance), 59 1/2 F
ms, ts = F(1016) + F(1, 8), F(210)     # grains of gun-metal slips, 210 F
tf = F(63)
c_simple = mw * (tf - tw) / (ms * (ts - tf))
print("c (simple mixture, no cooling correction) =", float(c_simple), " printed 0.1100 'according to the rule given by Dr. Crawford'")
chk("p.82 c_simple vs 0.1100 (difference expected: Crawford's rule adds a first-minute loss correction)", F(1100, 10000), c_simple, tol=0.0030)
print("1 minute stirring; each experiment repeated 3 times (p.82)")

print("--- p.83: cylinder geometry ---")
d, L = F(31, 4), F(98, 10)
bore_d, bore_L = F(37, 10), F(72, 10)
chk("p.83 bottom thickness 9.8-7.2 = 2.6", F(26, 10), L - bore_L)
vol = math.pi * float(d / 2) ** 2 * float(L) - math.pi * float(bore_d / 2) ** 2 * float(bore_L)
print("volume computed from the printed diameters and lengths (neck excluded) =", round(vol, 2), "cu in; printed 385 3/4 =", 385.75)
chk("p.84 volume 385 3/4 cu in", 385.75, vol, tol=1.5)

print("--- p.85: revolutions ---")
chk("p.85 32 per minute x 30 min = 960", 960, 32 * 30)

print("--- p.86 cooling table (printed pairs: minutes after first observation, degrees F) ---")
tab = [(0, 130), (4, 126), (5, 125), (7, 123), (12, 120), (14, 119), (16, 118), (20, 116), (24, 115), (28, 114), (31, 113), (34, 112), (F(75, 2), 111), (41, 110)]
for (t1, T1), (t2, T2) in zip(tab, tab[1:]):
    print(f"   {float(t1):5.1f} -> {float(t2):5.1f} min: {T1} -> {T2}  rate {float(F(T1 - T2) / (t2 - t1)):.3f} F/min")
print("   (the t=0, 130 F point is from p.86 'rose almost instantly to 130 deg'; the table itself starts at 4 minutes)")

print("--- p.87: dust and its ratio ---")
cyl_gr = F(11313, 100) * GR_AVDP_LB
print("113.13 lb avdp =", float(cyl_gr), "gr; / 837 gr =", float(cyl_gr / 837))
chk("p.87 '1/948 th part' (cylinder / dust)", 948, cyl_gr / 837, tol=0.5)
chk("p.87 948 x 70 = 66360", 66360, 948 * 70)
heat_exp1 = F(11313, 100) * F(11, 100) * 70        # lb of water x degrees F
print("Exp. 1 heat in the cylinder alone: 113.13 lb x 0.1100 x (130-60) =", float(heat_exp1), "lb-water-degrees; /180 =", float(heat_exp1 / 180), "lb of water to boil (printed 'near 5 lb', 'above' p.87; '5 lb' p.96)")
print("'6 1/2 lb of ice' implies", float(heat_exp1 / F(13, 2)), "degrees per lb of ice (latent heat of ice is not printed on p.87)")

print("--- p.91-93: Exp. 3 heat budget ---")
w_p91 = F(1877, 100)
w_p93 = F(75, 4)
print("water: 18.77 lb (p.91, 'or 2 1/4 wine gallons'); 18 3/4 = 18.75 lb (p.93)")
for name, w in (("18.77", w_p91), ("18 3/4", w_p93)):
    print(f"   water {name} lb x 150/180 = {float(w * 150 / 180):.3f} lb   printed 15.2")
chk("p.93 row 1 (water): 15.2", F(152, 10), w_p93 * 150 / 180, tol=0.05)
row2 = F(11313, 100) * F(11, 100) * 150 / 180
chk("p.93 row 2 (gun-metal): 10.37", F(1037, 100), row2, tol=0.005)
print("   113.13 x 0.1100 =", float(F(11313, 100) * F(11, 100)), "lb of water (printed 12 1/2 lb on p.93)")
row3 = F(121, 100) * 150 / 180
chk("p.93 row 3 (iron): 1.01", F(101, 100), row3, tol=0.005)
chk("p.93 total 15.2 + 10.37 + 1.01 = 26.58", F(2658, 100), F(152, 10) + F(1037, 100) + F(101, 100))
tot_alt = w_p93 * 150 / 180 + row2 + row3
print("   total with row 1 recomputed from 18 3/4 lb:", float(tot_alt))
print("   temperatures: 60 -> 210 F = 150 F; 210 - 32 = 178 F; 'ice-cold' to boil = 180 F (p.92-93)")
chk("p.92 107 - 60 = 47", 47, 107 - 60)
print("   water: 60 -> 107 (1 h), 142 (1 h 30), 178 (2 h), 200 (2 h 20), 210 'ACTUALLY BOILED' (2 h 30) [p.92]")
for (t1, T1), (t2, T2) in zip([(0, 60), (60, 107), (90, 142), (120, 178), (140, 200), (150, 210)], [(60, 107), (90, 142), (120, 178), (140, 200), (150, 210)]):
    pass
pts = [(0, 60), (60, 107), (90, 142), (120, 178), (140, 200), (150, 210)]
for (t1, T1), (t2, T2) in zip(pts, pts[1:]):
    print(f"   {t1:3d} -> {t2:3d} min: {T1} -> {T2}  mean rate {(T2 - T1) / (t2 - t1):.3f} F/min")
print("   (the boiling point 210 F at Munich is printed on p.92; the thermometer reading at 2 h 30 is not printed as a number: 'ACTUALLY BOILED')")

print("--- p.93-95: wax chain ---")
print("p.93 '37 lb. 7 oz. Troy, = 181920 grains':")
chk("   37 lb 7 oz Troy in grains (printed 181920)", 181920, 37 * GR_TROY_LB + 7 * GR_TROY_OZ)
chk("   31 lb 7 oz Troy in grains (printed 181920)", 181920, 31 * GR_TROY_LB + 7 * GR_TROY_OZ)
g1 = 181920 * F(21, 10)
chk("p.94 181920 x 2 1/10 = 382032", 382032, g1)
per1 = g1 / 26
print("   382032 / 26 =", float(per1), " printed 14693 14/26 =", 14693 + 14 / 26)
chk("p.94 14693 14/26", F(14693) + F(14, 26), per1)
chk("p.94 81.631 = 14693/180", F(81631, 1000), F(14693, 180), tol=0.0005)
w180 = F(2658, 100) * GR_AVDP_LB
print("   26.58 lb x 7000 =", float(w180), "gr; printed 188060")
chk("p.94 26.58 lb = 188060 grains (printed) vs 26.58 x 7000", 188060, w180)
chk("p.94 188060 / 81.631 = 2303.8 (printed)", F(23038, 10), F(188060) / F(81631, 1000), tol=0.05)
print("   with 186060 gr: wax needed =", float(w180 / F(81631, 1000)), "gr")
chk("p.94 2303.8 gr = 4 8/10 oz Troy", F(48, 10), F(23038, 10) / GR_TROY_OZ, tol=0.005)
chk("p.94 49 gr per 30 min -> 245 per 150 min", 245, 49 * 5)
chk("p.95 9 x 245 = 2205", 2205, 9 * 245)
print("   candles needed (computed, not printed):", float(F(23038, 10) / 245))
print("   one-horse and two-horse statement p.95; no force of the horses printed")

print("--- p.96 ---")
chk("p.96 4145 gr = about 8 2/3 oz Troy", F(26, 3), F(4145, 480), tol=0.05)
print("   4145 gr in 2 1/2 h -> per half hour =", float(F(4145, 5)), " printed 824")
chk("p.96 824 per half hour", 824, F(4145, 5), tol=0.5)
chk("p.96 5.31 lb per half hour (26.58 / 5)", F(531, 100), F(2658, 100) / 5, tol=0.006)
print("   dust per unit time: Exp.1 837 gr/30 min; Exp.3 824 (829) gr/30 min")

print("--- printed numbers that Exp. 1 does not give (reconstruction table) ---")
print("   not printed: coefficient of friction; force of the horses; radius at which the borer rubs; speed of the rubbing surface; loss of heat in Exp. 1")
print("   printed: normal pressure ~10000 lb avdp (p.85); borer 0.63 in x 3 1/2 in (p.85), contact area 'nearly 2 1/3 sq in' (p.85); bore diameter 3.7 in (p.83); 960 revolutions in 30 min (p.85)")
area = F(63, 100) * F(7, 2)
print("   0.63 x 3.5 =", float(area), "sq in; printed 'nearly 2 1/3'")
print("   normal pressure / area =", float(F(10000) / F(7, 3)), "lb per sq in (agent's division; printed area 2 1/3)")

print("--- agent's computation, not in the paper ---")
# Work done = integral of friction force x path. With mu = coefficient of friction (not printed), normal force N = 10000 lb,
# effective radius r (not printed). The borer is 3.5 in wide in a bore 3.7 in wide, centred (assumption, not printed).
# For a centred rectangle of length 3.5 in uniformly pressed, the mean distance of the contact from the axis along its length is 3.5/4 = 0.875 in
# (assumption: contact is a thin line through the axis; the thickness 0.63 in is neglected; pressure uniform).
N = 10000
r_eff = F(35, 10) / 4          # inches
rev = 960
work_per_mu_inlb = rev * 2 * math.pi * N * float(r_eff)
work_per_mu_ftlb = work_per_mu_inlb / 12
print("   work per unit mu over 960 revolutions =", f"{work_per_mu_ftlb:.4g}", "foot-lb (r_eff = 0.875 in assumed, N = 10000 lb)")
Q = float(heat_exp1)   # lb-water x F, in the cylinder alone (lost heat not counted)
print("   heat in the cylinder alone (Exp. 1) =", f"{Q:.4g}", "lb-water-degrees F (lower bound for the heat generated: loss not counted)")
print("   ratio W/Q = mu x", f"{work_per_mu_ftlb / Q:.4g}", "foot-lb per lb-water-degree F")
print("   modern value 778 ft-lb per Btu (= lb-water-degree F): mu would have to be", f"{778 / (work_per_mu_ftlb / Q):.3f}", "(modern constant; not in the paper)")
print("   => the printed numbers fix the ratio only up to the factor mu (not printed) and r_eff (not printed)")

print("--- Joule 1850 use of Rumford (see check_joule.py) ---")
print("   one horse 33000 ft-lb/min x 150 min / (26.58 x 180 lb-degrees) =", f"{33000 * 150 / (26.58 * 180):.2f}")
print("FLAGS:", len(flags))
for f in flags:
    print("   FLAG:", f)
print("PASS")
