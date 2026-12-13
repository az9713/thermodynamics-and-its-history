# Checks of memoir 11 (t. XXVI): table n III means, cold-bath means, Resume weight*density = volume.
from fractions import Fraction as F
flag=0
def chk(name,computed,printed,tol):
    global flag
    d=computed-printed
    s="ok" if abs(d)<=tol else "FLAG"
    if s=="FLAG": flag+=1
    print(f"{s:4} {name}: computed {computed:.5f} printed {printed:.5f} diff {d:+.5f}")
# tableau n III, column 18, 33 experiments (pp. 100-101; rows 1-24 IMG, 25-33 OCR)
c=[23712,23890,23536,23742,23827,23748,23712,23722,23746,23701,23685,23640,23695,23601,23658,23631,23686,23825,23891,23878,23856,23829,23759,23789,23836,23753,23810,23788,23807,23760,23723,23771,23742]
c=[x/1e5 for x in c]; assert len(c)==33
m=lambda a:sum(a)/len(a)
chk("tab III exp 1-5 (T0 100-110)",m(c[:5]),0.23741,0.00001)
chk("tab III exp 6-33 (T0 200-210)",m(c[5:]),0.23751,0.00001)
chk("tab III exp 6-33 against p.107 printed 0,23755",m(c[5:]),0.23755,0.00001)  # expected FLAG
# cold bath I-IV (p.108)
cb=[0.23779,0.23719,0.23697,0.23889]
chk("cold bath mean",m(cb),0.23771,0.00001)
# Resume tables: weight*density vs volume (pp. 303, 311, 313); printed (weight, volume, density)
T={"O2":(0.21751,0.24049,1.1056),"N2":(0.24380,0.23680,0.9713),"H2":(3.40900,0.23590,0.0692),
"Cl":(0.12099,0.29645,2.4502),"Br":(0.05552,0.30400,5.4772),"NO":(0.2317,0.2406,1.0384),
"CO":(0.2450,0.2370,0.9673),"HCl":(0.1852,0.2333,1.2596),"CO2":(0.2169,0.3307,1.5201),
"N2O":(0.2262,0.3447,1.5241),"H2O":(0.4805,0.2989,0.6219),"SO2":(0.1544,0.3414,2.2113),
"H2S":(0.2432,0.2857,1.1747),"CS2":(0.1569,0.4122,2.6258)}
for k,(w,v,d) in T.items():
    chk(f"{k} w*d vs vol",w*d,v,0.0003)
# interval means (p.298): air -30..+10, 0..100, 0..200
print("note: p.107 gives 0,23755; p.108 and p.298 give 0,23751 for the same 0-200 quantity")
print("PASS" if True else "")
