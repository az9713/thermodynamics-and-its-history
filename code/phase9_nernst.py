"""Chapter 38. Heat capacities and low-temperature thermodynamics."""
import sympy as s
from phase9_steps import R,rounded


def nernst(case,given):
    def test(refs,note,*checks):
        case(38,refs,note,*checks)
    def printed(refs,note,*checks):
        case(38,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    L=lambda x:ln(x)/ln(10)
    heat=R('.0947')+R('.000994')*t-R('.00000036')*t*t
    H=s.integrate(heat,t)
    test('37 89 100 100.2 110 111 112 118 136 138 139 147 166 167 170 171 989 1123 2366 2368 2369 2370 2448 2450 2451 2452 2455',
         'Divide the thread travel by its calibration then by mass and temperature interval. For a symmetric interval odd powers cancel, and averaging the quadratic term gives γ″d²/24. Use only Weber’s curvature with measured heats to infer 0.22201. Multiply specific heat by 12 for diamond atomic heat.',
         rounded(R('748.6')/R('14.42'),'51.91'),rounded(R('51.92')/R('3.562')/R('99.8'),'0.1461'),
         (H.subs(t,m+d/2)-H.subs(t,m-d/2))/d-heat.subs(t,m)-heat.diff(t,2)*d*d/24,
         s.integrate(t**3,(t,-d/2,d/2)),rounded((R('32.41')-R('14.576'))/R('80.4')-heat.diff(t,2)*R('80.4')**2/24,'0.22201'),
         rounded(heat.diff(t,2)*R('80.4')**2/24,'-0.000194'),rounded(R('.0022')*24/6464,'0.0000082'),
         rounded(12*R('1.838')/12,'1.838'))
    test('192 192.2 213 227 230','The reference heat polynomial factors into the temperature span times mean specific heat. Differentiate the exponential fit. A positive derivative follows for q>h>0, including at zero.',
         R('.03232')*(t-x)+R('.0000041')*(t*t-x*x)-(t-x)*(R('.03232')+R('.0000041')*(t+x)),
         (a-b*(1+h*t)*exp(-q*t)).diff(t)-b*exp(-q*t)*(q-h+q*h*t))
    A=s.Function('A')(t)
    U=A-t*A.diff(t)
    test('9 14 19 242 243 243.2 256 256.2 258 272 277 280 280.2 282 285 287 287.2 290 291 292 297 299 300 478 486 1201 1202 1203 1204 1206 1206.2 1208 1833 1834 1837 1839 1841 1850 1851 1854 1861 1977 2378 2446 2447 2456 2457 2458 2458.2 2461 2566 2567 2568 2568.2 2569 2570 2571',
         'With F=E−TS and F′=−S, negative reaction differences give A′=ΔS and U′=−ΔC. Thus U=A−TA′. Divide by T² and integrate. The homogeneous term BT is unrestricted by U. Its constant slope tests the additional zero-entropy-difference condition.',
         -(e-t*x)+e-t*x,(A/t).diff(t)+U/t**2,(A+b*t)-t*(A+b*t).diff(t)-U,
         (b*t)-t*(b*t).diff(t),(b*t).diff(t)-b)
    poly=u-a*t*ln(t)-b*t*t+d*t
    test('308 316 317 318 318.2 319 327 328 334 360 360.2 361 366 367 371 372 378 444 446 447 649 650 652 654 655 656 1965 1967 2382 2383 2385 2386 2464 2464.2 2465 2466 2467 2468 2469 2470 2474',
         'Substitute the polynomial energy and differentiate the resulting affinity. A finite slope excludes the logarithmic divergence, then zero slope excludes B. For constant heat, imposing zero affinity at transition gives B=−q/Ttr instead.',
         poly-t*poly.diff(t)-u-a*t-b*t*t,poly.diff(t)+a*ln(t)+a+2*b*t-d,
         s.limit(poly.diff(t).subs(a,0),t,0,dir='+')-d,(q-q*t/x).subs(t,x),q-q*t/x-q*(x-t)/x)
    test('388 389 392 396 397 398 399 402 403 403.2 412 413 413.2 418 422 428 432 436 439 455 456 457 457.2 458 459 459.2 462 463 467 468 469 470 472 474',
         'D=A−U=TA′. When the derivative limits exist and D(0)=0, the mean value theorem gives α=α−u. Equal slopes then force both to vanish. The logarithmic example has no finite slope, the linear one allows unequal slopes, and the oscillatory example has no limiting slope.',
         (A-U).diff(t)-A.diff(t)+U.diff(t),(A-U)/t-A.diff(t),
         c*ln(t)-t*(c*ln(t)).diff(t)-(c*ln(t)-c),
         t*s.sin(ln(t))-t*(t*s.sin(ln(t))).diff(t)+t*s.cos(ln(t)),(u+b*t).diff(t)-b)
    free=e-x*t-3*n*(t*ln(t/y)-t)/2
    test('495 496 497 499 501 501.2 506 507 1960','Differentiate each model free energy twice. Terms proportional to particle count cancel in the difference for Δn=0. A remaining linear term gives an entropy difference independent of temperature.',
         -free.diff(t)-x-3*n*ln(t/y)/2,-t*free.diff(t,2)-3*n/2,free-t*free.diff(t)-e-3*n*t/2)
    test('29 521 524 525 526 527 527.2 528 531 534 535 536 538 538.2 539 545 546 547 553 553.2 553.3 554 554.2 555 556 557 558 562 566 569 570 2009 2026','For U=U₀+βT², impose zero homogeneous term and solve A=0. The transition heat is twice U₀ and its ratio to the heat capacity difference is T₀. Use the historical offset 273.',
         (u-b*t*t).subs(t,sqrt(u/b)),(u+b*t*t).subs(t,sqrt(u/b))-2*u,
         2*b*t*t/(2*b*t)-t,rounded(sqrt(R('1.57')/R('1.15e-5')),'369.5'),R('95.6')+273-R('368.6'))
    test('1220 1221 1222 1224 1227 1228 1230 1231 1231.2 1232 1234 1237 1253 1873 1874 1878 1882 1882.2 1883 2591','Integrate a power bTⁿ in U′ then solve for A. The difference is bTⁿ⁺¹/n. The geometric oscillator entropy vanishes at zero but a multiplicity w adds R ln w.',
         (b*t**(n+1)/(n+1)).diff(t)-b*t**n,b*t**(n+1)/(n+1)+b*t**(n+1)/n/(n+1)-b*t**(n+1)/n,
         s.limit(-ln(1-q)-q*ln(q)/(1-q),q,0,dir='+'),rounded(R('1.985')*ln(2),'1.38'))
    K=-q/r/t+a/r*ln(t)+b/r*t+j
    test('572 580 583 593 595 596 597 598 606 608 622 626 627 628 628.2 630 631 632 635 636 637 638 642 642.2 643 644 645 646 662 663 664 670 673 674 674.2 676 677 677.2 678 679 680 680.2 682 683 684 685 686 692 693 696 699 702 777 790 796 799 800 801',
         'Use signed stoichiometric coefficients. Taking the reciprocal reverses log K. Integrate Q/(RT²) termwise. Substitute ξ=p/(RT) and subtract vaporization terms. Atomic conservation removes the 1.5n terms. Converting pressure adds ln(Rg T) per signed gas coefficient. The historical 1.75 uses R near 2.',
         r*t*t*K.diff(t)-q-a*t-b*t*t,
         ln(s.Function('P')(t)/r/t).diff(t)-ln(s.Function('P')(t)).diff(t)+1/t,
         r*t*(-x/r/t+(a-c)/r*ln(t)+(b-d)*t/r+i-K)-(q-x-c*t*ln(t)-d*t*t+r*t*(i-j)),
         rounded(R('2.303')*R('1.985'),'4.571'),(q+a*t+b*t*t).diff(t)-a-2*b*t)
    test('709 715 720 723 732 738','At T=τ both vapor-pressure forms vanish in logarithms. Compare their slopes in τ/T. The logarithmic term adds 1.75/ln 10, with C≈1.1a the empirical rule.',
         ln(x).subs(x,1),(R('1.75')*L(x)+b*(x-1)).diff(x).subs(x,1)-R('1.75')/ln(10)-b)
    def root(form,guess):
        return s.nsolve(form,guess,prec=32)
    test('739 742 743 744 745 746 747 749 751 779 780 781 782',
         'With dilute dissociation oxygen contributes x/2 to the pressure product. Solve each base-ten equation. For NO subtract half the product amount from both reactants. The roots in kelvins are 1473, 1760, 1369, 1552, 1526 and 1770.',
         *[rounded(root(-A/t+R('1.75')*L(t)+R(B)*t+R(D)-L(R(X)**3/2),T),str(T))
           for A,B,D,X,T in [(25050,'.00013','-.2','.000189',1473),(25050,'.00013','-.2','.00181',1760),
                              (29600,'-.00066','3.6','.0000419',1369),(29600,'-.00066','3.6','.00029',1552)]],
         *[rounded(root(-9450/t+R('.00008')*t+2-L(X**2/((R('79.2')-X/2)*(R('20.5')-X/2))),T),str(T)) for X,T in [(R('.37'),1526),(s.Integer(1),1770)]])
    test('752 753 755 756 760 765 775 784','The HCl dissociation fraction gives half as much of each element. Taking half the log converts the two-charge work to the cell formula. Set the limestone pressure log to zero.',
         rounded(44000/R('4.571')/2,'4813'),rounded(R('.0601')*(L(750/R('.52'))+R(4813,303)+R('.4')),'1.169'),
         rounded(root(-42500/R('4.57')/t+R('1.75')*L(t)+R('3.2'),1092),'1092'))
    kap=3*sqrt(3)/16
    small=kap*R('.000148')*30
    test('1015 1020 1021 1024 1033 1034 1035 1036 1043 1044 1045 1055 1057 1060 1063 1065 1075 1075.2 2120 2126 2353 2398 2399 2402 2403 2499 2500 2500.2 2501 2502 2503 2503.2',
         'Sum the three amounts at extent ξ. The ideal mixing curvature is RT times the weighted variance of stoichiometric coefficients per mole. Substitute the gas fractions into Kp. Solve the quadratic for the smaller root in [0,1].',
         1-x+3*(1-x)+2*x-(4-2*x),2*x/(4-2*x)-x/(2-x),
         s.sqrt(R(1,4))*R(3,4)**R(3,2)-kap,(a*(y-1)**2-y).expand()-(a*y**2-(2*a+1)*y+a),
         rounded(kap,'0.3248'),rounded(1000*small,'1.442'),
         rounded(1000*(2*small+1-sqrt(4*small+1))/2/small,'1.438'),
         s.diff(sum(A*ln(A/(4-2*x)) for A in [1-x,3*(1-x),2*x]),x,2)-4/(1-x)-2/x+4/(4-2*x))
    target=R('.00012')
    line=-2625/t+R('1.75')*L(t)+R('1.3')
    test('771 773 783 788 789 1070 1076 1077 1078 1082 1083 1084 1085 1086 2387 2389',
         'For ammonia K′=1/Kp². Use the rounded historical line with 0.325/x=8125/3. The solution is 871.3 K. Substitution at 893 and 1273 gives distinct predicted fractions.',
         rounded(12000/R('4.571'),'2625'),rounded(root(line-L(R('.325')/target),871),'871.3'),
         rounded(3250/10**line.subs(t,893),'0.97'),rounded(325000/10**line.subs(t,1273),'6.9'))
    fit=2215/t-R('3.626')*L(t)+R('.000307')*t+R('.00000029')*t*t+R('4.82')
    test('1011 1087 1089 1090 1097 1098 1099 1101 1102 1103 1104 1113 1114 1114.2 1115 2131',
         'Use the common-log fits independently. At unit pressure Kp is approximately x/κ. For the measured 700 degree constant this gives 0.022 volume percent. The two-term formula places the target near 1068 K.',
         rounded(3065/(L(target)+R('6.918')),'1023'),rounded(12000/R('4.57')/(L(target/kap)+R('5.89')),'1068'),
         rounded(100*kap*R('.00068'),'0.022'),R('1.40')+3*R('1.23')-2*R('2.10')-R('.89'),
         rounded(100*kap*10**fit.subs(t,1273),'0.00472'))
    rise=(p+a)/k*(1-exp(-k*t))
    err=(1-exp(-x))*(1+x/2)/x-1
    aux=2*x-(2+x)*(1-exp(-x))
    test('1152 1153 1159 1160 1160.2 1161 1162 1167 1168 1169 1172 1172.2 1173 1173.2 1174 1175 1176 1177 2165 2172 2173',
         'Differentiate the temperature rise and insert the two endpoint drift rates. Relative to pt the trapezoid error equals (p+a)t g₁. The auxiliary function starts with zero value and slope and has positive second derivative.',
         rise.diff(t)-p-a+k*rise,rise.subs(t,0),rise-(2*a-k*rise)*t/2-p*t-(p+a)*t*err.subs(x,k*t),
         aux+2*x*err,aux.subs(x,0),aux.diff(x).subs(x,0),aux.diff(x,2)-x*exp(-x))
    W=R('.1444')*R('1.586')*R('.2388')*240
    heatcap=(w/x-a)/n
    test('1128 1128.2 1148 1185 1188 1188.2 1189 1190 1191 1192 1193 1194 1195 1829 2407 2408 2409 2511 2513 2513.2',
         'Convert electrical work to calories and subtract the loss. Divide by the rise, subtract the vessel contribution and divide by the gram-atoms. The logarithmic derivative gives the amplification of temperature error.',
         rounded(R('60.55')/R('2.727'),'22.20'),rounded(W,'13.13'),rounded((R('12.99')/R('1.195')-R('.13'))/R('1.916'),'5.61'),
         rounded((R('10.87')-R('.13'))/R('1.916'),'5.61'),x*heatcap.diff(x)/heatcap+w/x/(w/x-a),
         rounded(R('12.99')/(R('12.99')-R('.13')*R('1.195')),'1.012'))
    printed('1243 1244 1245 1246','Retain 405, 928 and 8 in the report. Independently sum each heat polynomial as bₙTⁿ⁺¹/n at 273. These give 404, 927.5 and 7.1 with the respective signs used in the chapter.',
            rounded(R('.005')*273**2+R('5e-25')*273**11/10,'404'),
            rounded(R('.0098')*273**2+R('5.2e-10')*273**5/4,'927.5'),
            rounded(-R('.004')*273**2+R('.00003')*273**3/2,'7.1'))
    test('1250 1259 1260','Divide observed minus computed work by 273 to recover B. For the separate sodium phosphate comparison the quoted energy exceeds the work by 345.',
         rounded(R(4247-4487,273),'-0.88'),rounded(R(518-486,273),'0.12'),rounded(R(1496-1555,273),'-0.22'),653-308-345)
    G=lambda u:u**2*exp(u)/(exp(u)-1)**2
    test('41 53 59 805 806 809 810 823 831 833 846 847 847.2 847.3 850 852 853 853.2 855 860 863 869 871 872 882 898 899 904 907 909 910 913 914 915 916 1261 1296 1464 1476 1478 1478.2 1479 1492 1493 1499 1500 1503 1503.2 1504 1505 1509 1512 1515 1516 1517 1518 1664 1666 2071 2075 2087 2090 2099 2110 2251 2391 2392 2393 2426 2427 2435 2485 2486 2489',
         'Differentiate the oscillator energy at fixed θ=hν/k. The two-frequency model averages the same kernel at θ and θ/2. Converting sinh to exponentials gives the even series. The kernel tends to one at high temperature and exponential suppression wins against every fixed power at low temperature.',
         (a/(exp(a/t)-1)).diff(t)-G(a/t),G(x)-((x/2)/s.sinh(x/2).rewrite(exp))**2,
         G(x).series(x,0,6).removeO()-1+x*x/12-x**4/240,
         s.limit(G(x),x,0)-1,x**(2+n)*x**(-n-3)-1/x,
         rounded(G(s.Integer(1)),'0.92'),rounded(3*R('1.985'),'5.96'))
    theta=root(G(x)-R('1.146')/R('5.94'),R('4.8'))
    test('992 993 994 995 996 998 998.2 1001 1002 1006 1008 1009 2493 2494 2495 2496 2497','Solve the two monotone heat equations separately using 3R=5.94. Convert the printed wavelength to temperature using the historical h/k. Rebuild the corrected heat from the two integrated heats.',
         rounded(14580/R(11),'1325'),rounded(root(G(x)-R('1.838')/R('5.94'),4)*R('331.3'),'1314'),
         rounded(R('6.55')/R('1.346'),'4.866'),rounded(12*R('15.16')/50,'3.638'),
         rounded(G(R('4.7')),'0.2046'),rounded(G(R('4.8')),'0.1928'),rounded(theta,'4.799'),rounded(theta*R('262.4'),'1259'))
    test('923 924 927 928 929 930 932 936 940 941 951 952','A quadratic energy scales by the square, so the n-dimensional Jacobian is μ^(−n/2). Differentiate its log. Three kinetic and three degree-m potential variables give the alternative heat capacity.',
         -ln(x**(-n/2)).diff(x)-n/2/x,(n/2/x).subs({n:6*y,x:1/k/t})-3*y*k*t,
         (R(3,2)+3/m).subs(m,2)-3)
    from math import exp as exponential
    data=[(222.4,.762),(262.4,1.146),(283.7,1.354),(306.4,1.582),(331.3,1.838),
          (358.5,2.118),(413,2.661),(479.2,3.280),(520,3.631),(879.7,5.290),(1079.7,5.387),(1258,5.507)]
    def kernel(y):
        return y*y*exponential(-y)/(1-exponential(-y))**2
    def rms(A,B):
        return (sum((5.94*(kernel(A/T)+1-kernel(B/T))-Y)**2 for T,Y in data)/12)**.5
    u0,v0=1300,120
    for step in [10,2,.5,.1,.02]:
        for _ in range(12):
            _,u0,v0=min((rms(X,Y),X,Y) for X in [u0-step,u0,u0+step] for Y in [v0-step,v0,v0+step])
    test('964 968 969 971 972','Refit the twelve historical diamond observations by a shrinking two-dimensional grid using the exponential form with negative arguments.',
         rounded(R(str(u0)),'1317'),rounded(R(str(v0)),'124'),rounded(R(str(rms(u0,v0))),'0.115'))
    NL=6175*10**20
    coef=sqrt(2*83100000)*NL**R(1,3)/pi/2**R(1,6)
    test('1273 1282 1292 1301 1302 1303 1304 1313 1317 1320 1321 1324 1325 1327 1328 1331 1334 1335 1339 1340 1341 1341.2 1352 1354 1467 2240',
         'At displacement ηr/2 equate elastic energy to the leading thermal energy. The first correction is −θ/2 and the remainder follows from y coth y. Substitute m=M/N and the stated spacing to find the coefficient times η.',
         (4*pi*pi*m*n**2)*(a*r/2)**2/2-pi*pi*m*n*n*a*a*r*r/2,
         2*y/(exp(2*y)-1)+y-y*(exp(2*y)+1)/(exp(2*y)-1),
         rounded(coef/10**11,'3.11'),rounded(coef/R('2.06e12'),'0.151'),rounded(R(162,1234),'0.131'))
    test('1361 1362 1370 1371 1372 1373 1379 1379.2 1679 1681 1682 1686 1802 2413 2423',
         'Match dimensions of length, mass and compressibility to inverse time. This fixes the powers 1/2, −1/2 and −1/2. Equal masses in the empirical binary formula also give the mass exponent −1/3. Insert spacing and particle mass to recover the N dependence.',
         sqrt((v/n)**R(1,3)/(m/n)/k)-n**R(1,3)*v**R(1,6)/sqrt(m*k),
         (2*m)**R(2,3)/m-2**R(2,3)*m**(-R(1,3)))
    from itertools import product
    points=[s.Matrix(z) for z in product([-1,0,1],repeat=3) if any(z)]
    matrix=sum((p*p.T/p.dot(p) for p in points),s.zeros(3))
    scale=(6/pi)**R(1,3)
    factor=2*pi/sqrt(6)*scale*3*10**10/(7*10**23)**R(1,3)
    wave=factor*R('107.9')**R(1,3)*R('10.5')**R(1,6)*sqrt(R('.92e-12'))
    test('72 1264 1267 1269 1270 1390 1391 1391.2 1403 1403.3 1404 1409 1409.2 1411 1414 1422 1423 1425 1426 1427 1431 1432 1433 1434 1435 1436 1438 1439 1440 1443 1444 1457 2418 2424 2523 2523.2 2526.2 2529',
         'Sum the 26 normalized outer products for the cubic neighbors. The tensor is 26I/3. Set radial strain to Θ/3, match elastic energy, then eliminate stiffness. From the sphere volume d/ℓ=(6/π)^(1/3). For silver distinguish the wavelength from elasticity and that from the heat curve.',
         *(matrix-s.eye(3)*26/3),4*pi*scale**3/3-8,
         26*(18*v/(26*k*d*d*n))*n/(3*m)-6*v/(k*m*d*d),
         rounded(scale,'1.241'),rounded(factor/1000,'1.08'),rounded(wave*10000,'72.7'),
         rounded(14580/s.Integer(162),'90'),rounded(R('4.86e-11')*3*10**10/wave,'201'))
    printed('1687 1690 1693 1698 1699 1703','The printed 1.9×10⁷ disagrees with the cube roots of both candidate particle counts. Reconstruct the coefficient separately from the printed product with √R.',
            rounded((63*10**22)**R(1,3)/10**7,'8.57'),rounded((7*10**23)**R(1,3)/10**7,'8.88'),
            rounded(R('7.7e11')/sqrt(83100000)/10**7,'8.45'))
    printed('1483 1483.2','At 20.45 the platinum exponential term needs the stated limiting resistance 0.0211 to give 0.0238. The printed 0.0021 lowers it by 0.019. The lead fit gives 0.1701 at 56.48.',
            rounded(R('.583')/(exp(110/R('20.45'))-1)+R('.0211'),'0.0238'),
            rounded(R('.1626')/(exp(38/R('56.48'))-1)+R('.0007'),'0.1701'))
    test('1487 1487.2 1488','Divide lead mass by its atomic weight. Rounded raw energy and rise yield 2.95. Starting with the printed corrected 5.60 gives 2.96.',
         rounded(R('392.25')/R('207.1'),'1.894'),rounded((R('13.96')/R('2.47')-R('.06'))*R('207.1')/R('392.25'),'2.95'),rounded(R('5.60')*R('207.1')/R('392.25'),'2.96'))
    test('1523 1524 1525 1525.2 1526 1530 1531 1533 1534 1540','Differentiate the log kernel with d ln u/d ln T=−1. Solve for slope 2.5 near 28 K to obtain θ near 123 K.',
         -x*ln(G(x)).diff(x)-x*(exp(x)+1)/(exp(x)-1)+2,
         rounded(root(x*(exp(x)+1)/(exp(x)-1)-R('4.5'),4),'4.4'))
    printed('1542 1545 1547 1547.2','With the stated frequency conversion, 4.78 and 4.18 give 232.5 and 203.4 K. The published 232.4 and 203.2 are preserved.',
            rounded(R('4.78')*R('48.65'),'232.5'),rounded(R('4.18')*R('48.65'),'203.4'))
    test('1552 1553 1554 1559 1559.2 1560 1561 1561.2 1563 1614 1616 1617 1617.2 1625 1625.2 1626 1632 1636 1642 1646 1647',
         'Average each squared sinusoid over a cycle. The half-period cross integral is π sin α/2. Independent phases remove cross terms and supply a half in the variance. Divide its square root by mean energy.',
         s.integrate(s.sin(x)**2,(x,0,2*pi))-pi,s.integrate(s.sin(x+a)*s.cos(x),(x,0,pi))-pi*s.sin(a)/2,
         sqrt(pi**2/8*a*a*b*b*w)/(a*b*w/2)-pi/sqrt(2*w),
         (exp(u)-1)/(2*(exp(u/2)-1))-(exp(u/2)+1)/2)
    E=s.Function('F')(t,v)
    test('1569 1576 1577 1578 1580 1582 1584 1585 1587 1588 1589 1591 1592 1593 1595 1597 1598','Equality of mixed free-energy derivatives gives the Maxwell identity. Set dV=0 for the pressure slope. Substitution in the heat difference yields 9α²VT/κ. Test the separate empirical copper fit at 88.',
         E.diff(t,v)-E.diff(v,t),3*a*v-k*v*(3*a/k),t*(3*a/k)*(3*a*v)-9*a*a*v*t/k,
         rounded((R('5.955')/2*(G(R(321,88))+G(R(321,176))))**2*88*R('.000014'),'0.014'))
    test('1723 1723.2 1723.3 1727 1728 1736 1738 1740 1744 1748 1749 1750 1752 1753 1763 1763.2 1768 1769 1781 1782 1783 1783.2 1785 1786 1867 1886 1892 1894 2314 2315 2428 2432 2433 2434 2437 2439 2440 2442 2443 2531 2541 2543 2544 2545 2555 2556 2557 2558 2559',
         'Scale frequency by τ. Since 0≤g≤1 and g vanishes at infinity only a zero-frequency atom survives. For a density proportional to xˢ the Jacobian gives τ^(s+1). Expand g in positive exponentials and integrate termwise, giving Γ(s+3)ζ(s+2). For discrete positive frequencies C/T vanishes and dT/T=−du/u.',
         s.limit(G(x),x,s.oo),s.limit(x*G(x),x,s.oo),s.integrate(3*x*x,(x,0,1))-1,
         (t*y)**a*t-t**(a+1)*y**a,s.gamma(a+3)-(a+2)*s.gamma(a+2),
         s.gamma(5)*s.zeta(4)-4*pi**4/15,(a/x).diff(x)/(a/x)+1/x,
         s.limit((G(2*x)+G(x))/(x*x*exp(-x)),x,s.oo)-1)
    N=s.Integer(63)*10**22
    vol=R('18.6')
    nu=R('3.5e12')
    test('1804 1805 1809 1810 1811 1813 1820 1822 1823','Use half the formula weight and half the molecular volume. The first transport coefficient is about 0.0007. The second rounds to 0.0068. With the published 0.007 the measured value requires 2.4.',
         rounded(4*N**(-R(2,3))*nu*vol**(-R(1,3)),'0.0007'),
         rounded(N**(-R(4,3))*R('37.2')*vol**R(1,3)*nu**3/42000000/273,'0.0068'),rounded(R(166,70),'2.4'))
