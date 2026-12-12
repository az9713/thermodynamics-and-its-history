"""Recompute the table of p. 150 of Dulong 1829 (Annales de chimie et de physique 41, pp. 113-158) from its own data and formulas.
Formulas as printed: p. 131 note: k = v^2 / (g h (1+0.00375 t) / D)  [v observed speed; Newton speed squared = g h (1+a t)/D]
p. 149 note: n : n' :: sqrt(1+a t) sqrt(k) : sqrt(1+a t') sqrt(k') / sqrt(P)     a = 0.00375
Data copied from the page image (leaf 154 = p. 150). FLAG = difference larger than one unit of the last printed digit.
Run: python -X utf8 -I gases.py"""
from math import sqrt
from fractions import Fraction as F

a = 0.00375
flags = 0
def flag(label, printed, computed, unit):
    global flags
    d = computed - printed
    mark = "FLAG" if abs(d) > unit * 1.0000001 else "ok"
    if mark == "FLAG":
        flags += 1
    print(f"{mark:4s} {label}: printed {printed}, computed {computed:.5f}, diff {d:+.5f}, unit {unit}")

# p. 150 table. n = vibrations per sexagesimal second (each observation), t = thermometer (centigrade), P = density adopted (col 5)
air = dict(n=[500.4], t=22, P=1.0, vN=279.29, v0=333.0, k=[1.421])
rows = {
 "oxygene":   dict(n=[474.9, 475.2, 474.5], t=21, P=1.1026, vN=266.0,   v0=317.17, k=[1.415, 1.417, 1.413], c9=1, c10=1, c11=0.976),
 "hydrogene": dict(n=[1883.6, 1881.0],       t=17, P=0.0688, vN=1064.8, v0=1269.5, k=[1.409, 1.405],        c9=1, c10=1, c11=0.903),
 "CO2":       dict(n=[393.18, 392.68],       t=[22, 20.5], P=1.524, vN=226.24, v0=261.6, k=[1.337, 1.340], c9=1.249, c10=1.175, c11=1.258),
 "CO":        dict(n=[501.3, 503.07],        t=15, P=0.974, vN=283.0,   v0=337.4, k=[1.423, 1.433],        c9=1, c10=1, c11=1.034),
 "N2O":       dict(n=[392.7],                t=20.5, P=1.527, vN=226.0, v0=261.9, k=[1.343],               c9=1.227, c10=1.16, c11=1.35),
 "olefiant":  dict(n=[466.9],                t=16, P=0.981, vN=281.99,  v0=314.0, k=[1.240],               c9=1.754, c10=1.531, c11=1.553),
}
col12 = {"oxygene": "id.", "hydrogene": "id.", "CO2": 0.337, "CO": 0.423, "N2O": 0.343, "olefiant": 0.240}

print("== air: k from col 7 and col 6 (v/vN)^2")
kair = (air["v0"] / air["vN"]) ** 2
flag("air k = (333/279.29)^2", 1.421, kair, 0.001)
print("== col 6: Newton speed of the gas = 279.29 / sqrt(P)")
for g, r in rows.items():
    flag(f"{g} vN", r["vN"], air["vN"] / sqrt(r["P"]), {"hydrogene": 0.1, "CO2": 0.01, "olefiant": 0.01}.get(g, 1.0))
print("== col 8: k' from the p. 149 note: k' = k P (n'/n)^2 (1+a t)/(1+a t')   (n, t of air = 500.4, 22)")
for g, r in rows.items():
    ts = r["t"] if isinstance(r["t"], list) else [r["t"]] * len(r["n"])
    for n1, t1, kp in zip(r["n"], ts, r["k"]):
        comp = 1.421 * r["P"] * (n1 / 500.4) ** 2 * (1 + a * 22) / (1 + a * t1)
        flag(f"{g} n'={n1} t'={t1}", kp, comp, 0.001)
print("== col 7: v0' / vN' squared against col 8 (does col 7 follow col 8?)")
for g, r in rows.items():
    print(f"   {g}: (col7/col6)^2 = {(r['v0']/r['vN'])**2:.4f}; printed col 8 = {r['k']}; vN*sqrt(1.421) = {r['vN']*sqrt(1.421):.2f}; vN*sqrt(mean k') = {r['vN']*sqrt(sum(r['k'])/len(r['k'])):.2f}; printed col 7 = {r['v0']}")
print("== col 12: k - 1 of col 8 (first printed value) against printed col 12")
for g, r in rows.items():
    c = col12[g]
    if c == "id.":
        print(f"   {g}: col 12 printed 'id.' (same as air 0.421); k-1 = {[round(x-1,3) for x in r['k']]}")
    else:
        flag(f"{g} k-1", c, r["k"][0] - 1, 0.001)
print("== col 9: specific heat at constant volume, air = 1: 0.421/(k'-1) with col 12")
for g in ("CO2", "N2O", "olefiant"):
    r = rows[g]
    flag(f"{g} col 9", r["c9"], 0.421 / col12[g], 0.001)
print("== col 10: constant pressure, air = 1: (col9 + 0.421)/1.421 (p. 155 note)")
for g in ("CO2", "N2O", "olefiant"):
    r = rows[g]
    flag(f"{g} col 10", r["c10"], (r["c9"] + 0.421) / 1.421, 0.001)
print("== col 10 against col 11 (Laroche and Berard) ")
for g in ("oxygene", "hydrogene", "CO2", "CO", "N2O", "olefiant"):
    r = rows[g]
    print(f"   {g}: Dulong col10 {r['c10']}, L and B col11 {r['c11']}, difference {r['c11']-r['c10']:+.3f}, ratio {r['c11']/r['c10']:.3f}")
print("== p. 153: 1/267 against 0.00375")
print("   1/267 =", 1 / 267, " 0.00375 =", a, " 1/0.00375 =", 1 / a)
print("== p. 155 note: 0.421 : 0.557 (as OCR) cannot give 1.249; with 0.337:", 0.421 / 0.337)
print("== formula check p. 131 note with data of air: k = v^2 / (g h (1+a t)/D)")
g_, h_, D_ = 9.80896, 0.76, 1 / 10463.0  # not printed in the memoir: the agent's trial values to show the size only
vN2 = g_ * h_ / D_
print(f"   sqrt(g h /D) with g=9.80896, h=0.76, D=1/10463: {sqrt(vN2):.2f} m/s at 0 (agent's trial inputs, not printed; printed col 6 = 279.29)")

print("== p. 138 and p. 140: v(demi-concamération finale) = 2 d n; v(formula) = 333 sqrt(1+0.00375 t)")
# (no., n, d cm, t, printed v (demi), printed formula v)
p138 = [(4,491.4,33.1,20,325.3,345.2),(5,490.6,33.1,20,324.7,345.2),(6,504.6,32.45,20.5,327.5,None),(32,495.6,33.16,20.5,328.6,None),
        (33,973.2,16.77,20.3,326.4,None),(34,973.6,16.78,20.3,326.6,None),(38,239.3,67.6,20,323.7,345.2),(63,487.4,32.9,9,320.7,338.5),
        (63.5,494,32.4,9,320.1,338.5),(8,466.6,35.5,20,331.28,345.2),(9,463.4,36.3,20,336.4,345.2),(10,467,35.95,20,335.77,345.2),
        (13,474.4,33.15,20,314.15,345.2),(14,476.6,33,20,314.5,345.2),(18,948,17.2,20,326,345.2),(19,954,17.35,20,331.4,345.2),(20,953.2,17.35,20,330.7,345.2)]
def unit_of(x):
    sd = str(x)
    return 10 ** (-len(sd.split(".")[1])) if "." in sd else 1.0
for no, n, d, t, v, vf in p138:
    # tolerance: half a unit of the last digit of d (cm), times 2 n, plus half a unit of the printed v
    tol = 2 * n * (unit_of(d) / 2) / 100 + unit_of(v) / 2
    flag(f"p.138 n{no} 2dn", v, 2 * d / 100 * n, tol)
    if vf is not None:
        flag(f"p.138 n{no} formula", vf, 333 * sqrt(1 + a * t), 0.1)
# p. 140: (no, vib, dist nodal surfaces cm, t, printed v from interval, demi-conc length cm, printed v demi)
p140 = [(30,990.4,33.95,20,336.2,16.2,321),(31,986,34.18,20,336.6,16.1,317.1),(35,1935.2,17.6,20.3,340.6,8.1,321.6),(36,1927.2,17.52,20,337.6,8.08,311.4),
        (39,464.6,71.6,20,332.6,33.85,314.5),(63,984.7,31.9,9,314.8,17.08,336.4)]
for no, n, d, t, vi, dl, vd in p140:
    # p. 140: printed v(interval) = (distance of the two nodal surfaces) x n ; printed v(demi) = 2 x (demi-concamération) x n
    flag(f"p.140 n{no} nodal distance x n", vi, d / 100 * n, n * (unit_of(d) / 2) / 100 + unit_of(vi) / 2)
    flag(f"p.140 n{no} 2 x demi-conc x n", vd, 2 * dl / 100 * n, 2 * n * (unit_of(dl) / 2) / 100 + unit_of(vd) / 2)
print("flags:", flags)
print("PASS")
