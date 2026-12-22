"""Arrhenius 1887, ZPC 1, pp. 634-636 (leaves 639-641): every row, read on the page image.
Recomputes i = 1 + (k-1)*alpha and measures the agreement of the two printed i columns."""
from decimal import Decimal as D, ROUND_HALF_UP
import math
# class | substance | formula | k | alpha | i_freeze | i_cond   (- = dash in print)
RAW = """N|Methylalkohol|CH3OH|1|0.00|0.94|1.00
N|Aethylalkohol|C2H5OH|1|0.00|0.94|1.00
N|Butylalkohol|C4H9OH|1|0.00|0.93|1.00
N|Glycerin|C3H5(OH)3|1|0.00|0.92|1.00
N|Mannit|C6H14O6|1|0.00|0.97|1.00
N|Invertzucker|C6H12O6|1|0.00|1.04|1.00
N|Rohrzucker|C12H22O11|1|0.00|1.00|1.00
N|Phenol|C6H5OH|1|0.00|0.84|1.00
N|Aceton|C3H6O|1|0.00|0.92|1.00
N|Aethylaether|(C2H5)2O|1|0.00|0.90|1.00
N|Aethylacetat|C4H8O2|1|0.00|0.96|1.00
N|Acetamid|C2H3ONH2|1|0.00|0.96|1.00
B|Baryt|Ba(OH)2|3|0.84|2.69|2.67
B|Strontian|Sr(OH)2|3|0.86|2.61|2.72
B|Kalk|Ca(OH)2|3|0.80|2.59|2.59
B|Lithion|LiOH|2|0.83|2.02|1.83
B|Natron|NaOH|2|0.88|1.96|1.88
B|Kali|KOH|2|0.93|1.91|1.93
B|Thallion|TlOH|2|0.90|1.79|1.90
B|Tetramethylammoniumhydrat|(CH3)4NOH|2|-|1.99|-
B|Tetraaethylammoniumhydrat|(C2H5)4NOH|2|0.92|-|1.92
B|Ammoniak|NH3|2|0.01|1.03|1.01
B|Methylamin|CH3NH2|2|0.03|1.00|1.03
B|Trimethylamin|(CH3)3N|2|0.03|1.09|1.03
B|Aethylamin|C2H5NH2|2|0.04|1.00|1.04
B|Propylamin|C3H7NH2|2|0.04|1.00|1.04
B|Anilin|C6H5NH2|2|0.00|0.83|1.00
A|Chlorwasserstoff|HCl|2|0.90|1.98|1.90
A|Bromwasserstoff|HBr|2|0.94|2.03|1.94
A|Jodwasserstoff|HJ|2|0.96|2.03|1.96
A|Kieselfluorwasserstoff|H2SiF6|2|0.75|2.46|1.75
A|Salpetersaeure|HNO3|2|0.92|1.94|1.92
A|Chlorsaeure|HClO3|2|0.91|1.97|1.91
A|Ueberchlorsaeure|HClO4|2|0.94|2.09|1.94
A|Schwefelsaeure|H2SO4|3|0.60|2.06|2.19
A|Selensaeure|H2SeO4|3|0.66|2.10|2.31
A|Phosphorsaeure|H3PO4|4|0.08|2.32|1.24
A|Schweflige Saeure|H2SO3|3|0.14|1.03|1.28
A|Schwefelwasserstoff|H2S|3|0.00|1.04|1.00
A|Jodsaeure|HJO3|2|0.73|1.30|1.73
A|Phosphorige Saeure|P(OH)3|2|0.46|1.29|1.46
A|Borsaeure|B(OH)3|1|0.00|1.11|1.00
A|Cyanwasserstoff|HCN|2|0.00|1.05|1.00
A|Ameisensaeure|HCOOH|2|0.03|1.04|1.03
A|Essigsaeure|CH3COOH|2|0.01|1.03|1.01
A|Buttersaeure|C3H7COOH|2|0.01|1.01|1.01
A|Oxalsaeure|(COOH)2|3|0.25|1.25|1.49
A|Weinsaeure|C4H6O6|3|0.06|1.05|1.11
A|Aepfelsaeure|C4H6O5|3|0.04|1.08|1.07
A|Milchsaeure|C3H6O3|2|0.03|1.01|1.03
S|Chlorkalium|KCl|2|0.86|1.82|1.86
S|Chlornatrium|NaCl|2|0.82|1.90|1.82
S|Chlorlithium|LiCl|2|0.75|1.99|1.75
S|Chlorammonium|NH4Cl|2|0.84|1.88|1.84
S|Jodkalium|KJ|2|0.92|1.90|1.92
S|Bromkalium|KBr|2|0.92|1.90|1.92
S|Cyankalium|KCN|2|0.88|1.74|1.88
S|Kaliumnitrat|KNO3|2|0.81|1.67|1.81
S|Natriumnitrat|NaNO3|2|0.82|1.82|1.82
S|Ammoniumnitrat|NH4NO3|2|0.81|1.73|1.81
S|Kaliumacetat|KC2H3O2|2|0.83|1.86|1.83
S|Natriumacetat|NaC2H3O2|2|0.79|1.73|1.79
S|Kaliumformiat|KCHO2|2|0.83|1.90|1.83
S|Silbernitrat|AgNO3|2|0.86|1.60|1.86
S|Kaliumchlorat|KClO3|2|0.83|1.78|1.83
S|Kaliumcarbonat|K2CO3|3|0.69|2.26|2.38
S|Natriumcarbonat|Na2CO3|3|0.61|2.18|2.22
S|Kaliumsulfat|K2SO4|3|0.67|2.11|2.33
S|Natriumsulfat|Na2SO4|3|0.62|1.91|2.24
S|Ammoniumsulfat|(NH4)2SO4|3|0.59|2.00|2.17
S|Kaliumoxalat|K2C2O4|3|0.66|2.43|2.32
S|Chlorbaryum|BaCl2|3|0.77|2.63|2.54
S|Chlorstrontium|SrCl2|3|0.75|2.76|2.50
S|Chlorcalcium|CaCl2|3|0.75|2.70|2.50
S|Kupferchlorid|CuCl2|3|-|2.58|-
S|Zinkchlorid|ZnCl2|3|0.70|-|2.40
S|Baryumnitrat|Ba(NO3)2|3|0.57|2.19|2.13
S|Strontiumnitrat|Sr(NO3)2|3|0.62|2.23|2.23
S|Calciumnitrat|Ca(NO3)2|3|0.67|2.02|2.33
S|Bleinitrat|Pb(NO3)2|3|0.54|2.02|2.08
S|Magnesiumsulfat|MgSO4|2|0.40|1.04|1.40
S|Ferrosulfat|FeSO4|2|0.35|1.00|1.35
S|Kupfersulfat|CuSO4|2|0.35|0.97|1.35
S|Zinksulfat|ZnSO4|2|0.38|0.98|1.38
S|Kupferacetat|Cu(C2H3O2)2|3|0.33|1.68|1.66
S|Magnesiumchlorid|MgCl2|3|0.70|2.64|2.40
S|Quecksilberchlorid|HgCl2|3|0.03|1.11|1.05
S|Jodkadmium|CdJ2|3|0.28|0.94|1.56
S|Kadmiumnitrat|Cd(NO3)2|3|0.73|2.32|2.46
S|Kadmiumsulfat|CdSO4|2|0.35|0.75|1.35"""
rows=[l.split('|') for l in RAW.split('\n')]
cls={'N':'non-conductors','B':'bases','A':'acids','S':'salts'}
n={c:sum(r[0]==c for r in rows) for c in cls}
print('rows',len(rows),{cls[c]:n[c] for c in cls})
q=D('0.01')
exact=0; off=[]; bad=[]
for c,name,f,k,a,tf,ic in rows:
    k=int(k)
    if ic=='-' or a=='-': continue
    calc=(1+(k-1)*D(a)).quantize(q,ROUND_HALF_UP)
    if calc==D(ic): exact+=1; continue
    d=D(ic)-(1+(k-1)*D(a))
    # alpha printed to 2 places: true alpha within +-0.005, i printed to 2 places
    ok=abs(d)<=(k-1)*D('0.005')+D('0.005')
    off.append((f,k,a,ic,str(calc)))
    if not ok: bad.append(f)
print('column i_cond: exact',exact,'differ',len(off),'outside rounding of alpha',bad)
for o in off: print('  ',o)
pairs=[(r[0],r[2],int(r[3]),float(r[5]),float(r[6])) for r in rows if r[5]!='-' and r[6]!='-']
print('rows with both i values',len(pairs))
def stat(sel,label):
    d=[x[3]-x[4] for x in sel]; rel=[abs(x[3]-x[4])/x[4] for x in sel]
    print(f'{label:34s} n={len(d):3d} mean={sum(d)/len(d):+.3f} mean|d|={sum(map(abs,d))/len(d):.3f} rms={math.sqrt(sum(v*v for v in d)/len(d)):.3f} mean rel={100*sum(rel)/len(rel):.1f}% >5%:{sum(v>0.05 for v in rel)} >10%:{sum(v>0.10 for v in rel)} >15%:{sum(v>0.15 for v in rel)}')
stat(pairs,'all')
for c in cls: stat([p for p in pairs if p[0]==c],cls[c])
el=[p for p in pairs if p[0]!='N']
stat(el,'bases+acids+salts')
excl={'H2SiF6','MgSO4','FeSO4','CuSO4','ZnSO4','CdSO4','CdJ2'}
stat([p for p in el if p[1] not in excl],'electrolyte rows less his exceptions')
stat([p for p in el if p[1] not in excl and p[4]>=1.5],'  of these, i_cond>=1.5')
# correlation
def corr(sel):
    x=[p[3] for p in sel];y=[p[4] for p in sel];mx=sum(x)/len(x);my=sum(y)/len(y)
    return sum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
print('Pearson r all',round(corr(pairs),3),'electrolytes',round(corr(el),3))
print('worst rows (|i_f - i_c| >= 0.15), relative to i_c:')
for p in sorted(pairs,key=lambda p:-abs(p[3]-p[4])):
    if abs(p[3]-p[4])>=0.15: print(f'   {p[1]:14s} k={p[2]} freeze {p[3]:.2f} cond {p[4]:.2f} diff {p[3]-p[4]:+.2f} ({100*(p[3]-p[4])/p[4]:+.0f}%)')
assert len(rows)==sum(n.values()) and not bad
print('PASS')
