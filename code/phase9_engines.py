"""Chapter 4. Steam use, expansion, calorimetry, engine power and indicators."""
from datetime import date
import sympy as s
from phase9_steps import R,rounded


def engines(case,given):
    def test(keys,note,*checks):
        case(4,keys,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi=s.pi
    ln=s.log
    V=pi*R(4,3)**2*R(26,5)
    steam=R(629,5)
    rho=R('62.5')
    hot=R('1601.6')
    test('12 13 14 15 16 17 18 22 22.2 23 23.2 27 51 138 139 140 140.2 167 167.2 1033 1034 1115 1118 1120',
         'Convert the diameter to feet before multiplying the circular area by stroke. Dividing total volume by swept volume gives 4.332 fills. The two excess fractions are 0.769 and 0.843.',
         R(32,12)-R(8,3),R(26,5)*12-R('62.4'),steam-R('125.8'),V-416*pi/45,rounded(V,'29.04'),
         rounded(steam/V,'4.332'),rounded(1-V/steam,'0.769'),rounded(4*pi,'12.57'),rounded(1-4*pi/80,'0.843'))
    test('4 5 32 33 34 35 37 37.2 37.3 37.4 37.5 44 45 45.2 45.3 45.4 45.5 45.6 47 48 53 54 141 147 149 151 155 157 158 158.3 170 171 173 174 182 183 932 934 953 1031 1035 1036 1037 1122 1124 1206 1207 1208 1209 1210',
         'At equal heating power the heat per mass scales with duration. Divide water density by the volume ratio, then multiply by volume and latent heat. Repeat with 1800 and 1601.6. Density and latent heat cancel from the cylinder-to-stroke fraction.',
         s.solve(l/y-(212-t)/x,l)[0]-(212-t)*y/x,l*(m/r)*V/(l*(m/r)*steam)-V/steam,
         rounded(rho*steam/1800,'4.368'),rounded(rho*steam/hot,'4.909'),rounded(rho*steam*825/hot,'4050.1'),
         *[rounded(rho*v*l/1800,target) for v,l,target in [(steam,825,'3603.6'),(steam,810,'3538.1'),(V,825,'831.9'),(V,810,'816.8')]])
    surface=4/d+2/l
    test('63 64 66 67 69 1038 1040 1043 1044 1127 1128 1129 1130',
         'Divide curved surface plus two ends by cylinder volume. Equal length and diameter give 6/d. Compare the model with the 32-inch cylinder in common units.',
         (pi*d*l+pi*d**2/2)/(pi*d**2*l/4)-surface,surface.subs(l,d)-6/d,R(6,10)-R('.6'),
         rounded(R(7,3)/(R(4,32)+2/R('62.4')),'14.86'),R(4,6)+R(2,12)-R(5,6))
    progression=p*r**((t-u)/h)
    test('82 84 87 93 94 95 101 121 123 124 125 126 127 133 134 940 945',
         'A geometric progression has a constant step ratio. For a power law the logarithmic derivative of the ratio is negative for positive exponent and step. At 212 °F add 0.1 inch to each historical E.',
         progression.subs(t,u+k*h)-p*r**k,progression.subs(t,t+h)/progression-r,
         s.diff(n*(ln(t+10)-ln(t)),t)+10*n/(t*(t+10)),
         rounded(264**R('5.14')/94250000000,'29.700'),rounded(R('263.3')**R('5.13')/87344000000+R('.1'),'30.001'))
    test('103 106 113 117 944','An open gauge adds atmospheric head. A depressed column subtracts both heads after converting water height to mercury height by division by 13.6.',
         s.solve(x-R('29.9')-h,x)[0]-R('29.9')-h,s.solve(x+y+z/R('13.6')-b,x)[0]-b+y+z/R('13.6'))
    F=c*(1-ln(c))
    G=1-ln(c)
    test('3 7 8 180 244 249 254 255 255.2 256 257 257.2 271 275 275.2 277 280 281 286 287 288 289 289.2 290 291 292 295 296 297 379 380 814 860 968 970 1048 1049 1052 1136 1137 1138 1139 1140 1141 1142 1143 1144',
         'Use x=s/ℓ. Boyle’s law after cutoff gives p₀c/x. Integrate the constant and expansion parts separately. Divide by c for work per admitted volume. Evaluate at ¼, ⅓, ½ and 1.',
         (l*x).diff(x)-l,s.solve(y*a*l*x-p*a*l*c,y)[0]-p*c/x,
         s.integrate(p,(x,0,c))+s.integrate(p*c/x,(x,c,1))-p*F,F/c-G,F.diff(c)+ln(c),G.diff(c)+1/c,G.subs(c,1)-1,
         *[rounded(expr.subs(c,cut),val) for cut,ff,gg in [(R(1,4),'0.5966','2.386'),(R(1,3),'0.6995','2.099'),(R(1,2),'0.8466','1.693')] for expr,val in [(F,ff),(G,gg)]])
    def sums(size,cut):
        heights=[s.S.One]+[min(s.S.One,R(cut,i)) for i in range(1,size+1)]
        return sum(heights[1:])/size,sum(heights[:-1])/size
    low,high=sums(20,5)
    lower,upper=sums(12,4)
    test('302 303 304 305 309 312 313 315 318 320 322 327 334 338.2 343 351 353 354 355 356 975 1063 1065 1067 1158 1160 1161 1161.3 1163 1164',
         'Sample min(1,c/x) at both ends of every interval. The sums differ by (1−c)/n. Division 13 is x=0.65, while one-third pressure is at division 15. The twelve-point sum is 55991/83160.',
         R(14,4)/R(1,2)-7,R(5,15)-R(1,3),R(13,20)-R('.65'),high-low-R('.0375'),rounded(low,'0.5786'),
         lower-R(55991,83160),upper-lower-R(2,36),rounded(lower,'0.6733'))
    net=p*G-b/c
    test('365 366 367 370 371 372 378 1055 1056 1057 1061 1145 1146 1146.2 1149 1149.2 1150 1153 1154 1156 1157',
         'Subtract back-pressure work before dividing by admitted volume. The derivative changes from positive to negative at b/p, also the smallest cutoff with nonnegative final pressure difference.',
         net.diff(c)+p/c-b/c**2,s.solve(net.diff(c),c)[0]-b/p,net.subs(c,b/p)-p*ln(p/b),
         R(3,21)-R(1,7),R(1,14)*14-1)
    test('205 965 1077 1078 1172','Subtract new consumption from old and divide by old consumption. The two readings give 14/33 and 169/396.',
         1-R(19,33)-R(14,33),1-R(227,24)/R(33,2)-R(169,396),rounded(R(169,396),'0.427'))
    test('214 223 228 229 233 234 535 536 715 1021 1071 1075 1168 1169 1170 1171',
         'Divide lifted weight times head by bushels consumed. Multiply horsepower by 33,000 and by 60 for hourly work. At 84 lb per bushel, use the full 15.876 lb per horse-hour.',
         m*v*h/(c/b)-m*v*h*b/c,R(33000*40*60,4)-R(19800000),rounded(R('635.04')/40,'15.88'),
         rounded(1980000*84/R('15.876'),'10476190'),1980000*84/R(30000000)-R('5.544'))
    total=m*(t-u)/w+t
    test('9 11 389 403 404 405 407 408 409 410 411 425 427 433 621 630 642 643 643.2 643.3 644 646 651 672 673',
         'Equate heat surrendered by steam and condensate to corrected water gain. A common correction to final temperature and rise enters with multiplier (M+w)/w. For the alternate 23.25-degree rise subtract 212 from the total.',
         s.solve(w*(x-t)-m*(t-u),x)[0]-total,total-((m+w)*t-m*u)/w,total.subs(t,t+a)-total-a*(m+w)/w,
         rounded(17500*R('46.5')/760+R('89.5'),'1160.22'),rounded(17500*R('23.25')/369+R('67.25')-212,'957.89'))
    for j,(start,end,mass,extra,before,after) in enumerate([
        (48,80,'.878',R(13,8),'1118.72','1173.10'),(48,R(244,3),'.857',R(2,3),'1189.85','1212.69'),
        (R(191,4),81,'.826',R(1,2),'1228.25','1246.00')],1):
        row=total.subs({m:R(57,2),w:R(mass),u:start})
        test(f'661.{j} 678.{j}',f'Southern row {j}. Use 28½ pounds and condensate {mass} lb. Raising the final reading by {extra} gives {after} from {before} before rounding the intermediate values.',
             rounded(row.subs(t,end),before),rounded(row.subs(t,end+extra),after))
    test('450 451 453 455 461','The stated displacement implies specific gravity 7.429. Apply the heat capacity factor ¾. The 146-degree run uses a truncated quotient of 1090.79.',
         rounded(1000/R('134.6'),'7.429'),rounded(R('134.6')*3/4,'101'),63679*R('9.25')-R('589030.75'),
         s.floor(63679*R('9.25')*100/540)/100+62-146-R('1006.79'))
    test('444 467 469 470 472 475 696 697 698 699 701 704 707 713 854 855 856 857 877 878',
         'Constant total heat has slope −1 for latent heat. The constant latent heat alternative meets it at 211.80 °F.',
         s.solve(x+t-c,x)[0]-c+t,R('1157.10')-R('945.3')-R('211.80'),R('1157.10')-212-R('945.10'))
    power=f*x*m/60
    hp=k*n*p*pi*d**2*l/(4*33000)
    test('485 486 488 489 489.3 492 493 494 514 515 517 517.2 520 521 521.2 521.3 523 526 528 529 530 911 1085 1086 1087 1089 1093 1094 1095 1096 1179 1180 1181 1182 1184',
         'Convert miles per hour to feet per minute before multiplying by force. The piston rating scales with the number of acting strokes k, giving a factor two between single and double action.',
         *[power.subs({f:150,x:R(5,2),m:length})-expected for length,expected in [(5000,31250),(5280,33000),(5300,33125)]],
         s.solve(power.subs({f:150,x:R(5,2)})-32400,m)[0]-5184,power.subs({f:200,x:R(3,2),m:5280})-26400,
         hp.diff(k)-hp/k,hp.subs(k,2)-2*hp.subs(k,1),hp.subs(p,10)/hp.subs(p,7)-R(10,7))
    flask=R('437.5')*(17+f)/(4+f)
    test('10 565 565.2 569 570 573 574 576 576.2 918',
         'Convert ounces to grains before dividing. A shared fraction makes the quotient decrease. Unequal fractions ½ and ¼ give 1801.5, whereas two halves give 1701 to units.',
         flask.diff(f)+R('437.5')*13/(4+f)**2,rounded(flask.subs(f,0),'1859'),rounded(flask.subs(f,R(1,2)),'1701'),
         rounded(R('17.5')*R('437.5')/R('4.25'),'1801.5'))
    vg,vf=R('26.7702'),R('.0167148')
    test('541 543 544 580 581 582 583 584 596 597 598 1098 1099 1100 1101 1102 1186 1187 1188 1188.3',
         'The two reference states differ by the factor ρ_w v_f. At 212 °F use the tabulated specific volumes. At 229 °F use 19.7065. Convert cubic feet to cubic inches by 1728.',
         rounded(vg/vf,'1601.6'),rounded(vg*rho,'1673.1'),rounded(rho*vf,'1.0447'),
         vg*rho/(vg/vf)-rho*vf,rounded(R('19.7065')*rho,'1231.7'),rounded(1728/R('27.65'),'62.50'))
    def day(y,m,d):
        a=int((m-14)/12)
        return 1461*(y+4800+a)//4+367*(m-2-12*a)//12-3*((y+4900+a)//100)//4+d-32075
    test('606 606.2 607 608 612 616 1000 1191 1192 1193 1194',
         'Use truncation for the month correction and floor for the positive terms. Compare against Gregorian ordinals for every month in three sample years. Monday corresponds to residue one.',
         *[day(y,m,1)-date(y,m,1).toordinal()-1721425 for y in (1781,1793,2000) for m in range(1,13)],
         day(1793,6,22)-2376113,day(1781,11,19)-2371880,(2371880+1)%7-1)
    test('728 730 731 732 734 735 737 738 741 745 745.2 745.3 745.4 748 751 1012 1013 1014 1111 1112 1201 1203',
         'Solve the static spring balance at vacuum and at external pressure. For sinusoidal input normalize the squared impedance by k². Below resonance with zero damping, the 2% bound gives r²≤1/51.',
         s.solve(k*x-a*(p-q),q)[0]-p*(1-x/(p*a/k)),(p*(1-x/(p*a/k))).subs(x,p*a/k),
         ((k-m*w**2)**2+(c*w)**2)/k**2-(1-(w/s.sqrt(k/m))**2)**2-(2*c/(2*s.sqrt(k*m))*w/s.sqrt(k/m))**2,
         1/(1-R(1,2)**2)-R(4,3),1-1/R('1.02')-R(1,51),rounded(s.sqrt(51),'7.14'))
    test('757 758 764 767 770 770.2 799 808 812 1020 1106 1109 1110',
         'Integrate pressure over piston travel and multiply by area. Double action gives speed 2ℓN. The horsepower denominator is 132000/π. The diagram scale follows by cross multiplication.',
         hp.subs(k,2)-d**2*p*2*l*n/(132000/pi),rounded(132000/pi,'42017'),
         s.solve(d*f-b*e/a,f)[0]-b*e/(d*a),2*5*R('21.5')-215)
