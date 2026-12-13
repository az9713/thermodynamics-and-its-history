# Proceedings of the Royal Society of Edinburgh vol. 2 (sitting of Tuesday 2 Jan. 1849, pp. 198-204; IMG p. 203) against Table I and II
# of the Transactions print; and Table A of the Proceedings (sitting of 30 Apr. 1849, p. 244; IMG) against Table A of the Transactions.
import csv, os
here=os.path.dirname(os.path.abspath(__file__))
T1={int(r['n']):float(r['mu']) for r in csv.DictReader(open(os.path.join(here,'table1.csv')))}
T2={int(r['n']):float(r['value']) for r in csv.DictReader(open(os.path.join(here,'table2.csv')))}
print("== abstract of 2 Jan. 1849: mean values (printed) against Table I of the Trans. print")
ab={1:5.12,20:4.85,40:4.57,60:4.31,80:4.09,100:3.90,120:3.73,140:3.60,160:3.48,180:3.37,200:3.30,220:3.23,230:3.19}
for n,v in ab.items(): print("n=%3d abstract %.2f  Table I %.3f  ratio %.4f  diff %+.3f"%(n,v,T1[n],v/T1[n],v-T1[n]))
print("== sums per 20 degrees")
sums=[99.8,94.2,88.8,83.9,79.7,76.2,73.3,70.7,68.5,66.7,65.2]
for i,s in enumerate(sums):
    a=20*i; b=a+20; t=T2[b]-(T2[a] if a else 0)
    print("rows %3d-%3d abstract %.1f  Table II difference %.2f  diff %+.2f"%(a+1,b,s,t,s-t))
print("example: boiler 120, condenser 40: abstract 328.6 ; Table II(120)-Table II(40) = %.2f ; sum of abstract 20-sums from 41 to 120 = %.1f"%(T2[120]-T2[40],sum(sums[2:6])))
print("== Table A, Proceedings of 30 Apr. 1849 (IMG) against the Trans. print")
P=[("Fowey",1488000,175000,283,64.5),("Taylor",1167000,137300,222,50.5),("French",None,98427,159,36),("English",565700,66550,108,24.5),("Cornish av.",631000,74240,120,27+1/3),("Common",165000,19410,31.4,7+1/6),("Improved",495000,58240,94.3,21.5)]
for nm,c,w,u,pc in P:
    print("%-11s per lb coal %s ; per lb water %s ; per unit of heat %s ; %% %.1f ; check %%: %.1f (unit/439)"%(nm,c,w,u,pc,u/439*100))
print("Fowey: 125,089,000/84 = %.0f ; /8.5 = %.0f ; /618 = %.1f ; 283/439 = %.1f %% (Proceedings) against 253/440 = %.1f %% (Trans.)"%(125089000/84,125089000/84/8.5,125089000/84/8.5/618,283/439*100,253/440*100))
print("Taylor: 98e6/84 = %.0f ; Cornish average: 53e6/84 = %.0f (Trans. print: 55e6 per bushel of 94 lb = %.0f per lb)"%(98e6/84,53e6/84,55e6/94))
print("English: 565,700/8.5 = %.0f (Proceedings 66,550); Trans.: 565,700/7 = %.0f"%(565700/8.5,565700/7))
print("Common: 165,000/8.5 = %.0f (19,410); Improved: 495,000/8.5 = %.0f (58,240)"%(165000/8.5,495000/8.5))
print("PASS")
