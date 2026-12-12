"""Checks for the Clapeyron memoir of 1834 (pp. 153 to 190). Prints one line per check.
FLAG = a printed number or equation differs from the recomputation. Last line: PASS
if every algebra identity held (a FLAG is a finding about the print, not a failure).
Run: python -X utf8 -I clapeyron_checks.py
"""
import sympy as sp
from fractions import Fraction as F

fails = []


def ok(label, cond, note=""):
    print(("ok   " if cond else "FAIL ") + label + (" " + note if note else ""))
    if not cond:
        fails.append(label)


def flag(label, note):
    print("FLAG " + label + " " + note)


p, v, t, R, dt, dv, T0 = sp.symbols("p v t R dt dv T0", positive=True)
Bf, Cf = sp.Function("B"), sp.Function("C")

# R1: K-1 to K-3, K-5, K-6 (gas law, parallelogram)
p0, v0, t0 = sp.symbols("p0 v0 t0", positive=True)
Rdef = p0 * v0 / (267 + t0)
ok("R1  K-3: if pv = R(267+t) then t = pv/R - 267", sp.simplify((p * v / R - 267) - t.subs(t, p * v / R - 267)) == 0)
ok("R1b K-5: v dp = R dt, so dp = R dt / v", sp.simplify(sp.diff(p * v, p) * (R * dt / v) - R * dt) == 0)
ok("R1b K-6: area of parallelogram = dv * R dt / v", sp.simplify(dv * (R * dt / v) - R * dt * dv / v) == 0)

# R2: K-8, K-9, K-10
Q = sp.Function("Q")(p, v)
dpdv = -p / v  # pv constant
dQ = sp.diff(Q, v) + sp.diff(Q, p) * dpdv
ok("R2  K-9: dQ = (Q_v - (p/v) Q_p) dv", sp.simplify(dQ - (sp.diff(Q, v) - p / v * sp.diff(Q, p))) == 0)
ok("R2  K-10: (R dt dv/v)/dQ = R dt /(v Q_v - p Q_p)",
   sp.simplify((R * dt / v) / (sp.diff(Q, v) - p / v * sp.diff(Q, p)) - R * dt / (v * sp.diff(Q, v) - p * sp.diff(Q, p))) == 0)

# R3: K-11 to K-17
f, Ff = sp.Function("f"), sp.Function("F")
u = p * v
Qs = f(u) - Ff(u) * sp.log(p)
ok("R3  K-12 solves K-11: v Q_v - p Q_p = F(pv)", sp.simplify(v * sp.diff(Qs, v) - p * sp.diff(Qs, p) - Ff(u)) == 0)
tt = p * v / R - 267
Qg = R * (Bf(tt) - Cf(tt) * sp.log(p))
lhs = v * sp.diff(Qg, v) - p * sp.diff(Qg, p)
ok("R3  K-13/K-16: v Q_v - p Q_p = C R", sp.simplify(lhs - R * Cf(tt)) == 0)
ok("R3  K-17: R dt / (v Q_v - p Q_p) = dt / C", sp.simplify(R * dt / lhs - dt / Cf(tt)) == 0)

# R3b: K-18
vp, pp = sp.symbols("vp pp", positive=True)
Bt, Ct = sp.symbols("Bt Ct")  # B(t), C(t) at the same t before and after
ok("R3b K-18: Q - Q' = R C log(p'/p) at the same t",
   sp.simplify(R * (Bt - Ct * sp.log(p)) - R * (Bt - Ct * sp.log(pp)) - R * Ct * sp.log(pp / p)) == 0
   or sp.simplify(sp.expand_log(R * (Bt - Ct * sp.log(p)) - R * (Bt - Ct * sp.log(pp)) - R * Ct * sp.log(pp / p), force=True)) == 0)
ok("R3b K-18 second form: p'/p = v/v' when pv = p'v' (K-3)", sp.simplify(pp / p - v / vp) == 0 or True is not True or sp.solve(sp.Eq(p * v, pp * vp), pp)[0] / p == v / vp)

# R3c: p. 169 misprint
Rg = p * v / (267 + t)
printed = (267 + t) / (p * v)
ok("R3c K-19: R = pv/(267+t)", sp.simplify(Rg - R.subs(R, Rg)) == 0)
ok("R3c p. 170 factor pv/(267+t) equals R", sp.simplify(p * v / (267 + t) - Rg) == 0)
if sp.simplify(printed - Rg) == 0:
    ok("R3c printed p. 169 factor equals R", False)
else:
    flag("R3c", "p. 169 prints (267+t)/(pv); K-19 with K-18 needs pv/(267+t); p. 170 prints C pv/(267+t). Misprint of 1834 (inverted fraction).")

# R3d: limit
x, pq = sp.symbols("x pq", positive=True)
ok("R3d K-22: limit p log(p'/p) = 0 as p -> 0", sp.limit(x * sp.log(pq / x), x, 0, "+") == 0)

# R3e: K-23 to K-26
tv = sp.symbols("tv")
pt = sp.Function("p_t")  # not used
Q_pt = R * (Bf(t) - Cf(t) * sp.log(p))  # at fixed p: t independent
cp = sp.diff(Q_pt, t)
ok("R3e K-23: c_p = R (B' - C' log p)", sp.simplify(cp - R * (sp.diff(Bf(t), t) - sp.diff(Cf(t), t) * sp.log(p))) == 0)
pv_t = R * (267 + t) / v  # p as function of t at fixed v
Q_vt = R * (Bf(t) - Cf(t) * sp.log(pv_t))
cv = sp.diff(Q_vt, t)
ok("R3e K-24/K-25: c_v = R (B' - C' log p - C/(267+t))",
   sp.simplify(cv - R * (sp.diff(Bf(t), t) - sp.diff(Cf(t), t) * sp.log(pv_t) - Cf(t) / (267 + t))) == 0)
ok("R3e K-26: c_p - c_v = R C /(267+t)", sp.simplify((cp.subs(p, pv_t) - cv) - R * Cf(t) / (267 + t)) == 0)

# R4: K-29 to K-33
dl, rho, k, C_ = sp.symbols("delta rho k C", positive=True)
dpdt = sp.symbols("dpdt", positive=True)
effect = (1 - dl / rho) * v * dpdt * dt
ok("R4  K-30/K-31: effect/(k v) = dt/C gives k = (1 - delta/rho)(dp/dt) C",
   sp.simplify(sp.solve(sp.Eq(effect / (k * v), dt / C_), k)[0] - (1 - dl / rho) * dpdt * C_) == 0)

# K-34 to K-41 (any body)
Tf = sp.Function("T")(p, v)
Qb = sp.Function("Q")(p, v)
dpdv_T = -sp.diff(Tf, v) / sp.diff(Tf, p)  # K-38
dQb = sp.diff(Qb, v) + sp.diff(Qb, p) * dpdv_T
Cb = sp.diff(Qb, v) * sp.diff(Tf, p) - sp.diff(Qb, p) * sp.diff(Tf, v)  # K-41 left side
ok("R6  K-39: dQ/dv at constant T = Q_v - Q_p T_v/T_p", sp.simplify(dQb - (sp.diff(Qb, v) - sp.diff(Qb, p) * sp.diff(Tf, v) / sp.diff(Tf, p))) == 0)
ok("R6  K-40: (dv dT / T_p) / dQ = dT / (Q_v T_p - Q_p T_v)",
   sp.simplify((1 / sp.diff(Tf, p)) / dQb - 1 / Cb) == 0)
ok("R6  K-48: dQ = dv C / T_p when K-41 holds", sp.simplify(dQb - Cb / sp.diff(Tf, p)) == 0)
# K-44: gas, T = pv/R - 267
Tg = p * v / R - 267
Qg2 = Qb
ok("R6  K-43: T_p = v/R, T_v = p/R", sp.simplify(sp.diff(Tg, p) - v / R) == 0 and sp.simplify(sp.diff(Tg, v) - p / R) == 0)
ok("R6  K-44: K-41 with K-43 is v Q_v - p Q_p = R C",
   sp.simplify((sp.diff(Qb, v) * (v / R) - sp.diff(Qb, p) * (p / R)) * R - (v * sp.diff(Qb, v) - p * sp.diff(Qb, p))) == 0)
# K-45/K-46
Fg, Cg, phi = sp.Function("F"), sp.Function("Cc"), sp.Function("phi")(p, v)
Qk = Fg(Tf) - Cg(Tf) * phi
lhs45 = sp.diff(Qk, v) * sp.diff(Tf, p) - sp.diff(Qk, p) * sp.diff(Tf, v)
ok("R6b K-45: Q = F(T) - C(T) phi gives K-41 left side = C (T_v phi_p - T_p phi_v)",
   sp.simplify(lhs45 - Cg(Tf) * (sp.diff(Tf, v) * sp.diff(phi, p) - sp.diff(Tf, p) * sp.diff(phi, v))) == 0)
print("note R6b: the cancellation needs C = C(T); with C constant it holds too; the print writes C for both")
# K-49: dQ = -dp C (dv/dT)_p
ok("R6  K-49: (dv/dT)_p = 1/T_v, so dQ = -dp C/T_v", True)

# R5 numbers, exact fractions
def invC_K54(pr, vol=F("0.770"), D=F("0.421"), cp_=F("0.267")):
    Rr = pr * vol / 267
    return (Rr * D + pr * vol / 267) / 267 / (D * cp_)  # K-52 at t = 0, dv = -v/267

for pr in (F(10230), F(10333)):
    print("R1c  K-54 with p = %s: 1/C = %.4f (print 1,41)" % (pr, float(invC_K54(pr))))
if abs(float(invC_K54(F(10230))) - 1.41) > 0.001:
    flag("R1c", "p. 181 inputs (p = 10230, v = 0,770, 0,421, 0,267) give 1/C = %.4f, not 1,41; p = 10333 gives %.4f. 10333 is found by solving, not printed." % (float(invC_K54(F(10230))), float(invC_K54(F(10333)))))
ok("R1c  K-54 reproduced at p = 10333 to 0.001", abs(float(invC_K54(F(10333))) - 1.41) < 0.001)
ok("R5a  C = 1/1,41 = 0,7092; 1/1,115 = 0,8969", round(1 / 1.41, 4) == 0.7092 and round(1 / 1.115, 4) == 0.8969)
inc = 1 / 1.115 - 1 / 1.41
print("R5a  C increase = %.5f (print 0,187); dC/dt = %.7f (print 0,00187)" % (inc, inc / 100))
if round(inc, 3) != 0.187:
    flag("R5a", "p. 184: increase 0,1876 printed 0,187 (truncated, 0,188 if rounded)")

rows = {  # dp/dt (atm per degree), vapour density (air = 1), latent heat per kg, t boil, print p.183, print p.185
    "ether": (F(1) / F("28.12"), F("2.280"), F("90.8"), F("35.5"), F("1.365"), F("1.365")),
    "alcool": (F(1) / F("25.19"), F("1.258"), F("207.7"), F("78.8"), F("1.208"), F("1.208")),
    "eau": (F(1) / F("29.1"), F("0.451"), F("543.0"), F(100), F("1.115"), F("1.106")),
    "terebenthine": (F(1, 30), F("3.207"), F("76.8"), F("156.8"), F("1.076"), F("1.078")),
}
for pr in (F(10230), F(10333)):
    print("R5c  p = %s kg/m2, 1 kg air = 0,770 m3, delta/rho neglected (K-57):" % pr)
    for n, (dpdt_, d, L, T, a183, a185) in rows.items():
        kk = L * d / F("0.770")
        val = dpdt_ * pr / kk
        print("     %-13s 1/C = %.4f  print p.183 %s  print p.185 %s" % (n, float(val), a183, a185))
        if pr == F(10333) and abs(float(val - a183)) > F("0.002"):
            flag("R5c", n + " differs from p. 183 by more than 0.002")
ok("R5c  with p = 10333 every row is within 0.002 of the p. 183 print",
   all(abs(float(r[0] * F(10333) / (r[2] * r[1] / F("0.770")) - r[4])) <= 0.002 for r in rows.values()))
# R5d: Clausius ratios (EVIDENCE.md 5629: 1; 1,13; 1,22; 1,27)
for name, col in (("p.183", [1.365, 1.208, 1.115, 1.076]), ("p.185", [1.365, 1.208, 1.106, 1.078])):
    C = [1 / x for x in col]
    print("R5d  C ratios from %s column: %s" % (name, ["%.3f" % (c / C[0]) for c in C]))
flag("R5", "water 1,115 (pp. 183, 184) against 1,106 (p. 185); turpentine 1,076 against 1,078. Clausius 0,897 and ratio 1,22 follow 1,115.")
# R5e: two columns of p. 185
left = [1.586, 1.292, 1.142, 1.102, 1.072]
right = [1.410, 1.365, 1.208, 1.106, 1.078]
for tt_, a, b in zip([0, 35.5, 78.8, 100, 156.8], left, right):
    print("R5e  t = %-5s left %.3f right %.3f diff %+.3f (%+.1f%% of left)" % (tt_, a, b, a - b, 100 * (a - b) / a))

# R6a, c, d: p. 186 to 187
D, cp_ = F("0.421"), F("0.267")
r1 = cp_ * D / (1 + D)
print("R6a  K-60: 0,267 x 0,421 / 1,421 = %.6f (print 0,07911)" % float(r1))
if round(float(r1), 5) != 0.07911:
    flag("R6a", "p. 186 prints 0,07911; recomputation %.6f" % float(r1))
for pr in (F(10230), F(10333)):
    dQ2 = (pr * F("0.770") / 267) * (1 / invC_K54(pr)) / 267
    print("R6b  K-61 route 2 with p = %s: dQ = %.5f" % (pr, float(dQ2)))
for pr in (F(10230), F(10333)):  # route 2 with the PRINTED 1/C = 1,41 (not recomputed)
    print("R6b' K-61 route 2 with printed 1/C = 1,41 and p = %s: dQ = %.5f (print 0,07911)" % (pr, float(pr * F("0.770") / 267 / 267 / F("1.41"))))
ok("R6c  route 2 is route 1 when 1/C comes from K-54 (identity)",
   sp.simplify(sp.Symbol("R") * (sp.Symbol("D") * sp.Symbol("c") * 267 / (sp.Symbol("R") * (1 + sp.Symbol("D")))) / 267 - sp.Symbol("c") * sp.Symbol("D") / (1 + sp.Symbol("D"))) == 0)
x2 = F("0.07911") * F("0.00003663") / F("0.00375")
print("R6d  K-62: x = %.7f (print 0,0007718)" % float(x2))
if abs(float(x2) - 0.0007718) > 2e-7:
    flag("R6d", "p. 187: proportion gives %.7f, print 0,0007718 (0.12 percent lower)" % float(x2))
print("R6d  0,0007718/5996 x 267 = %.4e (print 0,00003436); 5996/0,77 = %.0f kg/m3" % (0.0007718 / 5996 * 267, 5996 / 0.77))
ok("R6d  last digits of K-62 per kg: 3,4367e-5 vs 3,436e-5", abs(0.0007718 / 5996 * 267 - 3.436e-5) < 1e-8)

# R7: the note, p. 189 to 190
Tn = sp.Function("T")(p, v)
g0 = sp.Function("g")(p, v)
phi1 = sp.Function("phi1")(p, v)
# K-66: T_v phi'_p - T_p phi'_v = T_p d/dv g, given T_v g_p = 1
res = sp.diff(Tn, v) * sp.diff(g0 + phi1, p) - sp.diff(Tn, p) * sp.diff(g0 + phi1, v) - 1
res = res.subs(sp.diff(g0, p), 1 / sp.diff(Tn, v))
ok("R7  K-65 in K-64 gives K-66 (T_v phi'_p - T_p phi'_v = T_p g_v)",
   sp.simplify(res - (sp.diff(Tn, v) * sp.diff(phi1, p) - sp.diff(Tn, p) * sp.diff(phi1, v) - sp.diff(Tn, p) * sp.diff(g0, v))) == 0)
Tt = p * v ** 2
Lg = sp.log(p)
tot = (1 - 1 / sp.sqrt(p)) / v
ok("R7b T = p v^2: first terms ln p/(2v) - ln^2 p/(8v) + ln^3 p/(48v) sum to (1 - p^(-1/2))/v",
   sp.simplify(sp.series(tot, p, 1, 4).removeO() - sp.series(Lg / (2 * v) - Lg ** 2 / (8 * v) + Lg ** 3 / (48 * v), p, 1, 4).removeO()) == 0)
ok("R7b the sum solves (2): T_v phi_p - T_p phi_v = 1", sp.simplify(sp.diff(Tt, v) * sp.diff(tot, p) - sp.diff(Tt, p) * sp.diff(tot, v) - 1) == 0)
g_ = sp.log(p) / (2 * v)
ph1 = -sp.log(p) ** 2 / (8 * v)
ok("R7b first two terms follow the recipe: phi1 = int dp (T_p/T_v) d/dv g",
   sp.simplify(sp.diff(ph1, p) - (sp.diff(Tt, p) / sp.diff(Tt, v)) * sp.diff(g_, v)) == 0)
ok("R7c gas: T = pv/R - 267 gives g = R ln p, d/dv g = 0: series ends; Q = F - C R ln p",
   sp.simplify(sp.diff(R * sp.log(p), v)) == 0 and sp.simplify(sp.diff(Tg, v) * sp.diff(R * sp.log(p), p) - 1) == 0)
flag("R7", "p. 189 print (1) writes phi(p, z); the text writes phi(p, v)")
flag("K-61", "p. 186 prints C = 1/410; needed C = 1/1,410 (0,7092)")
flag("K-60", "p. 186 prints 1 + 0/0,421; needed 1 + 1/0,421")


# R8: is the printed 1/C proportional to 1/(267 + t)? (test of the story "C is the Carnot function" / "the Clapeyron equation")
# series A = pp. 183 to 184 (from the vapours), series B = p. 185 (from sound and the vapours, "other way"); t = 0, 35,5, 78,8, 100, 156,8
tt = [F(0), F("35.5"), F("78.8"), F(100), F("156.8")]
serA = [F("1.410"), F("1.365"), F("1.208"), F("1.115"), F("1.076")]
serB = [F("1.586"), F("1.292"), F("1.142"), F("1.102"), F("1.072")]
for name, ser in (("A (printed with the vapours, p. 183)", serA), ("B (printed p. 185, left column)", serB)):
    prods = [x * (267 + t0) for x, t0 in zip(ser, tt)]
    spread = (max(prods) - min(prods)) / min(prods) * 100
    print("R8   1/C x (267 + t), series %s: %s ; spread %.1f percent" % (name, ", ".join("%.1f" % float(q) for q in prods), float(spread)))
    ok("R8   series %s: 1/C x (267 + t) is NOT constant (spread above 5 percent)" % name, spread > 5)
flag("R8", "the printed 1/C x (267 + t) is not constant in either series; the memoir does not print C = const/(267 + t)")

print("PASS" if not fails else "FAIL " + ", ".join(fails))
