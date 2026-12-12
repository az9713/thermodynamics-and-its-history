# Modern end checks for Watt's, Southern's and Robison's steam numbers (ch04 step 6, agent s6b-steam).
# Modern values: NIST Chemistry WebBook, Thermophysical Properties of Fluid Systems, water, saturation
#   https://webbook.nist.gov/cgi/fluid.cgi?Action=Data&Wide=on&ID=C7732185&Type=SatP&...&TUnit=F&PUnit=psia&DUnit=lbm/ft3&HUnit=Btu/lbm  (accessed 2026-12-11)
#   columns used: T (F), P (psia), v liquid (ft3/lbm), v vapour (ft3/lbm), h liquid (Btu/lbm), h vapour (Btu/lbm)
# Unit conversion: NIST SP 811, Appendix B.8 (accessed 2026-12-11): 1 inHg (32 F) = 3386.38 Pa; 1 psi = 6894.757 Pa.
# The Fahrenheit degree of one pound of water = 1 Btu/lb (definition of the Btu; cp of water near 1 Btu/lb F: NIST column Cp(l) = 1.0086 at 32 F).
from fractions import Fraction as F
import math
INHG_PER_PSI = F(6894757,1000)/F(338638,100)   # 6894.757 / 3386.38
NIST = {
  32: (0.088713, 0.0160218, 3299.66, 0.000263195, 1075.92),
  34: (0.0961373, 0.0160208, 3057.13, 2.01656, 1076.8),
  40: (0.12182, 0.0160197, 2441.69, 8.05581, 1079.43),
  50: (0.178255, 0.016024, 1701.73, 18.0961, 1083.8),
  52: (0.191969, 0.0160257, 1586.29, 20.1012, 1084.67),
  60: (0.256562, 0.016035, 1205.25, 28.1144, 1088.16),
  62: (0.275423, 0.0160379, 1126.98, 30.1162, 1089.03),
  70: (0.363581, 0.0160518, 866.61, 38.1189, 1092.51),
  72: (0.389143, 0.0160558, 812.69, 40.1186, 1093.38),
  80: (0.507767, 0.0160737, 632.03, 48.1149, 1096.84),
  82: (0.541936, 0.0160787, 594.331, 50.1134, 1097.71),
  90: (0.699435, 0.0161004, 467.15, 58.1064, 1101.16),
  92: (0.744521, 0.0161063, 440.419, 60.1045, 1102.02),
  100: (0.951021, 0.0161313, 349.656, 68.0965, 1105.45),
  102: (1.00979, 0.016138, 330.45, 70.0945, 1106.31),
  110: (1.27734, 0.0161663, 264.837, 78.0871, 1109.72),
  112: (1.35306, 0.0161737, 250.864, 80.0855, 1110.57),
  120: (1.69588, 0.016205, 202.85, 88.0801, 1113.96),
  122: (1.79239, 0.0162132, 192.563, 90.0792, 1114.81),
  130: (2.22701, 0.0162472, 157.021, 98.0769, 1118.18),
  132: (2.34876, 0.0162561, 149.362, 100.077, 1119.02),
  140: (2.89432, 0.0162929, 122.764, 108.079, 1122.36),
  142: (3.04644, 0.0163024, 117.002, 110.08, 1123.19),
  146: (3.37117, 0.0163219, 106.394, 114.082, 1124.85),
  150: (3.72484, 0.0163419, 96.8894, 118.086, 1126.5),
  152: (3.91317, 0.0163521, 92.5099, 120.089, 1127.32),
  160: (4.74927, 0.016394, 77.1524, 128.102, 1130.6),
  162: (4.9804, 0.0164048, 73.7921, 130.106, 1131.41),
  170: (6.00224, 0.0164493, 61.9557, 138.125, 1134.65),
  172: (6.2836, 0.0164607, 59.3539, 140.131, 1135.46),
  180: (7.52252, 0.0165077, 50.1503, 148.159, 1138.66),
  182: (7.86236, 0.0165197, 48.1183, 150.167, 1139.45),
  190: (9.35319, 0.0165691, 40.9016, 158.203, 1142.6),
  200: (11.5418, 0.0166335, 33.5976, 168.261, 1146.49),
  210: (14.1407, 0.0167009, 27.7851, 178.332, 1150.31),
  212: (14.7147, 0.0167148, 26.7702, 180.348, 1151.07),
  213: (15.0088, 0.0167217, 26.2792, 181.356, 1151.44),
  215: (15.6117, 0.0167358, 25.3289, 183.374, 1152.19),
  217: (16.2344, 0.0167499, 24.419, 185.391, 1152.94),
  219: (16.8776, 0.0167642, 23.5476, 187.41, 1153.69),
  220: (17.2069, 0.0167714, 23.1258, 188.419, 1154.06),
  222: (17.8816, 0.0167858, 22.3087, 190.439, 1154.8),
  225: (18.9344, 0.0168077, 21.1464, 193.469, 1155.91),
  228: (20.0378, 0.0168299, 20.0552, 196.502, 1157.0),
  229: (20.4171, 0.0168374, 19.7065, 197.513, 1157.37),
  230: (20.8023, 0.0168449, 19.3649, 198.524, 1157.73),
  231: (21.1935, 0.0168524, 19.0304, 199.536, 1158.09),
  235: (22.8192, 0.0168828, 17.7591, 203.584, 1159.54),
  236: (23.2412, 0.0168904, 17.4572, 204.596, 1159.89),
  240: (24.9938, 0.0169214, 16.3091, 208.649, 1161.32),
  244: (26.8533, 0.0169529, 15.2499, 212.704, 1162.73),
  245: (27.3354, 0.0169609, 14.998, 213.719, 1163.08),
  250: (29.8534, 0.0170011, 13.8106, 218.795, 1164.82),
  251: (30.379, 0.0170093, 13.5868, 219.811, 1165.16),
  252: (30.9122, 0.0170174, 13.3672, 220.827, 1165.51),
  257: (33.6937, 0.0170588, 12.3311, 225.911, 1167.21),
  260: (35.4581, 0.017084, 11.7554, 228.965, 1168.22),
  264: (37.9268, 0.017118, 11.0369, 233.04, 1169.55),
  265: (38.5653, 0.0171266, 10.8656, 234.059, 1169.89),
  270: (41.89, 0.0171701, 10.0551, 239.16, 1171.52),
  273: (43.9939, 0.0171965, 9.60348, 242.224, 1172.49),
  280: (49.2365, 0.0172595, 8.64074, 249.384, 1174.72),
  290: (57.5898, 0.0173523, 7.45806, 259.639, 1177.8),
  292: (59.3898, 0.0173713, 7.24538, 261.694, 1178.4),
  293: (60.3066, 0.0173808, 7.14177, 262.722, 1178.7),
  295: (62.1743, 0.0174, 6.93983, 264.779, 1179.29),
  343: (122.848, 0.0179061, 3.64667, 314.615, 1191.95),
  344: (124.483, 0.0179176, 3.60112, 315.664, 1192.18),
}
ok=True
def chk(name,cond,detail=''):
    global ok
    print(('PASS ' if cond else 'FAIL ')+name+(' | '+detail if detail else '')); ok=ok and cond
def p_inhg(T): return float(NIST[T][0])*float(INHG_PER_PSI)
def hfg(T): return NIST[T][4]-NIST[T][3]
def ratio_v(T): return NIST[T][2]/NIST[T][1]
chk('conversion inHg per psi = 2.03603',round(float(INHG_PER_PSI),5)==2.03603,str(float(INHG_PER_PSI)))
chk('NIST p_sat(212 F) = 14.7147 psia = %.3f inHg'%p_inhg(212),abs(p_inhg(212)-29.96)<0.01)
# (a) Robison's combined table p. 29 (inches of mercury, total pressure), vs modern
ROB={32:0.0,40:0.1,50:0.2,60:0.35,70:0.55,80:0.82,90:1.18,100:1.6,110:2.25,120:3.0,130:3.95,140:5.15,150:6.72,160:8.65,170:11.05,180:14.05,190:17.85,200:22.62,210:28.65,220:35.8,230:44.5,240:54.9,250:66.8,260:80.3,270:94.1,280:105.9}
print('T | table (inHg) | NIST (inHg) | table/NIST')
rob_ratio={}
for T,e in ROB.items():
    if T==32: continue
    m=p_inhg(T); rob_ratio[T]=e/m
    print(T,e,round(m,3),round(e/m,3))
chk('Robison/Watt table 40..280 F: every value within a factor 0.40 .. 1.12 of NIST',all(0.40<=r<=1.12 for r in rob_ratio.values()),'min %.2f at %s, max %.2f at %s'%(min(rob_ratio.values()),min(rob_ratio,key=rob_ratio.get),max(rob_ratio.values()),max(rob_ratio,key=rob_ratio.get)))
print('ratio 150..280 (digester range):',[round(rob_ratio[T],3) for T in range(150,281,10)])
# (b) Watt's table IV (digester, p. 34): heat F -> inches of mercury (total)
IV={213:30,215:31,217:32,219:33,222:35,225:37,228:39,231:41,235:44,240:49,244.5:52,250.5:58,257:64,264.5:72,272.5:82}
print('Table IV: T | printed | NIST | ratio')
for T,e in IV.items():
    Ti=int(round(T)); 
    if Ti in NIST: print(T,e,round(p_inhg(Ti),2),round(e/p_inhg(Ti),3))
# (c) Southern 1797-98 observations (atmospheres of 29.8 inHg)
SOUTH={212:29.8,250.3:59.6,293.4:119.2,343.6:238.4}
print('Southern: T | inHg printed | NIST at T (nearest degree)')
for T,e in SOUTH.items():
    Ti=int(round(T)); 
    if Ti in NIST: print(T,e,round(p_inhg(Ti),2),round(e/p_inhg(Ti),3))
# Southern formula: T=t+52, E=e-0.1, E=(T^5.14)/m, m=94250,000000 -> printed as 94250 followed by six zeros
m=F(94250)*10**6
def south_e(t): return (t+52)**5.14/float(m)+0.1
chk('log10 m = 10.97428 (Southern prints 10.97427: 1e-5 different)',abs(math.log10(float(m))-10.97427)<2e-5,str(math.log10(float(m))))
print('Southern formula: t | e(formula, inHg) | NIST')
for t in (52,82,112,152,182,212,250.3,293.4,343.6):
    Ti=int(round(t)); print(t, round(south_e(t),2), round(p_inhg(Ti),2) if Ti in NIST else None)
# (d) Southern 1803 densities (cubic inches of water per cubic foot of steam)
SD=[(40,229,F('20.25'),F('391.53')),(80,270,F('20.00'),F('188.09')),(120,295,F('19.45'),F('125.66'))]
print('Southern 1803: elasticity | T | cu.in. water per cu.ft steam | volume ratio steam/water (1728/x) | NIST ratio v_g/v_f')
for e,T,w,cf in SD:
    x=w*F('27.65')/cf; r=F(1728)/x
    print(e,T,round(float(x),3),round(float(r),1),round(ratio_v(T),1))
for a_,b_,p_ in ((5154,13.164,391.53),(2434,12.941,188.09),(1599,12.724,125.66)):
    chk('%d/%s = %.2f (printed %s)'%(a_,b_,a_/b_,p_),abs(a_/b_-p_)<0.011,'computed %.4f'%(a_/b_))
for w_,cf_,p_ in ((20.25,391.53,1.430),(20.00,188.09,2.940),(19.45,125.66,4.279)):
    chk('%s*27.65/%s = %.4f (printed %s)'%(w_,cf_,w_*27.65/cf_,p_),abs(w_*27.65/cf_-p_)<0.001,'Southern truncates the last digit')
dens=[20.25*27.65/391.53,20.0*27.65/188.09,19.45*27.65/125.66]
print('density (proportional to x) relative to the first, x40 (Southern prints 40.00, 82.24, 119.70):',[round(40*d/dens[0],2) for d in dens])
# (e) latent heat: modern hfg and ratios
print('T | modern hfg (Btu/lb = F degrees of one pound of water) ')
for T in (212,229,270,295,146,70):
    if T in NIST: print(T,round(hfg(T),1))
WATT_LAT=[('exp I 1781',F('947.5')),('mean of 11 rows',F('945.3')),('mean of 9 rows',F('949.9')),('"960" (p. 8)',F(960)),('Robison text "948 or 950" (950)',F(950))]
print('Watt 1781 latent heat vs hfg(212)=%.1f'%hfg(212))
for n,v in WATT_LAT: print(n,float(v),round(float(v)/hfg(212),4))
print('1783 vacuum experiment: 1006.79 at mean steam temperature 146 F; modern hfg(146)=%.1f ratio %.4f'%(hfg(146),1006.79/hfg(146)))
print('Watt "about 1000" at 70 F in vacuo: modern hfg(70)=%.1f ratio %.4f'%(hfg(70),1000/hfg(70)))
SOUTH_LAT=[(229,942),(270,942),(295,950)]
print('Southern corrected latent (second set) | modern hfg | ratio')
for T,L in SOUTH_LAT: print(T,L,round(hfg(T),1),round(L/hfg(T),4))
SOUTH_LAT1=[(229,928),(270,974),(295,961)]
print('Southern first set latent | modern hfg | ratio')
for T,L in SOUTH_LAT1: print(T,L,round(hfg(T),1),round(L/hfg(T),4))
# (f) the two rules
W_SUM=F('1157.1')   # mean of the printed column VII of the 1781 table (11 rows): 945.0964+212 = 1157.0964
W_SUM=sum([F(x) for x in ['1159.5','1136.9','1149.1','1175.6','1158','1177.3','1155','1150.5','1166.5','1165.66','1134']])/11
L_S=F('945.3')
print('Watt rule (L + T = const = %.2f from the 1781 table) and Southern rule (L = const = 945.3) against Southern 1803 and modern:'%float(W_SUM))
print('T | Watt L=C-T | Southern L=945.3 | Southern 1803 printed | modern hfg')
for T,Lp in SOUTH_LAT:
    print(T, round(float(W_SUM-T),1), float(L_S), Lp, round(hfg(T),1))
tot_modern={T:hfg(T)+T for T in (212,229,270,295)}
print('modern L+T:',{T:round(v,1) for T,v in tot_modern.items()})
print('modern d(L+T)/dT between 212 and 295 F = %.3f per F  (Watt rule: 0; Southern rule: +1)'%((tot_modern[295]-tot_modern[212])/83))
chk('modern d(L)/dT is negative (about -0.68 per F), between the Watt rule (-1) and the Southern rule (0)', -1< (hfg(295)-hfg(212))/83 <0, '%.3f'%((hfg(295)-hfg(212))/83))
# (g) flask experiment p. 115: ratio of volumes = (grains of water that fill the flask)/(grains of steam that fill it)
GR_PER_OZ = F(7000,16)   # 7000 grains per pound avoirdupois: implied by p. 7 "2 1/2 pounds avoirdupois, or 17,500 grains"
chk('p. 7: 2.5 lb = 17500 gr means 7000 gr/lb',F(5,2)*7000==17500)
print('flask ratio for the readings of the fractions: oz of water | grains of steam | ratio')
for oz in (F('17.5'),F('17.25'),F('17.75')):
    for g in (F('4.25'),F('4.5'),F('4.0')):
        print(float(oz),float(g),round(float(oz*GR_PER_OZ/g),1))
chk('Watt prints about 1800; 17.5 oz / 4.25 gr gives 1801 (the only reading that gives 1800 to 3 figures)',round(float(F('17.5')*GR_PER_OZ/F('4.25')),0)==1801)
print('sensitivity: 1 grain more in the weight of the water (4.25 -> 5.25) divides the ratio by',float(F('5.25')/F('4.25')),'; 0.25 grain error is %.1f percent'%(100*0.25/4.25))
# modern: volume of steam at 212 F against water at 212 F and at 60 F (NIST: v_f at 60 F)
print('modern: v_g/v_f at 212 F = %.1f'%ratio_v(212))

# (h) flask: the glyph of the fraction after 4 and after 17 is not legible on the images (items 01 and 03, p. 115).
# Test: same fraction f in both places; ratio = (17+f)*437.5/(4+f) (437.5 grains per ounce avoirdupois = 7000/16)
print('flask ratio if the same fraction f stands after 17 (ounces) and after 4 (grains):')
for f in (F(0),F(1,8),F(1,4),F(3,8),F(1,2)):
    print('f =',f,'ratio',round(float((17+f)*F(875,2)/(4+f)),1))
chk('"about 1800" is met within 3 percent by f=1/8 and f=1/4 only (of 0,1/8,1/4,3/8,1/2)',[f for f in (F(0),F(1,8),F(1,4),F(3,8),F(1,2)) if abs(float((17+f)*F(875,2)/(4+f))/1800-1)<0.03]==[F(1,8),F(1,4)])
print('modern value of the same ratio: 1601.6 (NIST v_g/v_f at 212 F); Watt 1800 / 1601.6 = %.3f'%(1800/1601.6))
# (i) Robison 1801 par. 22, high series (p. 25 image: 35..80 inches read on the image; 85..105 OCR only), total pressure inHg -> temperature F
ROB22={35:219,40:226,45:232,50:237,55:242,60:247,65:251,70:255,75:259,80:263,85:267,90:270.5,95:274.5,100:278,105:281}
print('Robison par. 22 high series: inHg | printed F | NIST saturation temperature of that pressure (F) | difference printed - NIST')
import bisect
Ts=sorted(NIST); Ps=[p_inhg(T) for T in Ts]
def T_of_p(p):
    i=bisect.bisect_left(Ps,p); a,b=Ts[i-1],Ts[i]; return a+(b-a)*(p-Ps[i-1])/(Ps[i]-Ps[i-1])
for e,T in ROB22.items(): print(e,T,round(T_of_p(e),1),round(T-T_of_p(e),1))

# (j) every integer degree 32..300 F (NIST saturation pressure, psia, same source and date as above); log-linear interpolation for half degrees
NIST_P = {32: 0.088713, 33: 0.0923591, 34: 0.0961373, 35: 0.100052, 36: 0.104107, 37: 0.108307, 38: 0.112656, 39: 0.117159, 40: 0.12182, 41: 0.126645, 42: 0.131637, 43: 0.136803, 44: 0.142147, 45: 0.147674, 46: 0.15339, 47: 0.159301, 48: 0.165411, 49: 0.171727, 50: 0.178255, 51: 0.185, 52: 0.191969, 53: 0.199168, 54: 0.206603, 55: 0.214282, 56: 0.22221, 57: 0.230395, 58: 0.238844, 59: 0.247564, 60: 0.256562, 61: 0.265846, 62: 0.275423, 63: 0.285302, 64: 0.295489, 65: 0.305995, 66: 0.316826, 67: 0.327991, 68: 0.3395, 69: 0.35136, 70: 0.363581, 71: 0.376172, 72: 0.389143, 73: 0.402503, 74: 0.416262, 75: 0.43043, 76: 0.445017, 77: 0.460034, 78: 0.47549, 79: 0.491398, 80: 0.507767, 81: 0.524609, 82: 0.541936, 83: 0.559759, 84: 0.57809, 85: 0.596941, 86: 0.616325, 87: 0.636253, 88: 0.656739, 89: 0.677795, 90: 0.699435, 91: 0.721673, 92: 0.744521, 93: 0.767994, 94: 0.792106, 95: 0.816871, 96: 0.842305, 97: 0.868421, 98: 0.895236, 99: 0.922764, 100: 0.951021, 101: 0.980024, 102: 1.00979, 103: 1.04033, 104: 1.07167, 105: 1.10381, 106: 1.13679, 107: 1.17061, 108: 1.2053, 109: 1.24087, 110: 1.27734, 111: 1.31474, 112: 1.35306, 113: 1.39235, 114: 1.43262, 115: 1.47388, 116: 1.51616, 117: 1.55948, 118: 1.60386, 119: 1.64932, 120: 1.69588, 121: 1.74356, 122: 1.79239, 123: 1.84238, 124: 1.89357, 125: 1.94597, 126: 1.99961, 127: 2.05451, 128: 2.11069, 129: 2.16818, 130: 2.22701, 131: 2.2872, 132: 2.34876, 133: 2.41174, 134: 2.47616, 135: 2.54204, 136: 2.60941, 137: 2.67829, 138: 2.74872, 139: 2.82072, 140: 2.89432, 141: 2.96956, 142: 3.04644, 143: 3.12502, 144: 3.20531, 145: 3.28735, 146: 3.37117, 147: 3.4568, 148: 3.54426, 149: 3.6336, 150: 3.72484, 151: 3.81802, 152: 3.91317, 153: 4.01031, 154: 4.1095, 155: 4.21075, 156: 4.31411, 157: 4.4196, 158: 4.52727, 159: 4.63715, 160: 4.74927, 161: 4.86368, 162: 4.9804, 163: 5.09949, 164: 5.22096, 165: 5.34487, 166: 5.47124, 167: 5.60013, 168: 5.73157, 169: 5.86559, 170: 6.00224, 171: 6.14157, 172: 6.2836, 173: 6.42838, 174: 6.57596, 175: 6.72638, 176: 6.87967, 177: 7.03589, 178: 7.19507, 179: 7.35727, 180: 7.52252, 181: 7.69087, 182: 7.86236, 183: 8.03705, 184: 8.21498, 185: 8.39619, 186: 8.58073, 187: 8.76865, 188: 8.96, 189: 9.15483, 190: 9.35319, 191: 9.55512, 192: 9.76068, 193: 9.96991, 194: 10.1829, 195: 10.3996, 196: 10.6202, 197: 10.8446, 198: 11.073, 199: 11.3054, 200: 11.5418, 201: 11.7824, 202: 12.0271, 203: 12.2759, 204: 12.5291, 205: 12.7866, 206: 13.0484, 207: 13.3147, 208: 13.5855, 209: 13.8608, 210: 14.1407, 211: 14.4254, 212: 14.7147, 213: 15.0088, 214: 15.3078, 215: 15.6117, 216: 15.9205, 217: 16.2344, 218: 16.5534, 219: 16.8776, 220: 17.2069, 221: 17.5416, 222: 17.8816, 223: 18.227, 224: 18.5779, 225: 18.9344, 226: 19.2965, 227: 19.6642, 228: 20.0378, 229: 20.4171, 230: 20.8023, 231: 21.1935, 232: 21.5907, 233: 21.994, 234: 22.4035, 235: 22.8192, 236: 23.2412, 237: 23.6696, 238: 24.1044, 239: 24.5458, 240: 24.9938, 241: 25.4485, 242: 25.9099, 243: 26.3781, 244: 26.8533, 245: 27.3354, 246: 27.8246, 247: 28.3209, 248: 28.8244, 249: 29.3352, 250: 29.8534, 251: 30.379, 252: 30.9122, 253: 31.4529, 254: 32.0014, 255: 32.5576, 256: 33.1217, 257: 33.6937, 258: 34.2737, 259: 34.8618, 260: 35.4581, 261: 36.0627, 262: 36.6756, 263: 37.2969, 264: 37.9268, 265: 38.5653, 266: 39.2125, 267: 39.8685, 268: 40.5334, 269: 41.2072, 270: 41.89, 271: 42.5821, 272: 43.2833, 273: 43.9939, 274: 44.7138, 275: 45.4433, 276: 46.1824, 277: 46.9311, 278: 47.6897, 279: 48.4581, 280: 49.2365, 281: 50.0249, 282: 50.8236, 283: 51.6324, 284: 52.4517, 285: 53.2813, 286: 54.1215, 287: 54.9724, 288: 55.834, 289: 56.7064, 290: 57.5898, 291: 58.4842, 292: 59.3898, 293: 60.3066, 294: 61.2347, 295: 62.1743, 296: 63.1254, 297: 64.0882, 298: 65.0627, 299: 66.0491, 300: 67.0474}

def P_in(T):
    a=int(T//1); b=a+1; f=T-a
    if f==0: return NIST_P[a]*float(INHG_PER_PSI)
    return math.exp(math.log(NIST_P[a])*(1-f)+math.log(NIST_P[b])*f)*float(INHG_PER_PSI)
print('Table IV (Watt, p. 34, total elasticity, inHg) against NIST, all printed rows read on the image:')
IVALL={213:30,215:31,217:32,219:33,220.5:34,222:35,223.5:36,225:37,226.5:38,228:39,229.5:40,231:41,232.5:42,234:43,235:44,236.5:45,237.5:46,238.5:47,240:49,242.5:50,244.5:52,247:54,248.5:56,250.5:58,252.5:60,255:62,257:64,259:66,261:68,262.5:70,264.5:72,266.5:74,268:76,269.5:78,271:80,272.5:82}
rat=[e/P_in(T) for T,e in IVALL.items()]
print('  min %.3f  max %.3f  mean %.3f (printed / NIST)'%(min(rat),max(rat),sum(rat)/len(rat)))
print('  at 213 F: printed 30 vs NIST %.2f; at 272.5 F: printed 82 vs NIST %.2f'%(P_in(213),P_in(272.5)))
chk('Table IV: every printed elasticity is within 10 percent of the NIST saturation pressure at its temperature',all(0.90<r<1.02 for r in rat))
print('Table I (Watt, p. 32, water, 1773-4; elasticity = pressure above the pillar, stationary barometer 29.4): printed e | e+0.2 (Watt p. 34 reconciliation) | NIST at T (inHg)')
for T,e in ((55,0.15),(74,0.65),(95,1.30),(118,2.68),(135,4.53),(153,7.325),(172,11.95),(189,18.45),(196.5,21.26)):
    print('  %5s  %6.3f  %6.3f  %7.3f  ratio(e+0.2)/NIST %.3f'%(T,e,e+0.2,P_in(T),(e+0.2)/P_in(T)))
print('Watt 1764-5 points (p. 30): digester 15 in at 236 F, 30 in at 252 F; sealed tube 29.5 at 252, 75.5 at 264, 110.5 at 292. Two readings: total pressure, or pressure above the atmosphere (add 29.9 in):')
for T,e in ((236,15),(252,30),(252,29.5),(264,75.5),(292,110.5)):
    print('  %d F  printed %5.1f  NIST %6.2f  ratio if total %.3f  ratio if above atmosphere (e+29.9) %.3f'%(T,e,P_in(T),e/P_in(T),(e+29.9)/P_in(T)))
chk('the reading "above the atmosphere" fits 236 F and 252 F (ratio 0.93 .. 0.99); the reading "total" does not (ratio 0.31 .. 0.49)',all(0.9<(e+29.9)/P_in(T)<1.0 for T,e in ((236,15),(252,30))) and all(e/P_in(T)<0.5 for T,e in ((236,15),(252,30))))

# (k) the two rules at the low-temperature end (Watt 1783: 1006.79 at 146 F; Watt in vacuo about 1000 at 70 F)
for T in (70,146):
    print('T=%d F: Watt rule C-T = %.1f ; Southern rule 945.3 ; NIST hfg = %.1f ; Watt rule / NIST = %.4f ; Southern rule / NIST = %.4f'%(T,float(W_SUM-T),hfg(T),float(W_SUM-T)/hfg(T),945.3/hfg(T)))
chk('Watt rule at 146 F is within 0.1 percent of NIST (1011.1 against 1010.8)',abs(float(W_SUM-146)/hfg(146)-1)<0.001)
chk('Watt measured 1006.79 at 146 F: ratio to NIST 0.996',abs(1006.79/hfg(146)-0.996)<0.001)

# (l) Southern's low-pressure table (App. pp. 171-172, item 01 leaf 206, IMG): three sets; printed mean; his formula; NIST
SL={52:(None,0.42,0.40,0.41),62:(0.53,0.52,0.52,0.52),72:(0.73,0.73,0.73,0.73),82:(1.03,1.02,1.02,1.02),92:(1.42,1.41,1.42,1.42),102:(1.98,1.92,1.95,1.95),112:(2.67,2.63,2.66,2.55),
    122:(3.58,3.54,3.58,3.57),132:(4.68,4.65,4.72,4.68),142:(6.05,6.00,6.14,6.06),152:(7.86,7.80,7.89,7.85),162:(9.98,9.96,10.04,9.99),172:(12.54,12.72,12.67,12.64),182:(16.01,15.84,15.88,15.91)}
print('Southern low-pressure rows: T | recomputed mean | printed mean | NIST | printed/NIST | formula')
bad=[]
for T,(a,b,c,mp) in SL.items():
    v=[x for x in (a,b,c) if x is not None]; mm=sum(v)/len(v)
    if abs(mm-mp)>0.006: bad.append((T,round(mm,3),mp))
    print('  %d  %.3f  %.2f  %.3f  %.3f  %.2f'%(T,mm,mp,P_in(T),mp/P_in(T),south_e(T)))
print('rows where the printed mean differs from the mean of the printed sets by more than 0.006:',bad)
chk('only the row 112 F differs (image reads 2.55; mean of the sets 2.653)',[b[0] for b in bad]==[112])
print('PASS' if ok else 'FAIL')
