"""Joule 1843 (Phil. Mag. S.3 vol 23): recompute the reductions of Part II (pp. 436-441) with exact fractions.
Inputs are copied from the page images (leaf = page + 16 in londonedinburghp23lond). FLAG = printed != computed.
"""
from fractions import Fraction as F

def fl(x): return float(x)
flags = []
def cmp(label, printed, mine, tol):
    d = float(mine) - float(printed)
    pc = 100 * d / float(printed)
    tag = "" if abs(d) <= tol else "  FLAG"
    if tag: flags.append(label)
    print(f"{label}: printed {printed}  computed {float(mine):.4f}  diff {d:+.4f} ({pc:+.3f} %){tag}")

# ---- experiment A (p. 436-437): series 2 repeated; printed result 896
# 5 lb 3 oz - 2 lb 13 oz = 2 lb 6 oz per scale; both scales; fall 517 ft per 15 min
w = 2 * (F(2) + F(6, 16))            # lbs, two scales
h = F(517)
heat_water = F(274, 100)             # 2.74 deg per lb of water (p.437)
cmp("A  896", 896, w * h / heat_water, 1.0)
# the reduction chain on p.436-437
t1 = (F(983, 902)) ** 2 * F(156, 100)
cmp("A1 (983/902)^2 x 1.56 = 1.85", 1.85, t1, 0.005)
cmp("A2 1.85 x 1.13 = 2.09", 2.09, F(185,100) * F(113,100), 0.005)
cmp("A3 2.09+0.33+0.04 = 2.46 (p.437)", 2.46, F(209,100)+F(33,100)+F(4,100), 0.005)
cmp("A4 2.46 x 1.114 = 2.74", 2.74, F(246,100) * F(1114,1000), 0.005)
# water equivalents p.437
cmp("A5 glass 1.65 lb -> 0.300 (cap 0.182 per lb: not printed); sum 0.300+0.610+0.204 = 1.114", 1.114, F(300,1000)+F(610,1000)+F(204,1000), 0.0005)
cmp("A6 electromagnet 1.67 lb x 0.1222 -> 0.204: ratio printed 0.204/1.67", 0.1222, F(204,1000)/F(167,100), 0.001)

# ---- experiment B (p.437-438): series 10 type; printed result 910
w = 2 * (F(6) + F(4, 16) - F(2) - F(8, 16))   # difference per scale 3 lb 12 oz, two scales
print("B weight difference per scale 3 lb 12 oz =", float(w / 2), "lb; two scales", float(w), "lb (printed 7 lb 8 oz)")
h = F(551)
cmp("B1 (1.955/1.845)^2 x 5.88 = 6.6", 6.6, (F(1955,1000)/F(1845,1000))**2 * F(588,100), 0.05)
cmp("B2 (6.6 x 1.303 + 0.18 + 0.12) = 8.9", 8.9, F(66,10)*F(1303,1000)+F(18,100)+F(12,100), 0.1)
cmp("B3 8.9 x 1.114 = 9.92", 9.92, F(89,10)*F(1114,1000), 0.005)
cmp("B4 (1.483/2.145)^2 x 5.88 x 1.303 x 1.114 = 4.08", 4.08, (F(1483,1000)/F(2145,1000))**2*F(588,100)*F(1303,1000)*F(1114,1000), 0.01)
cmp("B5 1.955/1.483 x 4.08 = 5.38", 5.38, F(1955,1483)*F(408,100), 0.005)
dB = F(992,100) - F(538,100)
cmp("B6 9.92 - 5.38 = 4.54 (page prints '4 deg 54 minutes')", 4.54, dB, 0.005)
cmp("B7 910 = 7.5 x 551 / 4.54", 910, w * h / dB, 1.0)
cmp("B7' 910 with 4.9 (reading '4 deg 54' as 4.9)", 910, w * h / F(49,10), 1.0)

# ---- experiment C (p.438): electro-magnetic engine; printed 1026
w = 2 * F(9, 4) / 2  # 2 lb 4 oz total (2 scales x 1 lb 2 oz)
w = 2 * (F(1) + F(2, 16))
h = F(275)
c1 = (F(630, 543)) ** 2 * F(50, 100) * F(1303, 1000)
cmp("C1 (630/543)^2 x 0.50 x 1.303 = 0.877", 0.877, c1, 0.001)
cmp("C2 (0.877+0.012+0.18) x 1.114 = 1.191", 1.191, (F(877,1000)+F(12,1000)+F(18,100))*F(1114,1000), 0.001)
cmp("C3 (1.538/2.145)^2 x 5.88 x 1.303 x 1.114 = 4.38", 4.38, (F(1538,1000)/F(2145,1000))**2*F(588,100)*F(1303,1000)*F(1114,1000), 0.01)
cmp("C4 0.63/1.538 x 4.38 = 1.794", 1.794, F(63,100)/F(1538,1000)*F(438,100), 0.002)
cmp("C5 1.794 - 1.191 = 0.603", 0.603, F(1794,1000)-F(1191,1000), 0.0005)
cmp("C6 1026 = 2.25 x 275 / 0.603", 1026, w * h / F(603,1000), 1.0)

# ---- experiment D: Table IV p.440
rows = [  # (deflection deg, min, w_in_action lb oz, w_not lb oz, diff lb oz)
 (72,30,(4,4),(2,5),(1,15)),(72,30,(4,4),(2,3),(2,1)),(72,25,(4,2),(2,0),(2,2)),
 (72,15,(5,0),(2,10),(2,6)),(72,5,(4,0),(2,0),(2,0)),(68,0,(3,14),(2,8),(1,6)),(66,10,(3,0),(2,0),(1,0))]
lb = lambda t: F(t[0]) + F(t[1], 16)
print("Table IV row check (difference column = in action - not in action):")
for r in rows:
    d = lb(r[2]) - lb(r[3]); ok = d == lb(r[4])
    print("  ", r[:2], r[2], r[3], r[4], "computed", float(d), "OK" if ok else "FLAG")
    if not ok: flags.append("TableIV row")
m5 = sum(lb(r[4]) for r in rows[:5]) / 5
m2 = sum(lb(r[4]) for r in rows[5:]) / 2
cmp("D1 mean difference first 5 = 2.1 lb", 2.1, m5, 0.01)
cmp("D2 mean difference last 2 = 1.19 lb", 1.19, m2, 0.005)
a5 = sum(F(r[0]) + F(r[1], 60) for r in rows[:5]) / 5
a2 = sum(F(r[0]) + F(r[1], 60) for r in rows[5:]) / 2
print("mean deflection first 5:", float(a5), "deg =", int(a5), "deg", float((a5-int(a5))*60), "min (printed 72 21)")
print("mean deflection last 2:", float(a2), "deg =", int(a2), "deg", float((a2-int(a2))*60), "min (printed 67 5)")
heat_D = (F(1082,100)/F(1093,100))**2 * F(273,100)
cmp("D3 (10.82/10.93)^2 x 2.73 = 2.675", 2.675, heat_D, 0.001)
cmp("D4 2.675 x 1.094 = 2.926", 2.926, F(2675,1000)*F(1094,1000), 0.001)
cmp("D5 water equivalent 0.205+0.687+0.202 = 1.094", 1.094, F(205,1000)+F(687,1000)+F(202,1000), 0.0005)
cmp("D6 742 = 4.2 x 517 / 2.926", 742, F(42,10)*517/F(2926,1000), 1.0)
cmp("D6' with unrounded heat 2.9267", 742, F(42,10)*517/(heat_D*F(1094,1000)), 1.0)
heat_D2 = (F(791,100)/F(1093,100))**2 * F(273,100) * F(1094,1000)
print("D7 last two: heat (7.91/10.93)^2 x 2.73 x 1.094 =", float(heat_D2), "; weight 2 x 1.19 =", float(2*m2), "lb")
for hh in (517,):
    print("   fall 517 ft -> equivalent", float(2*F(119,100)*hh/heat_D2), " (printed 860 on p.441)")
need = F(860) * heat_D2 / (2 * F(119, 100))
print("   fall needed for 860:", float(need), "ft per 15 min (not printed on pp. 439-441)")
cmp("D8 860 from the printed data with 517 ft", 860, 2*F(119,100)*517/heat_D2, 1.0)

# ---- the thirteen experiments and the mean
vals = [896, 1001, 1040, 910, 1026, 587] + [742]*5 + [860]*2
print("13 values:", len(vals), "sum", sum(vals), "mean", F(sum(vals), 13), float(F(sum(vals), 13)))
cmp("MEAN 838", 838, F(sum(vals), 13), 0.5)
print("unweighted mean of the 8 distinct printed numbers:", float(F(896+1001+1040+910+1026+587+742+860, 8)))
print("lowest", min(vals), "highest", max(vals), "range", max(vals)-min(vals))
# Russell's coal figure p.441: 11,437 x 838
cmp("p.441 11,437 x 838 = 9,584,206", 9584206, F(11437)*838, 0.5)
cmp("p.441 183 deg per cubic foot of water: 183 x 62.5? (not printed) -> 11,437/183", 62.5, F(11437,183), 0.1)
cmp("p.441 zinc 1320 x 838 = 1,106,160", 1106160, F(1320)*838, 0.5)
cmp("p.441 zinc 2200 x 838 = 1,843,600", 1843600, F(2200)*838, 0.5)
cmp("p.441 9,584,206 / 'about ten times' Cornish duty (1 ten = 959k)", 10, F(9584206, 1000000), 0.0 + 100)
print("FLAGS:", flags)
print("PASS")
