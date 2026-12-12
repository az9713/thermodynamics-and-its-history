"""Check the numbers and the algebra of Carnot 1824, pp. 43-60 (task theory, chapter 13).
Printed values were read on the page images of IA bub_gb_QX9iIWF3yOMC (leaf = page + 11).
Prints FLAG where a printed value differs from the computed value by more than 1 per cent
(or by more than the author's own stated precision); FLAG is not a failure.
Last line: PASS.
"""
from fractions import Fraction as F
import math
import sympy as sp

flags = 0


def cmp(label, printed, computed, tol=0.01, note=""):
    global flags
    printed = float(printed)
    computed = float(computed)
    diff = computed - printed
    rel = abs(diff) / abs(printed) if printed else abs(diff)
    tag = "FLAG" if rel > tol else "ok"
    if tag == "FLAG":
        flags += 1
    print(f"{tag:4s} {label}: printed {printed:.5g}  computed {computed:.5g}  diff {diff:+.5g}  rel {rel*100:.2f}% {note}")


# ---- 1. the chain of the proposition of p. 46 (R2) -------------------------------------
# pp. 43-45: compression of 1/116 raises air by 1 deg C (Poisson); heating at constant
# pressure by 1 deg expands by 1/267 (rule of Gay-Lussac, p. 44).
print("== 1. ratio of the capacities, pp. 44-45")
r = F(267, 267 + 116)
cmp("p.45 Cv/Cp = 267/(267+116) (printed 'a peu pres 0,700')", 0.700, r, tol=0.005,
    note="(author: 'a peu pres')")
cmp("p.45 Cp-Cv (printed 0,300) in units of Cp", 0.300, 1 - r, tol=0.01)
g = F(267 + 116, 267)
cmp("p.60 note: (267+116)/267 (printed 1,44)", 1.44, g, tol=0.001,
    note="the exact fraction is 1.4345; printed 1,44 (OCR had 1,43)")
cmp("p.60 note: Gay-Lussac and Welter 1,3748 against 1,44: relative difference, printed 1/20",
    1 / 20, (F(144, 100) - F(13748, 10000)) / F(13748, 10000), tol=0.10,
    note="(author: 'en differe de 1/20')")
cmp("same with the exact 383/267 (1.4345)", 1 / 20, (g - F(13748, 10000)) / F(13748, 10000), tol=0.30)

# symbolic chain of R2
print("== 1b. symbolic chain of R2 (agent's symbols)")
V, k, dT = sp.symbols("V k dT", positive=True)
# k = heat absorbed per unit fractional change of volume at constant temperature,
# the same for all gases by the theorem of p. 41-42; 'small changes: proportional' (p. 45).
Cv_ = k * V * sp.Rational(1, 116)             # heat to raise 1 deg at constant volume = heat given up by compression 1/116 (p. 44)
Cp_ = k * V * (sp.Rational(1, 116) + sp.Rational(1, 267))   # heat from volume V-V/116 to V+V/267 (p. 44)
assert sp.simplify(Cp_ - Cv_ - k * V * sp.Rational(1, 267)) == 0
assert sp.simplify(Cp_ / Cv_ - sp.Rational(267 + 116, 267)) == 0
print("ok   Cp - Cv = k V/267 for every gas that obeys the law of Gay-Lussac and Dalton (same 1/267) and the theorem of p. 41 (same k per equal volume)")
print("ok   Cp/Cv = (267+116)/267 = 383/267")
# the equation of p. 57: a + b = a' + b'  =>  a - a' = b' - b
a, b, a1, b1 = sp.symbols("a b a1 b1")
assert sp.simplify(((a - a1) - (b1 - b)) - ((a + b) - (a1 + b1))) == 0
print("ok   p.57: a + b = a' + b'  gives  a - a' = b' - b")

# ---- 2. the tables of pp. 47 and 49 --------------------------------------------------------
print("== 2. table p.47 (second column = first column - 0,300) and table p.49")
gases = ["Air atmospherique", "Gaz hydrogene", "Acide carbonique", "Oxigene", "Azote",
         "Protoxide d'azote", "Gaz olefiant", "Oxide de carbone"]
cp = [F("1.000"), F("0.903"), F("1.258"), F("0.976"), F("1.000"), F("1.350"), F("1.553"), F("1.034")]
cv_printed = [F("0.700"), F("0.603"), F("0.958"), F("0.676"), F("0.700"), F("1.050"), F("1.253"), F("0.734")]
elev_printed = [F("1.000"), F("1.160"), F("0.730"), F("1.035"), F("1.000"), F("0.667"), F("0.558"), F("0.955")]
for n, c, v, e in zip(gases, cp, cv_printed, elev_printed):
    assert c - F("0.300") == v, n
    # p.48: the rise of temperature is inversely as the specific heat at constant volume; air = 1,000
    comp = F("0.700") / v
    cmp(f"p.49 {n}: rise for 1/116 = 0,700/Cv (printed)", e, comp, tol=0.001,
        note="(rounded to 3 decimals in the print)")
print("ok   p.47: every Cv = Cp - 0,300 (8 rows)")

# ---- 3. the table of p. 61 is in task numbers: not checked here ------------------------------

# ---- 4. the footnote of p. 54: compression to 1/14 and to 1/2 ---------------------------------
print("== 4. footnote p.54: (115/116)^x = 1/14 and 1/2")
q = math.log(116 / 115)
x14 = math.log(14) / q
x2 = math.log(2) / q
cmp("p.54 x for volume 1/14 (printed 300 environ)", 300, x14, tol=0.01, note="(author: 'environ')")
cmp("p.54 x for volume 1/2 (printed 80)", 80, x2, tol=0.01)
cmp("p.54 80 x 700/616 (printed 90)", 90, 80 * 700 / 616, tol=0.01)
cmp("p.54 x2 x 700/616 (from the exact x2)", 90, x2 * 700 / 616, tol=0.01)
# the figure 616: p. 62 (task numbers) gives the specific heat of air compressed to half; here only the ratio
print("     700/616 =", F(700, 616), "=", float(F(700, 616)))
# the text of p.54 says the air reduced to 1/14 'doit s'elever d'environ 300 deg' (the text p.53-54):
print("     rise by x degrees needs x compressions of 1/116 each: volume (115/116)^x")

# ---- 5. the number 1/116 in the proof: modern cross-check (labelled modern) -----------------------
print("== 5. consistency of Carnot's 116 and 267 with each other (agent's calculation, modern relation)")
# modern relation for an ideal gas: for adiabatic compression dT/T = (gamma-1) dV/V.
# With T = 267 (Carnot's constant), dV/V = 1/116 and gamma = 383/267: dT = 267 * (116/267) * (1/116) = 1.
dT_modern = F(267) * (g - 1) * F(1, 116)
print("     dT (modern relation, T=267, gamma=383/267, dV/V=1/116) =", dT_modern)
assert dT_modern == 1
print("ok   the two numbers 116 and 267 of pp.43-45 are consistent with a rise of exactly 1 degree under the modern relation")

# ---- 6. the p.40-42 proposition: periods 1 and 2 ------------------------------------------------
print("== 6. p.45: 'sensiblement proportionnelles': the error of proportionality for the volumes used")
for v in (F(-1, 116), F(1, 267)):
    # exact isothermal heat for an ideal gas is proportional to ln(1+v); the author takes v
    exact = math.log(1 + float(v))
    print(f"     v = {float(v):+.6f}: ln(1+v) = {exact:+.6f}; relative departure from v: {abs(exact - float(v)) / abs(float(v)) * 100:.2f}%  (modern relation, agent's check)")

print(f"flags: {flags}")
print("PASS")
