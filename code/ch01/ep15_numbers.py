# code/ch01/ep15_numbers.py -- every number printed in ch01/ep15.md (episode 1.5, Hooke 1665).
# Data typed inline from EVIDENCE.md REPORT 6.2, page maps of Micrographia pp. 222-228 (IMG),
# and agree with step6-checks/check_power_hooke.py and units.py sections 5 and 6.
# Exact arithmetic with fractions.Fraction. Run:  python -X utf8 code/ch01/ep15_numbers.py
from fractions import Fraction as F
from math import log

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def mixed(x):
    x = F(x)
    s = "-" if x < 0 else ""
    x = abs(x)
    w, r = divmod(x.numerator, x.denominator)
    r = F(r, x.denominator)
    if r == 0:
        return f"{s}{w}"
    return f"{s}{w} {r.numerator}/{r.denominator}" if w else f"{s}{r.numerator}/{r.denominator}"


def unit_half(q):
    """Method (d): half the unit of the last printed place. q = denominator of the printed
    fraction (1 for a whole number)."""
    return F(1, 2 * q)


# ---------------------------------------------------------------------------
print("== A. Table p. 224 (first series; 1660 by inference) ==")
# rows: h (printed), denominator of h's printed fraction, V as (whole, num, den)
T224 = [
    (F(0), 1, (1, 0, 1)), (F(2), 1, (1, 1, 16)), (F(4), 1, (1, 1, 7)), (F(6), 1, (1, 2, 9)),
    (F(8), 1, (1, 1, 3)), (F(10), 1, (1, 1, 2)), (F(12), 1, (1, 2, 3)), (F(14), 1, (1, 5, 6)),
    (F(16), 1, (2, 2, 27)), (F(18), 1, (2, 4, 9)), (F(20), 1, (3, 0, 1)), (F(22), 1, (3, 7, 9)),
    (F(24), 1, (5, 7, 18)), (F(25), 1, (6, 2, 3)), (F(26), 1, (8, 1, 2)), (F(105, 4), 4, (9, 1, 2)),
    (F(53, 2), 2, (10, 3, 4)), (F(107, 4), 4, (13, 0, 1)), (F(27), 1, (15, 1, 2)),
]
S224 = [30, 28, 26, 24, 22, 20, 18, 16, 14, 12, 10, 8, 6, 5, 4, F(15, 4), F(7, 2), F(13, 4), 3]
P0, V0 = F(30), F(1)
check(len(T224) == 19 and len(S224) == 19, "19 rows")
# (1.70): column 4 = 30 - column 1
for (h, qh, _), s in zip(T224, S224):
    check(P0 - h == F(s), "col4 = 30 - col1")
print("(1.70) col. 4 = 30 - col. 1 in all 19 rows")
dP0, dV0 = unit_half(1), unit_half(1)   # "30" and "01" printed as whole numbers
rows224 = []
for (h, qh, (w, a, q)), s in zip(T224, S224):
    V = w + F(a, q)
    p = P0 - h
    ph = P0 * V0 / V
    r = p - ph
    eps = r / ph
    dh = unit_half(qh if qh > 1 else 1)
    # the printed h values 26 1/4, 26 1/2, 26 3/4 carry quarters and halves; others whole
    dV = unit_half(q)
    bound_full = dh + abs(1 - V0 / V) * dP0 + ph * (dV0 / V0 + dV / V)
    bound_V0exact = dh + abs(1 - V0 / V) * dP0 + ph * (dV / V)
    rows224.append((h, V, p, p * V, ph, r, eps, bound_full, bound_V0exact))
    print("  h=%6s V=%7s p=%5s pV=%7.3f phat=%7.3f r=%+7.3f eps=%+6.1f%% bound=%6.3f %s | V0 exact: %6.3f %s"
          % (mixed(h), mixed(V), mixed(p), float(p * V), float(ph), float(r), float(eps) * 100,
             float(bound_full), "in" if abs(r) <= bound_full else "OUT",
             float(bound_V0exact), "in" if abs(r) <= bound_V0exact else "OUT"))
low = [x[3] for x in rows224 if x[0] <= 22]
high = [x[3] for x in rows224 if x[0] >= 24]
check(abs(float(min(low)) - 29.04) < 0.005 and abs(float(max(low)) - 30.22) < 0.005, "pV h<=22")
check(abs(float(min(high)) - 32.33) < 0.005 and max(high) == F(93, 2), "pV h>=24")
print("pV for h <= 22: %.2f to %.2f; for h = 24 to 27: %.2f to %.2f (+%.1f %% to +%.1f %% above 30)"
      % (float(min(low)), float(max(low)), float(min(high)), float(max(high)),
         (float(min(high)) / 30 - 1) * 100, (float(max(high)) / 30 - 1) * 100))
eps_low = [x[6] for x in rows224 if x[0] <= 22]
eps_high = [x[6] for x in rows224 if x[0] >= 24]
print("eps for h <= 22: %+.2f %% to %+.2f %%; for h >= 24: %+.1f %% to %+.1f %%"
      % (float(min(eps_low)) * 100, float(max(eps_low)) * 100, float(min(eps_high)) * 100, float(max(eps_high)) * 100))
check(abs(float(min(eps_low)) * 100 + 3.20) < 0.01 and abs(float(max(eps_low)) * 100 - 0.74) < 0.01, "eps low range")
check(abs(float(min(eps_high)) * 100 - 7.78) < 0.01 and abs(float(max(eps_high)) * 100 - 55.0) < 0.01, "eps high range")
check(all(x[6] > 0 for x in rows224 if x[0] >= 22) and sum(1 for x in rows224 if x[0] >= 22) == 8, "r > 0 in the 8 rows h >= 22")
check(sum(1 for x in rows224 if x[0] <= 22) == 12 and sum(1 for x in rows224 if x[0] >= 24) == 7, "12 rows h <= 22; 7 rows h >= 24")
print("rows: 12 with h <= 22; 8 with h >= 22 (all r > 0); 7 with h >= 24; pV - 30 from %.3f (h = 22) to %.3f (h = 27)" % (float(rows224[11][3] - 30), float(rows224[18][3] - 30)))
print("phat x dV0/V0 at h = 27: %.3f in" % float(rows224[18][4] / 2))
out_full = [x[0] for x in rows224 if abs(x[5]) > x[7]]
out_V0 = [x[0] for x in rows224 if abs(x[5]) > x[8]]
check(out_full == [], "p.224: all 19 inside the full bound (d)")
check(out_V0 == [F(107, 4), F(27)], "p.224 V0 exact: 2 rows outside")   # |1 - V0/V| dp0 (assembly, conflict (a))
print("full bound (d): rows outside:", [mixed(x) for x in out_full], "; with V0 exact:", [mixed(x) for x in out_V0])
# the bound at h = 27 and at h = 0 (V0 term)
b27 = [x for x in rows224 if x[0] == 27][0]
print("h = 27: r = %.4f, full bound %.4f, bound with V0 exact %.4f" % (float(b27[5]), float(b27[7]), float(b27[8])))
b0 = rows224[0]
print("h = 0: full bound %.4f (of which phat x dV0/V0 = %.1f)" % (float(b0[7]), float(P0 * dV0)))

check(abs(float(b27[7]) - 1.9667) < 5e-5 and abs(float(b27[8]) - 0.9990) < 5e-5 and b0[7] == F(61, 2), "h = 27 and h = 0 bounds")
# ---------------------------------------------------------------------------
print("\n== B. Table p. 226 (second series; compression part and 2 August 1661 part) ==")
# V, sign, col3 m (row 13 corrected from '24 11/6'), denominator of printed m, col4, col5 printed
T226 = [
    (12, +1, F(29), 1, F(58), F(58)), (13, +1, 24 + F(11, 16), 16, 53 + F(11, 16), 53 + F(7, 13)),
    (14, +1, 20 + F(3, 16), 16, 49 + F(3, 16), 49 + F(5, 7)), (16, +1, F(14), 1, F(43), 43 + F(1, 2)),
    (18, +1, 9 + F(1, 8), 8, 38 + F(1, 8), 38 + F(2, 3)), (20, +1, 5 + F(3, 16), 16, 34 + F(3, 16), 34 + F(4, 5)),
    (24, 0, F(0), 1, F(29), F(29)), (48, -1, 14 + F(5, 8), 8, 14 + F(3, 8), 14 + F(1, 2)),
    (96, -1, 22 + F(1, 8), 8, 6 + F(7, 8), 7 + F(2, 8)), (192, -1, 25 + F(5, 8), 8, 3 + F(3, 8), 3 + F(5, 8)),
    (384, -1, 27 + F(2, 8), 8, 1 + F(6, 8), 1 + F(7, 16)), (576, -1, 27 + F(7, 8), 8, 1 + F(1, 8), 1 + F(5, 24)),
    (768, -1, 28 + F(1, 8), 8, F(7, 8), F(29, 32)), (960, -1, 28 + F(3, 8), 8, F(5, 8), F(29, 40)),
    (1152, -1, 28 + F(7, 16), 16, F(9, 16), F(10, 16)),
]
check(len(T226) == 15, "15 rows")
Q0, W0 = F(29), F(24)
dQ0, dW0, dVc = unit_half(1), unit_half(1), unit_half(1)
mism = []
rows226 = []
for V, sg, m, qm, c4, c5 in T226:
    check(Q0 + sg * m == c4, f"col4 = 29 +- col3 at V={V}")
    ph = Q0 * W0 / V
    if ph != c5:
        mism.append(V)
    p = c4
    r = p - ph
    eps = r / ph
    dm = unit_half(qm)
    bound = dm + abs(1 - W0 / V) * dQ0 + ph * (dW0 / W0 + dVc / V)
    bound_W0exact = dm + abs(1 - W0 / V) * dQ0 + ph * (dVc / V)
    rows226.append((V, p, ph, p / ph, r, eps, bound, bound_W0exact))
    print("  V=%5d p=%8s phat=%8s ratio=%.4f r=%+.4f eps=%+6.2f%% bound=%.4f %s | W0 exact %.4f %s"
          % (V, mixed(p), mixed(ph), float(p / ph), float(r), float(eps) * 100, float(bound),
             "in" if abs(r) <= bound else "OUT", float(bound_W0exact), "in" if abs(r) <= bound_W0exact else "OUT"))
check(mism == [384, 1152], "col 5 = 29*24/V except 384 and 1152")
check(F(29 * 24, 384) == 1 + F(13, 16) and F(29 * 24, 1152) == F(29, 48), "rows 384 and 1152")
check(F(29, 32) == (7 + F(1, 4)) / 8 and F(29, 40) == (5 + F(4, 5)) / 8, "rows 768 and 960 readings")
ratios = [x[3] for x in rows226]
check(abs(float(min(ratios)) - 0.862) < 0.0005 and abs(float(max(ratios)) - 1.003) < 0.0005, "ratio range")
print("observed/phat: %.3f (V = 960) to %.3f (V = 13)" % (float(min(ratios)), float(max(ratios))))
comp = [x for x in rows226 if x[0] < 24]
rar = [x for x in rows226 if x[0] > 24]
print("compression rows: eps %+.2f %% to %+.2f %%; rarefaction rows: eps %+.2f %% to %+.2f %%"
      % (float(min(x[5] for x in comp)) * 100, float(max(x[5] for x in comp)) * 100,
         float(min(x[5] for x in rar)) * 100, float(max(x[5] for x in rar)) * 100))
check(all(x[4] < 0 for x in rar), "p.226 rarefaction rows: r < 0 in all 8")
check(abs(float(min(x[5] for x in comp)) * 100 + 1.76) < 0.01, "compression min eps -1.76 %")
out226 = [x[0] for x in rows226 if abs(x[4]) > x[6]]
out226b = [x[0] for x in rows226 if abs(x[4]) > x[7]]
check(out226 == [], "p.226 full bound: all 15 rows inside")
check(out226b == [], "p.226 W0 exact: all 15 rows inside")
r96 = [x for x in rows226 if x[0] == 96][0]
print("V = 96: |r| = %s, full bound = %s (margin %s in)" % (mixed(abs(r96[4])), mixed(r96[6]), mixed(r96[6] - abs(r96[4]))))
print("full bound: outside", out226, "; with W0 exact: outside", out226b)
# p. 226 row 384 and 1152 against the printed column 5
print("row 384: printed 1 7/16 against 29 x 24/384 =", mixed(F(29 * 24, 384)), "; difference", mixed(F(29 * 24, 384) - (1 + F(7, 16))))
print("row 1152: printed 10/16 = 0.625 against 29/48 = %.4f" % float(F(29, 48)))
# (1.77) volumes that (H) gives at the printed pressure
check(F(30, 3) == 10 and F(29 * 24) / F(5, 8) == F(5568, 5), "(1.77) V from (H)")
print("(1.77) (H) volume at p = 3 (p. 224, h = 27): %s, printed 15 1/2; at p = 5/8 (p. 226): %.1f, printed 960" % (F(30, 3), float(F(29 * 24) / F(5, 8))))
check(F(29 * 24, 1152) * 16 > 9 and F(29 * 24, 1152) * 16 < 10, "29/48 lies between 9/16 and 10/16")

# ---------------------------------------------------------------------------
print("\n== C. Siphon p. 225 and the two readings of row V = 20 ==")
check(29 + 29 == 2 * 29, "siphon 29 + 29 = 58 = 2 x 29")
check(F(2 * 29) * F(55, 16) == F(29) * F(55, 8), "p V at half volume = p0 V0 (6 7/8 in)")
print("(1.73) air 6 7/8 in halved under 29 in, p0 = 29: p = 58 = 2 p0; pV = 58 x 55/16 = 29 x 55/8 =", mixed(F(29) * F(55, 8)))
txt = Q0 + 5 + F(2, 16)
tab = Q0 + 5 + F(3, 16)
hyp20 = F(29 * 24, 20)
check(txt == 34 + F(2, 16) and tab == 34 + F(3, 16) and hyp20 == 34 + F(4, 5), "V = 20 readings")
print("(1.74) text 29 + 5 2/16 = %s, table 29 + 5 3/16 = %s, hypothesis %s; r = %s and %s (%.2f %% and %.2f %%)"
      % (mixed(txt), mixed(tab), mixed(hyp20), mixed(txt - hyp20), mixed(tab - hyp20),
         float((txt - hyp20) / hyp20) * 100, float((tab - hyp20) / hyp20) * 100))
check(txt - hyp20 == -F(27, 40) and tab - hyp20 == -F(49, 80), "r at V = 20")

# ---------------------------------------------------------------------------
print("\n== D. Units of the atmosphere, p. 227 ==")
sigma = 14000
check(30 * sigma == 420000 and F(420000, 12) == 35000, "30 in x 14000 = 420000 in = 35000 ft")
check(35 * 1000 == 35000 and F(35, 5) == 7 and F(35000, 5000) == 7, "N l* = 35000; 7 paces; 7 miles")
print("(1.80) H0 = 30 in x 14000 = 420000 in = 35000 ft = 1000 x 35 ft; 35 ft = 7 paces; 35000 ft = 7 miles of 5000 ft")

# ---------------------------------------------------------------------------
print("\n== E. Hooke's slices, pp. 227-228 ==")
N = 1000
H0 = F(35000)
ell = lambda n: H0 / (N - n)
printed = {1: 35 + F(35, 999), 2: 35 + F(70, 998), 3: 35 + F(105, 997), 4: 35 + F(140, 996)}
for n, v in printed.items():
    check(ell(n) == v and 35 + F(35 * n, N - n) == v, f"(1.81) n={n}")
    check((N - n) * ell(n) == 35000, f"(1.82) n={n}")
print("(1.81) n = 1..4: 35 35/999, 35 70/998, 35 105/997, 35 140/996 equal 35000/(1000 - n) exactly")
print("       ell_999 =", ell(999), "ft; ell_500 =", ell(500), "ft")
check(ell(999) == 35000 and ell(500) == 70, "ell_999, ell_500")
# Z_n and the two-sided bound for every n = 1..999
Z = F(0)
Zs = {}
for n in range(1, N):
    Z += ell(n)
    Zs[n] = Z
maxgap_rel = 0.0
for n in range(1, N):
    exact = 35000 * log(N / (N - n))
    gap = float(Zs[n]) - exact
    ub = 35000 * n / (N * (N - n))
    check(0 < gap < ub, f"(1.85) bound at n={n}")
Z500 = float(Zs[500])
c500 = 35000 * log(2)
check(abs(Z500 - 24278) < 0.5 and abs(c500 - 24260) < 0.5, "n = 500 heights")
print("(1.85) n = 500: Z = %.1f ft, H0 ln 2 = %.1f ft, difference %.1f ft, bound H0 n/(N(N-n)) = %.0f ft"
      % (Z500, c500, Z500 - c500, 35000 * 500 / (N * 500)))
check(abs((Z500 - c500) - 17.5) < 0.05, "difference 17.5 ft")
Z999 = float(Zs[999])
H999 = float(sum(F(1, k) for k in range(1, N)))
check(Zs[999] == H0 * sum(F(1, k) for k in range(1, N)), "Z_999 = H0 H_999")
check(abs(Z999 - 261956) < 0.5, "Z_999 = 261956 ft")
print("       Z_999 = %.2f Hooke miles of 5000 ft" % (Z999 / 5000))
check(abs(Z999 / 5000 - 52.39) < 0.005, "52.39 miles")
print("(1.86) Z_999 = 35000 H_999 = %.1f ft (H_999 = %.6f); H0 ln 1000 = %.1f ft; Z_999/H0 = %.3f"
      % (Z999, H999, 35000 * log(1000), Z999 / 35000))
check(H999 > log(1000), "H_999 > ln 1000")
check(abs(35000 * log(1000) - 241771) < 0.5, "H0 ln 1000 = 241771 ft")
print("       n = 999: gap Z - H0 ln(N/(N-n)) = %.1f ft; bound %.1f ft" % (Z999 - 35000 * log(1000), 35000 * 999 / 1000))
# growth with N (H0 fixed, l* = H0/N)
prev = 0.0
for NN in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
    HN1 = sum(1.0 / k for k in range(1, NN))
    check(HN1 > log(NN) and HN1 < 1 + log(NN - 1), f"ln N < H_(N-1) < 1 + ln(N-1), N={NN}")
    check(35000 * HN1 > prev, "grows with N")
    prev = 35000 * HN1
    print("       N = %7d: Z_(N-1) = %.0f ft; H0 ln N = %.0f ft" % (NN, 35000 * HN1, 35000 * log(NN)))
# base pressure variant (pressure N - n + 1 on slice n): all N slices finite
Zb = H0 * sum(F(1, k) for k in range(1, N + 1))
check(abs(float(Zb) - 261991) < 0.5, "base-pressure variant 261991 ft")
print("(1.88) base-pressure variant: Z'_1000 = 35000 H_1000 = %.1f ft; top slice %s ft" % (float(Zb), H0 / 1))
# exact slab between P+1 and P, against 35000/(P+1) and 35000/P, for P = 1..999
for P in range(1, N):
    ex = 35000 * log((P + 1) / P)
    check(35000 / (P + 1) < ex < 35000 / P, f"(1.87) P={P}")
print("(1.87) slab P=999 (lowest): %.4f ft, between %.4f and %.4f; slab P=1: %.1f ft, between %.0f and %.0f"
      % (35000 * log(1000 / 999), 35000 / 1000, 35000 / 999, 35000 * log(2), 35000 / 2, 35000 / 1))

print("\nPASS (%d checks)" % N_CHECKS)
