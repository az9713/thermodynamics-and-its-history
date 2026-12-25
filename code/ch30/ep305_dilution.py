#!/usr/bin/env python3
"""Numbers of section 30.5: the dilution law of 1888. Run: python -X utf8 ep305_dilution.py"""
from math import sqrt, pi, exp

bad = []
def chk(name, got, want, tol):
    ok = abs(got - want) <= tol
    print(("ok  " if ok else "BAD ") + f"{name}: {got:.6g} (text {want})")
    if not ok:
        bad.append(name)

# Ostwald, Zeitschrift 2, pp. 278-279: (v, mu, m per cent, printed C); printed C = m%^2/((1-m) v)
T = {
 "acetic": (360, [(4,2.566,.712,.1277),(8,3.663,1.018,.1306),(16,5.184,1.440,.1315),(32,7.271,2.020,.1289),(64,10.24,2.840,.1298),(128,14.36,3.983,.1292),(256,20.13,5.588,.1292),(512,28.13,7.810,.1295),(1024,39.28,10.91,.1305)]),
 "angelic": (350, [(32,13.98,3.995,.519),(64,19.48,5.564,.511),(128,27.36,7.808,.522),(256,37.95,10.84,.514),(512,52.46,14.98,.512),(1024,71.88,20.54,.519),(2048,97.21,27.78,.521)]),
 "chloroisocrotonic": (360, [(16,52.33,14.52,15.42),(32,71.58,19.88,15.37),(64,96.48,26.78,15.31),(128,127.9,35.47,15.25),(256,166.1,46.06,15.37),(512,208.5,57.80,15.47),(1024,252.1,69.32,15.30)]),
 "oxysalicylic": (350, [(64,84.06,24.00,11.85),(128,112.3,32.07,11.82),(256,146.7,41.86,11.78),(512,186.4,53.13,11.77),(1024,227.9,65.14,11.88),(2048,260.2,76.10,11.86)]),
}
C_of = lambda pct, v: pct**2 / ((1 - pct/100) * v)
means, devs = {}, {}
for name, (mu_inf, rows) in T.items():
    cs = [r[3] for r in rows]
    mean = sum(cs)/len(cs)
    means[name] = mean
    devs[name] = max(abs(c-mean)/mean for c in cs)*100
    print(name, "n", len(rows), "mean C", round(mean,4), "max dev %", round(devs[name],2), "K mol/L", f"{mean*1e-4:.3g}",
          "v range", rows[0][0], rows[-1][0], "m range %", rows[0][2], rows[-1][2])
    for v, mu, m, c in rows:
        r = C_of(m, v)
        if abs(r-c)/c > 0.004 or abs(100*mu/mu_inf - m)/m > 0.004:
            print(f"    {name} v={v}: printed m {m}, 100mu/mu_inf {100*mu/mu_inf:.3f}; printed C {c}, C from m {r:.4f}, C from mu {C_of(100*mu/mu_inf,v):.4f}")
chk("acetic mean C", means["acetic"], 0.1297, 5e-5)
chk("acetic max dev %", devs["acetic"], 1.5, 0.06)
chk("angelic max dev %", devs["angelic"], 1.1, 0.06)
chk("chloroisocrotonic max dev %", devs["chloroisocrotonic"], 0.7, 0.06)
chk("oxysalicylic max dev %", devs["oxysalicylic"], 0.5, 0.06)
chk("K acetic 1e-5", means["acetic"]*1e-4*1e5, 1.297, 5e-4)
chk("K ratio strongest/weakest", means["chloroisocrotonic"]/means["acetic"], 118, 1)
chk("acetic C range factor of v", 1024/4, 256, 0)
chk("acetic mu ratio 4->16", 5.184/2.566, 2.020, 5e-4)
chk("acetic mu ratio 256->1024", 39.28/20.13, 1.951, 5e-4)
# misprint check, oxysalicylic v=2048
chk("oxysalicylic m from mu 260.2", 100*260.2/350, 74.34, 0.005)
chk("mu needed for m=76.10", 76.10*350/100, 266.35, 0.01)
chk("oxysalicylic C from m=76.10", C_of(76.10,2048), 11.86, 0.03)
chk("oxysalicylic C from m=74.34", C_of(74.34,2048), 10.52, 0.01)
chk("chloroisocrotonic 100mu/360 at v=1024", 100*252.1/360, 70.03, 0.005)
for name, v, from_mu in (("chloroisocrotonic",1024,100*252.1/360),("oxysalicylic",2048,100*260.2/350)):
    cs = [C_of(from_mu, v) if r[0]==v else r[3] for r in T[name][1]]
    m_ = sum(cs)/len(cs); print(f"  {name} with C from mu: max dev {max(abs(c-m_)/m_ for c in cs)*100:.2f} %")
chk("chloroisocrotonic mu needed for m=69.32", .6932*360, 249.55, 0.01)

# butyric (v, mu, C, v-b, mu*y, C') p. 282, mu_inf = 360
B = [(2,1.726,.1152,1.9,1.940,.1538),(4,2.648,.1359,3.9,2.794,.1554),(8,3.870,.1475,7.9,3.965,.1549),(16,5.554,.1509,15.9,5.628,.1557),(32,7.874,.1530,31.9,7.922,.1551),(64,11.16,.1545,63.9,11.20,.1560),(128,15.67,.1541,127.9,15.68,.1550),(256,22.06,.1560,255.9,22.06,.1560),(512,30.73,.1558,511.9,30.73,.1558),(1024,42.40,.1535,1023.9,42.40,.1535)]
C1 = [C_of(100*mu/360, v) for v, mu, *_ in B]
C2 = [C_of(100*my/360, vb) for v, mu, c, vb, my, cp in B]
for (v, mu, c, vb, my, cp), a, b in zip(B, C1, C2):
    print(f"  butyric v={v}: C printed {c} re {a:.4f}; corrected printed {cp} re {b:.4f}")
spread = lambda xs: (max(xs)-min(xs))/(sum(xs)/len(xs))*100
printed_C = [r[2] for r in B]; printed_Cp = [r[5] for r in B]
chk("butyric uncorrected C at v=2", printed_C[0], .1152, 0)
chk("butyric uncorrected shortfall at v=2 vs mean v>=32 %", (1-printed_C[0]/(sum(printed_C[4:])/6))*100, 25.5, 0.1)
chk("butyric corrected spread all ten %", spread(printed_Cp), 1.6, 0.05)
chk("butyric corrected mean", sum(printed_Cp)/10, .1551, 5e-5)
chk("butyric uncorrected spread v>=32 %", spread(printed_C[4:]), 1.9, 0.05)
chk("butyric recomputed largest |diff| %", max(abs(b-c)/c for b,(_,_,_,_,_,c) in zip(C2,B))*100, 0.29, 0.01)
chk("friction product v=4", 2.648*1.056, 2.796, 5e-4)
chk("friction product v=8", 3.870*1.026, 3.971, 5e-4)
chk("friction product v=2", 1.726*1.124, 1.940, 5e-4)

chk("butyric C'/C at v=2", .1538/.1152, 1.335, 0.001)
chk("friction part (1.124^2)", 1.124**2, 1.263, 0.001)
chk("volume part 2/1.9", 2/1.9, 1.053, 0.001)
chk("moles of ions for 1e-8 C", 1e-8/96485.33, 1.04e-13, 0.005e-13)

# error of C (Ostwald p. 280)
F = lambda a: a*a/(1-a)
chk("factor (2-m)/(1-m) at .90", 1.10/0.10, 11, 1e-9)
chk("factor at .95", 1.05/0.05, 21, 1e-9)
chk("+1% at .90", (F(.909)/F(.90)-1)*100, 12.1, 0.05)
chk("+1% at .95", (F(.9595)/F(.95)-1)*100, 25.9, 0.05)
chk("-1% at .90", (1-F(.891)/F(.90))*100, 10.1, 0.05)
chk("-1% at .95", (1-F(.9405)/F(.95))*100, 17.6, 0.05)

e_, eps0_, kB_, NA, T25, er_ = 1.602176634e-19, 8.8541878128e-12, 1.380649e-23, 6.02214076e23, 298.15, 78.4
lB = e_*e_/(4*pi*eps0_*er_*kB_*T25)

# existence, limits
def alpha_of(k):               # k = K c0/c ; binary
    return (-k + sqrt(k*k + 4*k))/2
K = means["acetic"]*1e-4
for c in (1e-1,1e-3,1e-5,1e-7,1e-12):
    a = alpha_of(K/c); print(f"  c={c:g} alpha={a:.6f} residual={a*a*c/(1-a)/K-1:.1e} sqrt-law/alpha={sqrt(K/c)/a:.4f}")
chk("alpha at c=1e-12 -> 1", alpha_of(K/1e-12), 1, 1e-6)
chk("sqrt law sqrt(K c0/c) -> alpha sqrt(c) at c=1", alpha_of(K)/sqrt(K), 1, 2e-3)
chk("c for alpha=0.9, acetic, mol/L", K*0.1/0.81, 1.60e-6, 5e-9)
chk("its v in 1e5 L", 1/(K*0.1/0.81)/1e5, 6.25, 0.01)
chk("sqrt excess at alpha=.00712 %", (1/sqrt(1-.00712)-1)*100, 0.36, 0.005)
chk("sqrt excess at alpha=.109 %", (1/sqrt(1-.1091)-1)*100, 5.9, 0.05)
chk("sqrt excess at alpha=.693 %", (1/sqrt(1-.6932)-1)*100, 80.5, 0.1)

# Planck Feb 1888: i = 1 + (sqrt(1+2kP)-1)/(kP) satisfies alpha^2 (kP/2) = 1 - alpha
for x in (0.01, 1, 30):
    a = (sqrt(1+2*x)-1)/x
    chk(f"Planck root, kP={x}", a*a*x/2 - (1-a), 0, 1e-12)

# Planck April: g-fold polymer solvent leaves n*q unchanged
n, q = 55.5, 6.01e3
for g in (2, 3, 7): chk(f"n q at g={g}", (n/g)*(g*q), n*q, 1e-6)

# Arrhenius June 1888, NaCl: (c mol/L, i calc from conductivity, i observed)
NaCl = [(0.0467,1.88,2.00),(0.117,1.84,1.93),(0.194,1.82,1.87),(0.324,1.79,1.86),(0.539,1.74,1.85)]
def Kbin(al, c): return al*al*c/(1-al)
for scale in (1.0, 1.05, 1/1.05):
    ks = [Kbin((i-1)/scale, c) for c, i, _ in NaCl]
    print("  NaCl K, limit scaled by", round(scale,3), [round(k,3) for k in ks], "factor", round(max(ks)/min(ks),2))
ks = [Kbin(i-1, c) for c, i, _ in NaCl]
chk("NaCl K first", ks[0], 0.30, 0.005)
chk("NaCl K last", ks[-1], 1.14, 0.01)
chk("NaCl K factor", ks[-1]/ks[0], 3.8, 0.05)
for s, want in ((1.05, 4.5), (1/1.05, 2.8)):
    k2 = [Kbin((i-1)/s, c) for c, i, _ in NaCl]; chk(f"NaCl factor, limit x{s:.3f}", k2[-1]/k2[0], want, 0.06)
chk("error factor at alpha .88", (2-.88)/(1-.88), 9.3, 0.05)
chk("error factor at alpha .74", (2-.74)/(1-.74), 4.8, 0.05)

# NaCl with the limit free: does the two-constant law fit the five values?
al = [(c, i-1) for c, i, _ in NaCl]
fits = []
for j in range(8000, 11000):
    s_ = j/10000
    if max(a for c, a in al)/s_ >= 1: continue
    ks_ = [Kbin(a/s_, c) for c, a in al]; fits.append((max(ks_)/min(ks_), s_))
fac, s_ = min(fits)
chk("NaCl smallest spread factor with free limit", fac, 1.34, 0.01)
chk("at limit factor", s_, 0.90, 0.001)
q, s2, K2, res = min(((sum(r*r for r in rr), sc, Kf, rr) for sc in [j/10000 for j in range(8500,9300)] for Kf in [j/200 for j in range(200,800)]
                    for rr in [[sc*alpha_of(Kf/c)-a for c, a in al]]), key=lambda t: t[0])
chk("least-squares limit factor", s2, 0.8915, 0.00001)
chk("least-squares K", K2, 2.16, 0.0001)
chk("least-squares largest residual in i", max(map(abs, res)), 0.00783, 0.000005)
assert max(map(abs, res)) < 0.008
rounded_fit = [abs(0.89*alpha_of(2.2/c)-a) for c,a in al]
chk("maximum after rounding both parameters", max(rounded_fit), 0.00813, 0.000005)
chk("fit: conductivity rise from 0.047 M to zero %", (1/alpha_of(K2/0.0467)-1)*100, 2.1, 0.1)
chk("Arrhenius's limit: rise from 0.047 M %", (1/0.88-1)*100, 14, 0.5)

# other numbers of the text
chk("acetic: 1/1024 M over c(alpha=.9)", (1/1024)/(K*0.1/0.81), 610, 1)
chk("moles split fraction: 1e-13 mol in 0.1 L of 0.1 M", 1e-13/0.01, 1e-11, 1e-13)
tau = 78.4*8.8541878e-14/(1e-6*0.1/1000*150*1)   # eps/kappa, s; kappa = alpha c Lambda0
chk("relaxation time at alpha=1e-6, ms", tau*1e3, 0.46, 0.005)
for c, want in ((0.047, 1.4), (0.539, 0.41)):
    chk(f"screening length at {c} M, nm", 1e9/sqrt(8*pi*lB*c*1000*NA), want, 0.01)

chk("water H+ share at c(alpha=.9) %", 100*1e-7/(0.9*K*0.1/0.81), 7, 0.1)
chk("1 per cent of acetic lowering 0.268", 0.01*0.268, 0.0027, 0.00005)
m_ox = [C_of(100*260.2/350, 2048) if r[0]==2048 else r[3] for r in T["oxysalicylic"][1]]
chk("oxysalicylic largest departure, C from mu", max(abs(c-sum(m_ox)/6)/(sum(m_ox)/6) for c in m_ox)*100, 9.35, 0.004)

# freezing-point means, pp. 502-503 (printed)
chk("new/old mean error", 6.5/22.5, 0.29, 0.005)
chk("A2/old", 7.2/22.5, 0.32, 0.005)
chk("plain averages ratio", 5.7/15.5, 0.37, 0.005)

# van 't Hoff and Reicher
vh = lambda lk, v: alpha_of(10**(lk-10)*v)
chk("acetic 14.1 K 1e-5", 10**(5.25-10)*1e5, 1.778, 0.001)
chk("acetic 19.1 K 1e-5", 10**(5.337-10)*1e5, 2.17, 0.005)
chk("formic K 1e-4", 10**(6.296-10)*1e4, 1.98, 0.005)
chk("chloroacetic K 1e-3", 10**(7.2-10)*1e3, 1.58, 0.005)
chk("acetic v=15000 computed %", 100*vh(5.25,15000), 40.0, 0.06)
chk("acetic 14.1 v=15.9 K from obs", Kbin(.0166,1/15.9)*1e5, 1.76, 0.005)
chk("chloroacetic v=20700 K from obs 1e-3", Kbin(.963,1/20700)*1e3, 1.21, 0.005)
chk("its shortfall %", (1-Kbin(.963,1/20700)/10**(7.2-10))*100, 24, 0.6)
chk("factor at .963", (2-.963)/(1-.963), 28, 0.1)
chk("ratio vH/Ostwald K", 1.778/1.297, 1.37, 0.005)
chk("(360/316)^2", (360/316)**2, 1.30, 0.005)
chk("Ostwald mu/vH mu at v=16", 5.184/5.26, 0.986, 0.001)

# Coulomb lengths, water 25 C (modern constants)
e, eps0, kB, NA, T25, er = 1.602176634e-19, 8.8541878128e-12, 1.380649e-23, 6.02214076e23, 298.15, 78.4
lB = e*e/(4*pi*eps0*er*kB*T25)
chk("Bjerrum length nm", lB*1e9, 0.715, 0.001)
for c, want in ((0.001, 9.6), (0.01, 3.0), (0.1, 0.96)):
    lD = 1/sqrt(8*pi*lB*c*1000*NA)
    chk(f"screening length at {c} M, nm", lD*1e9, want, 0.05)

# worked exercise
a = alpha_of(1.78e-3)
chk("exercise alpha", a, 0.0413, 5e-5)
chk("exercise sqrt rule", sqrt(1.78e-3), 0.0422, 5e-5)
chk("exercise sqrt ratio", sqrt(1.78e-3)/a, 1.021, 5e-4)
chk("exercise c at alpha .5", 2*1.78e-5, 3.56e-5, 1e-9)
chk("exercise factor", (2-a)/(1-a), 2.04, 0.005)

# review repair: butyric entry at 8 liters, Amsterdam limit at 25 C, size of a 1 per cent error in alpha
chk("butyric C at v=8 from mu 3.870", C_of(100*3.870/360, 8), 0.1460, 5e-5)
chk("its distance from printed 0.1475 %", (0.1475/C_of(100*3.870/360, 8)-1)*100, 1.0, 0.05)
chk("Amsterdam limit carried to 25 C", 316+(335-316)*(25-14.1)/5, 357, 0.5)
chk("1 per cent of the smallest alpha of the NaCl rows", 0.01*(NaCl[-1][1]-1), 0.0074, 5e-5)
chk("1 per cent of the largest alpha of the NaCl rows", 0.01*(NaCl[0][1]-1), 0.0088, 5e-5)
print("FAIL " + str(bad) if bad else "PASS")
