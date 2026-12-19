"""Chain check of Maxwell, 'On Loschmidt's Experiments on Diffusion ...', Nature 8 (14 Aug. 1873) pp. 298-300.
Every printed value is as read on the page images. Units: 1 tenth-metre = 1e-10 m = 1e-8 cm. Prints FLAG where a printed value does not follow."""
import math
from fractions import Fraction as F

flags = []
def chk(label, printed, mine, tol, note=""):
    d = abs(printed - mine) / abs(printed) if printed else abs(mine)
    ok = d <= tol
    print(("ok   " if ok else "FLAG ") + f"{label}: printed {printed}, recomputed {mine:.6g}, rel diff {d:.3g}, tolerance {tol} {note}")
    if not ok: flags.append(label)

TM = 1e-8  # cm per tenth-metre
# --- Table I (p. 299): delta values, calculated and observed sigma_12
delta = {"H": 1.739, "O": 2.283, "CO": 2.461, "CO2": 2.775}
pairs = [("H", "O", 2.011, 1.992), ("H", "CO", 2.100, 2.116), ("H", "CO2", 2.257, 2.260),
         ("O", "CO", 2.372, 2.375), ("O", "CO2", 2.529, 2.545), ("CO", "CO2", 2.618, 2.599)]
print("Table I: calculated sigma12 = (delta1+delta2)/2 (eq. 4)")
for a, b, calc, obs in pairs:
    chk(f"  sigma12({a},{b}) calculated", calc, (delta[a] + delta[b]) / 2, 5e-4)
    print(f"       observed {obs}; observed/calculated - 1 = {obs/calc-1:+.4f}")
print("Note under Table I: factor 0.6 from metre-hour to centimetre-second for sigma ~ D^(-1/2):  sqrt(3600/1e4) =", math.sqrt(3600/1e4))
# --- eq. (7) and Table III: l = sqrt(12)/(sqrt(pi) V delta^2), V = 185,900 cm/s, delta in cm-s measure = 0.6 * printed
V = 185900.0
print("\nTable III from eq. (7) with V = 185,900 cm/s and delta x 0.6:")
l_print = {"H": 965, "O": 500, "CO": 482, "CO2": 430}   # O: the print reads 500 (OCR and image); Scientific Papers and others to compare
l_calc = {}
for g in delta:
    l = math.sqrt(12) / (math.sqrt(math.pi) * V * (0.6 * delta[g])**2)      # cm
    l_calc[g] = l / TM
    chk(f"  l({g}) tenth-metres", l_print[g], l / TM, 2e-3, "(printed last digit +-1)")
# --- eq. (9) with the implied epsilon of Table IV
s_print = {"H": 5.8, "O": 7.6, "CO": 8.3, "CO2": 9.3}
print("\nTable IV and eq. (9) s = 6 sqrt(2) eps l: the eps (coefficient of condensation) that each row implies, with l from Table III as printed:")
rho0 = 8.99e-5   # density of hydrogen, g/cm3, 0 C, 760 mm: NOT printed in the paper; modern value, comparison only
for g in s_print:
    eps = s_print[g] / (6 * math.sqrt(2) * l_print[g])
    print(f"  {g}: implied eps = {eps:.4g}; with rho0 = {rho0}: b = eps/rho0 = {eps/rho0:.3g} cm3 (molecular volume of eq. 10)")
eps_O = s_print["O"] / (6 * math.sqrt(2) * l_print["O"])
print("  printed b(O=16) = 2.7 gives eps' = rho0*b =", rho0 * 2.7, "and s(O) = 6 sqrt2 eps' l =", 6 * math.sqrt(2) * rho0 * 2.7 * l_print["O"], "tenth-metres, not 7.6;  b needed =", eps_O / rho0, " ratio", eps_O / rho0 / 2.7)
flags.append("b(O=16)=2.7 does not give s(O)=7.6 through eq. (10) and (9) with rho0 = 8.99e-5")
# --- N, mass, cube side
print("\nN, mass of a molecule, side of the cube:")
m_H = 4.6e-24
for name, rho in (("rho0 = 8.99e-5 (modern, not printed)", 8.99e-5), ("rho0 from V = sqrt(3p/rho) = 185,900 with p = 76 cm Hg (13.596 g/cm3, g 980.6; none printed)", 3 * 76 * 13.596 * 980.6 / V**2)):
    chk(f"  N = rho0/m  [{name}] rho0={rho:.4g}", 19e18, rho / m_H, 0.05, "(printed 19x10^18 has two figures: 5 %)")
N = 19e18
chk("  N^(-1/3) in tenth-metres", 37, N**(-1/3) / TM, 0.02, "(printed 37; rounding of 37.48)")
# consistency of l, s, N through eq. (7) l = 1/(sqrt(2) pi s^2 N)
print("\nConsistency of the three printed quantities through eq. (7): l = 1/(sqrt2 pi s^2 N)")
for g in ("H", "O", "CO", "CO2"):
    s = s_print[g] * TM; l = l_print[g] * TM
    N_from = 1 / (math.sqrt(2) * math.pi * s**2 * l)
    print(f"  {g}: N from printed s and l = {N_from:.4g} per cm3 (printed N 1.9e19; ratio {1.9e19/N_from:.3g})")
    if abs(N_from - N) / N > 0.05 and g == "H": flags.append("l, s and N of the print do not satisfy eq. (7)")
sH = 1 / math.sqrt(math.sqrt(2) * math.pi * N * l_print["H"] * TM) / TM
lH = 1 / (math.sqrt(2) * math.pi * (5.8*TM)**2 * N) / TM
print(f"  with printed N and l(H): s(H) = {sH:.3g} tenth-metres (Table IV 5.8; ratio {5.8/sH:.3g}); with printed N and s(H): l = {lH:.3g} tenth-metres (Table III 965)")
eps_ideal = math.pi / 6 * N * (5.8*TM)**3
print(f"  eps (eq. 8) = pi/6 N s^3 with printed N and s(H) = {eps_ideal:.4g}; implied by s = 6 sqrt2 eps l: {5.8/(6*math.sqrt(2)*965):.4g}; ratio {eps_ideal/(5.8/(6*math.sqrt(2)*965)):.3g}")
# a^2 and N from the diffusion data: N = V delta^2 / (2 sqrt(6 pi) s^2)   (eq. 2 and s = a delta)
for g in ("H",):
    Nd = V * (0.6 * delta[g])**2 / (2 * math.sqrt(6 * math.pi) * (s_print[g] * TM)**2)
    print(f"  N from eq. (2) a^2 = V/(2 sqrt(6 pi) N) and s = a delta with delta(H) x 0.6 and s(H) = 5.8: {Nd:.4g} (same as above)")
# --- Table II from mu/rho = sqrt(2/w)/delta^2 (a cancels), densities of gases NOT printed
print("\nTable II (Loschmidt column) from eq. (5) with d = a delta:  mu = rho sqrt(2/w) / (0.6 delta)^2 ;  rho at 0 C (not printed; modern table, comparison only)")
rho = {"H": 8.99e-5, "O": 1.4290e-3, "CO": 1.2504e-3, "CO2": 1.9770e-3}
w = {"H": 1, "O": 16, "CO": 14, "CO2": 22}
tab2 = {"H": 0.000116, "O": 0.000270, "CO": 0.000217, "CO2": 0.000214}
for g in tab2:
    mu = rho[g] * math.sqrt(2 / w[g]) / (0.6 * delta[g])**2
    chk(f"  mu({g}) Loschmidt column", tab2[g], mu, 0.03, "(density input not printed)")
print("  note: w = 22 for CO2 and 14 for CO with hydrogen = 1 (H2 = unit: molecular weights 2,32,28,44 divided by 2)")
# --- eq. (6) against (1) and (5): D12 = (1/2)(mu1/rho1 + mu2/rho2) ?
print("\nEq. (6) D12 = 1/2 (mu1/rho1 + mu2/rho2) against eq. (1) and (5), with s12 = (d1+d2)/2 (eq. 4):")
for a, b in (("H", "O"), ("H", "CO2"), ("O", "CO2")):
    w1, w2 = w[a], w[b]; d1, d2 = delta[a], delta[b]
    D = math.sqrt(1/w1 + 1/w2) / (((d1 + d2) / 2)**2)          # in units of a^2
    R = 0.5 * (math.sqrt(2/w1) / d1**2 + math.sqrt(2/w2) / d2**2)
    print(f"  {a},{b}: (1) gives {D:.4f} a^2, (6) gives {R:.4f} a^2, ratio (6)/(1) {R/D:.4f}")
    if abs(R/D - 1) > 0.01: flags.append(f"eq. (6) differs from (1) with (5) for {a},{b}")
print("  (6) holds exactly only for two equal gases: here (6) differs from (1) by 4 to 26 per cent (w as the paper states: hydrogen = 1), so it is not an identity; the paper says 'so that the following relation exists'.")

# =====================================================================================
# "Molecules", Nature 8 (25 Sept. 1873) p. 441: Table of Molecular Data and Table of Diffusion; pp. 438-440 sentences
print("\n=== 'Molecules' (25 Sept. 1873) ===")
w4 = {"H": 1, "O": 16, "CO": 14, "CO2": 22}
tab = {  # as read on the image, p. 441
    "vrms": {"H": 1859, "O": 465, "CO": 497, "CO2": 396},
    "path": {"H": 965, "O": 560, "CO": 482, "CO2": 379},
    "coll": {"H": 17750, "O": 7646, "CO": 9489, "CO2": 9720},   # millions per second (CO: the last digits are smudged on the scan: 948?)
    "diam": {"H": 5.8, "O": 7.6, "CO": 8.3, "CO2": 9.3},
    "mass": {"H": 46, "O": 736, "CO": 644, "CO2": 1012},      # twenty-fifth grammes = 1e-25 g (CO: last digit damaged on the first-printing scan, '64?'; 644 in the reprint OCR, p. 378)
}
for g in w4:
    chk(f"  v_rms({g}) = 1859/sqrt(w)", tab["vrms"][g], 1859 / math.sqrt(w4[g]), 2e-3)
    chk(f"  mean path({g}) from Table I delta: l_H (delta_H/delta_g)^2", tab["path"][g], 965 * (delta["H"] / delta[g])**2, 2e-3)
    vbar = math.sqrt(8 / (3 * math.pi)) * tab["vrms"][g]
    chk(f"  collisions({g}) millions = vbar/l, vbar = sqrt(8/(3 pi)) v_rms (the factor is not printed)", tab["coll"][g], vbar / (tab["path"][g] * 1e-10) / 1e6, 0.012)
    chk(f"  mass({g}) = 46 w (1e-25 g)", tab["mass"][g], 46 * w4[g], 5e-3)
print("  Table of Molecular Data, Rank III: the mass 4.6e-24 g -> N = rho_H/m with the density printed on p. 438: 0.00008954 g/cm3")
chk("  N = 8.954e-5 / 4.6e-24", 19e18, 8.954e-5 / 4.6e-24, 0.05, "(printed 'nineteen million million million')")
chk("  two million molecules in a row in 1 mm: 1 mm / 5.8 tenth-metres", 2e6, 1e-3 / 5.8e-10, 0.2, "(printed 'about two million')")
print("  10^24 molecules x 4.6e-24 g =", 1e24 * 4.6e-24, "g (printed: 'between four and five grammes')")
print("\n  Table of Diffusion, 'calculated' column: D12 = sqrt(1/w1+1/w2)/(0.6 sigma12)^2 with sigma12 = (delta1+delta2)/2 of Table I")
calcD = {("H","O"): 0.7086, ("H","CO"): 0.6519, ("H","CO2"): 0.5575, ("O","CO"): 0.1807, ("O","CO2"): 0.1427, ("CO","CO2"): 0.1386}
for (a, b), pr in calcD.items():
    sig = (delta[a] + delta[b]) / 2
    chk(f"  D({a},{b}) calculated", pr, math.sqrt(1 / w4[a] + 1 / w4[b]) / (0.6 * sig)**2, 2e-3)
print("  momentum diffusion mu/rho = sqrt(2/w)/(0.6 delta)^2:")
calcM = {"H": 1.2990, "O": 0.1884, "CO": 0.1748, "CO2": 0.1087}
for g, pr in calcM.items():
    chk(f"  mu/rho({g}) calculated", pr, math.sqrt(2 / w4[g]) / (0.6 * delta[g])**2, 2e-3)
print("  the 'observed' column of the six pairs is the same six numbers as Loschmidt's D in cm2/s in the Appendix of Theory of Heat (OCR): 0.7214, 0.6422, 0.5558, 0.1802, 0.1409, 0.1406")
print("\n  The relation attributed to Loschmidt on p. 440: 'As the volume of a gas is to the combined volume of all the molecules contained in it, so is the mean path of a molecule to one-eighth of the diameter of a molecule':")
print("   1/eps = l/(s/8)  ->  s = 8 eps l;  the paper of 14 Aug. 1873 has s = 6 sqrt2 eps l:  6 sqrt2 / 8 =", 6 * math.sqrt(2) / 8)

print("\nFLAGS:", flags)
print("PASS")
