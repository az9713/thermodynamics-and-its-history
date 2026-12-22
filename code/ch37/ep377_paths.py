"""Checks for section 37.7: displacements and rotations (Perrin 1909). Writes no file."""
from math import pi, sqrt, exp, erf, degrees
import random

R = 83.2e6            # erg/K, value printed by Chaudesaigues
def N_disp(tau, xi2, a, eta, T):
    return R * T * tau / (3 * pi * a * eta * xi2)

# Tables of memoir p. 77: tau (s), mean segment (um), xi^2 (1e-8 cm^2), printed N (1e22)
S1 = [(30, 8.9, 50.2, 66), (60, 13.4, 113.5, 59), (90, 14.2, 128, 78), (120, 15.2, 144, 89)]
S2 = [(30, 8.4, 45, 68), (60, 11.6, 86.5, 70.5), (90, 14.8, 140, 71), (120, 17.5, 195, 62)]
a = 0.212e-4
for name, S, eta in (("series1", S1, 0.011), ("series2", S2, 0.012)):
    for tau, rbar, xi2, printed in S:
        n = N_disp(tau, xi2 * 1e-8, a, eta, 290) / 1e22
        short = 2 / pi * rbar ** 2
        print(name, tau, "N=%.1f (print %s)  (2/pi)r^2=%.1f (print %s)" % (n, printed, short, xi2))
    print(name, "mean of printed N %.2f" % (sum(r[3] for r in S) / 4))
print("147 at 120 s gives", round(N_disp(120, 147e-8, a, 0.011, 290) / 1e22, 1),
      "; 71 row with eta .011:", round(N_disp(90, 140e-8, a, 0.011, 290) / 1e22, 1))
four = (80 + 73 + 68 + 56) / 4
assert four == 69.25 and (73 + 68) / 2 == 70.5
print("four series", four, "; two tables", (73 + 68) / 2, "; prelim", (94 + 66) / 2)
w = [4, 2, 1, 1]
for S in (S1, S2):
    print("weighted 4:2:1:1", round(sum(k * r[3] for k, r in zip(w, S)) / 8, 2))

# Sampling spread of one N from n independent plane segments: 1/sqrt(n)
for n in (50, 100, 200, 3000):
    print("n", n, "rel sd plane %.1f%%" % (100 / sqrt(n)))
print("89 against 70.5: %.1f%%" % (100 * (89 / 70.5 - 1)))

# Series 3 (sugar), mean segment at 30 s
for rbar, fac in ((4.7, 4.6), (6.7, 4.6), (4.7, 4.8)):
    for eta0, T in ((0.0100, 293), (0.011, 290)):
        print("series3 r=%s eta=%.4f T=%d N=%.1f" % (rbar, fac * eta0, T,
              N_disp(30, 2 / pi * (rbar * 1e-4) ** 2, a, fac * eta0, T) / 1e22))
print("water/sugar ratios", round(8.65 / 4.7, 2), round(8.65 / 6.7, 2), "sqrt4.6", round(sqrt(4.6), 2), "sqrt5", round(sqrt(5), 2))
print("sqrt-time", [round(6.7 * sqrt(k), 2) for k in (1, 2, 3, 4)])
print("radius ratio", round(.45 / .213, 2))

# Mastic with Dabrowski, p. 80
m1, m2 = [57, 64, 67, 70], [69, 65, 64, 88]
nine = (sum(m1) + sum(m2) + 77) / 9
three = (sum(m1) / 4 + sum(m2) / 4 + 77) / 3
cnt = [200, 100, 50, 25]
wt = (sum(c * v for c, v in zip(cnt, m1)) + sum(c * v for c, v in zip(cnt, m2)) + 200 * 77) / 950
print("mastic: series", sum(m1) / 4, sum(m2) / 4, "nine equal %.1f three equal %.1f by readings %.1f" % (nine, three, wt))
print("joint note (70.25+71.5)/2 =", (70.25 + 71.5) / 2)

# Gaussian test, p. 82: bins of 1.7 um
F1 = [38, 44, 33, 33, 35, 11, 14, 6, 5, 2]; C1 = [48, 43, 40, 30, 23, 16, 11, 6, 4, 2]
F2 = [48, 38, 36, 29, 16, 15, 8, 7, 4, 4]; C2 = [44, 40, 35, 28, 21, 15, 10, 5, 4, 2]
def bins(sig, n):
    return [n * (erf((i + 1) * 1.7 / (sig * sqrt(2))) - erf(i * 1.7 / (sig * sqrt(2)))) for i in range(10)]
for F, C, xi2 in ((F1, C1, 50.2), (F2, C2, 45.0)):
    n = sum(F)
    best = min((sum((b - c) ** 2 for b, c in zip(bins(s / 100, n), C)), s / 100) for s in range(400, 900))[1]
    print("found", sum(F), "calc", sum(C), "best sigma %.2f" % best, "table sigma %.2f" % sqrt(xi2))
    print("  from table sigma:", [round(x) for x in bins(sqrt(xi2), n)])

# Target, p. 84
obs = [24, 76, 90, 67, 45, 34, 20, 4, 5]; calc = [27, 71, 84, 76, 54, 30, 14, 5, 4]
rho = 7.16
P = [365 * (exp(-(2 * i / rho) ** 2) - exp(-(2 * (i + 1) / rho) ** 2)) for i in range(8)]
P.append(365 * exp(-(16 / rho) ** 2))
assert sum(obs) == 365
print("target sum calc print", sum(calc), "recomputed", [round(x, 1) for x in P])
chi = sum((o - e) ** 2 / e for o, e in zip(obs[:7] + [obs[7] + obs[8]], P[:7] + [P[7] + P[8]]))
print("chi-square (8 classes) %.1f" % chi)
print("rho from mean 6.4: exact %.3f, 9/8 %.3f" % (6.4 * 2 / sqrt(pi), 6.4 * 9 / 8))

# Large spheres at 25 C
T, eta, N = 298, 1.28 * 0.0089, 70.5e22
def mean_r(a, eta):                      # um, 60 s
    return sqrt(pi / 2) * sqrt(R * T * 60 / (N * 3 * pi * a * eta)) * 1e4
def rot(a, eta):                         # degrees, 60 s
    return degrees(sqrt(R * T * 60 / (N * 4 * pi * eta * a ** 3)))
rt, rr = mean_r(5.75e-4, eta), rot(6.5e-4, eta)
print("translation %.2f um (print 2.50), rotation %.1f deg (print 14)" % (rt, rr))
print("eta needed: %.4f %.4f" % (eta * (rt / 2.50) ** 2, eta * (rr / 14) ** 2))
print("N from 2.35 um: %.1f; from 14.5 deg: %.1f; 70.5*(14/14.5)^2 = %.1f" %
      (70.5 * (rt / 2.35) ** 2, 70.5 * (rr / 14.5) ** 2, 70.5 * (14 / 14.5) ** 2))
def rot1(eta):
    return degrees(sqrt(R * 290 * 1 / (N * 4 * pi * eta * (0.5e-4) ** 3)))
print("1 um grain, 1 s: %.0f deg (eta .010) %.0f deg (eta .011)" % (rot1(.010), rot1(.011)))

# Svedberg, V. Henri
print("25^3", 25 ** 3, "50^3", 50 ** 3, "(12000)^(1/3) %.1f" % 12000 ** (1 / 3), "; 3^2 =", 9, "; 9^2 =", 81)

# Path length: chords of 30 s against 30 pieces each (seeded)
random.seed(377)
long_, short_, worse = 0.0, 0.0, 0
for _ in range(20000):
    x = y = L = 0.0
    for _ in range(30):
        dx, dy = random.gauss(0, 1), random.gauss(0, 1)
        x += dx; y += dy; L += sqrt(dx * dx + dy * dy)
    c = sqrt(x * x + y * y)
    worse += L < c - 1e-9
    long_ += L; short_ += c
print("length ratio %.2f, sqrt30 %.2f, shorter cases %d" % (long_ / short_, sqrt(30), worse))
assert abs(long_ / short_ - sqrt(30)) < 0.05 and worse == 0
tm = 2 * 1.063 * (0.52e-4) ** 2 / (9 * 0.0100)
print("m/Gamma mastic %.1e s; sqrt(30 s / that) %.1e" % (tm, sqrt(30 / tm)))
s1 = sqrt(2 * 50.2 / 50.2)
print("exercise: s=1 um, 30 s, xi^2=50: N factor %.3f" % (50 / 52))
print("PASS")
