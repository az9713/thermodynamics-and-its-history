"""Chapter 32, nitrogen task: recompute the printed tables. No network. Prints PASS.

Data copied from page images: Rayleigh 1892 (Proc. R. Soc. 50, 461), 1893 (53, 134-149),
1894 (55, 340-344), Rayleigh and Ramsay 1895 (Phil. Trans. A 186, 187-191),
Ramsay 1898 (Proc. R. Soc. 64, 182).
"""
from math import cos, radians
from statistics import mean, stdev

def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b)

# --- 1892: oxygen : hydrogen (weights in the globe, corrected for contraction)
near(2.51777 / 0.158531, 15.882, 5e-4)
near(0.437 * 0.00122, 0.000533, 1e-6)          # contraction correction, grams
near(0.524 - 0.000047 * 1837, 0.437, 1e-3)

# --- 1893, air table (p. 142): empty weights, full weights, temperature correction
empty = [2.90941, 2.90867, 2.90923, 2.90872, 2.91036, 2.91056, 2.91039, 2.91043]
full = [(0.53327, 17.8, -.00112, .53219), (0.53271, 15.7, -.00028, .53243),
        (0.53151, 12.7, .00093, .53244), (0.53296, 12.4, .00105, .53401),
        (0.53251, 11.8, .00129, .53380), (0.53201, 11.0, .00161, .53362),
        (0.53219, 10.6, .00177, .53396)]
pairs = [(0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (6, 7), (7, 7)]
air_print = [2.37686, 2.37651, 2.37653, 2.37646, 2.37668, 2.37679, 2.37647]
air = []
for (raw, t, corr, red), (i, j), p in zip(full, pairs, air_print):
    if raw == 0.53327:
        # Sept 27 row, p. 142 (read on a zoom; same in Sci. Papers 4 by OCR):
        # 0.53327 - 0.00112 = 0.53215, printed 0.53219. One digit of the row is wrong.
        near(raw + corr, 0.53215, 1e-6)
    else:
        near(raw + corr, red, 1.1e-5)
    near(2.3766 * 0.000170 * (15 - t), corr, 1.6e-5)   # 0.000170 per degree (1905, p. 361)
    w = (empty[i] + empty[j]) / 2 - red
    near(w, p, 1.1e-5)
    air.append(w)
near(mean(air_print), 2.37661, 5e-6)
near(2.37661 + 0.00056, 2.37717, 1e-7)
near(max(air_print) - min(air_print), 0.0004, 5e-6)

# --- oxygen (p. 144)
ox = [2.6272, 2.6271, 2.6269, 2.6269, 2.6271]
near(mean(ox), 2.62704, 1e-6)
ox_w = (2*2.6272 + 2.6271 + 5*2.62691 + 5*2.62693 + 3*2.62714) / 16
print("oxygen mean weighted by number of fillings:", round(ox_w, 5), "printed 2.62704")
near(2.62704 + 0.00056, 2.62760, 1e-7)

# --- nitrogen 1892 (p. 145)
aug = [2.31035, 2.31026, 2.31024]
sep = [2.31012, 2.31027]
near(mean(aug), 2.31028, 5e-6)
near(mean(sep), 2.31020, 6e-6)
print("N2 mean of 5 runs %.6f, mean of 2 means %.6f, printed 2.31026"
      % (mean(aug + sep), (mean(aug) + mean(sep)) / 2))
near(2.31026 + 0.00056, 2.31082, 1e-7)

# --- reduction to standard conditions (p. 146-147)
g = lambda lat: 980.6056 - 2.5028 * cos(radians(2 * lat))
near(g(51 + 47/60), 981.193, 2e-3)
near(g(48 + 50/60), 980.939, 2e-3)
near(762.248 * 1.0003454, 762.511, 6e-4)
hg = lambda t: 1 + 0.0001818*t + 0.00000000017*t*t
near(hg(14.85), 1.002700, 2e-6)
F = 760/762.511 * 1.002700 * (980.939/981.193)
near(F, 0.99914, 6e-6)
for w, red, rho in [(2.37717, 2.37512, .00129327), (2.62760, 2.62534, .00142952),
                    (2.31082, 2.30883, .00125718)]:
    near(w * 0.99914, red, 1.1e-5)
    near(red / 1836.52, rho, 6e-9)
near(1834.170 - 0.182, 1833.988, 1e-9)
near(1833.988 + 2.314, 1836.30, 3e-3)
near(1836.30 / 0.99988, 1836.52, 1e-3)
near(0.00142952 / 15.882, 0.000090009, 6e-10)

# comparison tables (pp. 147-148), rows Regnault-Crafts, Jolly corr., Leduc, Rayleigh
A = [1.29349, 1.29383, 1.29330, 1.29327]
O = [1.43011, 1.42971, 1.42910, 1.42952]
N = [1.25647, 1.25819, 1.25709, 1.25718]
near(mean(A), 1.29347, 5e-6); near(mean(O), 1.42961, 5e-6)
near(mean(N[1:]), 1.25749, 5e-6)            # Regnault nitrogen omitted, as the text says
near(mean([.08988, .08985, .09001]), .08991, 5e-6)
near(mean([1.10562, 1.10502, 1.1050, 1.10535]), 1.10525, 1e-5)
near(mean([0.97245, 0.9720, 0.97209]), 0.97218, 5e-6)   # again without Regnault
print("N2/air with Regnault included would be %.5f" % mean([.97138, .97245, .9720, .97209]))

# --- 1894 (pp. 342-344), weights in grams, no contraction correction
NO = [2.30143, 2.29890, 2.29816, 2.30182]; N2O = [2.29869, 2.29940]; NIT = [2.29849, 2.29889]
IRON = [2.31017, 2.30986, 2.31010, 2.31001]; FERR = [2.31024, 2.31010, 2.31028]
near(mean(NO), 2.30008, 5e-6); near(mean(N2O), 2.29904, 1e-5); near(mean(NIT), 2.29869, 5e-6)
near(mean(IRON), 2.31003, 1e-5); near(mean(FERR), 2.31020, 1.2e-5)
print("ferrous hydrate mean %.5f, printed 2.31020" % mean(FERR))
near(mean([2.31163, 2.30956]), 2.31059, 1e-5); near(mean([2.30074, 2.30054]), 2.30064, 1e-6)
chem94 = mean([2.30008, 2.29904, 2.29869]); atm94 = mean([2.31026, 2.31003, 2.31020])
d = atm94 - chem94
print("1894 difference %.5f g = 1/%.0f" % (d, atm94 / d))
near(d, 0.011, 2e-4)

# --- 1895, section 1
UREA = [2.2978, 2.2987, 2.2982, 2.2994]; COLD = [2.2983, 2.2989, 2.2990]; MGN = 2.82313 - 0.52395
near(mean(UREA), 2.2985, 5e-5); near(mean(COLD), 2.2987, 5e-5); near(MGN, 2.29918, 1e-7)
near(mean([2.3001, 2.2990, 2.2987, 2.2985, 2.2987]), 2.2990, 1e-6)
near(mean([2.3103, 2.3100, 2.3102]), 2.3102, 5e-5)
for a, b in [(2.30008, 2.3001), (2.29904, 2.2990), (2.29869, 2.2987),
             (2.31026, 2.3103), (2.31003, 2.3100), (2.31020, 2.3102)]:
    near(a, b, 5e-5)                        # 1895 means = 1894 means rounded
near(1.2572 * 2.2996 / 2.3108, 1.2511, 5e-5)
near(2.3343 - 2.2990, 0.036, 1e-3); near(2.3343 - 2.3102, 0.025, 1.1e-3)
near(2.2996 / 2.6276, 0.87517, 5e-6); near(16 * 2.2996 / 2.6276, 14.003, 5e-4)
near(1.57490 * 107.930 - 107.930 - 48, 14.049, 6e-4)
# magnesium-nitride gas in the 162.843 cc vessel
near(0.18963/0.162843 * 760/754.4 * (273.15+18.38)/273.15, 1.2521, 6e-5)
# titrations (p. 191): 0.001701 g per cc reproduces the percents only if it is chlorine
for mass, cc, pc in [(.1106, 43.10, 66.35), (.1118, 43.6, 66.35), (.0630, 24.55, 66.30)]:
    as_cl = 100 * cc * 0.001701 / mass
    fcl = 35.46 / (14.04 + 4*1.0032 + 35.46)
    print("titration: as chlorine %.2f, as NH4Cl %.2f, printed %.2f" % (as_cl, as_cl*fcl, pc))
    near(as_cl, pc, 0.07)
print("theory Cl in NH4Cl %.3f, printed 66.27" % (100*35.46/(14.04+4*1.0032+35.46)))

# --- spread of the single runs (my estimate, not Rayleigh's)
atm = aug + sep + IRON + FERR
chem = NO + N2O + NIT + UREA + COLD + [MGN]
for name, x in [("atmospheric", atm), ("chemical", chem)]:
    print("%s: n=%d mean=%.5f sd=%.5f se=%.6f" % (name, len(x), mean(x), stdev(x), stdev(x)/len(x)**.5))
print("difference of run means: %.5f" % (mean(atm) - mean(chem)))
se = ((stdev(atm)**2/len(atm)) + (stdev(chem)**2/len(chem)))**.5
print("standard error of difference %.5f; ratio %.0f" % (se, (mean(atm)-mean(chem))/se))
""" end of spread """

# --- ammonia method: fraction of nitrogen from ammonia, 4 NH3 + 3 O2 -> 2 N2 + 6 H2O
atm_per_O2 = (100 - 20.95) / 20.95           # my value for dry air (not from a source)
f = 2 / (2 + 3 * atm_per_O2)
rel = (2.3102 - 2.2990) / 2.3102
print("fraction from ammonia %.4f = 1/%.1f; predicted deficiency 1/%.0f; ratio to pure %.1f"
      % (f, 1/f, 1/(f*rel), 1/f))
# oxygen hypothesis of 1894 p. 341
dO = 2.62760 / 2.31082 - 1
x = (1/200) / dO
print("O2 needed: 1/%.1f of the gas = 1/%.1f of the oxygen of air (0.2095)" % (1/x, 0.2095/x))
x1 = (1/1000) / dO
print("for 1/1000: %.2f per cent O2" % (100*x1))
# hydrogen of 1894 p. 344: 1/15 A for 2.5 h
ccH2 = (1/15) * 9000 / (2 * 96485) * 22414
print("H2 %.0f cc; weight loss in a 1836 cc globe %.1f per cent" % (ccH2, 100*ccH2/1836*(1-2.016/28.02)))

# --- argon fraction from the two weights (my estimate)
def frac(dens_ar, atm_w=2.3108, chem_w=2.2996):
    w_ar = 2.62760 * dens_ar / 16              # globe weight of argon, O2 = 16
    return (atm_w - chem_w) / (w_ar - chem_w)
for dens in (19.9, 20.6):
    print("argon density %.1f: %.3f per cent of atmospheric nitrogen" % (dens, 100*frac(dens)))
near(frac(19.9), 0.01156, 5e-5)
# 1895 p. 192: density double -> 0.5 per cent; 1.5 times -> 1 per cent
near((2.3102/2.2990 - 1) / 1.0, 0.005, 2e-4); near((2.3102/2.2990 - 1) / 0.5, 0.01, 3e-4)
# Ramsay 1898, p. 182
near((1.25718 - 1.25092*0.98814)/0.01186, 1.7787, 5e-5)   # printed 1.7791 (rounded inputs)
near((1.25700 - 1.25070*0.98817)/0.01183, 1.78324, 5e-5)          # printed 1.7828
print("PASS")

# --- image checks added: D93 p. 142 row Sept 27; A94 p. 343; D93 p. 144 weighted mean
near((2.90941 + 2.90867)/2 - 0.53219, 2.37685, 1e-6)
near((2.90941 + 2.90867)/2 - 0.53215, 2.37689, 1e-6)
near(mean(FERR), 2.310207, 1e-6)
near(ox_w, 2.62701, 5e-6)
near((2.3102 - 2.2990)/2.3102 * (2/(2 + 3*(1-.2095)/.2095)), 1/1374, 2e-6)
near(mean([19.904, 19.823, 19.816, 19.959, 19.969, 19.932]), 19.900, 6e-4)
near(mean([19.904, 19.959, 19.969, 19.932]), 19.941, 5e-4)
print("PASS")
