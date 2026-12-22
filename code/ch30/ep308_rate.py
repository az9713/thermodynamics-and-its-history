# Numbers of section 30.8 (Hood 1885, Arrhenius 1889, exchange of 1892). Standard library only.
import math
C = 273.0                      # T = theta + 273, as his printed columns require
def T(t): return t + C
def rms(v): return math.sqrt(sum(x*x for x in v)/len(v))
def line(x, y):                # least squares y = a + b x, equal weights
    mx, my = sum(x)/len(x), sum(y)/len(y)
    sxx = sum((u-mx)**2 for u in x)
    b = sum((u-mx)*(v-my) for u, v in zip(x, y))/sxx
    a = my - b*mx
    res = [v-a-b*u for u, v in zip(x, y)]
    se = math.sqrt(sum(r*r for r in res)/(len(x)-2)/sxx)
    return a, b, se, rms(res)

# Hood, Table II, p. 327: all 19 temperatures, rate b10/b(theta)
HT = [10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,28,30,32]
HR = [1.00,1.10,1.21,1.33,1.46,1.62,1.73,1.92,2.11,2.29,2.51,2.73,2.96,3.32,3.59,3.83,5.08,6.04,7.15]
Hb = {10:3327.8, 32:465.3, 20:1325.4}
assert abs(Hb[10]/Hb[20]-2.51) < 0.005 and abs(Hb[10]/Hb[32]-7.15) < 0.005
def rms_of(f, ts, rs): return rms([math.log(r/f(t)) for t, r in zip(ts, rs)])
hood_f = lambda t: 1.093**(t-10)
arr1 = lambda t: 1.46*math.exp(7695*(t-14)/(T(14)*T(t)))
used = [10,12,14,16,18,20,22,24,28,30,32]
UR = [HR[HT.index(t)] for t in used]
print("Hood omitted by Arrhenius:", [t for t in HT if t not in used])
for name, ts, rs in (("19 rows", HT, HR), ("11 rows", used, UR)):
    y = [math.log(r) for r in rs]
    _, b, se, r1 = line([1/T(t) for t in ts], y)
    _, b2, _, r2 = line([float(t) for t in ts], y)
    print(f"{name}: anchored (1) rms {rms_of(arr1,ts,rs):.4f}, anchored Hood {rms_of(hood_f,ts,rs):.4f}; "
          f"least squares: A={-b:.0f}+-{se:.0f} rms {r1:.4f}; exp in theta factor {math.exp(b2):.4f} rms {r2:.4f}")
# how much the two shapes differ on these 19 temperatures: fit exp(theta) to exact values of (1)
_, _, _, gap = line([float(t) for t in HT], [math.log(arr1(t)) for t in HT])
print(f"shape difference (1) vs exp in theta on Hood's temperatures, rms ln: {gap:.4f}")
Tm, h = T(21), 11.0
print(f"second-order estimate: chord {7695*h*h/Tm**3:.4f}, rms about best line {7695*h*h*math.sqrt(4/45)/Tm**3:.4f}")

# The eight tables: name, anchors, t0, k0, A printed, rows (t, observed, experimenter's formula or None)
def W(t): return 521.4/(62.5-t) - 7.5
S = [
 ("1 Hood",(14,28),14,1.46,7695,[(t,r) for t,r in zip(used,UR)]),
 ("2 Warder",(7.2,34.0),7.2,1.92,5579,[(3.6,1.42),(5.5,1.68),(7.2,1.92),(11.0,2.56),(12.7,2.87),(19.3,4.57),(20.9,4.99),(23.6,6.01),(27.0,7.24),(28.4,8.03),(30.4,8.88),(32.9,9.87),(34.0,10.92),(35.0,11.69),(37.7,13.41)]),
 ("3a Urech",(10,30),10,0.217,12800,[(1,0.0434),(10,0.217),(20,1.00),(30,4.3),(40,14.6)]),
 ("3b Spohr",(25,50),25,9.67,12820,[(25,9.67),(40,73.4),(45,139),(50,268),(55,491)]),
 ("4 Hecht-Conrad",(6,24),6,354,9850,[(0,168),(6,354),(12,735),(18,1463),(24,3010),(30,6250)]),
 ("5 chloroacetic",(80,130),80,2.22,13280,[(80,2.22),(90,6.03),(100,17.3),(110,43.6),(120,105),(130,237)]),
 ("6 Na chloroacetate",(80,120),80,19.8,13060,[(70,8.22),(80,19.8),(90,49.9),(100,128),(110,305),(120,857),(130,2170)]),
 ("7 dibromosuccinic",(50,89.4),50,108,11110,[(15,4.2),(40,37.5),(50,108),(60.2,284),(70.1,734),(80,2000),(89.4,4540),(101,13800)]),
]
def f1(t, t0, k0, A): return k0*math.exp(A*(T(t)-T(t0))/(T(t0)*T(t)))
# the experimenters' own formulas as printed (those Arrhenius tabulates)
OWN = {"1 Hood": hood_f, "2 Warder": W,
       "4 Hecht-Conrad": lambda t: 0.001671*10**(0.0524*t)*1e5,
       "6 Na chloroacetate": lambda t: 10**(0.0404*t-5.91554)*1e4,
       "7 dibromosuccinic": lambda t: 10**(0.0412*t-6.02219)*1e6}
rows_total = 0
for name, (ta, tb), t0, k0, A, rows in S:
    d = dict(rows); ts = [t for t, _ in rows]; y = [math.log(k) for _, k in rows]
    Aa = math.log(d[tb]/d[ta])/(1/T(ta)-1/T(tb))
    _, b, se, r_lsq = line([1/T(t) for t in ts], y)
    _, b2, _, r_exp = line([float(t) for t in ts], y)
    r1 = rms([math.log(k/f1(t,t0,k0,A)) for t, k in rows])
    own = rms([math.log(k/OWN[name](t)) for t, k in rows]) if name in OWN else None
    step = lambda t: 100*(math.exp(A/T(t)-A/T(t+1))-1)
    print(f"{name}: n={len(rows)} {min(ts)}-{max(ts)} C  A {A}, anchors {Aa:.0f}, lsq {-b:.0f}+-{se:.0f}; "
          f"rms(1) {r1:.4f} own {own and round(own,4)} lsq1/T {r_lsq:.4f} lsq exp {r_exp:.4f}; "
          f"per degree {step(max(ts)):.1f}-{step(min(ts)):.1f} %")
    rows_total += len(rows)
print("observed values in the eight tables:", rows_total)

def quad(ts, ks):              # ln k = c0 + c1 u + c2 u^2, u = 1000/T - 2.8
    X = [[1, 1000/T(t)-2.8, (1000/T(t)-2.8)**2] for t in ts]; y = [math.log(k) for k in ks]
    M = [[sum(r[i]*r[j] for r in X) for j in range(3)] + [1 if i == j else 0 for j in range(3)] for i in range(3)]
    for i in range(3):
        p = M[i][i]; M[i] = [v/p for v in M[i]]
        for k in range(3):
            if k != i:
                m = M[k][i]; M[k] = [a-m*b for a, b in zip(M[k], M[i])]
    Inv = [r[3:] for r in M]
    Xy = [sum(r[i]*v for r, v in zip(X, y)) for i in range(3)]
    c = [sum(Inv[i][j]*Xy[j] for j in range(3)) for i in range(3)]
    res = [v-sum(a*b for a, b in zip(c, r)) for r, v in zip(X, y)]
    se = math.sqrt(sum(e*e for e in res)/(len(ts)-3)*Inv[2][2])
    return c[2], se
for i, lab in ((0,"1"),(1,"2"),(4,"4"),(6,"6"),(7,"7")):
    rows = S[i][5]
    print(f"set {lab} curvature {quad(*zip(*rows))[0]:.2f} +- {quad(*zip(*rows))[1]:.2f}")
c, se = quad(*zip(*S[7][5][1:])); print(f"set 7 without first row: {c:.2f} +- {se:.2f}")

# misprints and odd rows
print("Urech 1 C formula value", round(f1(1,10,0.217,12800),4))
print("set 7: formula at 15", round(f1(15,50,108,11110),2), " at 80", round(f1(80,50,108,11110)), " at 101", round(f1(101,50,108,11110)))
for t in (60,70,60.2,70.1): print("  set 7 formula at", t, round(f1(t,50,108,11110),1))

# collisions against the observed slope
for t in (298.0,): print(f"mean speed: d ln sqrt(T) per K at {t} K = {100*0.5/t:.3f} %")
print("12 % per degree doubles every", round(math.log(2)/math.log(1.12),2), "degrees; 2^(1/6)-1 =", round(100*(2**(1/6)-1),1), "%")

# active sugar: q = R A
for A in (12820, 12790, 12800):
    print(f"A={A}: q(R=2)={2*A}  q(R=1.987)={1.987*A:.0f}  per cent per degree at 25 C {100*A/298**2:.1f}")
Rm = 8.314462618
print("A=12820: R A =", round(Rm*12820/1000,1), "kJ/mol; x = A/T at 298 K =", round(12820/298,1))

# fraction with translational energy above x kT
def F(x): return math.erfc(math.sqrt(x)) + 2*math.sqrt(x/math.pi)*math.exp(-x)
def num(x, n=200000, L=40.0):   # Simpson integral of the energy density as a check
    h = L/n; s = 0.0
    for i in range(n+1):
        u = x+i*h; w = 1 if i in (0,n) else (4 if i % 2 else 2)
        s += w*math.sqrt(u)*math.exp(-u)
    return 2/math.sqrt(math.pi)*s*h/3
for x in (1,5,20,43):
    assert abs(num(x)/F(x)-1) < 1e-8
    print(f"x={x}: F/exp(-x)={F(x)/math.exp(-x):.3f}")
x = 12820/298.0
g = 100*(F(12820/299.0)/F(x)-1); print(f"threshold x={x:.1f}: fraction grows {g:.1f} % from 298 to 299 K; (x-1/2)/T = {100*(x-.5)/298:.1f} %")

# thermal average identity on a three-state example
g_, eps, kap, b = [2,3,5], [0.0,1.0,3.0], [0.0,0.5,4.0], 0.7
def lnk(b): return math.log(sum(a*k*math.exp(-b*e) for a,e,k in zip(g_,eps,kap))) - math.log(sum(a*math.exp(-b*e) for a,e in zip(g_,eps)))
def mean(w): return sum(wi*e for wi,e in zip(w,eps))/sum(w)
lhs = -(lnk(b+1e-6)-lnk(b-1e-6))/2e-6
rhs = mean([a*k*math.exp(-b*e) for a,e,k in zip(g_,eps,kap)]) - mean([a*math.exp(-b*e) for a,e in zip(g_,eps)])
assert abs(lhs-rhs) < 1e-7; print("identity check", round(lhs,6), round(rhs,6))
# two channels: second derivative in x = 1/(RT)
a1,a2,E1,E2,x0,d = 1.0,50.0,2.0,5.0,0.9,1e-4
l = lambda x: math.log(a1*math.exp(-E1*x)+a2*math.exp(-E2*x))
w = a1*math.exp(-E1*x0)/math.exp(l(x0))
assert abs((l(x0+d)-2*l(x0)+l(x0-d))/d**2 - w*(1-w)*(E1-E2)**2) < 1e-5
# worked exercise: E1 = 50, E2 = 100 kJ/mol, equal shares at 300 K
def Ea(T_, E1=50e3, E2=100e3):
    w1 = 1.0; w2 = math.exp(-(E2-E1)/Rm*(1/T_-1/300.0))
    return (w1*E1+w2*E2)/(w1+w2), w2/(w1+w2)
for t in (280,300,320):
    e, s = Ea(t); print(f"exercise T={t}: E_a={e/1000:.1f} kJ/mol, share of channel 2 {s:.3f}")
# Thomsen's dilution heats against RT, and Raoult's half molar solutions
print("water per mole of salt at 0.5 mol per litre:", round(1000/18.015/0.5,1), "; RT at 273 K cal/mol:", round(1.987*273))
# neutral salt example, p. 238
print("expected", round(29.9*(1-0.089),1), "observed 33.9, ratio", round(33.9/(29.9*(1-0.089)),3))
# the columns as Arrhenius prints them: his (1) and the experimenter's formula (row 3a, 1 C: decimal corrected)
B1 = {"1 Hood":[1.00,1.21,1.46,1.76,2.11,2.54,3.02,3.62,5.08,6.04,7.11],
 "2 Warder":[1.48,1.70,1.92,2.51,2.82,4.38,4.86,5.78,7.16,7.81,8.82,10.24,10.92,11.60,13.59],
 "3a Urech":[0.0491,0.217,1.01,4.3,16.5], "3b Spohr":[9.67,75.7,144,268,491],
 "4 Hecht-Conrad":[163,354,745,1519,3010,5807], "5 chloroacetic":[2.22,6.27,16.7,42.4,102,237],
 "6 Na chloroacetate":[6.73,19.8,54.9,144,359,857,1950], "7 dibromosuccinic":[3.6,36,108,309,809,2060,4540,11800]}
B2 = {"1 Hood":[1.00,1.19,1.43,1.70,2.04,2.43,2.91,3.47,4.96,5.92,7.07],
 "2 Warder":[1.35,1.64,1.93,2.63,2.97,4.57,5.03,5.91,7.19,7.79,8.74,10.11,10.79,11.46,13.52],
 "4 Hecht-Conrad":[167,345,711,1466,3024,6237], "6 Na chloroacetate":[8.18,20.7,52.5,133,338,856,2170],
 "7 dibromosuccinic":[3.9,42.2,109,287,734,1880,4580,13800]}
for name, *_, rows in S:
    r = lambda col: rms([math.log(k/c) for (t, k), c in zip(rows, col)])
    print(f"{name}: printed columns, rms(1) {r(B1[name]):.4f}" + (f" own {r(B2[name]):.4f}" if name in B2 else ""))
# Hood, Table I, p. 326: b at 10..25, 28, 30, 32 C (ratios only between neighbouring degrees)
_b=[3327.8,3025,2752.9,2503,2282.7,2055.7,1920.8,1733,1577.4,1452.6,1325.4,1216.8,1123,1002.3,924.5,869]
_r=[_b[i]/_b[i+1] for i in range(len(_b)-1)]
print('Table I ratios',round(min(_r),3),round(max(_r),3),'rise 10-32',round(3327.8/465.3,2))
assert round(3327.8/465.3,2)==7.15
# printed ratios for 28, 30, 32 C (1.099, 1.090, 1.088) are per degree
for hi,lo,n,pr in ((869,654.8,3,1.099),(654.8,551.2,2,1.090),(551.2,465.3,2,1.088)):
    assert abs((hi/lo)**(1/n)-pr)<0.0015
assert round(4.2/1.65,1)==2.5 and round(4.2/3.6,2)==1.17 and (12820-12790)*2==60
assert abs(0.1531/0.00168-91)<2
# review repair: Hood's two reagents in equivalent amounts (mmol of electrons)
fe, clo3 = 0.5637/55.845*1000, 6*0.2057/122.55*1000
print(f"Hood: Fe(II) {fe:.2f} mmol, chlorate {clo3:.2f} mmol of electrons")
assert abs(fe-10.1) < 0.05 and abs(clo3-10.1) < 0.05
# curvature of sets 3a (1 C value with the decimal corrected) and 3b
for i, want, werr in ((2, -2.6, 0.6), (3, 1.5, 0.5)):
    c3, se3 = quad(*zip(*S[i][5])); print(f"set {S[i][0]} curvature {c3:.2f} +- {se3:.2f}")
    assert abs(c3-want) < 0.05 and abs(se3-werr) < 0.05
# per cent per degree over the eight tables
ends = [100*(math.exp(A/T(t)-A/T(t+1))-1) for *_, A, rows in S for t in (min(r[0] for r in rows), max(r[0] for r in rows))]
print(f"per degree, all tables {min(ends):.1f}-{max(ends):.1f} %")
assert abs(min(ends)-5.9) < 0.05 and abs(max(ends)-18.5) < 0.05
print("PASS")
