"""Section 32.2: every number of the text. No network. Ends with PASS.

Data read on page images:
  D93  Rayleigh, Proc. R. Soc. 53 (1893) 145-146
  A94  Rayleigh, Proc. R. Soc. 55 (1894) 340-344
  RR95 Rayleigh and Ramsay, Phil. Trans. A 186 (1895) 187-192, 221
Weights are grams held by one globe, without the 0.0006 g shrinkage.
"""
from itertools import combinations
from math import comb, sqrt
from statistics import mean, stdev


def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b)


# ---------------------------------------------------------------- data
# atmospheric nitrogen
CU92 = [2.31035, 2.31026, 2.31024]            # hot copper, August 1892
CUH92 = [2.31012, 2.31027]                    # hot copper, hydrogen added, September 1892
FE = [2.31017, 2.30986, 2.31010, 2.31001]     # hot iron, December 1893 (2nd, 3rd with H)
FH = [2.31024, 2.31010, 2.31028]              # ferrous hydrate, 1894
# chemical nitrogen, printed by 19 April 1894
NO = [2.30143, 2.29890, 2.29816, 2.30182]
N2O = [2.29869, 2.29940]
NIT = [2.29849, 2.29889]                      # ammonium nitrite over hot iron
# chemical nitrogen, later (printed January 1895)
UREA = [2.2978, 2.2987, 2.2982, 2.2994]       # June
COLD = [2.2983, 2.2989, 2.2990]               # July
MG = [2.82313 - 0.52395]                      # magnesium nitride, October
near(MG[0], 2.29918, 1e-9)
# electrified (left out of the statistics; tested below)
EL_ATM = [2.31163, 2.30956]
EL_N2O = [2.30074, 2.30054]

ATM = CU92 + CUH92 + FE + FH
CHEM94 = NO + N2O + NIT
CHEM95 = CHEM94 + UREA + COLD + MG
assert (len(ATM), len(CHEM94), len(CHEM95)) == (12, 8, 16)

# ---------------------------------------------------------------- printed means
near(mean(CU92), 2.31028, 5e-6); near(mean(CUH92), 2.31020, 6e-6)
print("five runs of 1892: mean %.6f (adopted 2.31026)" % mean(CU92 + CUH92))
near(mean(NO), 2.30008, 5e-6); near(mean(N2O), 2.29904, 1e-5); near(mean(NIT), 2.29869, 5e-6)
near(mean(FE), 2.31003, 1e-5)
print("ferrous hydrate %.6f (printed 2.31020)" % mean(FH))
near(mean(UREA), 2.2985, 5e-5); near(mean(COLD), 2.2987, 5e-5)
five = [2.3001, 2.2990, 2.2987, 2.2985, 2.2987]
atm3 = [2.3103, 2.3100, 2.3102]
near(mean(five), 2.2990, 1e-6); near(mean(atm3), 2.3102, 5e-5)
W_N, W_A = 2.2990, 2.3102

# ---------------------------------------------------------------- the differences
d95 = W_A - W_N
print("1895 means: %.1f mg; per cent of atmospheric %.3f, of chemical %.3f, 1/%.0f"
      % (1000 * d95, 100 * d95 / W_A, 100 * d95 / W_N, W_A / d95))
g_chem = mean([2.30008, 2.29904, 2.29869]); g_atm = mean([2.31026, 2.31003, 2.31020])
print("1894 method means: chem %.5f atm %.5f diff %.2f mg" % (g_chem, g_atm, 1000 * (g_atm - g_chem)))
print("1894 run means: chem %.5f atm %.5f diff %.2f mg"
      % (mean(CHEM94), mean(ATM), 1000 * (mean(ATM) - mean(CHEM94))))
print("all 16: chem %.5f diff %.2f mg" % (mean(CHEM95), 1000 * (mean(ATM) - mean(CHEM95))))
near(mean(ATM), 2.31017, 5e-6); near(mean(CHEM95), 2.29908, 5e-6)
near(mean(ATM) - mean(CHEM95), 0.01109, 5e-6)

# the filling of 25 June 1894 (urea and hypochlorite), left out
assert 2.3343 > max(ATM)
near(1000 * (mean(ATM) - mean(CHEM95 + [2.3343])), 9.0, 0.05)

# no overlap
print("lowest atm %.5f, highest chem %.5f, gap %.2f mg"
      % (min(ATM), max(CHEM95), 1000 * (min(ATM) - max(CHEM95))))
assert max(CHEM95) < min(ATM) and max(CHEM94) == 2.30182

# ---------------------------------------------------------------- ammonia method
f_am = (2 / 3) / (2 / 3 + 79 / 21)      # as (32.9)
near(f_am, 0.1505, 5e-5)
print("f_am %.4f; f_am x 1/200 = 1/%.0f; f_am x d95 = 1/%.0f" % (f_am, 200 / f_am, W_A / (f_am * d95)))
near(200 / f_am, 1329, 0.5); near(1 / f_am, 6.6, 0.05)

# ---------------------------------------------------------------- oxygen left in the heavy gas
W_O = 2.62760 - 0.00056        # oxygen 1893 on the basis without shrinkage
W_O_c, W_Nc = 2.62760, 2.31082  # with shrinkage, as printed in 1893
W_Nfree = W_Nc / 1.005          # chemical nitrogen, lighter by 1/200 than that of 1893
near(W_Nfree, 2.29932, 5e-6)
excess = W_O_c / W_Nfree - 1
near(excess, 0.1428, 5e-5)
y = (1 / 200) / excess
near(1 / y, 28.6, 0.05)
near(y / (1 - y) * 0.79 / 0.21, 1 / 7.3, 1e-3); near(y / 0.21, 1 / 6.0, 1e-3)
y95 = (W_A / W_N - 1) / (2.6270 / W_N - 1)   # means of 1895
near(1 / y95, 29.3, 0.05)
print("oxygen: O/N - 1 = %.4f; y = %.4f = 1/%.1f" % (excess, y, 1 / y))
for yy in (y, 1 / 30):
    print("   y=1/%.1f: share of the air's oxygen left %.3f = 1/%.1f ; y/0.21 = 1/%.1f"
          % (1 / yy, yy / (1 - yy) * 0.79 / 0.21, 1 / (yy / (1 - yy) * 0.79 / 0.21), 0.21 / yy))
near(y, 0.0350, 1e-4)
# 1892 letter: about 1 per cent of oxygen for 1/1000
print("letter of 1892: oxygen for 1/1000 = %.2f per cent" % (100 * 0.001 / excess))

# ---------------------------------------------------------------- hydrogen
F, Vm = 96485.0, 22414.0       # C/mol, cm3/mol at 0 C and 1 atm (present values)
Q = (1 / 15) * 2.5 * 3600
vH = Q / (2 * F) * Vm
Vg = 1836.52                   # cm3, water content of the globe
M_H2, M_N2 = 2.016, 28.01
drop = vH / Vg * (1 - M_H2 / M_N2)
print("H2 %.0f cm3 = %.2f per cent of the globe; weight loss if retained %.2f per cent"
      % (vH, 100 * vH / Vg, 100 * drop))
near(vH, 69.7, 0.2); near(drop, 0.0352, 3e-4); near(70 / Vg, 0.038, 5e-4)
# hydrogen needed in the chemical gas to make it light by d95
yH = d95 / (W_A * (1 - M_H2 / M_N2))
print("hydrogen share needed for 11.2 mg: %.2f per cent" % (100 * yH))
# 1892: one or two thousandths
for h in (0.001, 0.002):
    print("   %.1f per thousand H2 would be %.1f mg" % (1000 * h, 1000 * h * W_A * (1 - M_H2 / M_N2)))

# ---------------------------------------------------------------- dissociation
xi = W_A / W_N - 1
print("share of molecules split %.3f per cent; atoms among particles %.2f per cent"
      % (100 * xi, 100 * 2 * xi / (1 + xi)))
near(xi, 0.00487, 1e-5)

# storage and discharge
el_atm, el_n2o = mean(EL_ATM), mean(EL_N2O)
near(el_atm, 2.31059, 1e-5); near(el_n2o, 2.30064, 1e-6)
print("electrified minus plain: atm(iron) %+.2f mg, N2O %+.2f mg; electrified gap %.2f mg"
      % (1000 * (el_atm - mean(FE)), 1000 * (el_n2o - mean(N2O)), 1000 * (el_atm - el_n2o)))


# ---------------------------------------------------------------- statistics (this book)
def welch(a, b):
    va, vb = stdev(a) ** 2 / len(a), stdev(b) ** 2 / len(b)
    diff = mean(a) - mean(b)
    return diff, sqrt(va + vb), diff / sqrt(va + vb)


for name, x in [("atm 12", ATM), ("chem 8", CHEM94), ("chem 16", CHEM95)]:
    print("%s: mean %.5f sd %.2f mg se %.2f mg" % (name, mean(x), 1000 * stdev(x),
                                                  1000 * stdev(x) / sqrt(len(x))))
for name, c in [("1894", CHEM94), ("1895", CHEM95)]:
    diff, se, r = welch(ATM, c)
    print("%s: diff %.2f mg se %.2f mg ratio %.0f" % (name, 1000 * diff, 1000 * se, r))
near(welch(ATM, CHEM95)[1], 0.00028, 5e-6)
near(stdev(ATM), 0.00014, 5e-6); near(stdev(CHEM95), 0.00109, 5e-6)
# with the electrified runs
diff, se, r = welch(ATM + EL_ATM, CHEM95 + EL_N2O)
print("with the 4 electrified runs: diff %.2f se %.2f mg ratio %.0f" % (1000 * diff, 1000 * se, r))

# means of the chemical sources and the two pairs of nitric oxide
for n, x in [("NO", NO), ("N2O", N2O), ("nitrite hot", NIT), ("urea", UREA), ("cold", COLD), ("Mg", MG)]:
    print("   %-12s n=%d mean %.5f range %.2f mg" % (n, len(x), mean(x), 1000 * (max(x) - min(x))))
hi, lo = mean([2.30143, 2.30182]), mean([2.29890, 2.29816])
print("NO pairs: %.5f and %.5f, apart %.2f mg" % (hi, lo, 1000 * (hi - lo)))
rest = N2O + NIT + UREA + COLD + MG
print("the other 12 chemical runs: mean %.5f sd %.2f mg range %.5f to %.5f"
      % (mean(rest), 1000 * stdev(rest), min(rest), max(rest)))

# method means as the units (1894: three and three)
mc = [mean(NO), mean(N2O), mean(NIT)]
ma = [2.31026, mean(FE), mean(FH)]
diff, se, r = welch(ma, mc)
print("method means 3+3: diff %.2f mg se %.2f mg ratio %.0f; sd chem %.2f atm %.2f mg"
      % (1000 * diff, 1000 * se, r, 1000 * stdev(mc), 1000 * stdev(ma)))

# permutation bound: all of one set below all of the other
for n, m in [(8, 12), (16, 12), (3, 3), (5, 3)]:
    print("1/C(%d,%d) = 1/%d" % (n + m, n, comb(n + m, n)))
# small-case check of the counting premise: exactly one subset of given size is the lowest
vals = list(range(6))
assert sum(1 for s in combinations(vals, 3) if max(s) < min(set(vals) - set(s))) == 1

# unbiasedness of s^2: exact enumeration on a two-point distribution
from itertools import product
for n in (2, 3, 5):
    es2 = mean(sum((v - mean(s)) ** 2 for v in s) / (n - 1) for s in product([0, 1], repeat=n))
    near(es2, 0.25, 1e-12)

# ---------------------------------------------------------------- conversion to g/l (RR95 p. 189)
for w, rho in [(2.2990, 1.2511), (2.3102, 1.2572)]:
    near((w + 0.0006) * 1.2572 / 2.3108, rho, 5e-5)
near(16 * 2.2996 / 2.6276, 14.003, 5e-4)
# hypochlorite run
print("hypochlorite run: %+.1f mg over chemical, %+.1f mg over atmospheric"
      % (1000 * (2.3343 - W_N), 1000 * (2.3343 - W_A)))
print("PASS")
