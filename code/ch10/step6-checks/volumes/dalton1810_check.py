"""Recompute Dalton, New System Part II (1810), Appendix p. 560 (Tables 1 and 2) and the water pages 274 and 555-559.
Values read from the page image (leaf 364 of IA b33286206_0002 = p. 560; leaves 361 and 363 = pp. 557 and 559).
Run: python -X utf8 -I dalton1810_check.py. A FLAG is a difference larger than the stated tolerance, not an error of the script."""
def flag(label, printed, computed, tol):
    d = computed - printed
    print(("ok   " if abs(d) <= tol else "FLAG ") + f"{label}: printed {printed} computed {computed:.4f} diff {d:+.4f} (tol {tol})")

# Table 1: name: (atom weight, weight of 100 cubic inches in grains, specific gravity, diameter, atoms in a given volume)
T1 = {
 "hydrogen": (1, 2.5, .08, 1.000, 1000), "oxygen": (7, 34, 1.10, .794, 2000), "azote": (5, 30.2, .97, .747, 2400),
 "muriatic acid": (22, 39.5, 1.24, 1.12, 700), "ammonia": (6, 18.6, .60, .909, 1330), "oxymur. acid": (29, 76, 2.46, .981, 1060),
 "nitrous gas": (12, 32.2, 1.04, .980, 1060), "nitrous oxide": (17, 50, 1.60, .947, 1180), "carbonic oxide": (12.4, 29, .94, 1.020, 940),
 "carbonic acid": (19.4, 47, 1.52, 1.00, 1000), "sulphurous acid": (27, 71, 2.30, .95, 1170), "olefiant gas": (6.4, 29.5, .95, .81, 1890),
 "carburetted hyd.": (7.4, 18.6, .60, 1.00, 1000), "sulphureted hyd.": (14, 36, 1.16, 1.00, 1000), "phosphur. hyd.": (10, 26, .84, 1.00, 1000),
 "superfluate of silex": (75, 130, 4.20, 1.15, 658)}
AIR = 31.0  # grains per 100 cubic inches of air, printed
print("== Table 1: weight of 100 cubic inches = 31 x specific gravity (tol 0.6 grain)")
for k, (aw, w100, sg, dia, n) in T1.items():
    flag(f"{k} w100 vs 31*sg", w100, AIR * sg, 0.6)
print("== Table 1: atoms in a given volume, hydrogen = 1000 (n = 1000 x (w100/atom weight) / (2.5/1)); diameter = (1000/n)^(1/3); tol 6 percent of n, 0.006 of diameter")
h = T1["hydrogen"]
for k, (aw, w100, sg, dia, n) in T1.items():
    n_calc = 1000 * (w100 / aw) / (h[1] / h[0])
    flag(f"{k} atoms", n, n_calc, 0.06 * n)
    flag(f"{k} diameter", dia, (1000 / n) ** (1 / 3), 0.006)
C, S, P, N, H, O = 5.4, 13, 9, 5, 1, 7
print("== Table 1: atom weights as sums (C 5.4, S 13, P 9, N 5, H 1, O 7, mur. acid 22)")
for k, calc in {"ammonia": N + H, "nitrous gas": N + O, "nitrous oxide": 2 * N + O, "carbonic oxide": C + O, "carbonic acid": C + 2 * O,
                "sulphurous acid": S + 2 * O, "olefiant gas": C + H, "carburetted hyd.": C + 2 * H, "sulphureted hyd.": S + H,
                "phosphur. hyd.": P + H, "oxymur. acid": 22 + O}.items():
    flag(k + " atom weight", T1[k][0], calc, 0.01)

print("== Table 2 (p. 560): printed % of the first constituent against (V) printed measures x Table 1 specific gravities and (A) atom weights; tol 0.6")
d = {n: v[2] for n, v in T1.items()}
rows = [  # name, printed % first, (V) share from printed measures, (A) atom-weight share
 ("ammonia 52 azote + 133 hyd", 83, 52 * d["azote"] / (52 * d["azote"] + 133 * d["hydrogen"]), 5 / 6),
 ("water 100 oxy + 200 hyd (printed 87 + 12.5 = 99.5)", 87, 100 * d["oxygen"] / (100 * d["oxygen"] + 200 * d["hydrogen"]), 7 / 8),
 ("water, footnote 197 hyd", 87, 100 * d["oxygen"] / (100 * d["oxygen"] + 197 * d["hydrogen"]), 7 / 8),
 ("nitrous gas 46 azote + 55 oxy", 42, 46 * d["azote"] / (46 * d["azote"] + 55 * d["oxygen"]), 5 / 12),
 ("nitrous oxide 99 azote + 58 oxy", 59, 99 * d["azote"] / (99 * d["azote"] + 58 * d["oxygen"]), 10 / 17),
 ("nitric acid 180 nit.gas (46:55 split) + 100 oxy", 27, 180 * .46 * d["azote"] / (180 * .46 * d["azote"] + (180 * .55 + 100) * d["oxygen"]), 5 / 19),
 ("nitrous acid 360 nit.gas + 100 oxy", 33, 360 * .46 * d["azote"] / (360 * .46 * d["azote"] + (360 * .55 + 100) * d["oxygen"]), None),
 ("oxymur. acid 150 mur + 50 oxy", 76, 150 * d["muriatic acid"] / (150 * d["muriatic acid"] + 50 * d["oxygen"]), 22 / 29),
 ("sulphuric acid 100 sulphs + 50 oxy (printed 79 1/2)", 79.5, 100 * d["sulphurous acid"] / (100 * d["sulphurous acid"] + 50 * d["oxygen"]), 27 / 34),
 ("carbonic acid (72 oxy)", 72, None, 14 / 19.4),
 ("carburetted hyd. (27 hyd)", 27, None, 2 / 7.4),
 ("olefiant gas (15 hyd)", 15, None, 1 / 6.4),
 ("sulphureted hyd. (7 hyd)", 7, None, 1 / 14),
 ("carbonic oxide (55 oxy)", 55, None, 7 / 12.4),
 ("mur. of am. 100 mur + 100 am", 65, 100 * d["muriatic acid"] / (100 * d["muriatic acid"] + 100 * d["ammonia"]), None),
 ("carb. of am. 100 carb. acid + 80 am", 76, 100 * d["carbonic acid"] / (100 * d["carbonic acid"] + 80 * d["ammonia"]), None),
 ("subc. of am. 100 carb. acid + 160 am", 61, 100 * d["carbonic acid"] / (100 * d["carbonic acid"] + 160 * d["ammonia"]), None)]
for name, printed, v, a in rows:
    if v is not None:
        flag(name + " (V)", printed, 100 * v, 0.6)
    if a is not None:
        flag(name + " (A)", printed, 100 * a, 0.6)

print("== Water pages 274 and 559, and the appendix arguments")
flag("85.7+14.3", 100, 85.7 + 14.3, 0.001); flag("87.4+12.6", 100, 87.4 + 12.6, 0.001)
flag("O:H weight ratio 87.4/12.6 ('nearly 7 to 1')", 7, 87.4 / 12.6, 0.1)
flag("O/H density, 2 H per O, from 87.4:12.6 ('nearly 14 times')", 14, 2 * 87.4 / 12.6, 0.2)
flag("O:H ratio 85:15 ('5 2/3 to 1', IMG p. 275)", 5 + 2 / 3, 85 / 15, 0.01)
flag("O density as multiple of H if 85:15 and 2 H per O ('11 1/3', IMG p. 275)", 11 + 1 / 3, 2 * 85 / 15, 0.01)
flag("Table 1 atoms per volume, O : H (2000 : 1000) against 2 vol H + 1 vol O = 1 atom H + 1 atom O", 2.0, 2000 / 1000, 0.0)
flag("ammonia: 100 NH3 = 150 H needs 75 O; per 100 nitrous gas (from 120)", 62.5, 100 * 75 / 120, 0.01)
print("Dalton: 1.97 hydrogen to 1 oxygen (p. 559) against 2: relative difference", f"{(2 - 1.97) / 2:.3%}")
flag("Davy 44.05 N : 55.95 O by weight -> O per 100 N by volume with Biot-Arago (O 1.10359, N 0.96913); Gay-Lussac prints 108.9", 108.9, (55.95 / 1.10359) / (44.05 / 0.96913) * 100, 0.2)
print("  Dalton prints 112 (p. 557); with his own Table 1 densities (O 1.10, N 0.97):", f"{(55.95 / 1.10) / (44.05 / 0.97) * 100:.2f}")
print("== Table 2 measures of the gas pairs (p. 560, IMG): second/first and nearest simple ratio k/m with k, m <= 3; deviation = (printed - simple)/simple")
pairs = [("ammonia gas (azote : hyd.)", 52, 133), ("water (oxy. : hyd.)", 100, 200), ("nitrous gas (azote : oxy.)", 46, 55),
         ("nitrous oxide (azote : oxy.)", 99, 58), ("nitric acid (nit. gas : oxy.)", 180, 100), ("nitrous acid (nit. gas : oxy.)", 360, 100),
         ("oxymur. acid (mur. acid : oxy.)", 150, 50), ("sulphuric acid (sulphs. acid : oxy.)", 100, 50), ("mur. of am. (mur. acid : am. gas)", 100, 100),
         ("carb. of am. (carb. acid : am. gas)", 100, 80), ("subc. of am. (carb. acid : am. gas)", 100, 160)]
simple = sorted({(k, m) for k in range(1, 4) for m in range(1, 4)}, key=lambda p: p[0] / p[1])
for name, a, b in pairs:
    r = b / a
    k, m = min(simple, key=lambda p: abs(r - p[0] / p[1]) / (p[0] / p[1]))
    print(f"  {name}: {a} : {b} = 1 : {r:.3f}; nearest {k}:{m} (as 1 : {k/m:.3f}); deviation {100*(r-k/m)/(k/m):+.1f} percent")
print("PASS")
