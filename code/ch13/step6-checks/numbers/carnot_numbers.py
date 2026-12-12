"""Chapter 13, S6b "numbers": recompute every number in Carnot 1824, pp. 60-118.
Printed values are read from page images (IA bub_gb_QX9iIWF3yOMC, leaf = page + 11).
Prints FLAG for each printed value that differs from the recomputation; ends with PASS.
Run: python carnot_numbers.py   (needs ../../../code/ch09/step6-checks/vapours/dalton_table_data.py for part 5)
"""
import math
import os
import sys
from fractions import Fraction as F

flags = []


def flag(page, what, printed, computed, note=""):
    flags.append((page, what, printed, computed))
    print(f"FLAG p.{page} {what}: printed {printed}; recomputed {computed} {note}")


def ok(page, what, printed, computed):
    print(f"ok   p.{page} {what}: printed {printed}; recomputed {computed}")


def f6(x):
    return f"{float(x):.6g}"


# ---- 1. p.60 footnote and p.61 table --------------------------------------------------
x = F(267 + 116, 267)
print("p.60 fn: (267+116)/267 =", f6(x), "printed 1,44 'qui en differe de 1/20'")
if abs(float(x) - 1.44) > 0.005:
    flag(60, "(267+116)/267", "1,44", f6(x))
# "differs by 1/20" from 1,3748 (the value read from the 1/2 row of the p.61 table scale is not printed)
gl = F("1.3748")  # Gay-Lussac and Welter, printed in the footnote of p.59 (OCR line 2480)
for lab, val in (("1,44 as printed", F("1.44")), ("(267+116)/267 exact", x)):
    print(f"   {lab} against 1,3748: difference {f6(val - gl)} = 1/{f6(gl / (val - gl))} of 1,3748; printed 'differe de 1/20'")

# p.60 body: 0,967 at 1 m Hg against 1 at 0,760 m, with 0,084 per doubling of pressure
step = F(84, 1000)
v = 1 - float(step) * math.log2(1.0 / 0.76)
print("p.60: 1 - 0,084*log2(1/0,76) =", round(v, 4), "printed 0,967")
if abs(v - 0.967) > 0.0006:
    flag(60, "0,967", "0,967", round(v, 4))
else:
    ok(60, "0,967 from the p.61 law", "0,967", round(v, 4))

left = {1024: "1,840", 512: "1,756", 256: "1,672", 128: "1,588", 64: "1,504", 32: "1,420", 16: "1,336",
        8: "1,252", 4: "1,165", 2: "1,084", 1: "1,000"}  # key = 1/p in atm: p = 1/key
right = {1: "1,000", 2: "0,916", 4: "0,832", 8: "0,748", 16: "0,664", 32: "0,580", 64: "0,496",
         128: "0,412", 256: "0,328", 512: "0,244", 1024: "0,160"}
for k, s in left.items():
    n = int(round(math.log2(k)))
    exact = 1 + step * n
    pr = F(s.replace(",", "."))
    if pr != exact:
        flag(61, f"left column, pressure 1/{k}", s, f6(exact))
for k, s in right.items():
    n = int(round(math.log2(k)))
    exact = 1 - step * n
    pr = F(s.replace(",", "."))
    if pr != exact:
        flag(61, f"right column, pressure {k}", s, f6(exact))
print("p.61: 22 cells checked against 1 +/- 0,084 per doubling")

# ---- 2. p.67 table against the p.68 formula --------------------------------------------
# v = c(267+t)/p with p in mm Hg and v in litres per gram; c from 1700 L/kg at 100 C and 760 mm.
c = F(17, 10) * 760 / 367
# p.67 table read on the image (leaf 78): the 40 C tension is damaged (53,00 or 55,00; 53,00 fits v = 20,4).
tab = {0: (F("5.060"), F("185")), 20: (F("17.32"), F("58.2")), 40: (F("53.00"), F("20.4")),
       60: (F("144.6"), F("7.96")), 80: (F("352.1"), F("3.47")), 100: (F("760.0"), F("1.70"))}
for t in (0, 20, 40, 60, 80, 100):
    p, vprinted = tab[t]
    vcomp = c * (267 + t) / p
    print(f"p.67 t={t}: p={p} mm, v printed {vprinted}, recomputed {f6(vcomp)} L/g")
    if abs(float(vcomp) - float(vprinted)) / float(vprinted) > 0.01:
        flag(67, f"volume at {t} C", vprinted, f6(vcomp))
# p.68 formula: 19,64 + 5,30 log v exposed for t = ?  (relation between v and t; not tested: constants only printed)

# ---- 3. Air: p.79-82 --------------------------------------------------------------------
dv = F(1, 116) + F(1, 267)
water_m = F("10.40")
dp_m = water_m / 267 / 1000  # (1/267 of a thousandth) of atmospheric pressure, in m of water
prod = dv * F("0.77") * dp_m * 1000 / 1000  # volume 0,77 m3 * dp
print("p.79-81 air: dv =", f6(dv), " dp (m water) =", f6(dp_m), " product =", f6(prod))
# the product as printed: 0,000000372 (p.80) -- it should read 0,000000372
if abs(float(prod) - 3.72e-7) / 3.72e-7 > 0.001:
    flag(80, "product (1/116+1/267)*0,77*10,40/267000", "0,000000372", f6(prod))
# p.81 proportion 0,267 : 0,000372 :: 1000 : x
for lab, val in (("0,000372 printed for the 1 C fall", F("0.000372")), ("1000 x 0,000000372", F("0.000000372") * 1000)):
    xx = val * 1000 / F("0.267")
    print(f"p.82 air: x = {lab} * 1000 / 0,267 = {f6(xx)}; printed 1,395")
    if abs(float(xx) - 1.395) / 1.395 > 0.001:
        flag(82, "air 1000 units", "1,395", f6(xx))
print("p.82 372/267 exact =", f6(F(372, 267)))

# ---- 4. Steam 100 C / 99 C, p.84-85; steam 1 C / 0 C; alcohol; steam 78/77 ----------------
d26 = F(26, 1000) * F("13.6")  # 26 mm Hg in m water using 13.6
print("p.84: 26 mm Hg =", f6(d26), "m water; printed 0,36")
for lab, val in (("1,700*0,36", F("1.7") * F("0.36")), ("1,700*0,3536 (26 mm exact)", F("1.7") * d26)):
    print(f"p.84 {lab} = {f6(val)}; printed 0,611")
    if lab.startswith("1,700*0,36") and abs(float(val) - 0.611) > 0.0005:
        flag(84, "1,700*0,36", "0,611", f6(val))
for lab, val in (("0,611", F("0.611")), ("0,612", F("0.612"))):
    xx = val * 1000 / 550
    print(f"p.84 steam: {lab}*1000/550 = {f6(xx)}; printed 1,112")
    if abs(float(xx) - 1.112) > 0.0005:
        flag(84, f"steam x with {lab}", "1,112", f6(xx))
print("p.84: the printed proportion reads '550 : 0,611 :: 100 : x' (100 in place of 1000).")
print("p.85: (1,395 - 1,112)/1,112 =", f6(F(1395, 1000) / F(1112, 1000) - 1), "; printed 'differe de 1/4 environ'")
r = F(1395 - 1112, 1112)
if not (F(24, 100) <= r <= F(26, 100)):
    flag(85, "1/4", "1/4", f6(r))
print("p.85: 650 = 550 + 100 (Clement-Desormes, p.66); 1,290 not reproducible from printed data")
print("p.86: (1,395 - 1,290)/1,395 = 1/", f6(F(1395, 105)), "; printed 1/13")
if abs(float(F(1395, 105)) - 13) > 0.5:
    flag(86, "1/13", "1/13", "1/" + f6(F(1395, 105)))
else:
    ok(86, "1/13", "1/13", "1/" + f6(F(1395, 105)))

# alcohol p.87-88
for lab, a in (("text 0,251", F("0.251")), ("proportion 0,254", F("0.254")), ("0,2546 (back-computed)", F("0.2546"))):
    xx = a * 1000 / 207
    print(f"p.88 alcohol: {lab}: x = {a}*1000/207 = {f6(xx)}; printed 1,230")
    if abs(float(xx) - 1.230) > 0.0006:
        flag(88, f"alcohol x with {lab}", "1,230", f6(xx))
# INFERENCE (constants not printed on pp.60-118): alcohol vapour density 1,613 times air (Gay-Lussac), air 1,293 kg/m3 at 0 C
rho = 1.613 * 1.293 * 267 / (267 + 78.7)
v_alc = 1 / rho
dp_alc = 0.760 / 25 * 13.6  # 1/25 of the atmosphere, in m of water (p.87), 13.6 for mercury
print(f"p.87-88 INFERENCE: v(alcohol vapour, 78,7 C) = {v_alc:.4f} m3/kg; dp = {dp_alc:.4f} m water; product = {v_alc * dp_alc:.4f} (text 0,251; proportion 0,254)")
print("p.88: 'n'en differe que de 1/50': (1,230-1,212)/1,230 = 1/", f6(F(1230, 18)), " ; 1,230-1,212 = 0,018")
if abs(float(F(1230, 18)) - 50) > 5:
    flag(88, "1/50", "1/50", "1/" + f6(F(1230, 18)))
print("p.88: (1,230-1,212)/1,212 = 1/", f6(F(1212, 18)))

# Dalton check of the 26 mm and of the 1,212 steam value (part 5 of the file needs ch09 data)
try:
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "ch09", "step6-checks", "vapours")
    sys.path.insert(0, os.path.abspath(base))
    import dalton_table_data as d
    T = {}
    for n in dir(d):
        if n.startswith("P5") and isinstance(getattr(d, n), dict):
            for k, s in getattr(d, n).items():
                T[k] = d.parse(s)

    def mm(cdeg):
        f = F(cdeg) * 9 / 5 + 32
        lo = math.floor(f)
        return (T[lo] + (f - lo) * (T[lo + 1] - T[lo])) * F("25.4")

    print("Dalton 1802 (Manchester Memoirs) via ch09 data: p(100 C) =", f6(mm(100)), "mm; p(99 C) =", f6(mm(99)),
          "; difference =", f6(mm(100) - mm(99)), "mm (Carnot p.84: 26 mm)")
    if abs(float(mm(100) - mm(99)) - 26) > 0.5:
        flag(84, "Dalton difference 100 C - 99 C", "26 mm", f6(mm(100) - mm(99)) + " mm")
    cc = F(17, 10) * 760 / 367
    for a, b, heat, lab in ((100, 99, 550, "100/99"), (78, 77, 572, "78/77"), (1, 0, 650, "1/0")):
        dp = (mm(a) - mm(b)) / 1000 * F("13.6")
        vv = cc * (267 + a) / mm(a)
        xx = vv * dp * 1000 / heat
        print(f"steam {lab}: v = {f6(vv)} m3/kg, dp = {f6(dp)} m water, heat {heat}: x = {f6(xx)}")
    print("   printed: 1,112 (100/99), 1,212 (78/77), 1,290 (1/0). 1,290 is 10 % above this recomputation; Dalton's 1 C value is the cause (0,32 mm step).")
except Exception as e:  # pragma: no cover
    print("Dalton part skipped:", e)

# ---- 5. Watt's table p.101 -------------------------------------------------------------------
printed = ["0.830", "0.714", "0.625", "0.655", "0.500", "0.454", "0.417", "0.385", "0.375", "0.333", "0.312", "0.294", "0.277", "0.262", "0.025"]
s_print = 5 + sum(F(x) for x in printed)
print("p.101 Watt: sum of printed digits (5 + 15 cells) =", f6(s_print), "; printed 11,583; mean", f6(s_print / 20), "printed 0,579")
exact = [F(5, n) for n in range(6, 21)]
s_exact = 5 + sum(exact)
print("   exact 5/n sum =", f6(s_exact), " mean =", f6(s_exact / 20), " (Watt's 'more than 1/2' holds)")
for n, pr, ex in zip(range(6, 21), printed, exact):
    if abs(float(F(pr) - ex)) > 0.0006:
        flag(101, f"Watt table, division {n}", pr, f6(ex))
if abs(float(s_print) - 11.583) > 0.0006:
    flag(101, "sum", "11,583", f6(s_print))
fixed = list(printed)
fixed[3], fixed[14] = "0.555", "0.250"  # the two evident misprints: 0,655 -> 0,555 and 0,025 -> 0,250
s_fixed = 5 + sum(F(x) for x in fixed)
print("   sum with 0,555 and 0,250 in place of 0,655 and 0,025 =", f6(s_fixed), "-> matches printed 11,583:", s_fixed == F("11.583"))
assert s_fixed == F("11.583")
cut = [F(1, 4)]
m = lambda c: c * (1 + math.log(1 / float(c)))
print("   Rule B (ch04): m(1/4) =", round(m(F(1, 4)), 4), " (exact mean 0,5966; Watt's 20-ordinate mean 0,5786 on the digits as printed in Muirhead)")

# ---- 6. Chapter end: pp.114-117 ---------------------------------------------------------------
print("p.114: 1,12 * 1000 =", 1120, " ; 1,112*1000 =", 1112, " (p.84 prints 1,112; p.114 prints 1,12)")
flag(114, "1,12 cited as the p.84 value", "1,12 (p.114)", "1,112 (p.84)")
print("p.115: 7 * 560 =", 7 * 560, " printed 3920 (OCR 3930 is damage)")
FT = F(3048, 10000)
for lab, duty, bushel in (("56 million, 88 lb bushel", 56_000_000, 88), ("56 million, 84 lb bushel", 56_000_000, 84),
                          ("30 million, 88 lb", 30_000_000, 88), ("30 million, 84 lb", 30_000_000, 84)):
    kgm = duty * FT / bushel
    print(f"  {lab}: {f6(kgm)} kg.m per kg coal = {f6(kgm / 1000)} units (1 unit = 1 m3 raised 1 m = 1000 kg.m)")
print("  inverse: 195 units = 195000 kg.m/kg -> duty", f6(F(195000 * 88) / FT / 10**6), "million (88 lb bushel)")
if abs(56e6 * 0.3048 / 88 / 1000 - 195) > 0.5:
    flag(115, "56 million -> 195 units", "195", f6(F(56_000_000) * FT / 88 / 1000))
if abs(30e6 * 0.3048 / 88 - 104000) > 100:
    flag(116, "30 million -> 104 000 kg.m", "104000", f6(F(30_000_000) * FT / 88))
print("p.116: 10 hp: 750 * 3600 =", 750 * 3600, " /104000 =", f6(F(2700000, 104000)), " printed 26 kg")
print("p.117: 195/3920 =", f6(F(195, 3920)), " = 1/", f6(F(3920, 195)), " printed 'le vingtieme'")
print("p.117: Chaillot 20 m3 * 33 m / 30 kg =", F(20 * 33, 30), " printed 22; 195/22 =", f6(F(195, 22)), "printed 'neuf fois'; 3920/22 =", f6(F(3920, 22)), "printed '180 fois'")
if abs(float(F(3920, 22)) - 180) > 2:
    flag(117, "180 times", "180", f6(F(3920, 22)))
print("p.96-97: 160 - 40 =", 160 - 40, "; 6 atm ~ 160 C (Dalton table: 6 atm = 4560 mm; see ch09 vapours)")

# duty rows for comparison (Henwood 1830 via ch04; Gilbert 1830 pp. 122-127)
rows = [("Watt 1778 proposal (Farey)", F("23.44")), ("Poldice 1778 standard atmospheric", F("7.0378")), ("Cornwall 1793, 17 Watt engines", F("19.569")),
        ("Cornwall 1798, 23 engines, mean", F("17.671")), ("Cornwall 1798, best (45 in)", F("29.668")), ("Cornwall 1823 all (Henwood)", F("26.9")),
        ("Cornwall 1823 Woolf's (Henwood)", F("36")), ("Cornwall 1823 Watt's best (Henwood)", F("40.6")), ("Carnot p.115", F(56)),
        ("Carnot p.116 fn", F(30)), ("Dec. 1829 best (Gilbert)", F("75.628")), ("1829 mean (Gilbert)", F("41.5"))]
print("duty (million lb.ft per bushel) -> units (m3 per kg coal raised 1 m), 88 lb and 84 lb bushel:")
for lab, dd in rows:
    u88 = dd * 10**6 * FT / 88 / 1000
    u84 = dd * 10**6 * FT / 84 / 1000
    print(f"  {lab:40s} {f6(dd):>8s} -> {f6(u88):>8s} / {f6(u84):>8s}   ratio to Carnot 195: {f6(u88 / 195)}")

# Bulletin des sciences (Soc. philomathique), Feb. 1822, extract of Phil. Mag.: Woolf's engine at Redruth (70 in cylinder, 3800 bushels in 35 days)
print("Bulletin 1822 (Woolf, Redruth): 159,696 kg.m per kg coal =", f6(F(159696) / 1000), "units;",
      "duty =", f6(F(159696) * 88 / FT / 10**6), "million (88 lb bushel),", f6(F(159696) * 84 / FT / 10**6), "million (84 lb bushel)")
print("   3800 bushels / 35 days =", f6(F(3800, 35)), "bushels a day; 4250 kg a day / that =", f6(F(4250) / F(3800, 35)), "kg a bushel; 154 m3 / 35 days =", f6(F(154, 35)), "m3 a day (printed 5,8)")
print("   591 million kg a day / 4250 kg coal =", f6(F(591_000_000, 4250)), "kg.m per kg (printed 159,696)")
for page, what, p_, c_ in ((1822, "Bulletin 1822: 591e6/4250 against 159,696", "159696", f6(F(591_000_000, 4250))),
                           (1822, "Bulletin 1822: 154 m3 / 35 days against 5,8 m3 a day", "5,8", f6(F(154, 35)))):
    flag(page, what, p_, c_)
print("FLAGS:", len(flags))
for fl in flags:
    print("  ", fl)
print("PASS")
