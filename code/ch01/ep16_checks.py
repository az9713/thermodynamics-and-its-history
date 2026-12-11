# code/ch01/ep16_checks.py -- every number printed in ch01/ep16.md (episode 1.6, Boyle 1673),
# and the SymPy check of (1.104). Data typed inline from the page images of the 1673 first printing
# (archive.org boyleeffluviums, leaves n253-n263, n273-n280, read for this episode on 2026-12-11)
# and from EVIDENCE.md REPORT 6.1, R4 and 5d (Exper. VII, VIII: IMG of the report).
# Differences from step6-checks/fire_gain.py and units.py section 8:
#   * FF Exper. VI is a LOSS: "five Grains and somewhat better wanting of an Ounce" (p. 48, image).
#   * PG Exper. II: 4 1/2 grains weighed, "about half a grain more" of dust reckoned (p. 64, image).
#   * FF Exper. I: "eight Ounces (Troy weight)" is legible on the image (p. 38); the start is not inferred.
# ASSUMPTION (1.101): 1 ounce = 480 grains, 1 drachm = 60 grains. Boyle prints "Troy weight" (p. 38)
# and "four Scruples or eighty Grains" (p. 45); he prints no number of grains to the ounce.
# Run:  python -X utf8 code/ch01/ep16_checks.py      (prints PASS at the end)
from fractions import Fraction as F
import sympy as sp

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


OZ, DR, SCR = 480, 60, 20
check(F(80, 4) == SCR, "four Scruples or eighty Grains: 1 scruple = 20 grains")

# label, page, m0 (grains), printed change (grains), denominator of printed fraction, sealed, metal, qualifier
T = [
    ("FF I tin", "38-39", 8 * OZ, F(18), 1, False, True, "exact as printed"),
    ("FF II tin", "40-41", 8 * OZ + 18 - 3, F(9), 1, False, True, "exact as printed"),
    ("FF IV tin", "44-45", 8 * OZ, F(23), 1, True, True, "'and better': lower bound"),
    ("FF V tin", "46", 2 * OZ, F(12), 1, True, True, "exact as printed"),
    ("FF VI zinc", "47-48", 1 * OZ, F(-5), 1, False, False, "loss; 'and somewhat better': at least 5"),
    ("FF VII lead", "49-50", 4 * OZ, F(13), 1, True, True, "'somewhat above': lower bound"),
    ("FF VIII coral", "50", 2 * DR, F(7, 2), 2, True, False, "'about a half'"),
    ("PG I tin", "59-60", 2 * OZ, F(9, 2), 2, True, True, "'if both the Laborant and I be not mistaken'"),
    ("PG I repeat tin", "60", 2 * OZ, F(23, 2), 2, True, True, "'no less than ... (and somewhat better)': lower bound"),
    ("PG II tin", "62-64", 1 * OZ, F(9, 2), 2, True, True, "weighed; 'about half a grain more' of dust reckoned"),
    ("PG III lead", "64-65", 1 * OZ, F(6), 1, True, True, "'very near, if not full': at most 6"),
]
check(len(T) == 11, "11 weighed trials")
# (1.102): FF I to II
check(8 * OZ + 18 - 3 + 9 == 8 * OZ + 24, "8 oz + 18 - 3 + 9 = 8 oz 24 gr")
print("(1.102) 8 oz + 18 gr - 3 gr + 9 gr = 8 oz 24 gr: the printed total of FF II")

g = {}
print("%-16s %-6s %6s %7s %9s %9s  %s" % ("trial", "pp.", "m0 gr", "dm gr", "gamma %", "+- %", "qualifier"))
for lab, pp, m0, dm, q, sealed, metal, qual in T:
    gam = dm / m0
    dg = F(1, 2 * q) / m0              # method (d) on the printed change only; m0 as printed
    g[lab] = (gam, sealed, metal, dg)
    print("%-16s %-6s %6d %7s %9.3f %9.3f  %s; %s" % (lab, pp, m0, str(dm), float(gam) * 100, float(dg) * 100,
                                                    "sealed" if sealed else "open", qual))
# PG II with the reckoned dust
pg2_dust = F(5) / OZ
print("PG II with the reckoned dust: 5/480 = %.3f %%" % (float(pg2_dust) * 100))
check(pg2_dust == F(1, 96) and g["PG II tin"][0] == F(3, 320), "PG II: 3/320 weighed, 1/96 with dust")

gains_metal = [v[0] for k, v in g.items() if v[2] and v[0] > 0]
sealed_metal = [v[0] for k, v in g.items() if v[2] and v[1]]
check(min(gains_metal) == F(3, 1285) and max(gains_metal) == F(1, 80), "metal gains 3/1285 to 1/80")
check(min(sealed_metal) == F(3, 640) and max(sealed_metal) == F(1, 80), "sealed metal 3/640 to 1/80")
check(abs(float(F(3, 1285)) * 100 - 0.233) < 0.0005 and abs(float(F(3, 640)) * 100 - 0.469) < 0.0005, "0.233, 0.469")
check(g["FF V tin"][0] == F(1, 80) and g["PG III lead"][0] == F(1, 80), "FF V and PG III 1/80")
check(g["FF VI zinc"][0] == -F(1, 96), "FF VI -1/96")
check(g["FF VIII coral"][0] == F(7, 240) and abs(float(F(7, 240)) * 100 - 2.917) < 0.0005, "coral 7/240")
check(g["FF IV tin"][0] == F(23, 3840) and g["FF VII lead"][0] == F(13, 1920), "FF IV, VII")
check(g["PG I repeat tin"][0] == F(23, 1920), "PG I repeat")
print("(1.100) metal trials with a gain: %.3f %% (FF II, open) to %.2f %%; sealed metal trials: %.3f %% (PG I) to %.2f %% (FF V, PG III)"
      % (float(min(gains_metal)) * 100, float(max(gains_metal)) * 100, float(min(sealed_metal)) * 100, float(max(sealed_metal)) * 100))
print("        FF VI zinc (open): -1/96 = %.3f %% or less; coral (sealed): 7/240 = %.3f %%"
      % (float(-F(1, 96)) * 100, float(F(7, 240)) * 100))
# sealed metal trials: seven
check(len(sealed_metal) == 7, "seven sealed metal trials")
# the largest relative bound (d) among sealed metal trials, and the spread against it
dmax = max(v[3] for k, v in g.items() if v[2] and v[1])
check(dmax == F(1, 960), "largest bound among sealed metals 1/960 (FF V and PG I/II have halves or wholes)")
print("        bound (d) on gamma: at most %.3f %% for a sealed metal trial; spread of sealed metals %.3f %%"
      % (float(dmax) * 100, float(max(sealed_metal) - min(sealed_metal)) * 100))
# the gain of FF V in drachms and scruples under the assumption
check(F(12, SCR) == F(3, 5), "12 grains = 3/5 scruple")
# PG p. 61: the empty retort "above half a grain": against the gains
print("        empty retort 'above half a grain' (p. 61) against PG I 4 1/2 gr: ratio %.3f" % float(F(1, 2) / F(9, 2)))
check(F(1, 2) / F(9, 2) == F(1, 9), "half a grain is 1/9 of 4 1/2")

# ---------------------------------------------------------------------------
# (1.104): what a weighing of the sealed vessel would decide. Symbols (grains):
#   W1 sealed vessel before heating, W2 sealed vessel after heating, before opening;
#   dm gain of the metal (Boyle's measurement), u mass that passes through the glass into the vessel,
#   a mass that the metal takes from the enclosed air. Assumption of chapter 5 (conservation of mass):
#   W2 - W1 = u, and dm = u + a.
W1, u, a_, dm = sp.symbols("W1 u a dm", real=True)
W2 = W1 + u
sol = sp.solve([sp.Eq(dm, u + a_)], [a_], dict=True)[0]
# given dm (Boyle) and W2 - W1 (the missing weighing), u and a are determined:
assert sp.simplify((W2 - W1) - u) == 0
assert sp.simplify(sol[a_] - (dm - (W2 - W1))) == 0
# Boyle's datum alone: (u, a) = (dm, 0) and (0, dm) give the same dm
assert (sp.Integer(12) + 0) == (0 + sp.Integer(12))
print("(1.104) u = W2 - W1, a = dm - (W2 - W1): one weighing of the sealed vessel fixes both; dm alone does not")

print("\nPASS (%d checks)" % N_CHECKS)
