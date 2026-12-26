"""Thermometry, kinetic pressure, cooling curves and latent heats in Chapter 3."""
from datetime import date
from math import log
import sympy as s
from phase9_steps import R,rounded


def thermometry(case,given):
    def test(refs,note,*checks):
        case(3,refs,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    test('3 4 5 6 7 9 17 18','Use a common head unit. Boyle expansion at fixed temperature sets the rarefied head to 28 minus the difference and pressure varies inversely with relative volume. Duty is lifted weight times height per bushel.',
         (28-h)*28/(28-h)-28,(p/x)*x-p,(q*z/b)*b-q*z)
    test('40 43 44 44.2 44.3 45 50 52 62 66 67 68 69 75 75.3 1935','Every geometric step doubles the reading starting at twelve. A quarter step multiplies by the fourth root of two. Separately calibrate the expansion scale by a straight line through 10000 and 10256.',
         *(12*2**(I-1)-X for I,X in enumerate([12,24,48,96,192],1)),
         2**(g+R(1,4))/2**g-2**R(1,4),R(12,256)-R(3,64),
         rounded(10000*(R(15,13)-1)*3/64,'72.115'),rounded(R(3*1538,64),'72.094'))
    temp=a+(b-a)*exp(-k*t)
    test('11 87 87.2 87.3 87.4 89 93 94 95 96 97 97.2 98 99 104 104.2 105 105.2 106 107 109 111 112 114 115 116 117 118 122 124 129 136 137 139 304 306 309 310 359 847 849 850 854 855 855.2 858 943 1838 1851 1921 1923 1930',
         'Subtract ambient temperature before multiplying by the integrating factor. The derivative vanishes so the transformed excess is constant. Check the initial condition, the shift of zero and the logarithmic interval count.',
         temp.diff(t)+k*(temp-a),temp.subs(t,0)-b,((temp-a)*exp(k*t)).diff(t),
         temp-b*exp(-k*t)-a*(1-exp(-k*t)),temp.subs(a,-z)-(b+z)*exp(-k*t)+z,
         ln(exp(-k*h*n))/ln(exp(-k*h))-n)
    test('146 152 153 154 155 156 157 159 159.2 160 161 162 162.2 172 173 173.2 174 174.2 176 176.2 177 177.2 178 179 1913 1914 1919',
         'Taking logs turns the positive fractional cooling law into an additive function. Integer repetition and division determine its rational values. Monotonicity extends these by squeezing. Differentiate the resulting exponential and check the doubled loss fraction.',
         exp(-k*(a+b))-exp(-k*a)*exp(-k*b),n*ln(exp(-k/n))+k,
         m*ln(exp(-k/n))+k*m/n,s.limit((exp(-k*x)-1)/x,x,0)+k,
         1-r**2-2*(1-r)+(1-r)**2)
    def gap(A):
        b1=ln(6)
        b2=ln((72-A)/(12-A))
        S=ln((72-A)*b2/(72*b1))/(b2-b1)
        return 72*exp(-b1*S)-A-(72-A)*exp(-b2*S)
    readings=[a+e*r**I for I in range(3)]
    X,Y,Z=readings
    test('194 195 196 196.2 197 198 203 207 209 210 211 211.2 213 214 214.2 214.3 215 216 225 225.2 225.3 226 227 228 231 234 234.2 236 237 239 240 241 242 249 250 2122 2123 2125 2130 2131',
         'Log base two makes the excess scale linear in elapsed half-lives. Fix the endpoints 72 and 12 to eliminate the rate, and differentiate the difference between the two interpolants for the maximum. For three equally spaced readings eliminate the geometric ratio. Constant readings are singular.',
         ln(exp(-k*t))/ln(2)+t/(ln(2)/k),72*(R(1,6))**0-72,72*R(1,6)-12,
         (X*Z-Y**2)/(X+Z-2*Y)-a,(Z-Y)/(Y-X)-r,(X+Z-2*Y).subs(r,1),
         rounded(gap(R(1)),'0.49'),rounded(gap(R(2)),'1.03'),
         rounded(ln(R(72,96))/ln(6),'-0.1606'),rounded(ln(R(3,2)),'0.405465'),
         rounded(ln(2)/ln(R(3,2)),'1.7095'))
    test('253','Compare radiative and convective fluxes using the explicitly assumed emissivity, heat transfer coefficient and ambient temperature.',
         *(rounded(R('.8')*R('5.670374e-8')*(T**4-300**4)/(50*(T-300)),V)
           for T,V in zip(range(400,1201,200),['0.16','0.37','0.73','1.29','2.08'])))
    test('262 263 281 282 284 285 286 286.2 352 353 355 1944','Use freezing as origin and the boiling interval as unit. Divide the mercury weight by the equal-volume water weight. Shift each quoted Old Style day by eleven and compare offsets from freezing.',
         R(103,2)+R(43,2)-73,R(103,2)+R(43,2)*R(-103,43),R(13575,1000)-R('13.575'),
         *(D+11-E for D,E in zip((2,3,4),(13,14,15))),32-15-17,32-20-12,32-26-6)
    mix=(m*a+n*b)/(m+n)
    vessel=(m*a+n*b+g*c+h*d)/(m+n+g+h)
    test('319 321 327 337 338 341 344 346 347 348 350 375 377 383 385 391 394 396 398 410 411 1045 1048 1050 1052 1060 1071 1072 1399 1409 1410 1411 1415 1416 1417 1418 1419 1420 1427 1428 1429 1429.2 1430 1431 1432 2088 2089 2134 2136 2141',
         'Balance heat transfers by heat capacity, including the vessel and thermometer when present. A common change of origin shifts the mean by that amount. Compare mass and bulk weighting, then solve for the unknown heat capacity by inversion.',
         m*(mix-a)+n*(mix-b),mix-a-n*(b-a)/(m+n),mix.subs(n,m)-(a+b)/2,
         m*(vessel-a)+n*(vessel-b)+g*(vessel-c)+h*(vessel-d),
         k*(b-(a+k*(b-a)/(n+g)))-(n-k+g)*k*(b-a)/(n+g),
         rounded(300*R('.228')/(3785*R('4.186')),'0.0043'),(212+32)//2-122,
         *(mix.subs({a:A,b:B,m:1,n:R(2,3)})-T for A,B,T in [(150,100,130),(100,150,120)]),
         R(55-50,150-55)-R(1,19),R(20,21)-1+R(1,21))
    load=(1-m)/(x-m*x**R(2,3))
    test('427 428 434 448 448.2 448.3 452 464 464.2 466 473 475 476 478.2 481 481.2 483 484 484.2 485 486 488 489 490 491 494 499 501 503 509 513 515 516 517 525 528 542 542.2 542.3 545 546 553 560 565 674 1965 1967 1967.2 2003',
         'Scale a spacing with the cube root of relative volume and a face count with its inverse square. Multiply by the free-path ratio and invert for lid load. The pole lies at the cube of the particle-to-spacing ratio. The point-particle limit recovers Boyle scaling. Elasticity scales with squared speed.',
         (x**R(1,3))**(-2)-x**(-R(2,3)),x**R(2,3)*(l*x**R(1,3)-d)/(l-d)*load.subs(m,d/l)-1,
         (x-m*x**R(2,3)).subs(x,m**3),x*load-(1-m)/(1-m*x**(-R(1,3))),
         x*(1-m)-(x-m*x**R(2,3))-m*x**R(2,3)*(1-x**R(1,3)),
         load.subs(m,0)-1/x,(v**2*load).subs(x,1)-v**2,
         rounded((x*load).subs({x:R('1.01')*R('.008'),m:R('.2')}),'241.6'))
    energy=(p+q)*x-q*a*ln(a/(a-x))
    test('582 598 600 601 603 604 605 607 608 608.2 610 611 613 614 622 624 629 631 632 633 638 647 648 656 657 660 661 664 665 666 671 672',
         'Compress the gas from height a to a−x. Integrate net weight minus gas force. Both inertia conventions have the same work primitive but different masses multiplying half the squared speed. Compute the compression cost by removing the constant load work.',
         energy.diff(x)-(p-q*x/(a-x)),energy.subs(x,0),p*x-energy-q*(a*ln(a/(a-x))-x),
         *(M*sqrt(2*e/M)**2/2-e for M in (p,p+q)),
         rounded(2240*(360*ln(360)-359),'3942394'),rounded(2240*(10000*ln(10000)-9999),'183913864.3'))
    test('684 685 688 695 704 704.2 705 706 706.2 707 709 710 712 712.2 714 721 728 729 731 835 842 843',
         'Multiply incident flux by twice the normal momentum and integrate over a hemisphere. The angular coefficient is one third. Average squared speeds over classes and divide pressure by mass density.',
         s.integrate(s.cos(x)**2*s.sin(x),(x,0,pi/2))-R(1,3),
         n*m*(l*w)**2/3-l**2*n*m*w**2/3,rounded(sqrt(3*101325/R('1.204')),'502.5'))
    def impulse(L,D,T,velocities):
        free=L-len(velocities)*D
        hits=[abs(U)*T/(2*free) for U in velocities]
        assert all(q.is_integer for q in hits)
        return sum(2*abs(U)*H for U,H in zip(velocities,hits))-T*sum(U**2 for U in velocities)/free
    test('738 739 743 743.3 749 752 755 756 757 758 767 768 771 772 773 777 778 779 780 781 782 792 792.2 796',
         'Remove one diameter per rod, shifting each center by its index minus one half times the diameter. At a contact the transformed coordinates coincide. Identical masses exchange velocities, so count each free trajectory’s whole round trips and sum the wall impulses.',
         (x+d-(i+1-R(1,2))*d)-(x-(i-R(1,2))*d),
         n*m*u**2/(n*l-n*d)-m*u**2/(l-d),
         impulse(9,R(1),24,[R(3,2),-1,2]),impulse(7,R(1,2),20,[1,-1,R(1,2),-2]),
         impulse(5,R(2,5),1428,[R(-1,3),R(1,7),R(-1,5),R(1,2)]))
    test('804 806 807 808 809 809.2 809.3 811 814 815 816 816.3 818 819 822 823 825 826 827 828',
         'Multiply the force per column by the areal column density. Compare the geometric correction in d/ℓ with half the excluded sphere volume times number density, cubic in d/ℓ.',
         l**2*(l-d)/((l*x**R(1,3))**2*(l*x**R(1,3)-d))-load.subs(m,d/l),
         l/(l-d)-1/(1-d/l),4*pi*d**3/(3*2*l**3)-2*pi*(d/l)**3/3,
         *(1/(1-X)-1-X-X**2-X**3/(1-X) for X in [R('.1'),R('.2'),R('.3')]))
    test('364','A half-filled sphere has liquid volume divided by total area equal to radius over six. Divide heat capacity by conductance. The slowest assumed loss coefficient gives the largest residual temperature excess.',
         rounded(R('1.27')*R('4.186')*10000/(6*5*60),'29.5'))
    def rate(values,ambient):
        return sum(I*log((values[0]-ambient)/(V-ambient)) for I,V in enumerate(values))
    w1=rate([89,85.5,82,79,76,73.5,70.5,68,66,64.5,63,62],52)
    m1=rate([89,81.5,76,72,68,65,61.5,59.5,58,57,56,55.5],52)
    w2=rate([92,88,85,82,79.5,77,75,73,71.25,69.5,68,66.75,65.5,64.5,63.75,62.75,61.75,61],51)
    m2=rate([92,85.5,80.5,76,72.5,69.5,67,64.5,62.5,61,59.5,58.25,57,56.25,55.25,54.5,54,53.5],51)
    test('859 860 862 864 865 866 867 871 873 877 882 883 884 2012 2013',
         'Fit log excess ratios through the origin. The common sampling interval and sum of squared times cancel in each mercury-to-water slope ratio. Use all 12 and 18 time points respectively and differentiate each fitted log term for sensitivity.',
         ((x-k*t)**2).diff(k)-2*t*(k*t-x),(t*ln(a/b)/d).diff(a)-t/(a*d),
         (t*ln(a/b)/d).diff(b)+t/(b*d),rounded(R(str(m1/w1)),'1.860'),rounded(R(str(m2/w2)),'1.891'))
    steady=a+q/h
    warm=steady-(steady-a)*exp(-h*t/c)
    test('892 895 902 906 907 909 910 911 912 919 926 931 2010','Solve the forced cooling balance by subtracting equilibrium. Compare the initial slope with constant heating and the fitted loss rates with inverse capacities under equal heat transfer. Compute each liquid capacity as mass times specific heat.',
         c*warm.diff(t)-q+h*(warm-a),warm.subs(t,0)-a,warm.diff(t).subs(t,0)-q/c,
         rounded(14*R('.1395')/R('4.1855'),'0.4666'),rounded(R(96,7)*R('.1395')/R('4.1855'),'0.4571'))
    test('967 969 973 974 975 976 977 978 984 985 990 995 996 998 1001 1003 1004 1005 1009 1024 1026 1027 1031 1032 1104 1114 1147 1148 1894 2032 2114 2187 2192',
         'Infer the weighting ratio from rise and fall in both trials. Equal initial readings must reproduce themselves, and exchange of the two labels forces the antisymmetric correction to vanish. Normalize the weights to 11 and 8. Check the shift of origin and infer the ratio needed for a final reading of 68.',
         R(120-76,76-44)-R(11,8),(R('111.5')-84)/(84-64)-R(11,8),
         mix.subs({a:x,b:x})-x,mix.subs({a:a+z,b:b+z})-mix-z,
         mix.subs({m:11,n:8})-a-R(8,19)*(b-a),(172-88)//2-42,
         R(4*(68-42),212-68)-R(13,18),rounded(R(18,13),'1.3846'))
    test('1078 1079 1080 1082 1083 1083.2 1096 1097 1101 2035 2036',
         'Combine the previous contents with the new boiling measures. Invert the weighted average for the vessel weight assuming it starts at the old temperature. Reinsert the three-measure trial.',
         (n*a+k*212)/(n+k)-a-k*(212-a)/(n+k),
         (z+w*a)/(n+w)-b-(z-b*n+w*(a-b))/(n+w),
         (((z+3*a)/(n+3))*n-z)/(a-(z+3*a)/(n+3))-3)
    ratio=R(17,18)
    test('21 22 23 24 25 1171 1172 1173 1174 1174.2 1174.3 1175 1177 1178 1180 1181 1182 1182.2 1184 1185 1186 1209 1211 1212 1213 1214 1216 1218 1221 1223 1225 1227 1229 1232 1242 1245 1249 1250','Retain 153/162 of each excess every five minutes. Induct on the number of intervals and recover the continuous decay coefficient from its logarithm. Compare the named observations and test both last-row ambient readings.',
         a*((a-b)/a)**n-(a-b)**n/a**(n-1),rounded(-5*ln(2)/ln(ratio),'60.6'),
         *(rounded(R(Y)-20-162*ratio**I,V) for I,Y,V in [(10,'110.5','-0.97'),(20,'73.5','1.85'),
           (30,'53.5','4.34'),(36,'45.5','4.80'),(42,'34.2','-0.49')]),
         rounded(19+162*ratio**42,'33.69'),rounded(20+162*ratio**42,'34.69'))
    test('1258 1262 1265 1265.2 1265.3 1266 1268 1269 1272 1289 1294 1295 1297 1298 1304 1304.2 1304.4 1311 2046','Subtract final from initial weights. Additional vapor loss reduces inferred gas mass by that amount. Convert drams and scruples to grains and compare fire and acid losses on a common 120-grain basis.',
         1080+163-1215-28,4*60+20+7-267,4*60+20+2-262,7*60+1-421,6*60+40+14-414,
         120-52-36-32,R(32,120)-R(4,15),(m-(m-g-v))-g-v)
    rate1=2*ln(2)
    delay=ln(R(15,7))/rate1
    test('1323 1324 1325 1329 1334 1335 1345 1347 1354 1360 1360.2 1361 1362 1363 1364 2064','The constant-rate estimate subtracts the final eight degrees. For Newton cooling determine the coefficient from halving in half an hour. Subtract the logarithmic warm-up time and multiply the remaining time by the melting flux. The vessel scales the constant-rate estimate by 1+g.',
         7*21-8-139,rounded(rate1,'1.386'),rounded(delay,'0.5498'),
         rounded(15*rate1*(R('10.5')-delay),'206.9'),rounded(143/(15*rate1)+delay,'7.43'),
         139*(1+R('.1'))-R('152.9'))
    latent=(w+g)*(b-t)/m-(t-32)
    vals={w:135,g:8,b:190,t:53,m:119}
    test('1380 1380.2 1381 1382 1383 1384 1385 1388 1389 1390 1391 1391.2 1394 1395 2145',
         'Divide the heat lost by water and vessel by ice mass and subtract the final warming. Differentiate before substituting masses. The exact lost heat times 262 is 17,092. Substituting 65.2366 at that stage would give 17,091.9892.',
         latent.subs(vals)-R(17092,119),rounded(latent.subs(vals),'143.63'),(R(158*143,262)-21)*262-17092,
         *(rounded(latent.diff(X).subs(vals),V) for X,V in [(t,'-2.2017'),(b,'1.2017'),(m,'-1.3834'),(w,'1.1513'),(g,'1.1513')]),
         176-32-144)
    test('27 1444 1445 1450 1468 1473 1484 1491 1491.2 1507 1515 1515.2 1517 1521 1522 1525 2098 2099',
         'At a constant heat supply take the time ratio and correct for the fraction evaporated. Differentiate its log for timing sensitivity. Recalculate the three heating slopes from the same clock readings. Distinguish total duration from duration at boiling. The vessel area cancels at fixed depth and heat flux.',
         (212-50)-162,ln(162*y/x).diff(y)-1/y,ln(162*y/x).diff(x)+1/x,
         *(rounded(1193*R('15.696')/(R('1.469')*X),Y) for X,Y in [(1299/R('101.1'),'992.1'),(404/R('30.4'),'959.2'),(R('12.99'),'981.3')]),
         l*d*a*h/(q*a)-l*d*h/q,7*23-161,158*20//4-790,158*(20-4)//4-632)
    mixice=(m*b-u*n)/(m+n)
    test('29 1544 1547 1548 1549 1552 1553 1555 1556 1559 1561 1562 1563 1564 1566 1567 1575 1585 1600 1600.2 1600.4 1603 1605 1607 1611 1632 1633 1649 1652 1654 1657 1675 1676 1677 2074 2075 2113','Solve the heat balance for the final reading. With mass ratio k the depression is U/(k+1). A zero final reading requires hot water at U/k. Average the six separate estimates with equal group weights. With zero latent heat fold the vessel into the cold water equivalent.',
         m*(b-mixice)-n*(mixice+u),k*b/(k+1)-mixice.subs(m,k*n)-u/(k+1),
         mixice.subs({m:3,n:2,b:67,u:72})-R(57,5),mixice.subs({m:3,n:2,b:86,u:72})-R(114,5),
         mixice.subs(m,k*n).subs(b,u/k),mixice.subs({n:n+g,u:-a})-(m*b+(n+g)*a)/(m+n+g),
         rounded((R(1011,14)+R(2883,40)+72+R(143,2)+R(291,4)+R(581,8))/6,'72.194'))
    test('1703 1703.2 1704','Subtract years for each possible dating and use calendar dates for the elapsed-day interval.',
         *(Y-X-diff for Y,base in [(1772,15),(1771,14)] for X,diff in zip(range(1757,1760),range(base,base-3,-1))),
         (date(1783,5,1)-date(1780,3,15)).days-1142)
    Z=140/(1-r)
    test('31 1714 1729 1733 1733.2 1742 1749 1750 1751.2 1752 1753 1754 1759 1760 1769 1770 1779 1780.2 1784 1788 1793 1794 1795 1797 1804 1805 1805.2 1808 1809 1810 1811 1812 1814 1820 1821 1821.2 1821.3 1821.4 1849 2102 2105 2106 2110 2111 2159 2165 2166 2168 2170',
         'Eliminate the heat content of water. The latent heat is the fraction 1−r of Z. Differentiate before inserting the capacity ratio. Compare both historical ratios with the modern heat-capacity example and perturb the ratio on either side of 0.90.',
         a*x/b-x-(a-b)*x/b,Z-r*Z-140,Z.subs(r,R(9,10))-1400,Z.subs(r,R(125,139))-1390,
         R(125,139)*1390-1250,rounded(R('491.67')/140,'3.512'),
         Z.subs(r,R(1,2))-280,rounded(Z.subs(r,R('2.09')/R('4.1855')),'279.63'),
         Z.diff(r).subs(r,R('.90'))-14000,rounded(Z.subs(r,R('.89')),'1272.7'),rounded(Z.subs(r,R('.91')),'1555.6'))
