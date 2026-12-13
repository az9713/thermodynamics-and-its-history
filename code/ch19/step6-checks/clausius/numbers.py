"""numbers.py: numbers printed in Clausius 1856 (Annalen 97), recomputed with exact fractions where the inputs are printed.
Columns: item | printed | recomputed | difference | status. FLAG = difference larger than the rounding of the printed figure.
APPROX = needs a value (g = dp/dT) that is NOT read on a page image; tolerance stated; the result is not a proof.
Run: python -X utf8 -I numbers.py    (last line PASS)."""
from fractions import Fraction as F
import math

flags = []
rows = []
def row(item, printed, comp, tol, kind="EXACT"):
    d = float(comp) - float(printed)
    st = "ok" if abs(d) <= tol else "FLAG"
    if st == "FLAG":
        flags.append(item)
    rows.append((item, printed, comp, d, st, kind))
    print("%-62s printed %-9s computed %-12.5f diff %+.5f  %s %s" % (item, printed, float(comp), d, st, "" if kind == "EXACT" else "(" + kind + ")"))

# 1. p. 473: (T1-T0)/T1 with t0 = 50, T = 273 + t (the print's 273, as in (28))
T0 = 273 + 50
for t1, pr in ((110, 0.157), (150, 0.236), (180, 0.287)):
    T1 = 273 + t1
    row("(T1-T0)/T1, t1=%d, t0=50: %d/%d" % (t1, T1 - T0, T1), pr, F(T1 - T0, T1), 0.0005)
row("(T'-T0)/T', fire 1000 C: 950/1273", 0.746, F(1273 - T0, 1273), 0.0005)

# 2. p. 475: 26-fold expansion = table 2 value 25,7, rounded
row("26-fold: v/v1 at 50 C from 150 C, table 2 prints 25,7", 26, F(257, 10), 0.5)

# 3. (46) 1/(Ak) = 423,55/13,596 (print 31,1525; OCR gave 21,1525)
k = F("13.596")
row("(46) 423,55/13,596", 31.1525, F("423.55") / k, 0.00005)

# 4. (52) r = 607 - 0,708 t, the five printed values; and the p. 542 route to 536,2
for t, pr in ((0, 607.0), (50, 571.6), (100, 536.2), (150, 500.8), (200, 465.4)):
    row("(52) r at t=%d" % t, pr, F(607) - F("0.708") * t, 0.05)
row("p. 542: r100 = 636,67 - 100,5", 536.2, F("636.67") - F("100.5"), 0.05)
row("p. 542: 606,5 + 0,305 t - 1,013 t at t=100 (constant 606,5)", 536.2, F("606.5") + F("0.305") * 100 - F("1.013") * 100, 0.05)
row("p. 542: -0,708 = 0,305 - 1,013", -0.708, F("0.305") - F("1.013"), 1e-9)

# 5. p. 545-549: e, l
row("p. 549: e = eps + (1/3)(1-eps), eps=0,05  (print 0,36667)", 0.36667, F("0.05") + F(1, 3) * F("0.95"), 0.000005)
row("(53) l = 1/0,95 (print 1,053)", 1.053, 1 / F("0.95"), 0.0005)

# 6. p. 547: speed ratios x V(Pambour at 5 atm) = V printed 0,495 and 0,660
p1_kgm2 = F("5") * 10333                      # 5 atm; the print uses 10333 kg/m2 per atm (p. 514)
V29b = F(21232) / (3020 + p1_kgm2)            # (29b), no condenser, p in kg/m2
row("(29b) v at 5 atm = 21232/(3020+51665)", 0.3883, V29b, 0.00005)
row("p. 547: 1,275 x 0,3883", 0.495, F("1.275") * F("0.3883"), 0.0005)
row("p. 547: 1,70 x 0,3883", 0.660, F("1.70") * F("0.3883"), 0.0005)

# 7. Pambour column, no condenser (p. 548): W = B(1-eps) - V(1-eps)(b+p0) - l sigma (p1-p0)
B, b, p0 = 21232, 3020, 10333
def W_P(V, eps, l):
    return B * (1 - eps) - V * (1 - eps) * (b + p0) - l * F("0.001") * (p1_kgm2 - p0)
row("Pambour, eps=0: V=0,3883 (print 16000)", 16000, W_P(F("0.3883"), 0, 1), 10)
row("Pambour, eps=0,05: V=0,3883 (print 15200)", 15200, W_P(F("0.3883"), F("0.05"), 1 / F("0.95")), 10)
for V, pr in ((F("0.4"), 15050), (F("0.5"), 13780), (F("0.6"), 12520), (F("0.7"), 11250), (F("0.8"), 9980), (F("0.9"), 8710), (F(1), 7440)):
    row("Pambour (XII) e=1, V=%s" % V, pr, W_P(V, F("0.05"), 1 / F("0.95")), 10)

# 8. Pambour column with condenser (29a) and expansion e = 0,36667 (pp. 550-552); p0 = 152 mm Hg = 152 k kg/m2
Bc, bc = 20000, 1200
e, eps = F("0.36667"), F("0.05")
p0c = 152 * k
def W_Pc(V):
    return Bc * ((e - eps) / e + F(math.log(1 / float(e)))) - V * (1 - eps) * (bc + p0c) - (1 / F("0.95")) * F("0.001") * (p1_kgm2 - p0c)
for V, pr in ((F("1.2"), 33570), (F("1.5"), 32640), (F("1.8"), 31710), (F("2.1"), 30780)):
    row("Pambour (XII), condenser, V=%s" % V, pr, W_Pc(V), 12)

# 9. Case 1 of p. 552 (no clearance, complete expansion to p0 = 152 mm, t1 = 152,22, t0 = 60,46): (XI) per kg of steam
t1, t0 = F("152.22"), F("60.46")
T1, T0 = 273 + t1, 273 + t0
r1 = F(607) - F("0.708") * t1
l, c = 1 / F("0.95"), F("1.0130")
Wxi = F("423.55") * (r1 * (T1 - T0) / T1 + l * c * (T1 - T0 + F(float(T0) * math.log(float(T0 / T1)))))
row("p. 552 case 1: (XI) per kg, l=1,053, 1/A=423,55 (print 50460)", 50460, Wxi, 60)

# 10. APPROX: (54) smallest V. g1 = dp/dT at 152,22 interpolated from the printed row 154 deg (g 104,690; slope 2,220 per degree); g(100) from Regnault (ch14 p. 728 table).
g1 = F("104.690") - F("2.22") * F("1.78")           # mm Hg per degree, interpolated (APPROX; the row for 152-153 deg is on pp. 556-557, not read)
g1_alt = F("104.690") - F("2.10") * F("1.78")
Tg1 = T1 * g1
Ak_inv = F("423.55") / k
V54_0 = r1 * Ak_inv / Tg1 + F("0.001") * l
row("(54) eps=0: V ~ r1/(Ak T1 g1) + l sigma  (print 0,3637)", 0.3637, V54_0, 0.0010, "APPROX g1")
# eps = 0,05 needs u0, r0 at 100 deg: u0 = r0/(A T g) with g(100) from the p. 728 table of ch14 (central difference 90..110: (1075.37-525.45)/20)
g0 = F("1075.37") - F("525.45")
g0 = g0 / 20
T100 = F(373)
r0 = F(607) - F("0.708") * 100
u0 = r0 * F("423.55") / (T100 * g0 * k)
den = Tg1 - F("0.05") * ((r0 - c * (T1 - T100)) * Ak_inv / u0 + 3800 - 760)
V54 = (r1 * Ak_inv + l * F("0.001") * Tg1) / den
row("(54) eps=0,05: with u0 from r0/(A T g) at 100 deg  (print 0,3690)", 0.3690, V54, 0.0015, "APPROX g1, g0")

# 10a. Rows of the g table (pp. 555 and 558, read on image): T.g = (273 + t) g, and the printed differences of p.
for t_, g_, Tg_ in ((40, 2.935, 919), (41, 3.074, 965), (50, 4.581, 1480), (56, 5.886, 1936), (154, 104.690, 44703), (177, 164.250, 73912), (200, 243.455, 115154)):
    row("g table: T.g = (273+%d) g  (printed g %s, T.g %d)" % (t_, g_, Tg_), Tg_, (273 + t_) * g_, 0.6)
row("g table: p(200) - p(199) = printed delta 241,50", 241.50, 11688.96 - 11447.46, 0.006)
row("g table: p(41) - p(40) = printed delta 3,003", 3.003, 57.909 - 54.906, 0.0006)

# 10a2. Part 1, table 2 (p. 462): ratio of the printed row "usual assumptions" to the printed row v/v1 (printed numbers only; Regnault's data are not in the paper).
for t_, a_, b_ in ((125, 1.88, 1.93), (100, 3.90, 4.16), (75, 9.23, 10.21), (50, 25.7, 29.7), (25, 88.7, 107.1)):
    print("table 2 ratio at t=%3d: %.4f (printed %s and %s)" % (t_, b_ / a_, a_, b_))
# Part 1, table 1 (p. 461): steps of m/M per 25 degrees: 0,044 / 0,045 / 0,045 / 0,045 / 0,045 (printed 1; 0,956; 0,911; 0,866; 0,821; 0,776)
tab1 = [1, 0.956, 0.911, 0.866, 0.821, 0.776]
print("table 1 steps of m/M per 25 degrees:", ["%.3f" % (tab1[i] - tab1[i + 1]) for i in range(5)])

# 10b. IDEAL CYCLE TABLE (agent's computation, marked): the closed cycle of Part 1 (XI), per kg, with m1 = M (no liquid mixed in at the boiler: limiting case),
# r from the printed (52) r = 607 - 0,708 t and c = 1,0130 of Part 2 (printed numbers only; Part 1 itself prints no r), 1/A = 423,55 kgm per heat unit (p. 463).
import math
print("IDEAL CYCLE (XI), m1 = M = 1 kg, r by (52), c = 1,0130, 1/A = 423,55 [agent; the print states the cycle and (XI), p. 464-472, but prints no such row]")
print("t1  t0 | Q1 = r1 + c(T1-T0) | W' = (1/A)[r1 (T1-T0)/T1 + c(T1-T0+T0 ln(T0/T1))] kgm | W'/(Q1/A) | z=(T1-T0)/T1 | factor S(z) of (27) | check (27)")
for t1_, t0_ in ((110, 50), (150, 50), (180, 50)):
    T1_, T0_ = 273.0 + t1_, 273.0 + t0_
    r1_ = 607.0 - 0.708 * t1_
    Q1_ = r1_ + 1.0130 * (T1_ - T0_)
    Wp = 423.55 * (r1_ * (T1_ - T0_) / T1_ + 1.0130 * (T1_ - T0_ + T0_ * math.log(T0_ / T1_)))
    z_ = (T1_ - T0_) / T1_
    S = sum(z_ ** n / (n * (n + 1)) for n in range(0, 400) if n > 0) / z_
    # (27): W' = r1 z/A + c(T1-T0)(z/A)(1/2 + z/6 + z^2/12 + ...)  -> series factor = sum z^(n-1)/(n(n+1))
    W27 = 423.55 * (r1_ * z_ + 1.0130 * (T1_ - T0_) * z_ * S)
    print("%3d %3d | %9.3f | %12.1f | %.4f | %.4f | %.4f | %s" % (t1_, t0_, Q1_, Wp, Wp / (423.55 * Q1_), z_, S, "ok" if abs(W27 - Wp) < 1e-6 * Wp else "FLAG"))
    assert abs(W27 - Wp) < 1e-6 * Wp, "series (27) disagrees with (XI)"
    assert 0.5 <= S <= 1.0

# 11. Not recomputed here (needs the printed table pp. 556-557 on image, or data not in the paper):
for s in ("W = 11960 (p. 547)", "W = 31080 (p. 550)", "W values of the table p. 548 (Clausius column)", "W of the table p. 552 (Clausius column)",
          "table 3 of Part 1 (W/M)", "18700 (p. 463): needs r(150) and g(150) from Part 1's own data of Regnault, not printed there"):
    print("NOT RECOMPUTED:", s)

print("rows %d, FLAG %d %s" % (len(rows), len(flags), flags if flags else ""))
print("PASS")
