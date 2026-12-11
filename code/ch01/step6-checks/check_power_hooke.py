from fractions import Fraction as F
print("=== POWER 1664 pp.127-129 (decimal bar '|' read as decimal point) ===")
# (label, AE, AD, BD, B_initial (pressure when air sealed), B_final (barometer where read))
runs=[("Exp10 top long tube",F('50.15'),F('84.75'),F('11.26'),F('27.4'),F('27.4')),
      ("Exp10 Barlow long tube",F('50.15'),F('83.8'),F('11.78'),F('28.4'),F('28.4')),
      ("Exp11 top lesser tube",F(9),F('17.8'),F('13.86'),F('27.4'),F('27.4')),
      ("Exp11 Barlow mountain air",F(9),F('17.35'),F('14.31'),F('27.4'),F('28.4')),
      ("Exp11 Barlow valley air (table 14.02)",F(9),F('17.58'),F('14.02'),F('28.4'),F('28.4')),
      ("Exp11 Barlow valley air (text 14.2)",F(9),F('17.58'),F('14.2'),F('28.4'),F('28.4'))]
for lab,AE,AD,BD,Bi,Bf in runs:
    CD=Bf-BD
    pred=AE*Bi/CD
    Bimp=AD*BD/(AD-AE)  # barometer implied if Bi=Bf=B: AE*B=AD*(B-BD)
    print(f"{lab}: AE={float(AE)} AD={float(AD)} BD={float(BD)} B_seal={float(Bi)} B_read={float(Bf)}")
    print(f"   CD=B-BD={float(CD):.3f}; AD/AE={float(AD/AE):.4f}; Bi/CD={float(Bi/CD):.4f}; predicted AD={float(pred):.3f}; diff printed-pred={float(AD-pred):+.3f} ({float((AD-pred)/pred*100):+.2f}%)")
    print(f"   product AE*Bi={float(AE*Bi):.3f} vs AD*CD={float(AD*CD):.3f}; implied barometer if Bi=Bf: {float(Bimp):.3f}")
print("Geometry check Exp11: d*(31.5-AD)=BD -> division length d (inch)")
for AD,BD in [(F('17.8'),F('13.86')),(F('17.35'),F('14.31')),(F('17.58'),F('14.02')),(F('17.58'),F('14.2'))]:
    d=BD/(F('31.5')-AD); print(f"   AD={float(AD)} BD={float(BD)} d={float(d):.4f} tube length 31.5*d={float(31.5*d):.2f} (text says about 26 in)")
print("Geometry check Exp10: 42 in /102 div =",float(F(42,102)),"; AD*42/102+BD:",float(F('84.75')*F(42,102)+F('11.26')), float(F('83.8')*F(42,102)+F('11.78')))
print()
print("=== HOOKE 1665 p.224 table (rarefaction) ===")
h=[0,2,4,6,8,10,12,14,16,18,20,22,24,25,26,F(105,4),F(53,2),F(107,4),27]
e=[F(1),1+F(1,16),1+F(1,7),1+F(2,9),1+F(1,3),1+F(1,2),1+F(2,3),1+F(5,6),2+F(2,27),2+F(4,9),F(3),3+F(7,9),5+F(7,18),6+F(2,3),8+F(1,2),9+F(1,2),10+F(3,4),F(13),15+F(1,2)]
s=[30,28,26,24,22,20,18,16,14,12,10,8,6,5,4,F(15,4),F(7,2),F(13,4),3]
for hi,ei,si in zip(h,e,s):
    hi=F(hi); si=F(si)
    ok = (30-hi==si)
    pred=F(30)/si  # expansion predicted by reciprocal law, initial 1 inch at 30
    print(f"h={str(hi):>6} exp={str(ei):>7}={float(ei):7.4f} strength={str(si):>5} 30-h==strength:{ok}  pred exp 30/s={float(pred):7.4f} ratio obs/pred={float(ei/pred):.4f}  p*V={float(si*ei):.3f}")
print()
print("=== HOOKE 1665 p.226 table (condensation + rarefaction), atm 29, initial 24 ===")
rows=[(12,'+',F(29),F(58),F(58)),(13,'+',24+F(11,16),53+F(11,16),53+F(7,13)),(14,'+',20+F(3,16),49+F(3,16),49+F(5,7)),
      (16,'+',F(14),F(43),43+F(1,2)),(18,'+',9+F(1,8),38+F(1,8),38+F(2,3)),(20,'+',5+F(3,16),34+F(3,16),34+F(4,5)),
      (24,'0',F(0),F(29),F(29)),(48,'-',14+F(5,8),14+F(3,8),14+F(1,2)),(96,'-',22+F(1,8),6+F(7,8),7+F(2,8)),
      (192,'-',25+F(5,8),3+F(3,8),3+F(5,8)),(384,'-',27+F(2,8),1+F(6,8),1+F(7,16)),(576,'-',27+F(7,8),1+F(1,8),1+F(5,24)),
      (768,'-',28+F(1,8),F(7,8),F(29,32)),(960,'-',28+F(3,8),F(5,8),F(29,40)),(1152,'-',28+F(7,16),F(9,16),F(10,16))]
for V,sg,m,sm,hyp in rows:
    comp = 29+m if sg=='+' else (29-m if sg=='-' else F(29))
    H=F(29*24,V)
    print(f"V={V:5d} col3={str(m):>7} col4 printed={str(sm):>7} computed 29{sg}m={str(comp):>7} match={comp==sm} | col5 printed={str(hyp):>7}={float(hyp):.4f} hyp 29*24/V={str(H):>7}={float(H):.4f} match={hyp==H} | obs/hyp={float(sm/H):.4f}")
print()
print("=== HOOKE p.227 atmosphere division heights: 35*1000/(1000-n) ===")
for n in range(1,5):
    v=F(35*1000,1000-n); print(n, v, "=35+",v-35, "printed 35+%d/%d"%(35*n,1000-n), (v-35)==F(35*n,1000-n))
print("35000 ft / 5280 =",35000/5280,"miles; 30 in Hg * 14000 / 12 =",30*14000/12,"ft")
