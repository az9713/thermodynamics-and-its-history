# Recompute every sum, mean and difference of Lavoisier, Mem. 1774, Mem. pp. 354-364.
# Units as printed: onces . gros . grains (decimal grains). The memoir does not print
# the ratio of the units; the carries in the printed sums imply 1 gros = 72 grains
# and 1 once = 8 gros (test below). Exact fractions.
from fractions import Fraction as F
G=72; O=8*G   # implied by printed carries, tested in check_ratio()
def w(o,g,gr): return o*O+g*G+F(str(gr))
def show(x):
    o=x//O; x-=o*O; g=x//G; x-=g*G
    return f"{int(o)}.{int(g)}.{float(x):.4f}"
ok=True
def chk(name,computed,printed,tol=F(1,100)):
    global ok
    d=computed-printed
    flag='OK' if abs(d)<=tol else 'DIFF'
    if flag!='OK': ok=False
    print(f"{flag:4} {name}: computed {show(computed)} ({float(computed-0):.3f} gr)  printed {show(printed)}  d={float(d):+.4f}")
# -- ratio test: printed carries
print("-- ratio test")
chk("p.355 total of two means 13.1.68,75 + 13.1.69,00 = 26.3.65,75", w(13,1,'68.75')+w(13,1,'69.00'), w(26,3,'65.75'),F(0))
chk("p.355 half of 26.3.65,75 = 13.1.68,87 (printed 68,87; exact 68.875)", w(26,3,'65.75')/2, w(13,1,'68.87'), F(1,100))
chk("p.362 sum of means 20.6.61,50 + 20.6.62,12 = 41.5.51,62", w(20,6,'61.50')+w(20,6,'62.12'), w(41,5,'51.62'),F(0))
chk("p.362 half = 20.6.61,81", w(41,5,'51.62')/2, w(20,6,'61.81'),F(1,100))
chk("p.359 sum of two means 7.6.37,50+7.6.37,25 = 15.5.2,75", w(7,6,'37.50')+w(7,6,'37.25'), w(15,5,'2.75'),F(0))
chk("p.359 half = 7.6.37,37", w(15,5,'2.75')/2, w(7,6,'37.37'),F(1,100))
print("-- Experiment 1 (retort 43 cubic inches, 14 Feb 1774, Mem. pp. 354-359)")
chk("p.354 tin 8.0.0 + retort 5.2.2,50 = 13.2.2,50", w(8,0,'0')+w(5,2,'2.5'), w(13,2,'2.5'),F(0))
chk("p.355 mean of pans 67,0 and 70,50", (w(13,1,'67.0')+w(13,1,'70.50'))/2, w(13,1,'68.75'),F(0))
chk("p.355 mean of pans 68,00 and 70,00", (w(13,1,'68.00')+w(13,1,'70.00'))/2, w(13,1,'69.00'),F(0))
chk("p.356 air expelled by heat = 13.2.2,50 - 13.1.68,87 = 5,63", w(13,2,'2.50')-w(13,1,'68.87'), F('5.63'),F(0))
chk("p.357 mean of 66,90 and 70,30 = 68,60", (w(13,1,'66.90')+w(13,1,'70.30'))/2, w(13,1,'68.60'),F(0))
print("   p.357 difference sealed-after-heat minus sealed-before: printed 0,27 (less):", float(w(13,1,'68.87')-w(13,1,'68.60')))
chk("p.358 mean of 6,75 and 4,50 on 13.2 = 5,63 (exact 5.625)", (w(13,2,'6.75')+w(13,2,'4.50'))/2, w(13,2,'5.63'),F(1,100))
chk("p.358 gain on opening = 13.2.5,63 - 13.2.2,50 = 3,13", w(13,2,'5.63')-w(13,2,'2.50'), F('3.13'),F(0))
chk("p.359 mean of 37,75 and 37,25 = 37,50", (w(7,6,'37.75')+w(7,6,'37.25'))/2, w(7,6,'37.50'),F(0))
chk("p.359 mean of 37,50 and 37,00 = 37,25", (w(7,6,'37.50')+w(7,6,'37.00'))/2, w(7,6,'37.25'),F(0))
tot=w(7,6,'37.37')+w(0,1,'37.75')
chk("p.359 tin 7.6.37,37 + calx 0.1.37,75 = 8.0.3,12 (printed; exact sum 8.0.3.12)", tot, w(8,0,'3.12'),F(0))
chk("p.359 gain of metal = 3,12", tot-w(8,0,'0'), F('3.12'),F(0))
t2=w(5,2,'2.5')+w(7,6,'37.37')+w(0,1,'37.75')
chk("p.359 proof total 5.2.2,50+7.6.37,37+0.1.37,75 = 13.2.5,62", t2, w(13,2,'5.62'),F(0))
chk("p.359 proof gain = 13.2.5,62 - 13.2.2,50 = 3,12", t2-w(13,2,'2.5'), F('3.12'),F(0))
print("   p.359 air: 43 in3 x 0.48 gr (p.364) =", float(43*F('0.48')), "gr (printed 'environ 21 grains'); expelled 5 2/3 (printed) vs 5,63 (p.356) vs 12 in3 x 0.48 =", float(12*F('0.48')))
print("   p.359 air left to react: 21 - 5 2/3 =", 21-F(17,3), "= 15 1/3 (printed 15 grains 1/3)")
print("   p.359 absorption fraction: 3.12 / (15 1/3) =", float(F('3.12')/(F(46,3))), "(printed 'd'un cinquieme environ'); 3.12/21 =", float(F('3.12')/21))
print("   p.356 fraction expelled: 12/43 =", float(F(12,43)), " 2/7 =", float(F(2,7)), "; 5.63/20.64 =", float(F('5.63')/F('20.64')))
print("-- Experiment 2 (retort about 250 cubic inches, Mem. pp. 360-364)")
chk("p.360 mean of 56,00 and 47,50 = 51,75", (w(20,6,'56.00')+w(20,6,'47.50'))/2, w(20,6,'51.75'),F(0))
chk("p.360 retort alone = 20.6.51,75 - 8.0.0 = 12.6.51,75", w(20,6,'51.75')-w(8,0,'0'), w(12,6,'51.75'),F(0))
chk("p.360 mean of 16,50 and 17,25 = 16,88 (exact 16.875)", (w(20,6,'16.50')+w(20,6,'17.25'))/2, w(20,6,'16.88'),F(1,100))
chk("p.360 difference due to air leaving = 51,75 - 16,88 = 34,87", w(20,6,'51.75')-w(20,6,'16.88'), F('34.87'),F(0))
chk("p.361 mean hot 16,25 and 15,50 = 15,88 (exact 15.875)", (w(20,6,'16.25')+w(20,6,'15.50'))/2, w(20,6,'15.88'),F(1,100))
chk("p.361 apparent loss hot = 16,88 - 15,88 = 1,00", w(20,6,'16.88')-w(20,6,'15.88'), F('1.00'),F(0))
chk("p.361 mean next day 19,50 and 17,50 = 18,50", (w(20,6,'19.50')+w(20,6,'17.50'))/2, w(20,6,'18.50'),F(0))
chk("p.361 apparent gain next day = 18,50 - 16,88 = 1,62", w(20,6,'18.50')-w(20,6,'16.88'), F('1.62'),F(0))
chk("p.362 mean of 62,00 and 61,00 = 61,50", (w(20,6,'62.00')+w(20,6,'61.00'))/2, w(20,6,'61.50'),F(0))
chk("p.362 mean of 63,00 and 61,25 = 62,12 (exact 62.125)", (w(20,6,'63.00')+w(20,6,'61.25'))/2, w(20,6,'62.12'),F(1,100))
chk("p.362 gain on opening = 20.6.61,81 - 20.6.51,75 = 10,06", w(20,6,'61.81')-w(20,6,'51.75'), F('10.06'),F(0))
chk("p.363 mean of retort pieces 49,75 and 53,50 = 51,62 (exact 51.625)", (w(12,6,'49.75')+w(12,6,'53.50'))/2, w(12,6,'51.62'),F(1,100))
print("   p.363 retort alone after = 12.6.51,62 vs before 12.6.51,75: d =", float(w(12,6,'51.62')-w(12,6,'51.75')))
tt=w(2,7,'2.75')+w(5,1,'7.25')
chk("p.363 calx 2.7.2,75 + tin 5.1.7,25 = 8.0.10,00", tt, w(8,0,'10.00'),F(0))
chk("p.363 gain of metal = 10,00", tt-w(8,0,'0'), F('10.00'),F(0))
t3=w(12,6,'51.62')+tt
chk("p.364 proof: fragments 12.6.51,62 + tin 5.1.7,25 + calx 2.7.2,75 = 20.6.61,62 (printed 61,62; exact 61.62)", t3, w(20,6,'61.62'),F(0))
chk("p.364 proof gain = 61,62 - 51,75 = 9,87", t3-w(20,6,'51.75'), F('9.87'),F(0))
print("   p.364 air: 250 in3 x 0.48 =", float(250*F('0.48')), "gr (printed 120); 120 - 34.87 =", float(120-F('34.87')), "(printed 85,13)")
print("   p.364 absorption: 10,00/85.13 =", float(F(10)/F('85.13')), " 1/8 =", 1/8, " 1/9 =", 1/9, "; 85.13/8 =", float(F('85.13')/8), " 85.13/9 =", float(F('85.13')/9), "; 9.87/85.13 =", float(F('9.87')/F('85.13')), "; 10.06/85.13 =", float(F('10.06')/F('85.13')))
print("   comparison of the sealed-state changes with the gain on opening (grains):")
print("   exp1: sealed change -0.27; opening gain +3.13 (ratio 11.6)")
print("   exp2: sealed change hot -1.00, next day +1.62; opening gain +10.06 (ratio 6.2 against the larger sealed change)")
print("   exp2: gain of the whole 10.06 minus gain of contents 10.00 = 0.06; minus 9.87 = 0.19")
print("ALL OK" if ok else "SOME DIFF")
print("PASS" if ok else "FAIL")
