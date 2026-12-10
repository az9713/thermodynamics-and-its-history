"""Episode 17.4: every number that ch17/ep174.md prints.

Inputs are the numbers that Clausius prints in the first printing,
Annalen der Physik und Chemie Bd. 79 (1850), No. 4, p. 504-524, as the page map
of EVIDENCE.md REPORT 5.1 gives them (Tables I to VI, eq. (23.) to (35.)).
Regnault's pressures are Clausius's Table II (p. 511).
Run: python code/ch17/ep174_numbers.py   -> prints the numbers and PASS.
"""
import math

checks = []


def check(name, value, target, tol):
    ok = abs(value - target) <= tol
    checks.append((name, ok))
    print("  %-58s %12.5f  printed/target %10.5f  %s" % (name, value, target, "ok" if ok else "FAIL"))
    return value


a = 273.0
M = math.log10(math.e)                       # modulus of the common logarithms
m26, n26, k26 = 31.549, 1.0486, 0.007138     # (26a.), p. 514


def r(t):                                    # (24.), p. 510
    return 606.5 - 0.695 * t - 0.00002 * t ** 2 - 0.0000003 * t ** 3


def c_liq(t):                                # (23b.), p. 510
    return 1 + 0.00004 * t + 0.0000009 * t ** 2


def Y26(t):                                  # (26.): A p (s - sigma) a/(a+t)
    return m26 - n26 * math.exp(k26 * t)


print("1. Table I (p. 507): ratios of C, and 1/A = (a+t)/C")
T = [35.5, 78.8, 100.0, 156.8]
Ccl = [0.733, 0.828, 0.897, 0.930]
Cth = [0.728, 0.814, 0.855, 0.952]
pr_cl = [1.13, 1.22, 1.27]
pr_th = [1.12, 1.17, 1.31]
pr_aa = [1.14, 1.21, 1.39]
for i in range(1, 4):
    check("Clapeyron C(%g)/C(35.5)" % T[i], Ccl[i] / Ccl[0], pr_cl[i - 1], 0.005)
    check("Thomson   C(%g)/C(35.5)" % T[i], Cth[i] / Cth[0], pr_th[i - 1], 0.005)
    check("(a+t)/(a+35.5) at %g" % T[i], (a + T[i]) / (a + T[0]), pr_aa[i - 1], 0.005)
invA = [(a + t) / c for t, c in zip(T, Ccl)] + [(a + t) / c for t, c in zip(T, Cth)]
for t, c in zip(T, Ccl):
    print("    Clapeyron t=%6.1f  1/A=(a+t)/C = %6.1f" % (t, (a + t) / c))
for t, c in zip(T, Cth):
    print("    Thomson   t=%6.1f  1/A=(a+t)/C = %6.1f" % (t, (a + t) / c))
check("smallest 1/A from Table I (print: 416)", min(invA), 416, 0.5)
check("largest 1/A from Table I (print: 462)", max(invA), 462, 0.5)
# C at 100 deg with 1/A = 421 (C = A(a+t))
check("C = (a+100)/421 at 100 deg", (a + 100) / 421, 0.886, 0.0005)

print("\n2. Table III (p. 513) from Table II (p. 511), (24.), (25.), (22.)")
p_low = {-20: 0.91, -10: 2.08, 0: 4.60, 10: 9.16, 20: 17.39, 30: 31.55, 40: 54.91, 50: 91.98,
         60: 148.79, 70: 233.09, 80: 354.64, 90: 525.45, 100: 760.00}
p_num = {100: 760.0, 110: 1073.7, 120: 1489.0, 130: 2029.0, 140: 2713.0, 150: 3572.0, 160: 4647.0,
         170: 5960.0, 180: 7545.0, 190: 9428.0, 200: 11660.0, 210: 14308.0, 220: 17390.0, 230: 20915.0}
p_log = {100: 760.0, 110: 1073.3, 120: 1490.7, 130: 2030.5, 140: 2711.5, 150: 3578.5, 160: 4651.6,
         170: 5956.7, 180: 7537.0, 190: 9425.4, 200: 11679.0, 210: 14325.0, 220: 17390.0, 230: 20927.0}
col2 = {-15: 30.61, -5: 29.21, 5: 30.93, 15: 30.60, 25: 30.40, 35: 30.23, 45: 30.10, 55: 29.98,
        65: 29.88, 75: 29.76, 85: 29.65, 95: 29.49}
col2n = {105: 29.47, 115: 29.16, 125: 28.89, 135: 28.88, 145: 28.65, 155: 28.16, 165: 28.02,
         175: 27.84, 185: 27.76, 195: 27.45, 205: 26.89, 215: 26.56, 225: 26.64}
col2l = {105: 29.50, 115: 29.02, 125: 28.93, 135: 29.01, 145: 28.40, 155: 28.25, 165: 28.19,
         175: 27.90, 185: 27.67, 195: 27.20, 205: 26.94, 215: 26.79, 225: 26.50}
col3 = {-15: 30.61, -5: 30.54, 5: 30.46, 15: 30.38, 25: 30.30, 35: 30.20, 45: 30.10, 55: 30.00,
        65: 29.88, 75: 29.76, 85: 29.63, 95: 29.48, 105: 29.33, 115: 29.17, 125: 28.99, 135: 28.80,
        145: 28.60, 155: 28.38, 165: 28.14, 175: 27.89, 185: 27.62, 195: 27.33, 205: 27.02,
        215: 26.68, 225: 26.32}


def rhs22(t, pa, pb):
    q = (math.log10(pb) - math.log10(pa)) / (10 * M)     # (25.): (1/p) dp/dt at the mid point
    return a * r(t) / ((a + t) ** 2 * q)


def count(rows):
    n_eq = sum(1 for pr, mine in rows if abs(round(mine, 2) - pr) < 0.005)
    n_1 = sum(1 for pr, mine in rows if 0.005 <= abs(round(mine, 2) - pr) < 0.015)
    return n_eq, n_1


rows_low = [(col2[t], rhs22(t, p_low[t - 5], p_low[t + 5])) for t in range(-15, 100, 10)]
rows_num = [(col2n[t], rhs22(t, p_num[t - 5], p_num[t + 5])) for t in range(105, 230, 10)]
rows_log = [(col2l[t], rhs22(t, p_log[t - 5], p_log[t + 5])) for t in range(105, 230, 10)]
for name, rows in (("-15..95", rows_low), ("105..225 numbers", rows_num), ("105..225 logarithms", rows_log)):
    e, o = count(rows)
    print("    col. 2, %-20s rows %2d: equal %2d, differ by 0.01: %2d, more: %d" % (name, len(rows), e, o, len(rows) - e - o))
for t in range(-15, 100, 10):
    print("    t=%4d  print %.2f  this book %.2f  (26.) %.2f" % (t, col2[t], rhs22(t, p_low[t - 5], p_low[t + 5]), Y26(t)))
for t in range(105, 230, 10):
    print("    t=%4d  numbers: print %.2f this book %.2f | logarithms: print %.2f this book %.2f | (26.) %.2f" % (
        t, col2n[t], rhs22(t, p_num[t - 5], p_num[t + 5]), col2l[t], rhs22(t, p_log[t - 5], p_log[t + 5]), Y26(t)))
checks.append(("col. 2 -15..95: 9 equal, 3 differ by 0.01", count(rows_low) == (9, 3)))
checks.append(("col. 2 logarithms: 9 equal, 4 differ by 0.01", count(rows_log) == (9, 4)))
checks.append(("col. 2 numbers: 10 equal, 1 differ by 0.01", count(rows_num) == (10, 1)))
v215 = rhs22(215, p_num[210], p_num[220])
v225 = rhs22(225, p_num[220], p_num[230])
check("col. 2 (numbers) at 215 by this book (print 26.56)", v215, 26.63, 0.005)
check("col. 2 (numbers) at 225 by this book (print 26.64)", v225, 26.58, 0.005)
# p(220) on the curve of the numbers that would give the printed 26.56 and 26.64
for p220 in (17397.0, 17400.0):
    print("    p220 = %.0f: 215 -> %.2f, 225 -> %.2f" % (p220, rhs22(215, p_num[210], p220), rhs22(225, p220, p_num[230])))
check("fall of col. 2 from 30.61 to 26.50 (per cent)", (30.61 - 26.50) / 30.61 * 100, 13.4, 0.05)
check("fall of col. 2 from 30.61 to 26.64 (per cent)", (30.61 - 26.64) / 30.61 * 100, 13.0, 0.05)
n_col3 = sum(1 for t in col3 if abs(round(Y26(t), 2) - col3[t]) < 0.005)
print("    col. 3 from (26.): %d of %d rows equal to the print" % (n_col3, len(col3)))
checks.append(("col. 3: 25 of 25 rows from (26.)", n_col3 == 25))
check("Log n = Log 1.0486 (print 0.0206)", math.log10(n26), 0.0206, 0.00005)
check("k M = 0.007138 x 0.434294 (print 0.003100)", k26 * M, 0.003100, 0.0000005)

print("\n3. The three-point fit of (26.): k = ln[(y2-y3)/(y1-y2)]/80, points 45, 125, 205")


def fit3(y1, y2, y3, t1=45.0, h=80.0):
    q = (y2 - y3) / (y1 - y2)
    k = math.log(q) / h
    n = (y1 - y2) / (math.exp(k * t1) * (math.exp(k * h) - 1))
    m = y1 + n * math.exp(k * t1)
    return m, n, k


mm, nn, kk = fit3(Y26(45), Y26(125), Y26(205))
check("m from (26.) at 45,125,205 (print 31.549)", mm, 31.549, 1e-6)
check("n from (26.) at 45,125,205 (print 1.0486)", nn, 1.0486, 1e-6)
check("k from (26.) at 45,125,205 (print 0.007138)", kk, 0.007138, 1e-9)
for lab, (y2, y3) in (("numbers", (28.89, 26.89)), ("logarithms", (28.93, 26.94))):
    m_, n_, k_ = fit3(30.10, y2, y3)
    print("    fit through printed col. 2 (%s) 30.10, %.2f, %.2f: m=%.3f n=%.4f k=%.6f" % (lab, y2, y3, m_, n_, k_))
mA, nA, kA = fit3(30.10, 28.89, 26.89)
check("k through the printed col. 2 (numbers)", kA, 0.006282, 0.000001)

print("\n4. Table IV (p. 515) from (29.)")
tab4 = {0: 0.00342, 10: 0.00338, 20: 0.00334, 30: 0.00329, 40: 0.00325, 50: 0.00319, 60: 0.00314,
        70: 0.00307, 80: 0.00300, 90: 0.00293, 100: 0.00285, 110: 0.00276, 120: 0.00266, 130: 0.00256,
        140: 0.00244, 150: 0.00231, 160: 0.00217, 170: 0.00203, 180: 0.00187, 190: 0.00168, 200: 0.00149}


def eq29(t):
    return (m26 - n26 * (1 + k26 * (a + t)) * math.exp(k26 * t)) / ((m26 - n26) * a)


diff4 = [t for t in tab4 if abs(round(eq29(t), 5) - tab4[t]) > 0.000005]
print("    rows that differ from the print:", [(t, round(eq29(t), 5), tab4[t]) for t in diff4])
checks.append(("Table IV: 18 of 21 equal, 3 differ by 1 in the last digit",
               len(diff4) == 3 and all(abs(round(eq29(t), 5) - tab4[t]) <= 0.0000105 for t in diff4)))
check("1/a with 1/a = 0.003665 (gas law)", 0.003665, 0.003665, 0)
print("   carbonic acid, p. 516-517:")
cc = check("0.003710 + (0.003846-0.003710)(1500-760)/(2520-760)", 0.003710 + 0.000136 * 740 / 1760, 0.003767, 0.0000005)
check("1 + 0.003767 x 21.5", 1 + 0.003767 * 21.5, 1.08099, 0.000005)
check("ratio 1 m -> 2 m: 1 - (1-0.99146)/0.98292", 1 - (1 - 0.99146) / 0.98292, 0.99131, 0.000005)
check("(1.08099 x 0.99131 - 1)/21.5", (1.08099 * 0.99131 - 1) / 21.5, 0.00333, 0.000005)
check("(2 x 0.06926 + 1.10563)/2 (p. 518)", (2 * 0.06926 + 1.10563) / 2, 0.622, 0.0005)

print("\n5. Table V (p. 520) from (30.); (31.) at 0 deg")
tab5 = {0: 0.622, 50: 0.631, 100: 0.645, 150: 0.666, 200: 0.698}
for t, v in tab5.items():
    check("d(%d) = 0.622 (m-n)/(m-n e^{kt})" % t, 0.622 * (m26 - n26) / Y26(t), v, 0.0005)
check("(31.) at 0: 0.622 m/(m-n) (print 0.643)", 0.622 * m26 / (m26 - n26), 0.643, 0.0005)

print("\n6. Table VI (p. 521) from (33.)")
tab6 = {0: -1.916, 50: -1.465, 100: -1.133, 150: -0.879, 200: -0.676}


def h33(t):
    return 0.305 - r(t) / (273 + t)


for t, v in tab6.items():
    print("    t=%3d  h=%.5f  print %.3f" % (t, h33(t), v))
    checks.append(("h(%d) within 0.0012 of the print" % t, abs(h33(t) - v) < 0.0012))
check("h(0) = 0.305 - 606.5/273", h33(0), -1.91661, 0.000005)
check("h(200)", h33(200), -0.67661, 0.00001)
hmax = max(h33(t / 10) for t in range(-200, 2301))
print("    largest h on -20..230 deg: %.4f (at 230: %.4f)" % (hmax, h33(230)))
checks.append(("h < 0 on -20..230", hmax < 0))
check("h(230)", h33(230), -0.5736, 0.0001)
check("r(230)", r(230), 441.94, 0.005)
check("0.305 x (273 + 230)", 0.305 * 503, 153.42, 0.005)
check("r(230)/(a+230)", r(230) / (a + 230), 0.8786, 0.0001)

print("\n7. The equivalent from air, (34.) (p. 522)")
R = 10333 * 0.7733 / 273
check("R = 10333 x 0.7733 / 273 (print 29,26)", R, 29.269, 0.0005)
check("1/A = 1.421 x 29.26/(0.421 x 0.267) (print 370)", 1.421 * 29.26 / (0.421 * 0.267), 369.89, 0.005)
check("1/A with R unrounded", 1.421 * R / (0.421 * 0.267), 370.01, 0.005)

print("\n8. The equivalent from steam, (35.) (p. 522-523)")
Y100 = Y26(100)
check("(26.) at 100: m - n e^{100k}", Y100, 29.408, 0.0005)
coef = 10333 * a / ((a + 100) * Y100)
check("coefficient p a/((a+100) Y) of (35.) (print 257)", coef, 257.17, 0.005)
v0 = 0.7733 * (a + 100) / a                 # m^3 of 1 kg of air at 100 deg and 760 mm
check("volume of 1 kg air at 100 deg, 1 atm", v0, 1.05656, 0.00001)
for d, s_pr in ((0.6235, None), (0.622, 1.699), (0.645, 1.638)):
    s = v0 / d
    print("    d=%.4f  s=%.4f  257 s=%.2f  (coefficient unrounded: %.2f)" % (d, s, 257 * s, coef * s))
check("s with d = 0.6235 (Gay-Lussac, named on p. 523)", v0 / 0.6235, 1.6946, 0.00005)
check("257 x 1.6946: the value that d = 0.6235 gives", 257 * v0 / 0.6235, 435.5, 0.05)
check("s with d = 0.622 (p. 518)", v0 / 0.622, 1.6986, 0.00005)
check("257 x 1.699 (the printed s): print 437", 257 * 1.699, 436.6, 0.05)
check("s with d = 0.645 (Table V) (print 1.638)", v0 / 0.645, 1.6381, 0.00005)
check("257 x 1.638: print 421", 257 * 1.638, 420.97, 0.005)
check("relative gap 437 against 435.5 (per cent)", (436.64 - 435.52) / 435.52 * 100, 0.26, 0.01)
sig = 0.001
check("257 x sigma with sigma = 0.001 m^3 (shift of 1/A)", 257 * sig, 0.257, 0.0005)
check("257 x (1.699 - 0.001)", 257 * (1.699 - sig), 436.39, 0.005)
# 421 is the assumption d(0) = 0.622 restated: 1/A = p0 v0air/(Y(0) d(0)) at 0 deg
check("1/A from d(0)=0.622 and (26.) at 0 deg (p v at 0 deg)", 10333 * 0.7733 / ((m26 - n26) * 0.622), 421.19, 0.005)
check("1/A from d(100) unrounded = same number", 10333 * 0.7733 / (Y100 * 0.622 * (m26 - n26) / Y100), 421.19, 0.005)
check("1/A from d(100) = 0.645 rounded", 10333 * 0.7733 / (Y100 * 0.645), 421.26, 0.005)

check("m - n", m26 - n26, 30.5004, 1e-9)
check("421.19 x 0.622/0.643 (d(0) of (31.))", 10333 * 0.7733 / ((m26 - n26) * 0.622) * 0.622 / 0.643, 407.4, 0.05)

print("\n9. Joule's values (p. 523-524) in ft.lb per lb per deg F (factor 0.3048 x 1.8)")
f = 0.3048 * 1.8
check("460 kg.m -> ft.lb per deg F", 460 / f, 838.4, 0.05)
check("438 kg.m -> ft.lb per deg F", 438 / f, 798.3, 0.05)
check("425 kg.m -> ft.lb per deg F", 425 / f, 774.6, 0.05)
check("421 kg.m -> ft.lb per deg F", 421 / f, 767.35, 0.005)
check("Joule 838 ft.lb -> kg.m", 838 * f, 459.76, 0.005)
check("421 / 437 (per cent below)", (437 - 421) / 437 * 100, 3.66, 0.01)

bad = [n for n, ok in checks if not ok]
print("\n%d checks, %d failed" % (len(checks), len(bad)))
assert not bad, bad
print("PASS")
