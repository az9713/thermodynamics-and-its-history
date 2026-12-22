"""Chapter 29 measurements (E:vantHoff:R7): recompute every number. Stdlib only."""
from math import log, log10

bad = []
def eq(name, got, printed, nd):
    if round(got, nd) != round(printed, nd):
        bad.append((name, round(got, nd + 2), printed))

# 1. Pfeffer, appendix Nr. VII and XI, pp. 110 and 114: O = v0*(1+a*t)/V - S
# (log v0, V mm, t C, S cm Hg, printed O cm Hg)
RAW = [
 (4.10489,108.1,13.7,69.9,53.8),(4.10489,107.7,13.6,70.9,53.2),(4.10489,79.4,14.0,67.0,101.6),
 (4.10489,61.6,13.5,65.1,151.8),(4.10519,49.2,13.8,63.8,208.2),(4.10519,36.3,14.7,62.4,307.5),
 (4.10519,108.8,14.6,69.8,53.5),(4.12026,119.3,16.1,69.9,47.2),(4.12026,42.1,15.4,63.1,267.9),
 (4.15130,120.8,13.5,72.0,51.1),(4.15130,125.6,32.0,71.6,54.4),(4.15130,122.6,14.8,70.9,50.9),
 (4.10489,107.8,13.2,71.7,52.1),(4.10489,107.8,22.0,72.8,54.8),(4.10489,108.0,13.8,71.6,52.2),
 (4.10489,108.1,6.8,70.2,50.5),(4.10489,108.3,14.2,70.6,53.1),
 (4.11751,113.0,15.9,70.5,52.1),(4.11751,116.3,36.0,70.8,56.7),(4.11751,113.2,15.1,70.2,52.0)]
res = [10**lv*(1+0.003665*t)/V - S - O for lv,V,t,S,O in RAW]
print("Pfeffer raw rows: max |recomputed-printed| = %.3f cm Hg" % max(map(abs,res)))
for row, r in zip(RAW, res):
    if abs(r) > 0.07: print("   raw row t=%s V=%s printed %s recomputed %.2f" % (row[2], row[1], row[4], row[4] + r))
assert max(map(abs,res)) < 0.16

mean = lambda x: sum(x)/len(x)
# Table 12 from appendix XI means (t, p cm)
for name, rows, T, p in [("a14",[(13.5,51.1),(14.8,50.9)],14.2,51.0),
    ("b13.7",[(13.2,52.1),(13.8,52.2),(14.2,53.1)],13.7,52.5),
    ("c15.5",[(15.9,52.1),(15.1,52.0)],15.5,52.0)]:
    t, q = mean([r[0] for r in rows]), mean([r[1] for r in rows])
    print("Table12 %s: mean t %.3f, mean p %.3f, printed %s %s" % (name,t,q,T,p))
    assert abs(t-T) <= 0.051 and abs(q-p) <= 0.11

# Table 9 (p. 81): relative pressures
one = mean([53.8,53.2,53.5]); eq("T9 1% mean", one, 53.5, 1)
for c, a, b, mo, moc in [(2,101.6,None,1.90,.95),(2.74,151.8,None,2.65,.97),(4,208.2,None,3.89,.97),(6,307.5,267.9,5.71,.95)]:
    r = a/53.5 if b is None else mean([a/53.5, b/47.2])
    eq("T9 M.O %s%%"%c, r, mo, 2); eq("T9 M.O/c %s%%"%c, r/c, moc, 2)
print("cell spread 1%%: 53.5/47.2 = %.3f; difference %.0f mm; stated reading error at 1 atm about 3 mm" % (53.5/47.2,(53.5-47.2)*10))

# 2. Gas column, Z p. 493
V1 = 100.6
c_h2 = 2/342/V1*1000; eq("g H2 per litre", c_h2, 0.0581, 4)
p0 = c_h2/0.08956; eq("atm at 0 C", p0, 0.649, 3)
T12 = [(6.8,50.5,.664,.665),(13.7,52.5,.691,.681),(14.2,51.0,.671,.682),(15.5,52.0,.684,.686),
       (22,54.8,.721,.701),(32,54.4,.716,.725),(36,56.7,.746,.735)]
for t,cm,atm,calc in T12:
    eq("Z493 cm/76 %s"%t, cm/76, atm, 3)
    eq("Z493 calc %s"%t, 0.649*(1+0.00367*t), calc, 3)
    print("t=%4s  Pfeffer %.3f atm  calc %.3f  diff %+.1f %%" % (t,atm,calc,100*(atm-calc)/calc))
for a,b,i,j in [("a",0,54.4/51.0,305/287.2),("b",0,54.8/50.5,295/279.8),("c",0,56.7/52.0,309/288.5)]:
    print("series %s: pressure ratio %.3f, absolute temperature ratio %.3f" % (a,i,j))
print("weight per cent of solution instead of per 100 water: calc column x %.4f" % (100.6/99.6))
# A p. 272: i = 0.556 p/(t+273), p in mm
V = 342*101/1000; eq("V m3", V, 34.54, 2); eq("coef", 10333/760*V/845, 0.556, 3)
for t,p,i in [(6.8,505,1),(13.7,525,1.01),(14.2,510,.99),(15.5,520,1),(22,548,1.03),(32,544,.99),(36,567,1.02)]:
    eq("A272 i %s"%t, 0.556*p/(t+273), i, 2)

# 3. de Vries
for n,r,pr in [("sI",.13/.22,.591),("sII",.125/.21,.595),("sIII",.13/.21,.619),
               ("iI",.14/.225,.622),("iII",.125/.195,.641),("iIII",.13/.21,.629)]:
    eq("dV ratio "+n, r, pr, 3)
eq("sucrose ratio", mean([.591,.595,.619]), .602, 3)
eq("invert ratio", mean([.622,.641,.619]), .627, 3)
eq("sucrose 3x", 3*.602, 1.81, 2); eq("invert 3x", 3*.627, 1.88, 2)
eq("sucrose transport", 3*.65, 1.95, 2); eq("sucrose mean", (1.81+1.95)/2, 1.88, 2)
for n,v in [("invert",1.88),("malic",1.98),("tartaric",2.02),("citric",2.02),("Mg malate",1.88),("MgSO4",1.96)]:
    print("isotonic %-9s / sucrose 1.88 = %.3f ; /2 = %.3f" % (n, v/1.88, v/2))

# 4. Raoult vapour
ether = [.71,.71,.71,.68,.70,.71,.71,.72,.73,.74,.71,.69,.67]
assert len(ether)==13 and min(ether)==.67 and max(ether)==.74; eq("ether mean", mean(ether), .71, 2)
CR = [("water",18,.185,.0102),("PCl3",137.5,1.49,.0108),("CS2",76,.80,.0105),("CCl4",154,1.62,.0105),
 ("CHCl3",119.5,1.30,.0109),("amylene",70,.74,.0106),("benzene",78,.83,.0106),("CH3I",142,1.49,.0105),
 ("C2H5Br",109,1.18,.0109),("ether",74,.71,.0096),("acetone",58,.59,.0101),("methanol",32,.33,.0103)]
for n,M,K,q in CR: eq("CR K/M' "+n, K/M, q, 4)
m = mean([K/M for n,M,K,q in CR]); print("mean K/M' = %.5f (printed about 0.0105)" % m); eq("K/M' mean", m, .0105, 4)
for n in (4,5):
    print("ideal x/n*1: n=%d per 100 -> relative lowering per mole = %.5f" % (n, 1/(100+n)))
print("water K predicted %.3f, observed .185, ratio %.3f" % (18/100, .185/.18))
eq("C2H5Br M", 2*12+5*1+80, 109, 0); eq("CH3Br M", 12+3+80, 95, 0)

# 5. Freezing: Raoult (6) II Tables II and IV means
formic = [26.5,29.4,28.2,26.1,27.8,26.5,29.7,28.9,26.6]
nitro = [69.9,70.2,69.8,70.6,73.6,67.4,73.2,72.2,70.3,69.2,73.5,67.5,71.4]
assert len(formic)==9 and len(nitro)==13
eq("formic mean", mean(formic), 27.7, 1); eq("nitrobenzene mean", mean(nitro), 70.7, 1)
for n,T,W,z in [("water",273,79,18.9),("acetic",289.7,43.2,38.8),("formic",281.5,55.6,28.4),
                ("benzene",277.9,29.1,53),("nitrobenzene",278.3,22.3,69.5)]:
    eq("Z497 "+n, 0.02*T*T/W, z, 0 if n=="benzene" else 1)
for n,T,W,s,obs in [("water",273,79,18.7,18.5),("acetic",289.75,43.2,38.3,38.6),("formic",281.52,55.6,28.1,27.7),
                ("benzene",277.96,29.09,52.5,50),("nitrobenzene",278.28,22.3,68.6,70.7)]:
    eq("S48 "+n, 0.01976*T*T/W, s, 1)
    print("S p.48 %-12s recomputed %.2f printed %s" % (n,0.01976*T*T/W,s))
for n,T,W,obs in [("water",273,79,18.5),("acetic",289.7,43.2,38.6),("formic",281.5,55.6,27.7),
                  ("benzene",277.9,29.1,50),("nitrobenzene",278.3,22.3,70.7)]:
    c = 0.02*T*T/W
    print("Z p.497 %-12s recomputed %.2f observed %s (calc-obs)/obs %+.1f %%" % (n,c,obs,100*(c-obs)/obs))

# 6. Approximations at van 't Hoff's inputs
x = 4.5/104.5
print("linearizing -ln(1-x) at x=%.4f: error %.2f %%" % (x, 100*(-log(1-x)-x)/x))
print("replacing T*Tf by Tf^2 at 2 K below 273: %.2f %%" % (100*2/273))

print("505/760 = %.4f atm" % (505/760))
print("t/K predicted water = %.1f; measured 18.5/0.185 = %.0f" % ((0.02*273**2/79)/(18/100), 18.5/.185))
print("density difference 0.08958-0.08956: %.2f parts in 9000" % ((0.08958-0.08956)/0.08956*9000))
for x in (1/104, 1/105):
    print("ideal value %.5f is %.1f %% below mean K/M'" % (x, 100*(m-x)/m))
print("2.74 %% row: 151.8/53.5 = %.3f, /2.74 = %.3f; 101.6/53.5=%.2f" % (151.8/53.5, 151.8/53.5/2.74, 101.6/53.5))

# Expected mismatches: printed values that do not follow from printed inputs.
EXPECT = {"T9 M.O 2.74%","T9 M.O/c 2.74%","Z493 calc 13.7","Z493 calc 14.2","dV ratio iIII",
          "CR K/M' water","CR K/M' C2H5Br","CR K/M' acetone","Z497 acetic","Z497 formic","S48 acetic",
          "S48 water","S48 formic","A272 i 13.7"}
print("\nprinted values not reproduced:")
for b in bad: print("  %-18s recomputed %s printed %s" % b)
got = {b[0] for b in bad}
assert got == EXPECT, (got-EXPECT, EXPECT-got)
print("PASS")
