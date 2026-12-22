"""Section 33.5: the distribution law of 1896. Every number of the text.
u_lambda in units of C; lambda in micrometres; T in degrees absolute.
Paschen's Tables V and VI for iron oxide: Wied. Ann. 58 (1896), pp. 475-478.
Columns: t_C, T, lambda_m observed, lambda_m calculated, printed product, J_m observed, J_m calculated."""
import math
import numpy as np

D="""117 390 6.501 6.449 2536 .167 .161
144.5 417.5 6.077 6.038 2537 .247 .238
165 438 5.784 5.776 2534 .313 .310
194 467 5.380 5.435 2513 .446 .445
195 468 5.443 5.425 2547 .460 .450
225 498 5.147 5.113 2564 .624 .640
227 500 5.097 5.093 2549 .658 .656
228 501 5.106 5.085 2558 .665 .663
262 535 4.771 4.775 2553 .957 .962
295 568 4.499 4.513 2555 1.355 1.347
299 572 4.439 4.482 2540 1.370 1.404
301 574 4.405 4.468 2529 1.378 1.430
310 583 4.344 4.402 2533 1.513 1.561
329 602 4.198 4.271 2527 1.793 1.872
381 654 3.916 3.946 2561 2.889 2.988
388 661 3.856 3.907 2550 3.058 3.180
390 663 3.910 3.896 2593 3.196 3.231
393 666 3.945 3.880 2627 3.280 3.322
401 674 3.802 3.835 2563 3.663 3.552
415 688 3.751 3.761 2582 3.889 3.985
416 689 3.715 3.757 2560 3.909 4.013
437 710 3.604 3.649 2560 4.718 4.769
441 714 3.621 3.631 2583 4.730 4.913
481 754 3.463 3.448 2612 6.840 6.705
484 757 3.481 3.436 2635 6.888 6.845
528 801 3.188 3.255 2554 9.352 9.428
528 801 3.223 3.255 2582 9.775 9.428
602 875 2.967 2.993 2596 16.02 15.54
629 902 2.887 2.908 2604 18.97 18.47
693 966 2.701 2.724 2610 27.59 27.19
698 971 2.683 2.711 2604 28.20 28.01
703 976 2.674 2.698 2610 29.18 28.87
715 988 2.652 2.666 2620 31.62 30.93
743 1016 2.605 2.597 2648 37.67 36.18
824 1097 2.413 2.415 2647 56.56 55.90
840.5 1114 2.413 2.380 2688 61.30 60.87
878 1151 2.302 2.306 2650 74.10 73.35
888 1161 2.299 2.283 2670 78.40 76.99
937 1210 2.200 2.200 2661 99.04 97.36
973 1246 2.154 2.140 2684 114.8 114.9
974.5 1248 2.173 2.139 2710 115.2 115.2
982 1255 2.180 2.125 2735 119.6 119.6
1001 1274 2.129 2.095 2711 128.5 130.2
1009 1282 2.110 2.082 2705 134.6 135.0
1053 1326 2.103 2.015 2789 164.5 163.5
1084 1357 2.039 2.002 2723 168.7 170.4
1124 1397 2.005 1.919 2800 214.1 219.0"""
R = [list(map(float, l.split())) for l in D.splitlines()]
assert len(R) == 47

# 1. Paschen's maxima, iron oxide.
m = [r[2] * r[1] for r in R]
printed = [r[4] for r in R]
print(f"product recomputed {min(m):.0f}..{max(m):.0f}, printed {min(printed):.0f}..{max(printed):.0f}")
assert round(min(m)) == 2512 and round(max(m)) == 2801
f5, l5 = sum(m[:5]) / 5, sum(m[-5:]) / 5
print(f"first five {f5:.0f}, last five {l5:.0f}, rise {100*(l5/f5-1):.1f} per cent")
assert round(f5) == 2533 and round(l5) == 2755 and round(100 * (l5 / f5 - 1), 1) == 8.7
x = np.log([r[1] for r in R]); y = np.log([r[5] for r in R])
slope = np.polyfit(x, y, 1)[0]
grow = (R[-1][5] * R[-1][1] ** -5) / (R[0][5] * R[0][1] ** -5)
print(f"slope ln J_m / ln T {slope:.3f} (printed 5.6577); J_m T^-5 grows {grow:.2f} times")
assert abs(slope - 5.655) < 0.002 and abs(grow - 2.17) < 0.006
a, b = [r[2] for r in R if r[1] == 801]
print(f"two runs at 801 degrees: {a}, {b}: {100*(b/a-1):.1f} per cent")
assert round(100 * (b / a - 1), 1) == 1.1
assert round(2600 * 5.61) == 14586          # printed "1460"
assert abs(5.560 + 5.658 - 2 * 5.609) < 1e-9 and abs(5.6577 - 0.95 - 4.708) < 0.001

# 2. Wien's last step, exact. F(l) T^-q exp(-f(l)/T) = T^5 psi(l T) forces
#    f = c2/l and F = C l^-(5+q). q = 0: front factor free of T; q = 3/2: Maxwell's factor alpha^-3.
C, c2 = 1.0, 14455.0
def law(l, T, q):
    return C * l ** -(5 + q) * T ** -q * np.exp(-c2 / (l * T))
for q in (0.0, 1.5):
    psi = lambda s: C * s ** -(5 + q) * np.exp(-c2 / s)
    for l in (1.0, 2.0, 5.0):
        for T in (800.0, 1500.0):
            assert abs(law(l, T, q) / (T ** 5 * psi(l * T)) - 1) < 1e-12
    s = np.geomspace(150, 3e6, 2000001)                        # s = l T
    tot = []
    for T in (1000.0, 2000.0):
        l = s / T
        tot.append(np.trapezoid(law(l, T, q), l))
    assert abs(tot[1] / tot[0] - 16) < 1e-5                    # fourth power for both
    assert abs(tot[0] / (math.gamma(4 + q) * 1000.0 ** 4 / c2 ** (4 + q)) - 1) < 1e-4
    l = np.linspace(0.3, 8, 770001)
    top = l[np.argmax(law(l, 1500.0, q))] * 1500
    print(f"q={q}: exponent {5+q}, lambda_m T = {top:.1f} (= c2/{5+q})")
    assert abs(top - c2 / (5 + q)) < 0.05
# Maxwell's law (22.20) carries alpha^-3, alpha^2 proportional to T
mx = lambda v, al: 4 / math.sqrt(math.pi) * v * v / al ** 3 * math.exp(-(v / al) ** 2)
v = 1.3
assert abs(mx(v, 2.0) / mx(v, 1.0) / math.exp(-v * v / 4 + v * v) - 2.0 ** -3) < 1e-12

# 3. Wien's series: int l^-n exp(-c2/(l T)) dl = Gamma(n-1) (T/c2)^(n-1) for n > 1.
for n in (2, 3, 5, 6):
    s = np.geomspace(50, 3e8, 2000001)
    T = 1000.0; l = s / T
    val = np.trapezoid(l ** -n * np.exp(-c2 / s), l)
    assert abs(val / (math.gamma(n - 1) * (T / c2) ** (n - 1)) - 1) < 2e-4
# n <= 1: the integral to L grows without bound
g = [np.trapezoid(np.exp(-c2 / (1000 * l)) / l, l) for l in (np.geomspace(1, 1e4, 100001), np.geomspace(1, 1e8, 200001))]
assert g[1] - g[0] > 9
# Paschen's family with exponent al: total goes as T^(al-1)
al = 5.560
assert abs(al - 1 - 4.56) < 1e-9

# 4. The two maxima, c2 = 14455 (Paschen, April 1899).
def maxpos(fun, lo, hi):
    z = np.linspace(lo, hi, 2000001)
    return z[np.argmax(fun(z))]
T = 1500.0
lw = maxpos(lambda l: l ** -5 * np.exp(-c2 / (l * T)), 0.5, 10)
c = 2.998e14                                                   # micrometres per second
nu = maxpos(lambda n: n ** 3 * np.exp(-c2 * n / (c * T)), 1e12, 4e14)
print(f"lambda T: per wavelength {lw*T:.0f}, per frequency {c/nu*T:.0f}; at 1500: {lw:.3f} and {c/nu:.3f} um")
assert round(lw * T) == 2891 and round(c / nu * T) == 4818 and abs(lw - 1.927) < 6e-4 and abs(c / nu - 3.212) < 6e-4
assert round(c2 / 5) == 2891 and round(c2 / 3) == 4818
assert 5 * 2891 == 14455 and abs(5 / 3 - (c / nu) / lw) < 1e-4
# share of the total at wavelengths shorter than each maximum: int_X^inf x^3 e^-x / 6, X = c2/(l T)
share = lambda X: math.exp(-X) * (X ** 3 + 3 * X ** 2 + 6 * X + 6) / 6
print(f"share below c2/5T: {share(5):.3f}, below c2/3T: {share(3):.3f}")
assert round(share(5), 3) == 0.265 and round(share(3), 3) == 0.647

# 5. Inflexions at lambda_m (1 +- sqrt(1/6)); curves of two temperatures do not cross.
h = 1e-4
f = lambda s: s ** -5 * math.exp(-5 / s)                       # s = lambda / lambda_m
d2 = lambda s: (f(s + h) - 2 * f(s) + f(s - h)) / h ** 2
for sg in (-1, 1):
    assert abs(d2(1 + sg * math.sqrt(1 / 6))) < 1e-4
l = np.linspace(0.5, 100, 10000)
assert np.all(law(l, 1501.0, 0) > law(l, 1500.0, 0))
# Wien's condition of 1894 (p. 159): lambda^5 times the density does not fall when lambda grows
p = l ** 5 * law(l, 1500.0, 0)
assert np.all(np.diff(p) > 0)
# copper oxide, 1897, and the values of the constant
assert round(2562 * 5.618) == 14393 and round(c2 / 5) == 2891
print("PASS")
