"""Chapter 18. Throttling, dissipation and entropy."""
import sympy as s
from phase9_steps import R,rounded


def dissipation(case,given):
    def test(refs,note,*checks):
        case(18,refs,note,*checks)
    def printed(refs,note,*checks):
        case(18,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    mu=s.Function('mu')(t)
    H=s.Function('H')(t)
    P=h*(1+e*t)/v
    coeff=j*e/mu-(1+e*t)
    energy=h*coeff*ln(v/u)+j*H
    test('45 47 53 73 74.3 79 79.2 80 91 96 97 98 99 102 104 107 109 113 114 115 116 117 122 123 124 125 127 128 130 137 138 140 144 148 149 150 157 160 163 165','Match the independent differentials and commute mixed partials. Integrate in volume with a reference thermal term. For a constant pressure path use dv/dt=−p_t/p_v. Volume independence of energy sets the logarithmic coefficient itself to zero.',
         ((energy.diff(v)+P)/j).diff(t)-energy.diff(t,v)/j-P.diff(t)/j,
         energy.diff(v)-j*P.diff(t)/mu+P,energy.subs(v,u)-j*H,
         energy.diff(t)/j-H.diff(t)-h*ln(v/u)*coeff.diff(t)/j,
         -P.diff(t)**2/(mu*P.diff(v))-e**2*h/(mu*(1+e*t)),
         coeff.subs(mu,j/(1/e+t)),(j*(c*t+l*(v-x)/(y-x))).diff(v)-j*l/(y-x))
    F=s.Function('F')(t)
    G=s.Function('G')(t)
    ans=exp(F)*(G+x)
    printed('173 178 181 182 183 187 187.2 188 191 192 196 198 209 210 210.2 211 215 215.2','Differentiate the integrating-factor solution. The printed integrand needs μ/J in front of the energy derivative. Retain the homogeneous term until pressure at zero is imposed.',
            ans.diff(t).subs({F.diff(t):mu/j,G.diff(t):mu*z*exp(-F)/j})-mu*(ans+z)/j,
            ((1+e*t)*exp(-F)).diff(t).subs(F.diff(t),mu/j)-mu*coeff*exp(-F)/j)
    delta=h*coeff*ln(p/q)/(j*k)
    heat=h*(1+e*t)*ln(p/q)*(1/j-e/(mu*(1+e*t)))
    test('232 233 234 235 236 237 243 259 260 261 264 265 269 270 271 276 282 283 285 289 289.2 290 293 295 295.2 303 309 312 314 315 316 317 324 325 327 328 331 823','Add the plug and reheating balances. Equal-temperature pressure-volume products cancel. Solve for the cooling and independently recover it from the heat at fixed temperature.',
         -(q*b-p*u)+j*k*d-q*(w-b)-(p*u-q*w+j*k*d),
         heat+k*delta,delta.subs(mu,j/(t+1/e)),
         (1/e+t)/j+k*delta/(e*h*ln(p/q))-1/mu)
    PV=R('2116.3')*R('12.39')
    drop=lambda temp,m0,K:PV*ln(10)*(1/m0-(273+temp)/R(1390))/(273*K)
    test('365 367 368 369 373 374 375 376 377 377.2 387 388 394 398 399 400 401 407 411 447 454 468 469 471 711','Extrapolate μ to zero from the first two rows. Use natural logs for the pressure ratio. Check the crossing against the tabulated segment and invert the heating at 100 degrees.',
         rounded(PV,'26221'),R('4.960')+(R('4.960')-R('4.946'))/2-R('4.967'),
         rounded(drop(0,R('4.967'),R('.24')),'4.54'),rounded(drop(0,R('4.967'),R('.238')),'4.58'),
         rounded(R('4.967')*273/1390,'.976'),rounded(R('3.833')*373/1390,'1.029'),
         rounded(-drop(100,R('3.833'),R('.24')),'6.87'),
         rounded(1/(R(373,1390)-R('5.2')*273*R('.24')/(PV*ln(10))),'3.807'),
         rounded(s.nsolve((R('4.535')-R('.013')*(x-R('33.5')))*(273+x)-1390,x,33),'33.5'))
    ratio=(t+a)/(u+a)
    test('7 11 12 15 16 495 499 499.2 502 507 508 509 509.2 510 510.2 514 515 519 524 527 531 532 533 534 535 537 539 540 543 544 692 693 705 767',
         'Integrate the logarithmic heat rate and subtract the returned heat. The quarter-loss threshold solves 3S=4T+a. A common translation of the scale leaves the temperature difference unchanged.',
         ratio.diff(t)-ratio/(a+t),1-ratio-(u-t)/(u+a),
         rounded(1/R('.003665'),'272.851'),rounded(120/R('433.7'),'.277'),
         rounded((160+R('273.7'))/3,'144.6'),((x-k)-(y-k))/(x-k)-(x-y)/(x-k))
    test('557 558 562 571 572 573 578 582 584 584.2 590 591 592 593 607 609 610 610.2 611 615 616 617 621 626 627 629 632 635 642 643 644 644.2 644.3 645 648 656 658 660 661 662 663 664 673 675 678 686','Substitute the exponential weight and split t/(t+a) into two terms. Reversible exchanges preserve the weighted sum of logarithms. With positive excess transfer it increases. Compare harmonic and geometric means for 1 and 4.',
         exp(-ln((t+a)/a))-a/(t+a),t/(t+a)-1+a/(t+a),
         -q/x+(y/x+d)*q/y-q*d/y,
         2/(1+R(1,4))-R('1.6'),sqrt(4)-2,3-2*R('.6')-R('1.8'),3-2-1)
    work=h*(1+e*t)*ln(p/q)
    test('789 791 792 795 803 903 903.2 913 914 915 922 925 926 927 927.2 928 929 929.2 931','For an ideal gas the enthalpy difference is proportional to ΔT. For the isothermal work keep the pressure ratio fixed when differentiating.',
         c*x+r*x-c*y-r*y-(c+r)*(x-y),(c*t-a/v).diff(v)-a/v**2,
         (j*k*d+work)/work.diff(t)-1/e-t-j*k*d/(e*h*ln(p/q)))
    import ast
    from pathlib import Path
    raw=ast.parse(Path(__file__).with_name('ch18').joinpath('ep184_plug.py').read_text())
    data=next(ast.literal_eval(o.value) for o in raw.body if isinstance(o,ast.Assign) and getattr(o.targets[0],'id','')=='R349')
    E=R('.003665')
    for row in data:
        P1,P2,dp,D,C6,C7,C8,ref=map(R,row[1:])
        Eb=R('.0036534')+R('.0000441')*dp/(R('3.81')*R(2117,144)*ln(P1/P2))
        assert abs(1390*R('.238')*D/(26224*E*ln(P1/P2))-C6)<R('.03')
        assert abs(1/E-1/Eb-C7)<R('.03')
    test('878 935 957 959 1000 1001 1002 1003 1005 1006 1007 1009 1013 1021 1022 1045 1189 1224 3000 3003 3004 3398 3400 3401',
         'Read eight raw plug rows and reconstruct columns six and seven to 0.03. Treat column eight as supplied. Invert the separate ice-point coefficient and remove the air fraction from the mixed-gas cooling.',
         rounded(R('.1079')/R('6.345'),'.0170'),rounded(R(2117,144),'14.701'),
         rounded(1/E,'272.851'),rounded(1/R('.00365343'),'273.72'),
         rounded((R('347.2')-R('1.052')*R('4.49'))/R('95.51'),'3.586'))
    test('1084 1089 1090 1091 1092 1093','Replace each relative inverse volume by reduced pressure times C/(T+C). Evaluate per hundred pounds per square inch.',
         *(rounded(3*17116*R('1.9')*274*100/(R('300.7')*(R(T)+274)**2*R('14.7')),goal)
           for T,goal in [('12.844','7.350'),('19.077','7.041'),('91.516','4.527')]))
    W=s.Function('W')(v,q)
    fn=s.Function('phi')(q)
    store=q*W.diff(q)-W+fn
    theta=(1+fn.diff(q))/q
    test('1247 1262 1262.2 1265 1266 1268 1272 1272.2 1274 1275 1278 1278.2 1279 1281 1281.2 1283 1284 1290 1299 1301 1302 1303 1304 1304.2 1365 1368 1369 1370 1370.2 1371 1373 1374 1377 1377.3 1380 1385 1385.2 1385.3 1386 1386.2 1387 1388 1389 1391 1395 1396 1402 1403 1409 1418 1422 1425 1428 1429 1429.2 1435 1470 1474 1474.2 1479 1480 1485 1486 1487 1489 1494 1494.2 1496 1497 3041 3063 3403',
         'Integrate the pressure in volume. The stored term is QW_Q−W+φ. Divide the heat form by Q to find the missing temperature-only derivative. Along the two adiabats its integral cancels, so the isothermal F spans match.',
         store.diff(v)+W.diff(v)-q*W.diff(q,v),(1+store.diff(q))/q-W.diff(q,2)-theta,
         (store.diff(v)+W.diff(v))/q-W.diff(q,v),
         (x*d-y*d)/(x*d)-(x-y)/x,k*(x-a)*d/(x-a)-k*(y-a)*d/(y-a))
    scale=s.Function('psi')(t)
    test('1315 1317 1323 1323.2 1325 1326 1333 1334 1335 1345 1347 1351 1353 1502 1506 1508 1508.2 1508.3 1513 1513.2 1515 1518 1520 1521 1526 1528 1529 1532 1533 1535 1731 1734 1737 1738 1755 2982 3050 3053 3055 3339 3340 3341 3342',
         'Differentiate the logarithm of the shifted temperature function. Integration fixes a scale up to multiplication. Compare the two quoted denominator shifts.',
         ln(c*(scale-k)).diff(t)-scale.diff(t)/(scale-k),
         ln(c*(t+a)).diff(t)-1/(t+a),rounded(R('372.5')/R('1.265'),'294.5'),
         100+R('272.5')-R('372.5'))
    old=ln(v)-q/(5*v)
    change=ln(q)+q/5
    new=old+change
    test('1440 1441 1442 1443 1445 1446 1449 1450 1451 1452 1453 1455 1459 1481.2 3068 3069','Differentiate both proposed primitives and solve the two constant corrected-F equations independently.',
         old.diff(v)-(q/v+q**2/(10*v**2)).diff(q),change.diff(q)-1/q-R(1,5),
         rounded(change.subs(q,3)-change.subs(q,2),'.6055'),
         rounded(old.subs({q:3,v:2})-old.subs({q:3,v:1}),'.9931'),
         *(rounded(s.nsolve(new.subs(q,2)-new.subs({v:i,q:3}),v,i),target) for i,target in [(1,'1.3517'),(2,'3.0897')]))
    test('1541 1549 1549.2 1551 1561 1562 1567 1568 1571 1571.2 1579 1579.2 1583 1583.2 1583.3 1593 1606 1611 1613 1616 1617 1618 1619 1621 1626 1632 1633 1634 1635 1636 1637 1638 1639 3078 3092 3093','Induct on the remaining heat divided by stage temperature. Intermediate exchanges cancel in pairs and the final one closes the sum. Reverse both work and heat signs together.',
         y/x*(x*f+h)-y*(f+h/x),-(y/x)*(x*f+h)/y+f+h/x,-10+10,10-10)
    pell=c*t+d*t**2
    test('1645 1645.2 1649 1649.2 1651 1653 1654 1655 1656 1661 1662 1662.2 1664 1665 1668 1669 1670 1671 1672 1673 1673.2 1673.3 1673.4 1673.5 3118 3119','Apply the quotient rule to Π/t. Integrate the resulting electromotive force and differentiate the answer.',
         (pell/t).diff(t)-d,pell/t-pell.diff(t)+d*t,(j*(c*(t-u)+d*(t*t-u*u)/2)).diff(t)-j*pell/t)
    def reading(A,T):
        return 100*ln(1+T/A)/ln(1+100/A)
    ice=R('273.7')
    peak=100/ln(1+100/ice)-ice
    test('1685 1690 1691 1701 1702 1703 1704 1705 1712 1719 1722 3126 3131 3343 3344 3346 3347 3349','Equal ratios give an affine logarithmic scale. Set its slope equal to unity to locate the largest departure between the fixed points.',
         reading(ice,100)-100,reading(ice,0),rounded(peak,'47.4'),rounded(reading(ice,peak)-peak,'3.888'),
         rounded(abs(reading(ice,230)-reading(R(273),230)),'.056'))
    U=s.Function('U')(v,t)
    Pressure=s.Function('p')(v,t)
    Tv=s.Function('T')(t)
    Qt=U.diff(t)
    Qv=U.diff(v)+a*Pressure
    test('1773 1775 1780 1781 1782 1786 1787 1794 1794.2 1797 1799 1801 1802 1803 1826 2181 2182 2183 2184 2195 2198 2200 2201 2202 2204 2207 2208 2219 2220 2221 2222 2225 2233 2235 2236 2237 2239 2240',
         'Use the work term only in the volume component. Subtract mixed derivatives of the energy, then take the curl of the heat form divided by temperature. Solve for the volume component when the temperature derivative is nonzero.',
         Qv.diff(t)-Qt.diff(v)-a*Pressure.diff(t),
         ((Qv/Tv).diff(t)-(Qt/Tv).diff(v))*Tv**2-a*Tv*Pressure.diff(t)+Qv*Tv.diff(t),
         (a*Tv*Pressure.diff(t)/Tv.diff(t))*(Tv.diff(t)/Tv)-a*Pressure.diff(t))
    test('1900 1931 1940 1952 1954 1955 1979 1981 1982 1983 1983.2 2004 2006 2006.2 2007 2009','Reverse the transfer to negate its equivalence value. Eliminate the common term from the two compensated cycles, then substitute the heat ratio.',
         -q*x+l*(b-c)+q*x/y*y+l*(c-b),(q*x/y-q)*y+q*(y-x),
         (1/x-1/y)+(1/y-1/x))
    test('10 1764 1765 1767 2037 2048 2052 2058 2060 2061 2066 2067 2069 2071 2080 2081 2082 2083 2086 2093 2095 2097 2099 2100 2101 2107 2107.2 2117 2125 2136 2142 2159 2159.2 2160 2161 2164 2167 2167.2 2170 2246 2253 2260 2265 2265.2 2267 2268 2269 2272 2278 2278.2 2278.3 2278.4 2278.5 2278.6 2279 3168 3351 3352 3353 3354 3356 3357 3360 3361',
         'Combine engines against a reference bath. For reversibility a residue of either sign would yield positive cyclic work in one orientation. Check the three compensating heats and distinguish the irreversible 400 to 300 transfer.',
         -(q+l)/x+l/y-(-q/x+l*(1/y-1/x)),100/x-(100*y/x)/y,
         *(300*R(Q,T)-target for Q,T,target in [(-100,500,-60),(20,400,15),(45,300,45)]),
         -60+15+45,100-20-45-35,R(100,300)-R(100,400)-R(1,12))
    ideal=c*(a+t)/v
    test('2286 2292 2293 2296 2297 2300 2302 2304 2305 2306 2307 2308 2309 2328 2331 2333 2334 2336 2337 2339 2339.2 2341 2345 2346 2348 2349 2351 2353 2354.2 2355 2355.2 2355.3 2360 2369 2370 2371 2374 2374.2 2375 2377 2378 2378.2 2378.3 2379 2380 2381 2382 2383 2385 2385.2 2385.3 2387 2388 2389 2390 2392 2392.2 2392.3 2393 2835 2837 2849 2850 2851 2853 2854 2919 3142 3144 3145 3146 3184 3185 3185.2 3187 3189 3191 3316 3317 3321 3323 3324 3325 3326',
         'With the ideal pressure, zero volume derivative of energy implies Q_v=Ap. Its logarithmic pressure slope fixes T up to a common scale. Use A=1/J to recover C=1/μ.',
         ideal.diff(t)/ideal-1/(a+t),k*(a+t)*ideal.diff(t)/k-ideal,
         (a+t)/j-1/(j/(a+t)),rounded(1/R('.00367'),'272.48'),
         rounded(1/E,'272.851'),1-a/(100+a)-100/(100+a))
    hfun=s.Function('H')(t,x)
    test('2401 2403 2404 2406 2407 2411 2415 2419 2420 2421 2422 2425 2427 2428 2431 2453 2464 2469 2484 2487 2492 2503 2504 2507 2520 2528 2529 2535 2538 2543 2543.2 2545 2549 2567 2570 2571 2572 2573 2574 2576 2577 3198 3199 3215 3217 3235 3240 3243 3244','If both dH and dH/T are exact, subtract the two mixed derivative conditions. The coefficient of dX must vanish. For H=mcT integrate the remaining term, and reverse its sign for adiabatic disgregation.',
         t*t*((hfun.diff(t)/t).diff(x)-(hfun.diff(x)/t).diff(t))-hfun.diff(x),
         (m*c*ln(t/u)).diff(t)-m*c/t,(m*c*ln(u/t)).diff(t)+m*c/t,
         a*(t*z/a)/t-z,(k+t*a*F.diff(t))/t-k/t-a*F.diff(t))
    field=v*s.erf(x/(2*sqrt(k*t)))
    age=lambda V,L:V**2*L**2/(400*pi)
    test('2588 2589 2590 2592 2595 2596 2597 2598 2600 2601 2602 2603 2608 2609 2610 2618 2619 2620 2623 2624 2625 2628 3362 3363 3364 3365 3368',
         'Differentiate the error-function solution, evaluate its gradient at the boundary and invert. All inferred times scale with the square of the temperature contrast and inverse gradient.',
         field.diff(t)-k*field.diff(x,2),field.subs(x,0),field.diff(x).subs(x,0)-v/sqrt(pi*k*t),
         *(age(V,L)*400*pi/L**2-V**2 for V,L in [(10000,50),(7000,50),(7000,15),(7000,100),(7000,R('22.6'))]))
    inc=ln(u)-1+1/u
    test('2641 2645 2648 2650 2655 2656 2656.2','Subtract the bath contribution. The lower bound vanishes at unity and has derivative (u−1)/u².',
         inc.subs(u,1),inc.diff(u)-(u-1)/u**2,rounded(inc.subs(u,R(37315,27315)),'.044'))
    test('13 14 2660 2670 2673 2675 2680 2681 2682 2688 2688.2 2703 2711 2717 2721 2722 2723 2730 2731 2738 2747 2747.2 2748 2750 3282 3283','Change the heat sign between editions. Reversible closure makes the path integral independent of path. Add the exact state increments Y and Z and match both gradient components.',
         (h+t*z)/t-h/t-z,(y-u)+(z-v)-((y+z)-(u+v)),(m*x+n*y)/t-m*x/t-n*y/t)
    S=c*ln(t/u)+a*r*ln(v/w)
    V=s.Function('V')(t,p)
    C=s.Function('C')(t,p)
    test('2768 2769 2770 2771 2772 2773 2774 2775 2776 2777 2779 2780 2781 2782 2783 2784 2787 2790 2791 2794 2800 2801 2802 2810 2813 2814 2818 2827 3274 3276 3278 3315','Differentiate entropy in the two coordinate systems. Return reversibly to close the path. For isolated doubling at unchanged temperature the volume logarithm alone survives.',
         t*((C/t).diff(p)+(a*V.diff(t)).diff(t))-C.diff(p)-a*t*V.diff(t,2),
         S.diff(v)-a*r/v,S.diff(t)-c/t,S.subs(v,r*t/p).diff(t)-(c+a*r)/t,
         S.subs(v,r*t/p).diff(p)+a*r/p,rounded(R(3,2)*ln(2)+ln(3),'2.138'),
         S.subs({t:u,v:2*w})-a*r*ln(2),-(q+(x-y))-(y-x-q))
    test('2843 2844 2845 2878 2898 2900 2902 2903 2905 2945 2957 2959 2960 2993 3376 3378 3379 3380 3381 3382 3390 3392','Check the recap with the same plug balance and the two stated heat capacities. Pressure work is logarithmic along an isotherm.',
         (h*(1+e*t)*ln(v/u)).diff(v)-P,drop(0,R('4.967'),R('.24'))*R('.24')-drop(0,R('4.967'),R('.238'))*R('.238'),
         (x/y+d)/x-1/y-d/x)
