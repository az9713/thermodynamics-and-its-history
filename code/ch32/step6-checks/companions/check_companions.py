# Recompute the printed tables of the companions report. No network. Ends with PASS.
O_LITRE = 1.4296  # g per litre of O2 at NTP (Ramsay's value, memoir p. 53)

def dens(w, v_cc, p, t_abs):
    return w / v_cc * 1000 * 760 / p * t_abs / 273 * 16 / O_LITRE

def C(t): return 273 + t

rows = [  # label, weight g, bulb c.c., p mm, T abs, printed D
 ("1895 B", .0652, 162.843, 757.6, C(21.1), 4.84),
 ("1895 C", .0510, 162.843, 704.7, C(17.62), 3.89),
 ("1896 broggerite", .02320, 162.843, 601.2, C(17.0), 2.181),
 ("1896 samarskite HKSO4", .02860, 162.843, 771.4, C(18.6), 2.122),
 ("1896 samarskite heat", .02989, 162.843, 781.8, C(16.9), 2.121),
 ("1896 samarskite again", .02994, 162.843, 777.4, C(14.28), 2.117),
 ("1896 samarskite further", .02957, 162.843, 770.7, C(14.95), 2.114),
 ("1896 fergusonite 1", .02955, 162.843, 755.8, C(14.05), 2.147),
 ("1896 fergusonite 2", .02957, 162.843, 760.0, C(14.28), 2.139),
 ("1896 fergusonite 3", .03024, 162.843, 771.5, C(11.51), 2.134),
 ("1898 krypton a", .04213, 32.321, 521.85, C(15.95), 22.47),
 ("1898 krypton b", .04228, 32.321, 523.7, C(16.45), 22.51),
 ("1898 neon", .03184, 32.35, 612.4, C(19.92), 14.67),
 ("1898 metargon", .05442, 32.35, 765.0, C(17.43), 19.87),
 ("1901 p52 WR1", .00531, 7.152, 788.6, C(16.20), 8.48),
 ("1901 p52 MWT1", .00339, 7.152, 507.1, C(16.95), 8.44),
 ("1901 p52 WR2", .00331, 7.152, 422.5, C(18.40), 9.94),
 ("1901 p52 MWT2", .00320, 7.152, 417.2, C(20.15), 9.80),
 ("1901 neon WR", .01100, 32.038, 306.5, 292.05, 9.99),
 ("1901 neon MWT", .01120, 32.038, 313.8, 292.2, 9.94),
 ("1901 krypton 34", .01515, 7.152, 470.6, C(18.1), 40.82),
 ("1901 krypton 35", .01521, 7.152, 474.0, C(18.4), 40.73),
 ("1901 xenon a", .01224, 7.152, 245.4, C(21.6), 64.0),
 ("1901 xenon b", .01114, 7.152, 225.3, C(22.45), 63.64),
]
bad = []
for name, w, v, p, T, D in rows:
    d = dens(w, v, p, T)
    off = (d / D - 1) * 100
    flag = abs(off) > 0.4
    if flag: bad.append(name)
    print(f"{name:26s} printed {D:7.3f} from data {d:7.3f} {off:+5.2f}% {'MISMATCH' if flag else ''}")

# sound: gamma = 1.408 (l_gas/l_air)^2 (D_gas/D_air), D_air = 14.479, same T
def gamma(la, lg, D): return 1.408 * (lg / la) ** 2 * D / 14.479
g = {"krypton (34.33)": gamma(34.33, 30, 22.47), "krypton (mean air)": gamma((34.17+34.30+34.57)/3, 30, 22.47),
     "metargon": gamma(34.18, 31.68, 19.87), "helium 1895": gamma(34.45, 69.33, 4.84)}
for k, v in g.items(): print(f"gamma {k}: {v:.3f}")
print("helium 1895 with temperature factor 288/286.6:", round(g["helium 1895"] * 288 / 286.6, 3), "printed 1.863")

print("neon share, pure 10/11:", round((20-14.67)/10*100, 1), round((20-14.67)/9*100, 1))

# 1911 table (p. 548): total, pumped, decay, left, weighed; apparent, air, glass, gas, He, true; printed M
T = [(.0969,.0052,.0182,.0007,.0728, 721,31,-29,24,-8,739,227),
     (.1017,.0188,.0163,.0100,.0566, 477,103,-16,15,-7,572,226),
     (.1017,.0135,.0253,.0039,.0590, 577,37,-22,9,-10,591,225),
     (.0969,.0119,.0157,.0016,.0677, 673,10,-26,12,-6,663,220),
     (.0969,.0082,.0152,.0005,.0730, 704,29,-33,16,-6,710,218)]
for i,(tot,pu,de,le,we,a,b,c,d,e,tr,M) in enumerate(T,1):
    assert abs(tot-pu-de-le-we) < 1e-6 and a+b+c+d+e == tr
    calc = (tr*1e-9)/(we*1e-6)/1.429*32
    print(f"niton exp {i}: M from data {calc:.1f}, printed {M}")
    assert abs(calc-M) < 1
print("niton mean of printed", sum(r[-1] for r in T)/5, "| buoyancy 19.83/760*27000 =", round(19.83/760*27000,1), "printed 703.8")

assert bad == ["1895 C", "1896 broggerite", "1896 samarskite HKSO4", "1901 neon WR", "1901 neon MWT"], bad
print("mismatches:", bad)

# classify the mismatches
gl = lambda w,v,p,T: w/v*1000*760/p*T/273
k = 16/O_LITRE
assert abs(gl(.0510,162.843,704.7,C(7.62))-.3472) < .00006 and abs(.3472*k-3.89) < .005   # 1895 C: t 7.62 reproduces
assert abs(gl(.0652,162.843,757.6,C(21.1))-.4327) < .0001 and abs(.4327*k-4.84) < .005      # 1895 B: g/l line misprinted
for name,g,D in [("broggerite",.1949,2.181),("samarskite",.1896,2.122)]:
    assert abs(g*k-D) < .002; print(name,"printed g/l agrees with printed D; data give g/l", end=" ")
print()
for w,p_,T,D in [(.01100,306.5,292.05,9.99),(.01120,313.8,292.2,9.94)]:
    V = 32.038*dens(w,32.038,p_,T)/D; print("neon bulb volume needed:", round(V,3)); assert abs(V-32.69) < .005
print("helium sound, printed/computed:", round(1.863/gamma(34.45,69.33,4.84),4), round(1.74/gamma(34.45,67,4.84),4))
# one-digit search for the two 1896 rows
for name,w,p_,t,g in [("broggerite","0.02320","601.2","17.00",.1949),("samarskite","0.02860","771.4","18.60",.1896)]:
    hits=[]
    for j,x in enumerate((w,p_,t)):
        for i,ch in enumerate(x):
            if not ch.isdigit(): continue
            for d in "0123456789":
                v=[float(w),float(p_),float(t)]; v[j]=float(x[:i]+d+x[i+1:])
                if v[1] and abs(gl(v[0],162.843,v[1],C(v[2]))-g) < .00005: hits.append(("w","p","t")[j]+"="+x[:i]+d+x[i+1:])
    print(name,"one-digit repairs:",hits)
print("PASS")
