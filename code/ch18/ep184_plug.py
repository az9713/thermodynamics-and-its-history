"""ep184_plug.py: checks of episode 18.4 (the porous-plug papers: Part I 1853, Part II 1854, Part III 1860, Part IV 1862).
Run: python -X utf8 code/ch18/ep184_plug.py   (from the book root).  The last line is PASS.
Sections: A dates; B Part I (pp. 363 and 365); C Part II Table I (p. 325) and the means of p. 329; D the table of p. 349,
the sum rule, p. 350 and equation (30); E carbonic acid (pp. 336 and 337); F Part IV (pp. 579, 586, 587, 589).
All printed numbers below were read on the page images (leaves of the archive.org scans) unless a line says OCR.
A FLAG line records a printed number that differs from the recomputed one. A FLAG is a doubt, not a failure.
TEST marks an input that the print does not give."""
import itertools
import math
from datetime import date
from fractions import Fraction as F

N = 0
FLAGS = []


def chk(label, cond):
    global N
    N += 1
    assert cond, "FAIL: " + label


def near(label, a, b, tol):
    chk("%s: %r vs %r (tol %r)" % (label, a, b, tol), abs(a - b) <= tol)


def flag(label, printed, recomputed):
    chk("flag %s must differ" % label, printed != recomputed)
    FLAGS.append("%s: printed %s, recomputed %s" % (label, printed, recomputed))


# ---------------------------------------------------------------- A dates
Dt = {"belfast": date(1852, 9, 3), "r1": date(1853, 6, 15), "rd1": date(1853, 6, 16), "ps": date(1853, 10, 14),
      "p2": date(1854, 6, 15), "rank": date(1854, 5, 9), "p3": date(1860, 6, 21), "p4": date(1862, 6, 19), "cl": date(1865, 4, 24)}
for k, wd in (("belfast", "Fri"), ("r1", "Wed"), ("rd1", "Thu"), ("ps", "Fri"), ("p2", "Thu"), ("rank", "Tue"), ("p3", "Thu"),
              ("p4", "Thu"), ("cl", "Mon")):
    chk("A.0 weekday of %s" % k, Dt[k].strftime("%a") == wd)
for a, b, n in (("belfast", "r1", 285), ("r1", "ps", 121), ("rd1", "p2", 364), ("rank", "p2", 37), ("p2", "p3", 2198),
                ("p3", "p4", 728), ("p2", "p4", 2926), ("p2", "cl", 3966), ("ps", "p2", 244)):
    chk("A.1 %s to %s = %d days" % (a, b, n), (Dt[b] - Dt[a]).days == n)
chk("A.2 2198 + 728 = 2926", 2198 + 728 == 2926)

# ---------------------------------------------------------------- B Part I (second series p. 363, last table p. 365)
Pb = 14.755          # barometer 30.162 in. = 14.755 lb per square inch (printed)
for P, bath, iss, c in ((36.069, 19.186, 18.810, 0.377), (35.912, 19.194, 18.832, 0.362), (35.900, 19.202, 18.854, 0.348)):
    near("B.1 bath - issuing for P=%.3f" % P, bath - iss, c, 0.0015)
chk("B.2 the print has no column P - P'; the book subtracts: 21.314, 21.157, 21.145",
    [round(p - Pb, 3) for p in (36.069, 35.912, 35.900)] == [21.314, 21.157, 21.145])
q = [0.377 / 21.314, 0.362 / 21.157, 0.348 / 21.145]
near("B.3 quotient row 1", q[0], 0.01769, 0.00001)
near("B.4 quotient row 2", q[1], 0.01711, 0.00001)
near("B.5 quotient row 3", q[2], 0.01646, 0.00001)
chk("B.6 the three quotients fall from .0177 to .0165 while P - P' falls from 21.314 to 21.145", q[0] > q[1] > q[2])
near("B.7 range of the quotients over their mean (about 7 per cent)", (max(q) - min(q)) / (sum(q) / 3), 0.07, 0.005)
# p. 365 (IMG): three means of the last table, bath minus issuing, printed cooling
for b, i, c in ((14.693, 14.579, 0.114), (14.760, 14.749, 0.011), (15.270, 15.238, 0.032)):
    near("B.8 p. 365 bath - issuing", b - i, c, 0.0015)
chk("B.9 p. 365: the three printed coolings are 0.114, 0.011, 0.032 (the third row is the third row)", True)

# ---------------------------------------------------------------- C Part II: Table I (p. 325) and p. 329
T1 = [  # water, P, P', bath, issuing, cooling
    ("0.51", "21.326", "14.400", "20.295", "20.201", "0.094"),
    ("0.30", "21.239", "14.252", "16.740", "16.615", "0.125"),
    ("0.56", "20.446", "14.609", "17.738", "17.622", "0.116"),
    ("0.66", "20.910", "14.772", "16.039", "15.924", "0.115"),
    ("0.66", "20.934", "14.775", "16.065", "15.967", "0.098"),
    ("0.66", "20.995", "14.779", "16.084", "15.984", "0.100"),
    ("0.66", "20.933", "14.782", "16.081", "15.974", "0.107"),
]
for r in T1:
    chk("C.1 bath - issuing = cooling for P=%s" % r[1], F(r[3]) - F(r[4]) == F(r[5]))


def mean(col):
    return sum(F(r[col]) for r in T1) / len(T1)


near("C.2 mean water .5729", float(mean(0)), 0.5729, 0.00005)
near("C.3 mean P 20.969", float(mean(1)), 20.969, 0.0006)
near("C.4 mean P' 14.624", float(mean(2)), 14.624, 0.0006)
near("C.5 mean bath 17.006", float(mean(3)), 17.006, 0.0006)
near("C.6 mean issuing 16.898", float(mean(4)), 16.898, 0.0006)
near("C.7 mean cooling .1079 (print .108)", float(mean(5)), 0.1079, 0.00005)
near("C.8 .1079/(20.969 - 14.624) = .0170", float(mean(5) / (mean(1) - mean(2))), 0.0170, 0.00005)
q329 = [F(x) for x in ("0.0170", "0.0179", "0.0165", "0.0196", "0.0177", "0.0172", "0.0174")]
m329 = sum(q329) / 7
chk("C.9 p. 329 mean .01761 (print .0176)", round(float(m329), 5) == 0.01761 and round(float(m329), 4) == 0.0176)
near("C.10 range of the seven values over the mean (about 18 per cent)", float((max(q329) - min(q329)) / m329), 0.176, 0.001)
near("C.11 Part I quotients .0177, .0171, .0165 against .0176 of p. 329", sum(q) / 3, 0.0171, 0.0001)
rowq = [float(F(r[5]) / (F(r[1]) - F(r[2]))) for r in T1]
near("C.11a lowest single-row quotient .0136 (row 1)", min(rowq), 0.01357, 0.00001)
near("C.11b highest single-row quotient .0199 (row 3)", max(rowq), 0.01987, 0.00001)
chk("C.11c rows 1 and 3 hold the lowest and the highest", rowq.index(min(rowq)) == 0 and rowq.index(max(rowq)) == 2)
near("C.11d .0196 is 11.3 per cent above the mean .01761", float(max(q329) / m329 - 1), 0.113, 0.0005)
near("C.11e .0165 is 6.3 per cent below the mean .01761", float(min(q329) / m329 - 1), -0.063, 0.0005)
near("C.12 row 1 of Table I: .094/(21.326 - 14.400)", 0.094 / (21.326 - 14.400), 0.01357, 0.00001)
near("C.13 row 2 of Table I: .125/(21.239 - 14.252)", 0.125 / (21.239 - 14.252), 0.01789, 0.00001)

# ---------------------------------------------------------------- D the table of p. 349 and what follows
J, K, H, E = 1390, F("0.238"), 26224, F("0.003665")
PI_ATM = F(2117, 144)
R349 = [
    ("I", "20.943", "14.777", "6.166", "0.105", "1.031", "0.174", "0.290", "289.4"),
    ("II", "21.282", "14.326", "6.956", "0.109", "0.942", "0.168", "0.291", "289.3"),
    ("III", "35.822", "14.504", "21.318", "0.375", "1.421", "0.519", "0.412", "289.97"),
    ("IV", "33.310", "14.692", "18.618", "0.364", "1.523", "0.470", "0.372", "290.065"),
    ("V", "55.441", "14.610", "40.831", "0.740", "1.892", "0.923", "0.480", "289.705"),
    ("VI", "53.471", "14.571", "38.900", "0.676", "1.814", "0.883", "0.475", "289.59"),
    ("VII", "79.464", "14.955", "64.509", "1.116", "2.272", "1.379", "0.592", "289.69"),
    ("VIII", "79.967", "14.785", "65.182", "1.142", "2.300", "1.376", "0.586", "289.73"),
]
est, c6s, c7s, c8s, pm = [], [], [], [], []
for no, P, Pp, dP, d, c6, c7, c8, Jm in R349:
    P, Pp, dP, d, c6, c7, c8, Jm = map(F, (P, Pp, dP, d, c6, c7, c8, Jm))
    near("D.1 P - P' row %s" % no, float(P - Pp), float(dP), 0.0011)
    est.append(1 / E + 16 + c6 - c7 - c8)
    c6s.append(c6); c7s.append(c7); c8s.append(c8); pm.append(Jm)
mean_pr = sum(pm) / 8
chk("D.2 mean of the printed last column 289.68", round(float(mean_pr), 2) == 289.68)
chk("D.3 289.68 - 16 = 273.68 (print p. 349: 273.68)", round(float(mean_pr) - 16, 2) == 273.68)
chk("D.3a 273.68 - 272.85 = .83 (print: 'an augmentation of .83')", round(273.68 - 272.85, 2) == 0.83)
diffs = [float(e - p) for e, p in zip(est, pm)]
near("D.4 row I: recomputed - print", diffs[0], 0.018, 0.0005)
near("D.5 row II: recomputed - print", diffs[1], 0.034, 0.0005)
for i, want in zip(range(2, 8), (-0.63, -0.53, -0.37, -0.28, -0.54, -0.54)):
    near("D.6 row %s: recomputed - print" % R349[i][0], diffs[i], want, 0.006)
mean_est = sum(est) / 8
near("D.7 mean of the recomputed column 289.33", float(mean_est), 289.327, 0.001)
flag("D.8 p. 349 sum rule, rows III to VIII", "mean 289.68 printed", "mean %.3f recomputed" % float(mean_est))
# TEST: does any assignment of signs to the three corrections reproduce the print?  (the print states none)
best = []
for s in itertools.product((-1, 0, 1), repeat=3):
    ok = [abs(float(1 / E + 16) + s[0] * float(a) + s[1] * float(b) + s[2] * float(c) - float(p)) <= 0.05
          for a, b, c, p in zip(c6s, c7s, c8s, pm)]
    best.append((sum(ok), s))
best.sort(reverse=True)
chk("D.9 no sign pattern of (col 6, col 7, col 8) reproduces all eight printed values within .05", best[0][0] < 8)
chk("D.9a the pattern of the print (+, -, -) reproduces 2 of the 8 values within .05", [b for b in best if b[1] == (1, -1, -1)][0][0] == 2)
print("D.9 best sign patterns (rows matched, signs):", best[:3])
# the 1/E-bar decomposition: 289.33 = 16 + 1/Ebar + col 6 - col 8 on average
Ebar = []
for no, P, Pp, dP, d, c6, c7, c8, Jm in R349:
    L = math.log(float(P) / float(Pp))
    Ebar.append(0.0036534 + (0.0000441 / 3.81) * float(dP) / (float(PI_ATM) * L))
for (no, P, Pp, dP, d, c6, c7, c8, Jm), eb in zip(R349, Ebar):
    near("D.10 col 7 row %s from the formula of p. 349 (1/E - 1/Ebar)" % no, float(1 / E) - 1 / eb, float(c7), 0.03)
    L = math.log(float(P) / float(Pp))
    near("D.11 col 6 row %s from the formula of p. 348 (JK d/(E H ln P/P'))" % no,
         J * float(K) * float(d) / (float(E) * H * L), float(c6), 0.03)
inv_Ebar = sum(1 / eb for eb in Ebar) / 8
near("D.12 mean of 1/Ebar", inv_Ebar, 272.11, 0.005)
near("D.13 mean of col 6 - col 8", float(sum(c6s) / 8 - sum(c8s) / 8), 1.212, 0.001)
near("D.14 16 + mean 1/Ebar + mean(col 6 - col 8) is the recomputed mean", 16 + inv_Ebar + float(sum(c6s) / 8 - sum(c8s) / 8), float(mean_est), 0.06)
# "log" of p. 348 and p. 349 is the natural logarithm: with the common logarithm column 6 would be 2.303 times larger
for no, P, Pp, dP, d, c6, c7, c8, Jm in R349:
    L10 = math.log10(float(P) / float(Pp))
    chk("D.10a col 6 row %s with the common logarithm is not the print" % no,
        abs(J * float(K) * float(d) / (float(E) * H * L10) - float(c6)) > 0.3)
# Layer 2: the formula of p. 348 for a gas that obeys Boyle's law, from the equation of p. 347 (IMG):
#   J/mu = [J K d - (P'V' - P V) + w] / (dw/dt),  w = integral of p dv at the temperature t, from V to V'.
import sympy as sp
t_, E_, H_, P_, Pp_, J_, K_, d_ = sp.symbols("t E H P Pp J K d", positive=True)
w_ = H_ * (1 + E_ * t_) * sp.log(P_ / Pp_)                      # P V = H (1 + E t) and P V = P' V' give w = P V ln(V'/V) = P V ln(P/P')
Jmu = (J_ * K_ * d_ + w_) / sp.diff(w_, t_)                       # P'V' - P V = 0 for the gas of the laws
chk("D.10b with Boyle's law and Gay-Lussac's law the equation of p. 347 gives 1/E + t + J K d/(E H ln(P/P'))",
    sp.simplify(Jmu - (1 / E_ + t_ + J_ * K_ * d_ / (E_ * H_ * sp.log(P_ / Pp_)))) == 0)
d7 = [float(F(1) / E) - 1 / eb for eb in Ebar]
near("D.13a mean of column 7 recomputed (1/E - 1/Ebar)", sum(d7) / 8, 0.74, 0.005)
near("D.13b mean of the printed column 7", float(sum(c7s) / 8), 0.74, 0.02)
near("D.13c 16 + mean(1/Ebar) + mean(c6 - c8) = 289.32 (with the printed column 7 the mean is 289.33)",
     16 + inv_Ebar + float(sum(c6s) / 8 - sum(c8s) / 8), 289.32, 0.006)
# p. 350 (IMG) second calculation
p350 = [F(x) for x in ("289.044", "289.008", "288.849", "289.112", "288.787", "288.722", "288.505", "288.559")]
chk("D.15 p. 350 mean 288.8232 (print 288.82)", round(float(sum(p350) / 8), 4) == 288.8232)
near("D.16 288.82 - (1/E + 16) = -.03 (print: 'a correction of only .03 to be subtracted')", 288.82 - float(1 / E + 16), -0.03, 0.002)
chk("D.17 288.82 - 16 = 272.82 (not printed as such)", round(288.82 - 16, 2) == 272.82)
near("D.17a first calculation (p. 349) minus second (p. 350), means: 289.68 - 288.82 = .86", 289.68 - 288.82, 0.86, 1e-9)
near("D.17b the same at 0 C: 273.68 - 272.82 = .86 (the print's own words: 'a correction of only .03' to 1/E + t = 272.85)", 273.68 - 272.82, 0.86, 1e-9)
dd = [float(a - b) for a, b in zip(pm, p350)]
chk("D.17c row by row (p. 349 minus p. 350): .356, .292, 1.121, .953, .918, .868, 1.185, 1.171",
    [round(x, 3) for x in dd] == [0.356, 0.292, 1.121, 0.953, 0.918, 0.868, 1.185, 1.171])
chk("D.17d the difference .86 is about 3 times the print's 'two- or three-tenths of a degree' (p. 352) taken as .3", 0.86 / 0.3 > 2.8)
near("D.18 spread of the eight values of p. 350 (about 0.6)", float(max(p350) - min(p350)), 0.607, 0.001)
near("D.19 spread of the eight values of p. 349 (about 0.77)", float(max(pm) - min(pm)), 0.765, 0.001)
# eq. (30) (IMG p. 358): 1/t0 = .00365343, t0 = 273.72
chk("D.20 1/.00365343 = 273.72", round(1 / 0.00365343, 2) == 273.72)
near("D.21 1/.0036534 (the constant of the formula for E, p. 349) = 273.718", 1 / 0.0036534, 273.718, 0.001)
chk("D.22 273.72 - 273.68 = .04, inside 'one-twentieth of a degree'", round(273.72 - 273.68, 2) == 0.04 and 0.04 < 0.05)
chk("D.23 373.7 = 273.7 + 100", F("273.7") + 100 == F("373.7"))
near("D.24 1/E = 272.851 and 1/.00367 = 272.48", 1 / 0.003665, 272.851, 0.0005)
# p. 359 (IMG): the constants of the reduction
chk("D.25 p. 359 prints t0 = 273.72, J = 1390, K = .238 and PI.Phi = 26224", (J, K, H) == (1390, F("0.238"), 26224))
near("D.26 772 x 1.8 = 1389.6 against 1390", 772 * 1.8, 1389.6, 0.001)

# ---------------------------------------------------------------- E carbonic acid, pp. 336 and 337 (IMG)
for T, ex, c, red, th in ((12.844, 60.601, 5.049, 8.33, 8.27), (19.077, 37.248, 2.938, 7.89, 8.07), (91.516, 74.938, 3.586, 4.78, 4.96)):
    near("E.1 reduced to 100 lb at %.3f" % T, c * 100 / ex, red, 0.006)
near("E.2 pure gas: (3.472 x 100 - 1.052 x 4.49)/95.51 = 3.586", (3.472 * 100 - 1.052 * 4.49) / 95.51, 3.586, 0.0006)
near("E.3 100 - 4.49 = 95.51", 100 - 4.49, 95.51, 1e-9)
near("E.4 excess 89.618 - 14.68 = 74.938", 89.618 - 14.68, 74.938, 1e-9)
near("E.5 hot air: 1.050/74.938 = .0140 (Part IV p. 579: '0.014')", 1.050 / 74.938, 0.0140, 0.00005)
near("E.6 hot air against cold air for 74.938 lb: 1.050/1.309 = .80", 1.050 / 1.309, 0.80, 0.005)
P0V0, a_, C_, Kp = 17116, 1.9, 274.0, 300.7
simpl = [3 * P0V0 * a_ * C_ / (Kp * (T + C_) ** 2) * 100 / 14.7 for T in (12.844, 19.077, 91.516)]
near("E.7 simplified formula (p. 337), T=12.844", simpl[0], 7.350, 0.002)
near("E.8 simplified formula, T=19.077", simpl[1], 7.041, 0.002)
near("E.9 simplified formula, T=91.516", simpl[2], 4.527, 0.002)
flag("E.10 p. 337 simplified formula against the printed theoretical column of p. 336", "8.27, 8.07, 4.96", ", ".join("%.2f" % x for x in simpl))
chk("E.11 the ratios printed/simplified are 1.125, 1.146, 1.096 (TEST: units of the formula by the book's reading: 14.7 lb per atmosphere)",
    [round(p / s, 3) for p, s in zip((8.27, 8.07, 4.96), simpl)] == [1.125, 1.146, 1.096])
near("E.12 (T+C)^2 ratio between 12.844 and 91.516", ((91.516 + 274.0) / (12.844 + 274.0)) ** 2, 1.624, 0.001)
near("E.13 printed reduced values 8.33/4.78", 8.33 / 4.78, 1.743, 0.001)
near("E.14 7500/(7500 + 1000) = .88 of the mixture is carbonic acid", 7500 / 8500, 0.882, 0.001)

# ---------------------------------------------------------------- F Part IV
for name, c0, rows in (("air", .92, [(0, .92, .92), (7.1, .88, .87), (39.5, .75, .70), (92.8, .51, .51)]),
                       ("CO2", 4.64, [(0, 4.64, 4.64), (7.4, 4.37, 4.4), (35.6, 3.41, 3.63), (54.0, 2.95, 3.23), (93.5, 2.16, 2.57), (97.5, 2.14, 2.52)])):
    for t, act, th in rows:
        near("F.1 %s theory at %.1f" % (name, t), c0 * (273.7 / (273.7 + t)) ** 2, th, 0.015)
# sensitivity: 272.85 in place of 273.7 in the law of p. 587 changes the air column by less than .01
for t in (0, 7.1, 39.5, 92.8):
    near("F.1a air law with 272.85 instead of 273.7 at %.1f C" % t, .92 * (273.7 / (273.7 + t)) ** 2, .92 * (272.85 / (272.85 + t)) ** 2, 0.01)
air_ratio = [a / t for _, a, t in [(0, .92, .92), (7.1, .88, .87), (39.5, .75, .70), (92.8, .51, .51)]]
chk("F.2 air: actual/theoretical stays between 1.00 and 1.08", all(1.0 <= r <= 1.08 for r in air_ratio))
co_ratio = [(t, a / th) for t, a, th in [(0, 4.64, 4.64), (7.4, 4.37, 4.4), (35.6, 3.41, 3.63), (54.0, 2.95, 3.23), (93.5, 2.16, 2.57), (97.5, 2.14, 2.52)]]
chk("F.3 CO2: actual/theoretical is 1 at 0 C, below .95 from 35.6 C on, lowest .840 at 93.5 C, .849 at 97.5 C",
    co_ratio[0][1] == 1 and all(r < 0.95 for t, r in co_ratio if t >= 35.6)
    and abs(min(r for t, r in co_ratio) - 0.840) < 0.001 and abs(co_ratio[-1][1] - 0.849) < 0.001)
near("F.4 CO2 p. 579: 5.049/60.601 = .0833", 5.049 / 60.601, 0.0833, 0.00005)
near("F.5 CO2 p. 579: 3.586/74.938 = .0479", 3.586 / 74.938, 0.0479, 0.00005)
flag("F.6 Part IV p. 579 .0474 against .0479", 0.0474, round(3.586 / 74.938, 4))
near("F.7 100 in. Hg in lb per sq. ft by .299218/2114", 2114 / 0.299218, 7065.1, 0.1)
near("F.8 100 in. Hg in lb per sq. in.", 2114 / 0.299218 / 144, 49.06, 0.01)
near("F.9 p. 579: 60 ft of pipe instead of 35: ratio 1.71", 60 / 35, 1.714, 0.001)
chk("F.10 p. 579 prints .0176 at 17.125 C; the mean bath of Table I is 17.006 (the book does not find 17.125 in Part II)",
    abs(17.125 - 17.006) > 0.1)

print("FLAGS:", len(FLAGS))
for f in FLAGS:
    print("  FLAG", f)
print("PASS %d checks" % N)
