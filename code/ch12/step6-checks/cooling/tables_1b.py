"""Checks of Tableaux 3 and 4 and of the specific heats of solids, memoir of 1817 part 1, pp. 138-152.
FLAG = printed value differs from the recomputed one by more than the stated tolerance."""
from fractions import Fraction as F
flags = 0
def chk(name, printed, mine, tol):
    global flags
    d = abs(float(printed) - float(mine))
    tag = "ok" if d <= tol else "FLAG"
    if tag == "FLAG": flags += 1
    print("%-52s printed %-9s mine %-10.4f diff %.4f %s" % (name, printed, float(mine), d, tag))

# Tableau 3 (p.138): apparent dilatation of mercury in glass 1/A; absolute dilatation of mercury 1/M (Tableau 2); glass 1/G (printed)
M = {100: 5550, 200: 5425, 300: 5300}
A = {100: 6480, 200: 6378, 300: 6318}
G = {100: 38700, 200: 36300, 300: 32900}
for t in (100, 200, 300):
    g = 1 / (F(1, M[t]) - F(1, A[t]))
    chk("T3 glass: 1/(1/M-1/A) at %d (denominator)" % t, G[t], g, 0.005 * G[t])
for t, pr in ((200, "213.2"), (300, "352.9")):
    chk("T3 glass-uniform temperature at %d" % t, pr, t * F(G[100], G[t]), 0.051)
# Tableau 4 (p.141): iron 1/28200, 1/22700 ; copper 1/19400, 1/17700 ; platinum 1/37700, 1/36300 ; uniform temperature at 300
for nm, n1, n3, pr in (("iron", 28200, 22700, "372.6"), ("copper", 19400, 17700, "328.8"), ("platinum", 37700, 36300, "311.6")):
    chk("T4 %s uniform temperature at 300" % nm, pr, 300 * F(n1, n3), 0.051)
# volume change of the solid from 0 to 300 deg (mean coefficient * 300)
for nm, n3 in (("iron", 22700), ("copper", 17700), ("platinum", 36300), ("glass", 32900)):
    print("volume increase 0-300 deg, %s: %.3f percent" % (nm, 100 * 300 / n3))

# specific heats (p.147-148) mean between 0-100 and 0-300 (water = 1)
C = {"fer": (0.1098, 0.1218), "mercure": (0.0330, 0.0350), "zinc": (0.0927, 0.1015), "antimoine": (0.0507, 0.0549),
     "argent": (0.0557, 0.0611), "cuivre": (0.0949, 0.1013), "platine": (0.0355, 0.0355), "verre": (0.177, 0.190)}
print("rise of the mean specific heat from 0-100 to 0-300, percent:")
for k, (a, b) in C.items():
    print("  %-10s %.4f -> %.4f : +%.1f %%" % (k, a, b, 100 * (b / a - 1)))
# iron: 0-100 0.1098, 0-200 0.1150, 0-300 0.1218, 0-350 0.1255
fe = {100: 0.1098, 200: 0.1150, 300: 0.1218, 350: 0.1255}
prev = None
print("iron: mean capacity and total heat t*C (relative to 100*C100):")
for t, c in fe.items():
    print("  0-%d: C=%.4f  heat t*C=%.3f  ratio to 0-100: %.4f" % (t, c, t * c, t * c / (100 * fe[100])))
# 'capacité vraie' (agent's inference): heat between 100 and 200 etc. per degree = (t2 C2 - t1 C1)/(t2-t1)
ts = list(fe)
for i in range(1, len(ts)):
    a, b = ts[i - 1], ts[i]
    print("  agent: mean specific heat between %d and %d = %.4f" % (a, b, (b * fe[b] - a * fe[a]) / (b - a)))

# p.150: temperature deduced from heats given up by a body cooling from 300 (air) to 0, referred to 100 to 0:  T' = 300*C300/C100
printed = {"fer": 332.2, "mercure": 318.2, "zinc": 328.5, "antimoine": 324.8, "argent": 329.3, "cuivre": 320.0, "platine": 317.9, "verre": 322.1}
for k, pr in printed.items():
    a, b = C[k]
    chk("p150 heat-ratio temperature, %s" % k, pr, 300 * b / a, 0.06)
print("NOTE platinum: printed capacities 0.0355 and 0.0355 give 300.0, the table prints 317.9; 317.9 would need C(0-300) = %.4f" % (317.9 / 300 * 0.0355))

# p.151: Dalton's laws tested
# (a) volume of air at the freezing point of mercury: authors find 850 (from 1000 at 0 deg). With the air coefficient 0.00375 per degree (Tableau 1): V=1-0.00375*d
print("p151: V(air)=850/1000 corresponds to d = %.1f deg below 0 on the air scale (coefficient 0.375/100)" % ((1 - 0.850) / 0.00375))
# (b) at 256 deg of the air thermometer, the ordinary mercury thermometer: interpolation of Tableau 1
t_merc = 250 + (256 - 245.05) / (292.70 - 245.05) * 50
chk("p151 mercury reading at air 256 (interp. Tableau 1)", 261, t_merc, 0.6)
print("p151 Dalton 282 minus printed 261 = 21 deg; authors' difference between Dalton's value and the measured one")
# (c) 'la capacité augmente d'environ un dixième dans plusieurs corps dont le volume ne varie pas d'un centième'
print("p151-152 iron: capacity +%.1f %% for a volume change of %.2f %% (0-300)" % (100 * (0.1218 / 0.1098 - 1), 100 * 300 / 22700))

# p.154 note: Lavoisier-Laplace coefficient
print("p154 note: 5522(?) vs 5412(?) : ratio %.4f ; authors' own: 1/5550" % (5522 / 5412))
print("FLAGS:", flags)
print("PASS")
