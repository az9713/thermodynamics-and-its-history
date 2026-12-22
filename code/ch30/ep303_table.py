"""Numbers of section 30.3 (the table of 1887). Ends with PASS.
Table rows: Arrhenius, Z. phys. Chem. 1 (1887) pp. 634-636. Raoult lowerings and Kohlrausch
columns: as typed from page images in step6-checks/dissociation/primary1887.py."""
import math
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
R = {'HCl':(36.7,1.98),'HBr':(37.6,2.03),'HI':(37.5,2.03),'H2SiF6':(45.6,2.46),'HNO3':(35.8,1.94),'HClO3':(36.4,1.97),
 'HClO4':(38.7,2.09),'H2SO4':(38.2,2.06),'H2SeO4':(38.9,2.10),'H3PO4':(42.9,2.32),'H2SO3':(19.1,1.03),'HIO3':(24.0,1.30),
 'P(OH)3':(23.9,1.29),'B(OH)3':(20.5,1.11),'HCN':(19.4,1.05),'HCOOH':(19.3,1.04),'CH3COOH':(19.0,1.03),'oxalic':(23.2,1.25),
 'KCl':(33.6,1.82),'NaCl':(35.1,1.90),'LiCl':(36.8,1.99),'NH4Cl':(34.8,1.88),'KBr':(35.1,1.90),'KI':(35.2,1.90),
 'KCN':(32.2,1.74),'KNO3':(30.8,1.67),'NaNO3':(33.7,1.82),'NH4NO3':(32.0,1.73),'AgNO3':(29.6,1.60),'KClO3':(33.0,1.78),
 'K2SO4':(39.0,2.11),'Na2SO4':(35.4,1.91),'(NH4)2SO4':(37.0,2.00),'K2CO3':(41.8,2.26),'Na2CO3':(40.3,2.18),
 'Ba(NO3)2':(40.5,2.19),'Sr(NO3)2':(41.2,2.23),'Pb(NO3)2':(37.4,2.02),'BaCl2':(48.6,2.63),'SrCl2':(51.1,2.76),
 'CaCl2':(49.9,2.70),'MgCl2':(48.8,2.64),'MgSO4':(19.2,1.04),'ZnSO4':(18.2,0.98),'CuSO4':(18.0,0.97),
 'Cu acetate':(31.1,1.68),'HgCl2':(20.5,1.11),
 'CuCl2':(47.8,2.58),'Ca(NO3)2':(37.4,2.02),'Ba(OH)2':(49.7,2.69),'Sr(OH)2':(48.2,2.61),'Ca(OH)2':(48.0,2.59),
 'KOH':(35.3,1.91),'NaOH':(36.2,1.96),'LiOH':(37.4,2.02)}
M_=[1e-5,2e-5,6e-5,1e-4,2e-4,6e-4,1e-3,2e-3,6e-3,.01,.03,.05,.1,.5,1]
T=lambda s:[int(x) for x in s.split()]
# name: (equivalent weight g, Arrhenius alpha, column)
KK={'HCl':(36.5,.90,T('1254 2057 2968 3171 3340 3440 3455 3455 3438 3416 3369 3330 3244 3017 2780')),
 'HNO3':(63.0,.92,T('1144 1904 2863 3088 3285 3408 3427 3448 3421 3395 3328 3289 3225 2991 2770')),
 'H2SO4':(49.0,.60,T('1413 2077 2927 3118 3280 3342 3316 3240 3001 2855 2515 2343 2084 1899 1820')),
 'KOH':(56.1,.93,T('747 845 1474 1689 1892 2074 2110 2140 2141 2124 2078 2045 1986 1841 1718')),
 'KCl':(74.6,.86,T('1216 1217 1212 1209 1209 1199 1193 1185 1162 1147 1107 1083 1047 958 919')),
 'NH4Cl':(53.5,.84,T('1205 1209 1215 1209 1204 1197 1190 1180 1157 1142 1101 1078 1035 948 907')),
 'NaCl':(58.5,.82,T('1024 1028 1027 1029 1018 1014 1008 998 976 962 920 897 865 757 695')),
 'LiCl':(42.4,.75,T('965 955 945 943 938 926 921 911 889 875 834 811 775 661 591')),
 'KI':(166.0,.92,T('1207 1216 1216 1216 1214 1209 1203 1197 1176 1161 1123 1102 1069 997 968')),
 'KNO3':(101.1,.81,T('1215 1198 1220 1207 1199 1190 1180 1173 1140 1122 1067 1037 983 839 752')),
 'NaNO3':(85.0,.82,T('975 972 970 975 966 956 952 942 921 907 877 855 817 694 617')),
 'AgNO3':(169.9,.86,T('1080 1073 1077 1078 1077 1069 1068 1057 1033 1017 966 936 886 728 635')),
 'KClO3':(122.5,.83,T('1141 1135 1126 1122 1119 1109 1101 1091 1068 1053 1006 976 927 799')),
 'K2SO4':(87.1,.67,T('1275 1266 1254 1249 1241 1220 1207 1181 1130 1098 1008 959 897 736 672')),
 'Na2SO4':(71.0,.62,T('1054 1056 1038 1034 1026 1009 998 980 933 906 828 784 734 559 475')),
 'MgSO4':(60.2,.40,T('1056 1052 1036 1034 1015 967 935 881 773 715 587 532 474 330 270')),
 'ZnSO4':(80.7,.38,T('1060 1047 1032 1023 1001 953 919 861 744 685 556 500 431 302 249')),
 'CuSO4':(79.8,.35,T('1086 1084 1074 1062 1039 987 950 873 740 675 537 479 424 288 241')),
 'K2CO3':(69.1,.69,T('865 882 917 995 1128 1222 1221 1199 1124 1083 989 942 879 728 660')),
 'Na2CO3':(53.0,.61,T('697 715 790 874 988 1046 1037 1010 956 899 799 751 682 510 427'))}
def interp(col,m):
    x=M[:len(col)]
    for a,b,u,v in zip(x,x[1:],col,col[1:]):
        if a<=m<=b: return u+(v-u)*math.log(m/a)/math.log(b/a)
    raise ValueError(m)

rows = [l.split('|') for l in RAW.split('\n')]
CLS = {'N': 'non-conductors', 'B': 'bases', 'A': 'acids', 'S': 'salts'}
num = lambda s: None if s == '-' else float(s)
T = [dict(c=c, n=n, f=f, g=int(k), a=num(a), tf=num(tf), ic=num(ic)) for c, n, f, k, a, tf, ic in rows]
both = [r for r in T if r['tf'] is not None and r['ic'] is not None]
assert len(T) == 90 and len(both) == 86
assert [sum(r['c'] == c for r in T) for c in 'NBAS'] == [12, 15, 23, 40]
mean = lambda v: sum(v) / len(v)
rel = lambda r: abs(r['tf'] - r['ic']) / r['ic']
# ties are decided in decimal arithmetic: 'above t' means strictly larger
from decimal import Decimal as D
above_t = lambda r, t: abs(D(str(r['tf'])) - D(str(r['ic']))) > D(t) * D(str(r['ic']))
def corr(x, y):
    mx, my = mean(x), mean(y)
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
el = [r for r in both if r['c'] != 'N']
print('class n mean_d mean|d| rel% >5 >7.07 >10 >15 | |tf-g| |tf-1|')
for lab, sel in [('all', both)] + [(CLS[c], [r for r in both if r['c'] == c]) for c in 'NBAS'] + [('electrolytes', el)]:
    d = [r['tf'] - r['ic'] for r in sel]
    print(f"{lab:14s} {len(sel)} {mean(d):+.3f} {mean([abs(v) for v in d]):.3f} {100*mean([rel(r) for r in sel]):.1f}",
          *[sum(above_t(r, t) for r in sel) for t in ('0.05', str(math.hypot(.05, .05)), '0.10', '0.15')],
          f"| {mean([abs(r['tf']-r['g']) for r in sel]):.3f} {mean([abs(r['tf']-1) for r in sel]):.3f}")
print('r all %.3f electrolytes %.3f' % (corr([r['tf'] for r in both], [r['ic'] for r in both]), corr([r['tf'] for r in el], [r['ic'] for r in el])))
for g in (2, 3):
    s = [r for r in el if r['g'] == g]
    print(f"g={g} n={len(s)} r={corr([r['tf'] for r in s], [r['ic'] for r in s]):.3f}")
# null model: give each row the mean alpha of the other rows with the same class and g
loo, own, n = [], [], 0
for r in el:
    o = [q['a'] for q in T if q is not r and q['c'] == r['c'] and q['g'] == r['g'] and q['a'] is not None]
    if o:
        loo.append(abs(r['tf'] - (1 + (r['g'] - 1) * mean(o)))); own.append(abs(r['tf'] - r['ic']))
print(f'group-mean alpha: n={len(loo)} mean|d|={mean(loo):.3f}  own alpha mean|d|={mean(own):.3f}')
s = [r for r in both if r['c'] == 'S']
print('salts: freeze>cond', sum(r['tf'] > r['ic'] for r in s), 'freeze<cond', sum(r['tf'] < r['ic'] for r in s), 'equal', sum(r['tf'] == r['ic'] for r in s))
nc = [r for r in both if r['c'] == 'N']
print('non-conductors mean tf %.3f min %.2f max %.2f' % (mean([r['tf'] for r in nc]), min(r['tf'] for r in nc), max(r['tf'] for r in nc)))
by = {r['n']: r for r in T}
# (30.123) size of uncharged aggregates needed
EXC = ['Magnesiumsulfat', 'Ferrosulfat', 'Kupfersulfat', 'Zinksulfat', 'Jodkadmium', 'Kadmiumsulfat']
for n_ in EXC:
    r = by[n_]; g, a, tf = r['g'], r['a'], r['tf']
    s_ = (1 - a) / (tf - g * a)
    pair_min = 1 + (g - 1) * a - (1 - a) / 2
    assert abs(g * a + (1 - a) / s_ - tf) < 1e-9 and pair_min > tf
    print(f'{n_:16s} gA={g*a:.2f} pairs-min={pair_min:.3f} i_f={tf} s={s_:.1f}')
print('LiCl beta', round(by['Chlorlithium']['a'] / (by['Chlorlithium']['tf'] - 1), 2))
for n_ in ['Chlorlithium', 'Magnesiumchlorid', 'Chlorstrontium', 'Chlorcalcium', 'Lithion']:
    r = by[n_]; at = (r['tf'] - 1) / (r['g'] - 1); print(n_, 'alpha_from_freezing', round(at, 2), 'beta', round(r['a'] / at, 2))
r = by['Phosphorsaeure']; print('H3PO4 alpha needed', round((r['tf'] - 1) / 3, 2))
# later knowledge: first constant of phosphoric acid at 25 C, 10 g/L
K, c = 7.1e-3, 10 / 98.0
x = (-K + math.sqrt(K * K + 4 * K * c)) / (2 * c)
print(f'H3PO4 modern alpha1={x:.3f} i={1+x:.3f}')
# acetic and formic acid at 1 g/L and 10 g/L (later constants, check of the concentration)
for nm, Ka, M in [('acetic', 1.75e-5, 60.05), ('formic', 1.77e-4, 46.03)]:
    for gl in (1, 10):
        c = gl / M; x = (-Ka + math.sqrt(Ka * Ka + 4 * Ka * c)) / (2 * c); print(nm, gl, 'g/L alpha', round(x, 3))
# molality at 1 g in 100 g water
for nm, M in [('HCl', 36.46), ('KCl', 74.55), ('K2SO4', 174.26), ('cane sugar', 342.3)]:
    print(nm, 'molality', round(10 / M, 3))
# Raoult column
bad = {n_: v for n_, v in R.items() if abs(round(v[0] / 18.5 + 1e-9, 2) - v[1]) > 0.0051}
print('Raoult rows', len(R), 'disagree', bad)
assert set(bad) == {'KNO3'}
def interp(col, m):
    x = M_[:len(col)]
    for a_, b, u, v in zip(x, x[1:], col, col[1:]):
        if a_ <= m <= b: return u + (v - u) * math.log(m / a_) / math.log(b / a_)
    raise ValueError(m)
err = {10: [], 1: []}
for n_, (ew, al, col) in KK.items():
    for gl in err:
        err[gl].append(abs(interp(col, gl / ew) / max(col) - al))
    if n_ in ('KCl', 'NaCl', 'MgSO4', 'K2SO4', 'HCl'):
        print(' ', n_, al, round(interp(col, 10 / ew) / max(col), 2), round(interp(col, 1 / ew) / max(col), 2))
print(f'Kohlrausch n={len(KK)} mean|da| 10g/L {mean(err[10]):.3f} 1g/L {mean(err[1]):.3f}')
# Raoult's ion values (p. 647) against alpha from conductivity, same lowerings
NEG1, NEG2, POS1, POS2 = 20, 11, 15, 8
RA = {  # key: (table name, Raoult sum)
 'HCl': ('Chlorwasserstoff', POS1+NEG1), 'HBr': ('Bromwasserstoff', POS1+NEG1), 'HI': ('Jodwasserstoff', POS1+NEG1),
 'HNO3': ('Salpetersaeure', POS1+NEG1), 'HClO3': ('Chlorsaeure', POS1+NEG1), 'HClO4': ('Ueberchlorsaeure', POS1+NEG1),
 'H2SO4': ('Schwefelsaeure', 2*POS1+NEG2), 'H2SeO4': ('Selensaeure', 2*POS1+NEG2), 'KOH': ('Kali', POS1+NEG1),
 'NaOH': ('Natron', POS1+NEG1), 'LiOH': ('Lithion', POS1+NEG1), 'Ba(OH)2': ('Baryt', POS2+2*NEG1),
 'Sr(OH)2': ('Strontian', POS2+2*NEG1), 'Ca(OH)2': ('Kalk', POS2+2*NEG1),
 'KCl': ('Chlorkalium', 35), 'NaCl': ('Chlornatrium', 35), 'LiCl': ('Chlorlithium', 35), 'NH4Cl': ('Chlorammonium', 35),
 'KBr': ('Bromkalium', 35), 'KI': ('Jodkalium', 35), 'KCN': ('Cyankalium', 35), 'KNO3': ('Kaliumnitrat', 35),
 'NaNO3': ('Natriumnitrat', 35), 'NH4NO3': ('Ammoniumnitrat', 35), 'AgNO3': ('Silbernitrat', 35), 'KClO3': ('Kaliumchlorat', 35),
 'K2SO4': ('Kaliumsulfat', 41), 'Na2SO4': ('Natriumsulfat', 41), '(NH4)2SO4': ('Ammoniumsulfat', 41),
 'K2CO3': ('Kaliumcarbonat', 41), 'Na2CO3': ('Natriumcarbonat', 41),
 'Ba(NO3)2': ('Baryumnitrat', 48), 'Sr(NO3)2': ('Strontiumnitrat', 48), 'Pb(NO3)2': ('Bleinitrat', 48),
 'Ca(NO3)2': ('Calciumnitrat', 48), 'BaCl2': ('Chlorbaryum', 48), 'SrCl2': ('Chlorstrontium', 48),
 'CaCl2': ('Chlorcalcium', 48), 'MgCl2': ('Magnesiumchlorid', 48), 'CuCl2': ('Kupferchlorid', 48),
 'MgSO4': ('Magnesiumsulfat', 19), 'ZnSO4': ('Zinksulfat', 19), 'CuSO4': ('Kupfersulfat', 19),
 'Cu acetate': ('Kupferacetat', 48), 'HgCl2': ('Quecksilberchlorid', 48)}
def cmpfit(keys, label):
    da = [18.5 * by[RA[k][0]]['ic'] - R[k][0] for k in keys]
    dr = [RA[k][1] - R[k][0] for k in keys]
    f = lambda d: (mean([abs(v) for v in d]), math.sqrt(mean([v * v for v in d])))
    wins = sum(abs(a_) < abs(b) for a_, b in zip(da, dr))
    print(f'{label:28s} n={len(keys)} alpha: mean {f(da)[0]:.2f} rms {f(da)[1]:.2f} | Raoult: mean {f(dr)[0]:.2f} rms {f(dr)[1]:.2f} | alpha closer in {wins}')
keys = [k for k in RA if by[RA[k][0]]['ic'] is not None]
WEAKACID = {'H2SiF6': ('Kieselfluorwasserstoff', 41), 'H2SO3': ('Schweflige Saeure', 41), 'HIO3': ('Jodsaeure', 35),
  'P(OH)3': ('Phosphorige Saeure', 41), 'HCN': ('Cyanwasserstoff', 35), 'HCOOH': ('Ameisensaeure', 35),
  'CH3COOH': ('Essigsaeure', 35), 'oxalic': ('Oxalsaeure', 41)}
RA.update(WEAKACID)
cmpfit(keys + list(WEAKACID), 'with eight weak acids')
cmpfit(keys, 'all with both')
WEAKDISS = ['MgSO4', 'ZnSO4', 'CuSO4', 'Cu acetate', 'HgCl2']
cmpfit([k for k in keys if k not in WEAKDISS], 'highly split')
cmpfit(WEAKDISS, 'little split')
for k in ['HgCl2', 'Cu acetate', 'KCl', 'MgSO4']:
    print(' ', k, 'obs', R[k][0], 'alpha', round(18.5 * by[RA[k][0]]['ic'], 1), 'Raoult', RA[k][1])
print('HgCl2 p648 20.4/18.5 =', round(20.4 / 18.5, 3))
# weak rows (alpha<0.2)
w = [r for r in el if r['a'] < 0.2]
w2 = [r for r in w if r['n'] != 'Phosphorsaeure']
print('weak rows', len(w), round(mean([abs(r['tf']-r['ic']) for r in w]), 3), 'without H3PO4', round(mean([abs(r['tf']-r['ic']) for r in w2]), 3))
# neutralization heats, p. 643
HEAT = {'NaOH': [13.7, (13.7,0.0), (13.3,-0.4), (13.4,-0.3), (14.3,0.6), (15.8,2.1), (3.8,-9.9), (2.9,-10.8), (10.2,-3.5)],
 'KOH': [13.7, (13.8,0.1), (13.3,-0.4), (13.4,-0.3), (14.3,0.6), (15.7,2.0), (3.8,-9.9), (3.0,-10.7), (10.1,-3.6)],
 'NH3': [12.4, (12.5,0.1), (12.0,-0.4), (11.9,-0.5), (12.7,0.3), (14.5,2.0), (3.1,-9.3), (1.3,-11.1), (5.3,-7.1)],
 'Ca': [14.0, (13.9,-0.1), (13.4,-0.6), (13.5,-0.5), None, None, (3.9,-10.1), None, None],
 'Ba': [13.8, (13.9,0.1), (13.4,-0.4), (13.5,-0.3), None, None, None, None, None],
 'Sr': [14.1, (13.9,-0.2), (13.3,-0.8), (13.5,-0.6), None, None, None, None, None]}
cnt = off = 0
for b, v in HEAT.items():
    for x in v[1:]:
        if x:
            cnt += 1
            if abs(x[0] - v[0] - x[1]) > 0.051: off += 1; print('  heat off', b, x, v[0])
print('heat brackets', cnt, 'off', off)
print('13.7 kcal in kJ', round(13.7 * 4.184, 1))
# refraction, p. 645
RF = {'Chlorid': (18.44,15.11,14.44,3.3,4.0), 'Bromid': (25.34,21.70,20.63,3.6,4.7), 'Jodid': (35.33,31.59,31.17,3.7,4.2),
 'Nitrat': (21.80,18.66,17.24,3.1,4.5), 'Sulfat': (30.55,None,22.45,None,4.1), 'Hydrat': (12.82,9.21,5.95,3.6,6.8),
 'Formiat': (19.93,16.03,13.40,3.9,6.5), 'Acetat': (27.65,24.05,21.20,3.6,6.5), 'Tartrat': (57.60,50.39,45.18,3.6,6.2)}
for n_, (k, na, h, kna, kh) in RF.items():
    two = 2 if n_ in ('Sulfat', 'Tartrat') else 1
    print(' ', n_, None if na is None else round((k - na) / two, 2), kna, round((k - h) / two, 2), kh)
# Kohlrausch ion values: ratio of the reduced sets to the main set
for ion, a_, b in [('K',40,48), ('NH4',37,47), ('Na',22,31), ('Li',11,21), ('Ag',32,40), ('H',166,278), ('Mg',14,23), ('Zn',12,20), ('Cu',12,29), ('SO4 (second to third set)',22,40)]:
    print(' ', ion, round(a_ / b, 2))
print('Lambda0 HCl', 278 + 49, 'acetic', 278 + 23)
# equilibria, van 't Hoff p. 505
print('K pair', round(2.26/2.11, 3), round(2.38/2.33, 3), 'Na pair', round(2.18/1.91, 3), round(2.22/2.24, 3))
print('Ca', round(1/2.56, 4), round(1/0.37866, 3), round((1/0.37866 - 1)/2, 3), 'deficit of 1/3', round(100*(1 - (1/3)/0.37866), 1))
# sign of the specific-weight formula, p. 644
a_, b_, c_, d_, x_, y_ = 0.3, 0.2, 0.7, 0.9, 1e-5, 2e-5
exact = (1 + c_*x_ + d_*y_) / (1 + a_*x_ + b_*y_)
assert abs(exact - (1 + (c_-a_)*x_ + (d_-b_)*y_)) < 1e-8 < abs(exact - (1 + (c_-a_)*x_ + (b_-d_)*y_))

# ---- checks of the figures stated in the text ----
near = lambda x, y, tol: (abs(x - y) <= tol) or (_ for _ in ()).throw(AssertionError((x, y)))
d = [r['tf'] - r['ic'] for r in both]
near(mean(d), -0.038, 0.0005); near(mean([abs(v) for v in d]), 0.140, 0.0005); near(100 * mean([rel(r) for r in both]), 9.0, 0.05)
print('above', [sum(above_t(r, t) for r in both) for t in ('0.05', str(math.hypot(.05, .05)), '0.10', '0.15')])
near(math.hypot(5, 5), 7.07, 0.005)
near(corr([r['tf'] for r in both], [r['ic'] for r in both]), 0.926, 0.0005)
assert len(el) == 74
near(mean([abs(r['tf'] - 1) for r in el]), 0.729, 0.0005); near(mean([abs(r['tf'] - r['g']) for r in el]), 0.697, 0.0005)
near(mean(own), 0.141, 0.0005); near(mean(loo), 0.392, 0.0005); assert len(loo) == 72
near(mean(own) / mean(loo), 0.36, 0.005)
assert sum(r['g'] == 2 for r in el) == 44 and sum(r['g'] == 3 for r in el) == 28
above = [r['n'] for r in el if r['tf'] > r['g']]; below = [r['n'] for r in el if r['tf'] < 1]
print('above g', above, 'below 1', below)
assert len(above) == 6 and len(below) == 5
assert all(r['tf'] <= 1.05 * r['g'] for r in el if r['n'] in ('Lithion', 'Bromwasserstoff', 'Jodwasserstoff', 'Ueberchlorsaeure'))
off13 = [r for r in both if r['g'] == 3 and abs(round(1 + 2 * r['a'] + 1e-9, 2) - r['ic']) > 0.005]
assert len(off13) == 13 and all(abs(abs(1 + 2 * r['a'] - r['ic']) - 0.01) < 1e-9 for r in off13)
# mean errors of the 74 electrolyte rows and factor over class average
near(mean([abs(r['tf'] - r['ic']) for r in el]), 0.153, 0.0005)
assert mean(loo) / mean(own) > 2
# exercise 30.3 (sodium sulfate)
r = by['Natriumsulfat']
assert (r['a'], r['ic'], r['tf']) == (0.62, 2.24, 1.91)
near((r['ic'] - r['tf']) * 2 / (1 - r['a']), 1.74, 0.005); near(r['ic'] - (1 - r['a']) / 2, 2.05, 0.001)
near((1 - r['a']) / (r['tf'] - 3 * r['a']), 7.6, 0.05); near(r['a'] / ((r['tf'] - 1) / 2), 1.36, 0.005)
# molecular lowering of MgSO4 by the alpha rule; sulfates against Raoult's sum
near(18.5 * by['Magnesiumsulfat']['ic'], 25.9, 0.05)
assert all(abs(19 - R[k][0]) <= 1.2 + 1e-9 for k in ('MgSO4', 'ZnSO4', 'CuSO4'))


# (30.122) under an error of 5 per cent in i_f
for n_ in EXC:
    r = by[n_]; g, a, tf = r['g'], r['a'], r['tf']
    lo, hi = ((1 - a) / (tf * f - g * a) for f in (1.05, 0.95))
    print(f'{n_:16s} s range {lo:.2f} to {hi:.2f}')
S = lambda n_, f: (1 - by[n_]['a']) / (by[n_]['tf'] * f - by[n_]['g'] * by[n_]['a'])
assert [n_ for n_ in EXC if S(n_, 1.05) < 2] == ['Ferrosulfat']
four = {'Borsaeure', 'Cyanwasserstoff', 'Schwefelwasserstoff', 'Anilin'}
e4 = [r for r in el if r['n'] not in four]
for v, w in ((mean([abs(r['tf'] - r['g']) for r in e4]), 0.677), (mean([abs(r['tf'] - 1) for r in e4]), 0.765), (mean([abs(r['tf'] - r['ic']) for r in e4]), 0.156)):
    assert abs(v - w) < 0.0005, (v, w)
assert all(r['ic'] < round(1 + 2 * r['a'] + 1e-9, 2) for r in off13)
# Arrhenius, Z. phys. Chem. 2 (1888) p. 502: deviations in per cent; Raoult (R), new at the two highest dilutions (A1, A2)
R88 = [6,6,7,10,16,17,11,4,8,3,4,0,10,2,0,87,43,10, 12,16,4,14,13,9,15,8,10,13,10,8,40,26,29,28,44]
A1 = [3,3,7,1,4,2,3,4,4,9,4,8,4,4,3,5,5,12, 2,5,7,8,9,9,7,9,12,6,12,7,2,6,7,5,1]
A2 = [6,0,2,5,4,3,2,1,2,10,7,11,2,3,1,1,1,9, 3,3,5,9,5,1,6,9,6,10,12,6,10,5,17,15,8]
assert len(R88) == len(A1) == len(A2) == 35
rms = lambda v: math.sqrt(sum(x * x for x in v) / len(v))
print('1888 rms', round(rms(R88), 1), round(rms(A1), 1), round(rms(A2), 1), 'means', round(mean(R88), 1), round(mean(A1), 1), round(mean(A2), 1), 'printed 22.5 6.5 7.2')
# rows beyond the bounds (section 30.3, subsection 5); boric acid is counted apart
out = [r for r in el if (r['tf'] > r['g'] or r['tf'] < 1) and r['n'] != 'Borsaeure']
assert len(out) == 10
assert len([r for r in out if abs(r['tf'] - (r['g'] if r['tf'] > 1 else 1)) <= 0.05 * (r['g'] if r['tf'] > 1 else 1)]) == 6
flu = [r for r in el if r['tf'] == 2.46]
assert len(flu) == 1 and flu[0]['g'] == 2 and 1 <= flu[0]['tf'] <= 3
# size of the disagreement against errors of 5 per cent in each column
assert sum(above_t(r, '0.10') for r in both) == 21
assert sum(above_t(r, '0.14') for r in both) == 14 == sum(above_t(r, str(2 * math.hypot(.05, .05))) for r in both)
near(len(both) * math.erfc(2 / math.sqrt(2)), 4, 0.1)
print('PASS')
