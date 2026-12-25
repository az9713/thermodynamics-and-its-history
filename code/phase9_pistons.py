"""Chapter 2. Pressure loads, residual gas, pump work and cycle timing."""
from itertools import combinations
import sympy as s
from phase9_steps import R,rounded


def pistons(case,given):
    def test(keys,note,*checks):
        case(2,keys,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi=s.pi
    ln=s.log
    sqrt=s.sqrt
    area=pi*d**2/4
    load=lambda inches: pi/4*R(4500,13853)**3*inches/12*R('13595.1')/R('.489506')
    test('4 18 22 22.2 23 29 32 38 40 50 51 64 65 68 79 142 186 332 333 348 355 376 377 383 434 1139 1448 1478 1480 1480.2 1695 1706',
         'With zero top pressure, balance the column weight and cancel its cross-section. Multiply pressure by πd²/4. The historical 14 and 72 give 1814.3 on a unit piston. With the comparison units, 27½ and 28 pouces give 1713.5 and 1744.6.',
         s.solve(p*a-r*w*a*h,p)[0]-r*w*h,area.subs(d,2*d)-4*area,
         s.solve(area*r*w*h-f,h)[0]-4*f/(pi*d**2*r*w),14*72*R(55,24)-2310,
         rounded(pi*2310/4,'1814.3'),rounded(load(R(55,2)),'1713.5'),rounded(load(28),'1744.6'))
    test('84 85 88 88.3 89 101 102.3 137',
         'Cancel the equal area factors. A diameter ratio 2/5 gives a pressure load of 1.92. Divide the sum of the valve and hanging moments by this load times the first arm.',
         area.subs(d,R(2,5))/area.subs(d,1)-R(4,25),12*R(4,25)-R('1.92'),
         (12+4)/R('1.92')-R(25,3),rounded(2/R('1.92'),'1.0417'))
    rows=[(3,9),(4,9),(3,9),(90,3),(40,5),(4,9),(R(23,2),8),(4,6),(5,10),(3,5),(10,7),(6,7),(5,10),(4,10)]
    rev=[1 for (t1,p1),(t2,p2) in combinations(sorted(rows),2) if t2-t1>1 and p2-p1>1]
    test('138 138.2','Sort the fourteen trials by duration. Count later pressures exceeding earlier ones by more than one atmosphere when times differ by more than a second. Six of 91 pairs reverse beyond both bounds.',
         s.binomial(len(rows),2)-91,len(rev)-6,int(sorted(p for t,p in rows if t==3)!=[5,9,9]),int(sorted(p for t,p in rows if t==4)!=[6,9,9,10]))
    test('75 76 76.2 148 149 150 151.2 154 155 156 159 160 339 541 1366 1367 1450 1450.2 1470 1471',
         'Weight times lift gives work. Write lift as a fraction of the available stroke. The reported 150 versus 300 gives one half. Divide by time for power or by bushels for duty.',
         3000*30-90000,16-2-14,R(150,300)-R(1,2),2*q*z-q*(2*z),q*(x*h)/b-q*x*h/b)
    W=f*h*(x+r*ln(1-x))
    kap=1-r+r*ln(r)
    test('3 8 54 72 163 168 176 176.2 183 185 189 191 194 196 203 209 212 213 218 222 227 228 229 231 232 233 233.2 236 246 247 252 255 258 258.2 260 260.2 262 268 269 301 304 307 321 329 340 341 732 1490 1527 1540 1699 1742 1744 1747',
         'At fixed trapped-air mass solve the pressure-volume balance. Differentiate the proposed work to recover force times stroke. It vanishes at the starting position, and its negative second derivative gives the optimum x=1−r. The maximum fraction tends to one in vacuum.',
         s.solve(y*(1-x)*h*a-p*r*h*a,y)[0]-r*p/(1-x),W.subs(x,0),W.diff(x)-f*h*(1-r/(1-x)),
         W.diff(x,2)+f*h*r/(1-x)**2,W.diff(x).subs(x,1-r),W.subs(x,1-r)-f*h*kap,
         kap.diff(r)-ln(r),kap.subs(r,1),s.limit(kap,r,0)-1,1-R(1,5)-R(4,5))
    root=s.nsolve(kap-R(1,2),r,(R('.18'),R('.19')),solver='bisect',prec=30,maxsteps=140)
    test('270 271 275 276 280 281 282 283 296 297 298 302 303 306 308 309 310 1705 1753 1754',
         'Evaluate both residual fractions, then bisect the decreasing function on [0.18,0.19]. The unique half-work root is 0.186682308850837. The printed 0.1867 is an approximation.',
         rounded(kap.subs(r,R(1,5)),'0.4781'),rounded(kap.subs(r,R(1,5))*R(5,4),'0.5976'),
         rounded(kap.subs(r,R(1,6)),'0.5347'),rounded(root,'0.18668'),int(bool(kap.subs(r,R('.15'))<=R(1,2))),
         rounded(W.subs({r:R(1,5),f:300,h:1,x:R(4,5)}),'143.43'))
    test('316.2 316.3 324 345 345.2 345.3 345.4 385 387 392 397',
         'Load scales as squared diameter at common pressure. Compare each trial to a 2000-unit load. The two implied conversions assume full load, which need not hold with residual gas.',
         s.solve(x/24-10,x)[0]-240,2000*2**2-8000,rounded(5*sqrt(R(2000,300)),'12.91'),
         300*(R(5,2)/5)**2-75,rounded(R(5,2)*sqrt(R(2000,60)),'14.43'),(p-q)*a-p*a*(1-q/p))
    steam=f*(1-v/p-b/p/(1-u))
    test('406 409 413 416 417 418 418.2 419 421 427 432 433 437 438 439 441 441.2 442 443 446 447 452 454 458 459 463 467 468 475 482 483 493 500 501 888 888.2',
         'Fix vapor pressure by temperature and compress only the air. Subtract both partial pressures. For positive trapped air solve for the zero-force point. With air absent the force is constant. The primitive recovers both limits.',
         s.solve(y*(1-u)*h*a-b*h*a,y)[0]-b/(1-u),steam.subs({v:0,b:0})-f,
         steam.subs({b:0,v:p/5})-4*f/5,steam.subs(u,1-b/(p-v)),steam.subs(u,0)-f*(1-(v+b)/p),
         s.diff(f*h*((1-v/p)*u+b/p*ln(1-u)),u)-h*steam,steam.subs({v:0,b:p*r,u:x})*h-W.diff(x))
    test('508 509 512 514 518 519 526 537.2 547 548 550 561',
         'Use head as pressure in water units. At zero residual pressure the full head is available. Convert a third of a pound using 20 shillings and 12 pence, and divide gallons by 60.',
         s.solve(r*h-h+z,z)[0]-h*(1-r),(h*(1-r)).subs(r,0)-h,rounded(101325/(1000*R('9.80665')*R('.3048')),'33.90'),
         R(20,3)-6-R(2,3),R(2,3)*12-8,6240-104*60)
    test('567 568 569 571 575 588 636 645 646 648 1098 1099 1526 1741',
         'Add two lignes to nine pouces ten lignes. Multiply by fourteen for water head. Recompute the 5¼-inch differential. With water weight 70 and mercury height 28/12, a pressure of 2205 requires 13.5.',
         9+R(10+2,12)-10,10*14-140,R(70-28,8)*14-R('73.5'),2205/(70*R(28,12))-R('13.5'),
         rounded(70*R(28,12)*14,'2286.7'))
    test('625 631 656 659 661 675 675.2 676 677 686 686.2 687 705 707 708',
         'Divide the torque sum by common radius and weight. Uniform vertical displacement gives a semicircle mean π/4. Uniform angle gives 2/π. Integrating radius with annular weights gives 76/15.',
         q*r*x/(m*q*r)-x/m,s.diff(-s.cos(t),t)-s.sin(t),s.integrate(s.sqrt(1-y*y),(y,-1,1))/2-pi/4,
         s.integrate(s.sin(t),(t,0,pi))-2,s.integrate(s.sin(t),(t,0,pi/2))-1,
         s.integrate(r**2,(r,4,6))/s.integrate(r,(r,4,6))/5-R(76,75),
         rounded(R(66000,7)*R(220,7)/36,'8231.3'),60*R(88000,7)/3600-R(4400,21))
    head=h*(v/x-1)
    chord=head.subs(x,a)+(head.subs(x,b)-head.subs(x,a))*(x-a)/(b-a)
    test('725 733 742 742.2 742.4 746 753 753.2 753.3 758 760 762 766 767 768 768.2 771 772 782 783 784 784.2 785 803 804 807 860.2 1598',
         'Normalize pressure to one atmosphere and integrate excess head over the middle third of the volume. The chord overestimates the convex head by a positive product inside the interval. Calibrate volume from the 23-pouce vessel.',
         rounded(200*1728/(pi*R('11.5')**2*12),'69.32'),rounded(200*1600/(R('11.5')**2*12),'201.6'),
         head.subs({x:v/3,h:32})-64,head.subs({x:2*v/3,h:32})-16,
         s.expand_log(3*s.integrate(head,(x,v/3,2*v/3))/v)-h*(3*ln(2)-1),
         head.diff(x,2)-2*h*v/x**3,chord-head-h*v*(x-a)*(b-x)/(a*b*x),rounded(16*(3*ln(2)-1),'17.27'))
    primitive=sqrt(x)*sqrt(3*x-1)/3+ln(sqrt(3*x)+sqrt(3*x-1))/(3*sqrt(3))
    I=(sqrt(6)+sqrt(3)*ln(1+sqrt(2)))/9
    test('810 815 816 819 820 821 822 823 831 832 833 838 839 840 841 843 845 849 851 852 853',
         'Use v²=64ζ. Set x=V/V₀ and verify the primitive by differentiation inside the interval. The lower endpoint is an integrable inverse square root. Evaluate with the 23-pouce cylinder and four-pouce aperture.',
         64-head.subs(h,32)-(96-32*v/x),primitive.diff(x)-sqrt(x)/sqrt(3*x-1),
         primitive.subs(x,R(1,3)),primitive.subs(x,R(2,3))-I,rounded(I,'0.44179'),
         rounded(3*pi*R(23,24)**2*I/(32*sqrt(2)*pi/36),'0.968'),rounded(8*sqrt(48),'55.43'))
    launch=2*u*s.sin(a)/g
    vertical=u*s.sin(a)*t-g*t**2/2
    test('871 872 873 874 875 875.2 875.3 876 877 879 880',
         'Integrate constant downward acceleration. The nonzero ground crossing gives the range by horizontal motion. The double-angle sine is bounded by one, attained at 45°. Vertical velocity vanishes at u/g for a vertical shot.',
         vertical.diff(t,2)+g,vertical.subs(t,launch),u*s.cos(a)*launch-u**2*s.sin(2*a)/g,
         s.sin(2*pi/4)-1,vertical.subs(a,pi/2).diff(t).subs(t,u/g))
    force=pi*441*R('14.735')/4
    stroke=10*R(163,16)*153/force
    test('889 894 906 993 993.2','Divide lifted weight times head by atmospheric load for the shortest stroke. The 94-inch cylinder bounds the usable fraction from below. Check the separate 32 hundredweight lift in foot-pounds.',
         rounded(force,'5103.6'),rounded(stroke,'3.054'),rounded(R(94,12),'7.833'),
         rounded(stroke*12/94,'0.390'),32*112*6-21504)
    def rule(D,C):
        Q,B=divmod(D**2,10)
        return R(C*Q+10*B,D**2)
    N=(c*(d**2-r)/10+10*r)/d**2
    test('920 924 925 927 927.3 929 933 935 936 942 945 954 955 957 960 961 962 963 964 967 972 974 976 977 979 982 1521 1637 1709 1711 1712 1757 1758 1759 1760 1763 1767 1768 1768.2 1768.3 1805 1806',
         'Eliminate the quotient using the remainder of the squared diameter modulo ten. Recover the three rules and test the small diameters and the 22-inch example by integer division.',
         N-c/10+(c/10-10)*r/d**2,N.subs(c,100)-10,N.subs(c,112)-11-(d**2-6*r)/(5*d**2),
         N.subs(c,120)-12+2*r/d**2,22**2-10*48-4,rule(4,120)-R(180,16),
         rounded(rule(22,120),'11.98'),rounded(rule(7,112),'10.98'),
         *(rule(D,112)*D**2-B for D,B in enumerate([1*10,40,90,172,274,396,538,712],1)),
         *(rule(D,120)-10 for D in range(1,4)))
    beta=n*v/(m*u)
    test('1002 1005 1010 1010.2 1028 1031 1036 1045 1048 1048.2 1058 1058.2',
         'Balance the added load against excess pressure. Divide swept volume per minute by liquid consumption. The ratio decreases with the pints consumed. At fixed steam mass, the atmospheric specific volume bounds the expansion for the stated steam model. Convert a yard of stroke to gallons.',
         rounded(1+R(16,237),'1.0675'),beta.diff(m)+n*v/(m**2*u),beta*m*u-n*v,
         beta.subs(m,5-R(1,2))/beta.subs(m,5+R(1,2))-R(11,9),
         beta.subs(m,n*v/(u*p*q))-p*q,R('1.6718')*1000-R('1671.8'),area*36/282-3*pi*d**2/94)
    load30=R(22,7)*R(5,2)**2*2205/4
    test('1080 1092 1729 1731 1798 1799','With π taken as 22/7, apply 2205 per square pied to a 30-pouce bore. Invert the area at six fifths of the 9462 resistance.',
         load30-R(86625,8),rounded(load30,'10828'),rounded(R(6,5)*9462/2205,'5.1494'),
         rounded(sqrt(4*R('5.1494')*7/22),'2.5600'))
    test('1103 1104 1105 1107 1108.2 1335 1335.2 1337 1341 1780 1783 1784',
         'Add stroke durations before converting seconds to cycles per minute. Equal strokes split the period. Cross multiplication shows that a common delay reduces the speed advantage for unequal times.',
         60/(2*n)*2-60/n,R(60,15)/2-2,(60/(b+t))/(60/(a+t))-(a+t)/(b+t),
         (a+t)/(b+t)-a/b-t*(b-a)/(b*(b+t)),R(5,1)/R('3.5')-R(10,7),R(3,2)-(2+s.Integer(1))/2)
    net=1-w-r/(1-x)
    test('1124 1128 1132 1132.2 1132.3 1134 1135 1136 1137 1144 1150 1151 1156 1192',
         'The volume fraction remaining is 1−s. Boyle compression divides initial relative pressure by this fraction. Subtract pressure and resistance from unity and locate the zero before the singular endpoint for 0<r<1−w.',
         area*h*(1-x)-area*(h-h*x),net.subs(x,0)-(1-w-r),net.subs(x,1-r/(1-w)),
         (1-w-net)*(1-x)-r,s.limit(1/(1-w-net),x,1,dir='-'),(l/h)*h-l)
    pos=a*t**2/2
    test('1170 1196 1197 1197.2 1197.3 1198 1199 1200 1201 1202 1203 1204 1204.3 1204.4 1204.5 1207 1207.2 1210 1211 1212 1213',
         'Integrate acceleration twice with zero initial position and speed. At equal swept volumes the second stroke length is the first times the inverse squared diameter ratio. Take positive travel times.',
         pos.diff(t,2)-a,pos.subs(t,0),pos.diff(t).subs(t,0),pos.subs(t,sqrt(2*h/a))-h,
         b**2*(h*d**2/b**2)-h*d**2,sqrt(2*h*d**2/(a*b**2))/sqrt(2*h/a)-d/b)
    vel=s.Function('V')(x)
    acc=s.Function('A')
    part=s.Integral(acc(y),(y,0,x))
    test('1216 1224 1224.3 1224.4 1225 1226 1229 1230 1237 1239 1239.2 1239.3 1244 1246 1247 1248 1248.2 1248.3 1248.4 1251 1253 1254 1256 1259 1261 1263 1266 1267 1267.2 1267.3 1269 1271 1272 1273 1275',
         'Differentiate half the squared speed along a moving trajectory. Both scaled work integrals start at zero and have identical derivatives. Speed gains √λ and time gains λ/√λ. At a rest endpoint a continuous nonzero inward acceleration gives a simple zero of speed squared, so inverse speed is integrable. Check the linear profile independently.',
         (vel**2/2).diff(x)-vel*vel.diff(x),part.diff(x)-acc(x),part.subs(x,0).doit(),
         s.Integral(acc(y/l),(y,0,l*x)).diff(x)-l*part.diff(x),l/sqrt(l)-sqrt(l),
         s.integrate(1/sqrt(x),(x,0,h))-2*sqrt(h),1-R(3,2)*R(2,3),
         2*s.integrate(1-3*x/2,(x,0,1))-R(1,2),sqrt(4)-2,sqrt(R(1,4))-R(1,2))
    M=(m*h**2+n*l**2)/(p*v)
    path=s.Function('S')
    test('1278 1279 1287 1293 1293.2 1294 1296 1301 1302 1303 1303.2 1304 1304.2 1304.3 1304.4 1304.5 1310 1311 1311.2 1312 1313 1314 1314.2 1315 1316 1319 1320 1320.2 1322 1325 1326 1330',
         'Weight velocity is ℓ/h times piston velocity, so its kinetic energy contributes the square of that factor to inertia. Divide the force balance by pressure times V/h and substitute x=hs. Differentiate the rescaled trajectory twice and take the separate zero-mass limits.',
         (m+n*(l/h)**2)*h/(p*v/h)-M,(l/h)*q/(p*v/h)-l*q/(p*v),
         path(t/sqrt(M)).diff(t,2)-path(u).diff(u,2).subs(u,t/sqrt(M))/M,
         (t/sqrt(M)).subs(t,sqrt(M)*b)-b,M.subs({n:0,m:u*v/h})-u*h/p,M.subs(m,0)-n*l**2/(p*v))
    effect=R('9.375')*135
    test('1378 1379 1382 1382.2 1383 1387 1387.2 1393 1394 1395 1396.7 1396.9 1396.12 1397 1397.2 1397.3 1792',
         'Integrate net force per unit mass from rest. Remove the terminal kinetic energy to recover useful work. Convert the wheel speed to inches per second and gravity to inches per second squared. Compare the effect against printed and recalculated powers.',
         q*(2*g*(a-q*z)/q)/(2*g)+q*z-a,2*g*(v**2/(2*g))-v**2,
         rounded(R('80.43')*R('39.5')/12,'264.7'),R('264.7')*15-R('3970.5'),
         R(9)+R(6,16)-R('9.375'),30*R(9,2)-135,rounded(effect,'1265.6'),
         *(rounded(R(75*86,60)**2/(24*G),val) for G,val in [(32,'15.05'),(R('32.2'),'14.95')]),
         rounded(effect/3970,'0.3188'),rounded(effect/R('3960.8'),'0.3195'))
    test('1422 1439 1441.2','Solve the five proportions by cross products. Check the fifth discrepancy against 531. Convert 63 gallons at the quoted ounce density, retaining the printed 640 for the subsequent duty.',
         *(rounded(R(B*C,A),val) for A,B,C,val in [(161,355,328,'723.2'),(285,357,975,'1221.3'),
           (255,332,541,'704.4'),(228,262,317,'364.3'),(307,360,450,'527.7')]),
         rounded(63*282*R('.579')/16,'642.9'),640*10*5-32000)
