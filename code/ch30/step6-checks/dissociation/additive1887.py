"""Arrhenius 1887, pp. 643, 645-648: arithmetic of the additive-property tables (read on the image)."""
from decimal import Decimal as D
# p.643 heats: base: (chloride, {acid:(value, printed difference)})
T={'NaOH':(13.7,{'HNO3':(13.7,0.0),'acetic':(13.3,-0.4),'formic':(13.4,-0.3),'oxalic/2':(14.3,0.6),'H2SO4/2':(15.8,2.1),'H2S/2':(3.8,-9.9),'HCN':(2.9,-10.8),'CO2/2':(10.2,-3.5)}),
 'KOH (printed KON)':(13.7,{'HNO3':(13.8,0.1),'acetic':(13.3,-0.4),'formic':(13.4,-0.3),'oxalic/2':(14.3,0.6),'H2SO4/2':(15.7,2.0),'H2S/2':(3.8,-9.9),'HCN':(3.0,-10.7),'CO2/2':(10.1,-3.6)}),
 'NH3':(12.4,{'HNO3':(12.5,0.1),'acetic':(12.0,-0.4),'formic':(11.9,-0.5),'oxalic/2':(12.7,0.3),'H2SO4/2':(14.5,2.0),'H2S/2':(3.1,-9.3),'HCN':(1.3,-11.1),'CO2/2':(5.3,-7.1)}),
 'Ca(OH)2/2':(14.0,{'HNO3':(13.9,-0.1),'acetic':(13.4,-0.6),'formic':(13.5,-0.5),'H2S/2':(3.9,-10.1)}),
 'Ba(OH)2/2':(13.8,{'HNO3':(13.9,0.1),'acetic':(13.4,-0.4),'formic':(13.5,-0.3)}),
 'Sr(OH)2/2':(14.1,{'HNO3':(13.9,-0.2),'acetic':(13.3,-0.8),'formic':(13.5,-0.6)})}
bad=[]
n=0
for b,(cl,cols) in T.items():
    for a,(v,p) in cols.items():
        n+=1
        d=round(v-cl,1)
        if abs(d-p)>1e-9: bad.append((b,a,v,cl,d,p))
print('p643 bracket differences checked',n,'mismatches',bad)
for a in ['HNO3','acetic','formic','oxalic/2','H2SO4/2','H2S/2','HCN','CO2/2']:
    v=[c[1][a][1] for c in T.values() if a in c[1]]
    print(f'   {a:9s} differences {v} spread {max(v)-min(v):.1f}')
# p.645 refraction equivalents
R={'Chlorid':(18.44,15.11,14.44,3.3,4.0,1),'Bromid':(25.34,21.70,20.63,3.6,4.7,1),'Jodid':(35.33,31.59,31.17,3.7,4.2,1),
 'Nitrat':(21.80,18.66,17.24,3.1,4.5,1),'Sulfat':(30.55,None,22.45,None,4.1,2),'Hydrat':(12.82,9.21,5.95,3.6,6.8,1),
 'Formiat':(19.93,16.03,13.40,3.9,6.5,1),'Acetat':(27.65,24.05,21.20,3.6,6.5,1),'Tartrat':(57.60,50.39,45.18,3.6,6.2,2)}
for k,(K,Na,H,pn,ph,z) in R.items():
    a=None if Na is None else (K-Na)/z; h=(K-H)/z
    print(f'   {k:8s} K-Na {None if a is None else round(a,3)} ({pn})  K-H {round(h,3)} ({ph})')
    if a is not None: assert abs(a-pn)<0.051+1e-9
    assert abs(h-ph)<0.075
# p.646 ion conductivities: the two lists
s={'K':48,'NH4':47,'Na':31,'Li':21,'Ag':40,'H':278,'Cl':49,'Br':53,'J':53,'CN':50,'OH':141,'Fl':30,'NO3':46,'ClO3':40,'C2H3O2':23,'Ba/2':29,'Sr/2':28,'Ca/2':26,'Mg/2':23,'Zn/2':20,'Cu/2':29}
w={'K':40,'NH4':37,'Na':22,'Li':11,'Ag':32,'H':166}
print('p646 univalent cation minus K:',{i:(s[i]-s['K'],w[i]-w['K']) for i in w})
# p.647 Raoult ion values; p.648 'ber' column
a1,a2,c1,c2=20,11,15,8
ber={'weak acids':(c1+a1,35),'Cu(Ac)2':(c2+2*a1,48),'HgCl2':(c2+2*a1,48),'Pb(Ac)2':(c2+2*a1,48),'Al2(Ac)6':(c2+6*a1,128),'Fe2(Ac)6':(c2+6*a1,128),'PtCl4':(c2+4*a1,88),'K(SbO)tartrate = K + SbO + tartrate':(2*c1+a2,41)}
for k,(x,p) in ber.items(): print('  ber',k,x,p); assert x==p
gef={'weak acids':19,'Cu(Ac)2':31.1,'K stibio tartrate':18.4,'HgCl2':20.4,'Pb(Ac)2':22.2,'Al acetate':84.0,'Fe acetate':58.1,'PtCl4':29.0}
for k,v in gef.items(): print(f'  gef/18.5 {k}: {v/18.5:.2f}')
assert round(31.1/18.5,2)==1.68 and round(20.4/18.5,2)==1.10
assert bad==[('NH3','H2SO4/2',14.5,12.4,2.1,2.0)]
print('PASS')
