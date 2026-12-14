"""tables_arith.py: own arithmetic on the tables of Maxwell 1867 (Table 2, p. 85; column p. 75) and Clausius 1862 (K values, p. 53). Last line PASS."""
from fractions import Fraction as F
t2a = [(100,0,"4321","4375"),(97.5,2.5,"4714","4750"),(95,5,"5157","5089"),(90,10,"5722","5678"),(75,25,"6786","6822"),(50,50,"7339","7652"),(25,75,"7535","7468"),(10,90,"7521","7361"),(0,100,"7470","7272")]
t2b = [(100,0,"4434","4375"),(95,5,"5282","5300"),(90,10,"5880","6028"),(75,25,"7488","7438"),(50,50,"8179","8488"),(25,75,"8790","8946"),(10,90,"8880","8983"),(5,95,"8960","8996"),(0,100,"9000","9010")]
for name, t in (("H2+CO2", t2a), ("H2+air", t2b)):
    print("Table 2", name, "(calculated minus observed, relative to observed in per cent)")
    worst = 0
    for h, o, ob, ca in t:
        assert h + o == 100
        d = F(int(ca) - int(ob), 10000); rel = float(d / F(int(ob), 10000) * 100)
        worst = max(worst, abs(d))
        print("  %5s %5s obs .%s calc .%s diff %+.4f (%+.2f %%)" % (h, o, ob, ca, float(d), rel))
    print("  largest |diff| = %.4f" % float(worst))
col = [("0",0),("T",1193),("2T",2305),("3T",3376),("4T",4366),("5T",5267),("6T",6072),("8T",7321),("10T",8227),("12T",8845),("inf",10000)]
print("Column p1/p of p. 75 (every row): value, value/.1, increment from the row above")
prev = 0
for lab, v in col:
    print("  t = %-4s .%05d  ratio %.4f  step %+.5f" % (lab, v, v/10000, (v - prev)/100000)); prev = v
K = [("air", F(4406,100)), ("oxygen", F(4190,100)), ("nitrogen", F(4471,100)), ("hydrogen", F(16749,100))]
print("Clausius p. 53 K/eps and ratio to air:")
for n, k in K: print("  %-9s %s  ratio %.4f" % (n, float(k), float(k / K[0][1])))
print("PASS")
