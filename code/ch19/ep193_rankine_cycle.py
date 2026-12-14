"""ep193_rankine_cycle.py: checks for episode 19.3 (Rankine, Phil. Trans. 144, arts 41 to 47 and the priority sentence).
Run from ROOT: python -X utf8 code/ch19/ep193_rankine_cycle.py   (needs sympy). Prints PASS on the last line.
Every printed value is a value read on the page image (IMG) of Phil. Trans. 144 (1854) unless marked COMPUTED.
Pages read: 137, 147, 149, 159, 162 to 171. Premises of each proof are named in the comments."""
import math
import datetime as dt
import sympy as sp

FAILS = []
N = 0


def chk(name, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(name)
        print("FAIL", name)


def near(name, got, want, tol):
    chk("%s: got %r want %r" % (name, got, want), abs(got - want) <= tol)


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


# ------------------------------------------------------------------ 1. the table of p. 165 and the zero of the scale
# p. 147 (35): Q = k (tau - kappa); tau from the zero of gaseous tension, kappa the absolute cold from the same point.
# p. 165: tau = 414.6 and 314.6; tau - kappa = 412.5 and 312.5; T = 140 and 40 above melting ice.
near("p. 165: 414.6 - 412.5 = 2.1 (kappa in the example, COMPUTED)", 414.6 - 412.5, 2.1, 1e-9)
near("p. 165: 314.6 - 312.5 = 2.1", 314.6 - 312.5, 2.1, 1e-9)
near("p. 165: 140 + 272.5 = 412.5", 140 + 272.5, 412.5, 1e-9)
near("p. 165: 40 + 272.5 = 312.5", 40 + 272.5, 312.5, 1e-9)
near("p. 165: 140 + 274.6 = 414.6 (zero of gaseous tension 274.6 below melting ice, COMPUTED)", 140 + 274.6, 414.6, 1e-9)
near("p. 165: 509.1 x 1389.6 = 707,445.36 (L1 in foot-pounds; 1389.6 = 772 x 9/5)", 509.1 * 1389.6, 707445.36, 0.005)
near("772 x 9/5 = 1389.6", 772 * 9 / 5, 1389.6, 1e-9)
near("p. 162: 1398 foot-pounds (specific heat of water in motive power) against 1389.6: ratio 1.0060", 1398 / 1389.6, 1.0060, 1e-4)
near("p. 149: 272.5 x 9/5 = 490.5 (the footnote gives 490 1/2 Fahrenheit)", 272.5 * 9 / 5, 490.5, 1e-9)
near("p. 165: 52.5 lb per sq in x 144 = 7560 against 7557 printed (rounding of 52.5)", 52.5 * 144, 7560, 1e-9)
near("p. 165: 1.065 x 144 = 153.4 against 153.34", 1.065 * 144, 153.36, 0.05)
tau1, tau2 = 412.5, 312.5
L1 = 707445.36
KL = 1398.0
dP2 = 8.2075      # p. 162, dP/dtau at 40 C, lb per sq ft per C
v = 0.017         # p. 162, cubic foot
v1p = 8.004       # p. 165, saturated steam at 140 C
v2p = 313.56      # p. 159 col. 4 and p. 162

# ------------------------------------------------------------------ 2. art. 43: (69) and (70), proof by the strips
# Premises: P1 the area of the indicator diagram is the work (p. 137, art. 21); P2 on an isothermal of the aggregate dtau = 0, so (40) gives
# Delta Phi = (dP/dtau) x width; P3 Phi is a function of the state of the aggregate and is constant along a curve of no transmission
# (p. 163: "mutatis mutandis"; Gap: not proved for an aggregate, the print asserts it); P4 dP/dtau > 0 (table, p. 159);
# P5 heat taken in along an isothermal = (tau - kappa) Delta Phi (first term of (40 A), from (13) H = integral Q dF and Phi = k F).
tau, tk = sp.symbols("tau kappa", positive=True)
t1, t2 = sp.symbols("tau1 tau2", positive=True)
DPhi, Lsym, dPdt, w = sp.symbols("DeltaPhi L1 dPdtau w", positive=True)
# strip between isotherms tau and tau - dtau: width w(tau) = DeltaPhi / (dP/dtau) (P2 + P3), height (dP/dtau) dtau, area = DeltaPhi dtau
area_strip = (DPhi / dPdt) * dPdt
chk("strip area = DeltaPhi per unit tau", zero(area_strip - DPhi))
E = sp.integrate(DPhi, (tau, t2, t1))     # area ABCD = integral of w dP = integral of w (dP/dtau) dtau
chk("(69) first form: E = (tau1 - tau2) DeltaPhi", zero(E - (t1 - t2) * DPhi))
L1expr = (t1 - tk) * DPhi                 # P5 at tau1
E2 = E.subs(DPhi, Lsym / (t1 - tk))
chk("(69) second form: E = (tau1 - tau2)/(tau1 - kappa) L1", zero(E2 - (t1 - t2) / (t1 - tk) * Lsym))
chk("(70): E / L1 = (tau1 - tau2)/(tau1 - kappa)", zero(E2 / Lsym - (t1 - t2) / (t1 - tk)))
# (60) as used on p. 164: v' - v = L / ((tau - kappa) dP/dtau). (67) + (60) gives (68).
vp_v, Lz = sp.symbols("vpv L", positive=True)
dP1, dP2s = sp.symbols("dP1 dP2", positive=True)
VcVd67 = dP1 * vp_v / dP2s                          # (67): V_C - V_D = (dP1/dtau)(v' - v) / (dP2/dtau)
VcVd68 = VcVd67.subs(vp_v, Lsym / ((t1 - tk) * dP1))
chk("(68) from (67) and (60)", zero(VcVd68 - Lsym / ((t1 - tk) * dP2s)))
chk("(60) is the same as L1 = (tau1 - kappa) DeltaPhi with DeltaPhi = (dP1/dtau)(v' - v) (66)",
    zero(((t1 - tk) * dP1 * Lsym / ((t1 - tk) * dP1)) - Lsym))

# ------------------------------------------------------------------ 3. (71), (72): the volumes V_D and V_C
# Premises: Phi of the liquid from (40) with dV = 0, f' = 0 and k = K_L constant (mean specific heat); the liquid volume v constant.
# On the compression DA Phi is constant (P3): Phi(D) = Phi_liq(tau2) + (dP2/dtau)(V_D - v) = Phi_liq(tau1) = Phi(A).
KLs, VD, vs, dP2x = sp.symbols("K_L V_D v dP2", positive=True)
philiq = lambda T: KLs * sp.log(T - tk)
VD_sol = sp.solve(sp.Eq(philiq(t2) + dP2x * (VD - vs), philiq(t1)), VD)[0]
chk("(71): V_D = v + K_L hyp log((tau1 - kappa)/(tau2 - kappa)) / (dP2/dtau)",
    zero(sp.expand_log(VD_sol - (vs + KLs * (sp.log(t1 - tk) - sp.log(t2 - tk)) / dP2x), force=True)))
VC72 = VD_sol + VcVd68.subs(dP2s, dP2x)
chk("(72): V_C = v + (1/(dP2/dtau)) { K_L hyp log + L1/(tau1 - kappa) }",
    zero(sp.expand_log(VC72 - (vs + (KLs * (sp.log(t1 - tk) - sp.log(t2 - tk)) + Lsym / (t1 - tk)) / dP2x), force=True)))

ln_ratio = math.log(tau1 / tau2)
near("COMPUTED: ln(412.5/312.5) = 0.27763", ln_ratio, 0.27763, 1e-5)
near("p. 162 printed 402.624 = 8.2075 x 49.055", 8.2075 * 49.055, 402.624, 0.01)
near("p. 162 printed 402.624 / 1398 = 0.288", 402.624 / 1398, 0.288, 1e-4)
near("COMPUTED: 1398 x ln(412.5/312.5) = 388.1", KL * ln_ratio, 388.13, 0.01)
near("p. 162: 49.055 + 0.017 = 49.072", 49.055 + 0.017, 49.072, 1e-9)
VD_print = v + 402.624 / dP2
VD_ln = v + KL * ln_ratio / dP2
near("p. 165 V_D = 49.1 (computed with the printed 402.624)", VD_print, 49.072, 0.001)
near("COMPUTED: V_D with the logarithm = 47.3", VD_ln, 47.31, 0.01)
VC_print = v + (402.624 + L1 / tau1) / dP2
VC_ln = v + (KL * ln_ratio + L1 / tau1) / dP2
near("L1/412.5 = 1715.0", L1 / tau1, 1715.02, 0.01)
near("p. 165 V_C = 258.1 against (72) with 402.624: 258.03", VC_print, 258.03, 0.005)
near("COMPUTED: V_C with the logarithm = 256.26", VC_ln, 256.26, 0.01)
chk("the printed V_C (258.1) is within 0.1 of the value with the printed 402.624 and 1.9 from the value with the logarithm",
    abs(258.1 - VC_print) < 0.1 and abs(258.1 - VC_ln) > 1.8)
near("p. 165: 258.1 / 8.004 = 32.25 (ratio of expansion)", 258.1 / v1p, 32.25, 0.005)
near("COMPUTED: V_C(log) / 8.004 = 32.02", VC_ln / v1p, 32.02, 0.01)

# ------------------------------------------------------------------ 4. the numbers 0.2424 and 171,484.75
near("p. 165: 100/412.5 = 0.2424 (exact 0.242424)", 100 / 412.5, 0.2424, 5e-5)
near("p. 165: 0.2424 x 707,445.36 = 171,484.75 (printed; 171,484.76 computed)", 0.2424 * L1, 171484.75, 0.02)
near("COMPUTED: (100/412.5) x 707,445.36 = 171,501.9 (unrounded)", 100 / 412.5 * L1, 171501.9, 0.1)
near("COMPUTED: 100/(140 + 274) = 0.2415 (zero of the Manual, art. 201; not printed in 1854)", 100 / 414, 0.2415, 5e-5)
near("0.2424 - 0.2415 = 0.0009", 0.2424 - 0.2415, 0.0009, 1e-9)
near("kappa = 0 (Mayer, p. 147 note) would give 100/414.6 = 0.2412 (COMPUTED)", 100 / 414.6, 0.2412, 5e-5)

# ------------------------------------------------------------------ 5. art. 41 area with 0.288 and with the logarithm
area_print = KL * (tau1 - tau2 * (1 + 0.288))
area_ln = KL * (tau1 - tau2 * (1 + ln_ratio))
near("p. 162: 1398 x (412.5 - 312.5 x 1.288) = 13,980", area_print, 13980, 1.0)
near("COMPUTED: with the logarithm 18,510 (18,509.6)", area_ln, 18510, 1.0)
near("ratio 18,510/13,980 = 1.324", area_ln / 13980, 1.324, 5e-4)
near("p. 162: 21,502 = 13,980 + 7,522", 13980 + 7522, 21502, 1e-9)
near("p. 162: P2 (V_B - v) = 153.34 x 49.055 = 7,522 (p. 162 prints P2; COMPUTED 7,522.1)", 153.34 * 49.055, 7522, 0.5)

# ------------------------------------------------------------------ 6. art. 45: the fraction liquefied, (73), (75), (76)
# (73): v2' - V_C = (1/(dP2/dtau)) { L2/(tau2-kappa) - L1/(tau1-kappa) - K_L hyp log }, with (74) L = a - b (tau - kappa).
a, b = sp.symbols("a b", positive=True)
L_of = lambda T: a - b * (T - tk)
expr73 = L_of(t2) / (t2 - tk) - L_of(t1) / (t1 - tk)
chk("(75): L2/(tau2 - kappa) - L1/(tau1 - kappa) = a (tau1 - tau2)/((tau1 - kappa)(tau2 - kappa)) when L = a - b (tau - kappa) (b cancels)",
    zero(expr73 - a * (t1 - t2) / ((t1 - tk) * (t2 - tk))))
# hyp log x < x - 1 for x > 1 (p. 166): proof f(x) = x - 1 - ln x, f(1) = 0, f'(x) = 1 - 1/x > 0 for x > 1.
xx = sp.symbols("x", positive=True)
chk("f(x) = x - 1 - ln x has f' = 1 - 1/x", zero(sp.diff(xx - 1 - sp.log(xx), xx) - (1 - 1 / xx)))
chk("f(1) = 0", (1 - 1 - sp.log(1)) == 0)
# with x = (tau1-kappa)/(tau2-kappa): x - 1 = (tau1 - tau2)/(tau2 - kappa)
chk("x - 1 = (tau1 - tau2)/(tau2 - kappa)", zero((t1 - tk) / (t2 - tk) - 1 - (t1 - t2) / (t2 - tk)))
# (75) minus K_L (tau1-tau2)/(tau2-kappa) ... (75) > (tau1-tau2)/(tau2-kappa) { a/(tau1-kappa) - K_L }
chk("(75) bound: a(t1-t2)/((t1-k)(t2-k)) - K_L (t1-t2)/(t2-k) = ((t1-t2)/(t2-k)) (a/(t1-k) - K_L)",
    zero(a * (t1 - t2) / ((t1 - tk) * (t2 - tk)) - KLs * (t1 - t2) / (t2 - tk) - (t1 - t2) / (t2 - tk) * (a / (t1 - tk) - KLs)))
near("p. 166: a = 796 x 1389.6 = 1,106,122 (K_W = 1389.6)", 796 * 1389.6, 1106122, 1.0)
near("p. 166: b = 0.695 x 1389.6 = 965.772", 0.695 * 1389.6, 965.772, 0.001)
near("p. 166: 796 - 272.5 = 523.5 (the limit of (75 A))", 796 - 272.5, 523.5, 1e-9)
n_print = (313.56 - 258.1) / (313.56 - 0.016)
near("p. 166: n = 55.46/313.544 = 0.177", n_print, 0.177, 5e-4)
n_ln = (313.56 - VC_ln) / (313.56 - 0.016)
near("COMPUTED: n with V_C of the logarithm = 0.183", n_ln, 0.1827, 5e-4)
near("p. 166: 313.56 - 0.016 = 313.544", 313.56 - 0.016, 313.544, 1e-9)

# (73) from (60) at tau2 and (72): v2' = v + L2/((tau2 - kappa) dP2/dtau); v2' - V_C = (1/dP2){L2/(t2-k) - L1/(t1-k) - K_L ln}
L2s = sp.symbols("L2", positive=True)
v2p_sym = vs + L2s / ((t2 - tk) * dP2x)
chk("(73): v2' - V_C from (60) at tau2 and (72)",
    zero(sp.expand_log(v2p_sym - VC72.subs(dP2x, dP2x) - (L2s / (t2 - tk) - Lsym / (t1 - tk) - KLs * (sp.log(t1 - tk) - sp.log(t2 - tk))) / dP2x, force=True)))
# (76): the aggregate of n lb liquid (volume v) and 1 - n lb vapour (volume v2') has volume V_C = n v + (1 - n) v2'
nn, v2s, VCs = sp.symbols("n v2p V_C")
chk("(76): n = (v2' - V_C)/(v2' - v)", zero(sp.solve(sp.Eq(VCs, nn * vs + (1 - nn) * v2s), nn)[0] - (v2s - VCs) / (v2s - vs)))
near("p. 166: 6,000,000 / 847,245 = 7.08 ('about seven times its weight of water', p. 170)", 6e6 / 847245, 7.08, 0.005)
near("p. 166: a/(tau1 - kappa) at tau1 - kappa = 412.5: 1,106,122/412.5 = 2681.5, above K_L = 1398", 1106122 / 412.5, 2681.5, 0.1)
chk("(75 A) holds at 412.5 (a/(tau1 - kappa) > K_L)", 1106122 / 412.5 > 1398)
near("p. 162: 13,980/139,800 = 0.1000 (the 'one-tenth' of p. 162)", 13980 / 139800, 0.1, 1e-9)
near("COMPUTED: 18,510/139,800 = 0.1324 with the logarithm", 18509.6 / 139800, 0.1324, 5e-5)
near("p. 162: 312.5 x 1.288 = 402.5 (so 412.5 - 402.5 = 10.0 with the printed 0.288)", 312.5 * 1.288, 402.5, 1e-9)
near("p. 162: 49.072 / 313.56 = 0.1565, 'somewhat less than one-sixth' (1/6 = 0.1667)", 49.072 / 313.56, 0.1565, 5e-4)
near("COMPUTED: 47.31 / 313.56 = 0.1509 with the logarithm", VD_ln / 313.56, 0.1509, 5e-4)
# (78): the area ADE = integral over tau of K_L ln((tau1-k)/(tau-k)) dtau (the strip width (V_AM - v) times dP = K_L ln dtau)
uu, u1s, u2s = sp.symbols("u u1 u2", positive=True)
area78 = sp.integrate(sp.log(u1s) - sp.log(uu), (uu, u2s, u1s))
chk("(78): integral of ln(u1/u) du from u2 to u1 = u1 - u2 (1 + ln(u1/u2))",
    zero(sp.expand_log(area78 - (u1s - u2s * (1 + sp.log(u1s) - sp.log(u2s))), force=True)))
# (79) by hand: eff - r = K_L [ (tau1 - tau2) - (tau2 - k) ln - r (tau1 - tau2) ] / X, and (tau1-tau2)(1 - r) = (tau2 - k) r
rr = (t1 - t2) / (t1 - tk)
chk("hand step: (t1-t2)(1 - r) = (t2-k) r", zero((t1 - t2) * (1 - rr) - (t2 - tk) * rr))

# ------------------------------------------------------------------ 7. art. 46: (77), (78), (79)
Lh, KLh, T1, T2, K = sp.symbols("L1 K_L tau1 tau2 kappa", positive=True)
heat = Lh + KLh * (T1 - T2)                                           # (77)
areaABCD = (T1 - T2) / (T1 - K) * Lh                                  # art. 43
areaADE = KLh * ((T1 - K) - (T2 - K) * (1 + sp.log((T1 - K) / (T2 - K))))   # (78)
eff = (areaABCD + areaADE) / heat
form79 = (T1 - T2) / (T1 - K) - KLh * (T2 - K) * (sp.log((T1 - K) / (T2 - K)) - (T1 - T2) / (T1 - K)) / heat
chk("(79) follows from (77), (78) and (69): power/heat = (t1-t2)/(t1-k) - K_L (t2-k){ln - (t1-t2)/(t1-k)}/(L1 + K_L (t1-t2))",
    zero(sp.expand_log(eff - form79, force=True)))
near("p. 167: 707,445.36 + 139,800.00 = 847,245.36", 707445.36 + 139800.00, 847245.36, 1e-6)
near("p. 167: 1398 x 100 = 139,800", 1398 * 100, 139800, 1e-9)
near("p. 168: 171,484.75 + 13,980.00 = 185,464.75 (total printed)", 171484.75 + 13980.00, 185464.75, 1e-6)
near("p. 168: the efficiency line prints 185,484.75; the total printed is 185,464.75; difference 20", 185484.75 - 185464.75, 20.0, 1e-9)
near("p. 168: 185,464.75/847,245.36 = 0.2189", 185464.75 / 847245.36, 0.2189, 5e-5)
near("p. 168: 185,484.75/847,245.36 = 0.2189 (also)", 185484.75 / 847245.36, 0.2189, 5e-5)
near("p. 168: 0.2424 - 0.2189 = 0.0235", 0.2424 - 0.2189, 0.0235, 1e-9)
f79 = lambda lg: 100 / 412.5 - KL * 312.5 * (lg - 100 / 412.5) / 847245.36
near("(79) with the printed 0.288 = 0.2189", f79(0.288), 0.2189, 5e-5)
near("COMPUTED (79) with the logarithm = 0.2243", f79(ln_ratio), 0.2243, 5e-5)
near("COMPUTED: loss of efficiency with the logarithm = 0.0182", 100 / 412.5 - f79(ln_ratio), 0.0182, 5e-5)
near("p. 168: 'about one-tenth part': 0.0235/0.2424 = 0.097", 0.0235 / 0.2424, 0.097, 5e-4)

# the areas of art. 47 recomputed from (19.125) and (19.152): ABGL = (tau1 - tauG)/(tau1 - kappa) L1 with tauG - kappa = 372.5 (100 C);
# ALH = K_L {(tau1 - kappa) - (tauG - kappa)(1 + ln((tau1 - kappa)/(tauG - kappa)))} with K_L = 1409 (mean, 100 to 140 C, p. 169)
uG = 372.5
ABGL = L1 * (tau1 - uG) / tau1
ALH1409 = 1409 * (tau1 - uG * (1 + math.log(tau1 / uG)))
ALH1398 = 1398 * (tau1 - uG * (1 + math.log(tau1 / uG)))
print("ABGL computed:", round(ABGL, 2), " ALH with 1409:", round(ALH1409, 2), " ALH with 1398:", round(ALH1398, 2))
near("p. 169: ABGL = 40/412.5 x 707,445.36 = 68,601 (printed 68,601)", ABGL, 68601, 0.5)
near("p. 169: ALH computed with K_L = 1409 is 2,825.5 against the printed 2,818 (FLAG: difference 7.5, 0.27 per cent)", ALH1409, 2825.48, 0.01)
near("FLAG size: 2,825.48 - 2,818 = 7.48", ALH1409 - 2818, 7.48, 0.01)
VG_v = (L1 / tau1 + 1409 * math.log(tau1 / uG)) / 75.617     # (72) at the end of the expansion, p. 169: dP/dtau = 75.617 at 100 C
near("p. 169/170: V_G - v = {L1/412.5 + 1409 ln(412.5/372.5)}/75.617 = 24.58 (printed 24.58)", VG_v, 24.58, 0.01)
tot_book = ALH1409 + ABGL + 1963.06 * VG_v
print("total with the book's ALH:", round(tot_book, 1), " efficiency:", round(tot_book / 847245.36, 5))
near("COMPUTED: total with the recomputed ALH, ABGL and HGKE = 119,680", tot_book, 119680, 2.0)
near("COMPUTED: 119,680/847,245.36 = 0.14126, which rounds to the printed 0.1413", tot_book / 847245.36, 0.14126, 5e-6)
near("p. 170: HE = P2 - P3 = 2116.4 - 153.34 = 1963.06 (printed 1963)", 2116.4 - 153.34, 1963.06, 1e-9)
near("p. 169: (V_G - v) = 24.60 - 0.017 = 24.583 against the printed 24.58", 24.60 - 0.017, 24.583, 1e-9)

# ------------------------------------------------------------------ 8. art. 47 and the table of p. 171 (incomplete expansion to 100 C)
near("p. 169: 2818 + 68,601 + 48,250 = 119,669", 2818 + 68601 + 48250, 119669, 1e-9)
near("p. 169: 1963 x 24.58 = 48,250.5 (printed 48,250)", 1963 * 24.58, 48250.5, 0.1)
near("p. 170: 119,669/847,245 = 0.14124 (printed 0.1413)", 119669 / 847245, 0.14124, 5e-5)
near("0.1413 - 0.14124 = 0.00006 (printed minus computed)", 0.1413 - 119669 / 847245, 0.00006, 1e-5)
near("p. 170: 0.2189 - 0.1413 = 0.0776", 0.2189 - 0.1413, 0.0776, 1e-9)
near("p. 170: 24.60/8.004 = 3.07", 24.60 / 8.004, 3.07, 0.005)
near("p. 170: 24.60/8.4204 = 2.921", 24.60 / 8.4204, 2.921, 0.0005)
near("p. 170: 63,633 x 1.98 = 125,993", 63633 * 1.98, 125993, 1.0)
near("p. 170: 153.34 x 24.6 = 3,772", 153.34 * 24.6, 3772, 0.5)
near("p. 170: 125,993 - 3,772 = 122,221", 125993 - 3772, 122221, 1e-9)
near("p. 170: 'one forty-seventh': 122,221/119,669 - 1 = 1/46.9", 122221 / 119669 - 1, 1 / 47, 5e-4)
near("p. 171: 0.2424 x 6,000,000 = 1,454,400", 0.2424 * 6e6, 1454400, 1e-6)
near("p. 171: 0.0235 x 6,000,000 = 141,000", 0.0235 * 6e6, 141000, 1e-6)
near("p. 171: 0.0776 x 6,000,000 = 465,600", 0.0776 * 6e6, 465600, 1e-6)
near("p. 171: 141,000 + 465,600 = 606,600 and 0.0235 + 0.0776 = 0.1011", 0.0235 + 0.0776, 0.1011, 1e-9)
near("p. 171: 1,454,400 - 606,600 = 847,800 and 0.2424 - 0.1011 = 0.1413", 0.2424 - 0.1011, 0.1413, 1e-9)
near("p. 171: 0.1413 x 6,000,000 = 847,800", 0.1413 * 6e6, 847800, 1e-6)
near("COMPUTED: 33,000 x 60 = 1,980,000 foot-pounds per horse-power-hour (not printed)", 33000 * 60, 1980000, 1e-9)
near("p. 171: 1,980,000/847,800 = 2.34 (lb of coal per indicated horse-power per hour)", 1980000 / 847800, 2.34, 0.005)
near("p. 171: 100/412.5 uses 140 - 40 = 100 and 140 + 272.5; the table prints (140 - 40)/(140 + 272.5)", (140 - 40) / (140 + 272.5), 0.2424, 5e-5)

# ------------------------------------------------------------------ 9. p. 159: the table of computed volumes, column 6 = column 5 / column 4
rows = [(-20, 15757, 15718, 39, 0.0025), (0, 3390.4, 3377.2, 13.2, 0.0039), (20, 936.81, 934.50, 2.31, 0.0025),
        (40, 314.88, 313.56, 1.32, 0.0042), (60, 123.65, 122.63, 1.02, 0.0083), (80, 55.05, 54.19, 0.86, 0.0158),
        (100, 27.166, 26.478, 0.688, 0.0260), (120, 14.596, 14.076, 0.520, 0.0369), (140, 8.420, 8.004, 0.416, 0.0502),
        (160, 5.158, 4.838, 0.320, 0.0661), (180, 3.326, 3.071, 0.255, 0.0830), (200, 2.241, 2.033, 0.208, 0.1023),
        (220, 1.568, 1.396, 0.172, 0.1232), (240, 1.134, 0.990, 0.144, 0.1455), (260, 0.843, 0.722, 0.121, 0.1676)]
bad = []
for T, c3, c4, c5, c6 in rows:
    q = c5 / c4
    if abs(q - c6) > 0.00051:
        bad.append((T, c6, round(q, 4)))
print("p. 159, column 6 against column 5 / column 4, rows that differ by more than 0.0005:", bad)
chk("p. 159: only the row 140 C (0.0502 against 0.0520) differs by more than 0.0005", [x[0] for x in bad] == [140])
near("p. 159: 0.416/8.004 = 0.0520 (printed 0.0502)", 0.416 / 8.004, 0.0520, 5e-5)
near("p. 159: col. 3 - col. 4 at 140 C: 8.420 - 8.004 = 0.416", 8.420 - 8.004, 0.416, 1e-9)

# ------------------------------------------------------------------ 10. days
d = lambda y, m, dd: dt.date(y, m, dd)
chk("Mon 5 Dec 1853", d(1853, 12, 5).weekday() == 0)
chk("Thu 19 Jan 1854", d(1854, 1, 19).weekday() == 3)
near("5 Dec 1853 to 19 Jan 1854 = 45 days", (d(1854, 1, 19) - d(1853, 12, 5)).days, 45, 0)

chk("Mon 4 Feb 1850 (section 19.1: Rankine's first paper read at Edinburgh)", d(1850, 2, 4).weekday() == 0)
print("4 Feb 1850 to 19 Jan 1854:", (d(1854, 1, 19) - d(1850, 2, 4)).days, "days; years:", round((d(1854, 1, 19) - d(1850, 2, 4)).days / 365.2425, 3))
chk("4 Feb 1850 to 19 Jan 1854 is 1445 days, 3.956 years ('about four years since')", (d(1854, 1, 19) - d(1850, 2, 4)).days == 1445)
chk("9 June 1853 to 19 Jan 1854 = 224 days", (d(1854, 1, 19) - d(1853, 6, 9)).days == 224)
chk("Thu 9 June 1853", d(1853, 6, 9).weekday() == 3)
print("checks:", N)
if FAILS:
    print("FAILS:", FAILS)
    raise SystemExit(1)
print("PASS")
