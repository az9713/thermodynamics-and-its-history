"""Chapter 20. Impact rates, angular averages, heat and free paths."""
import sympy as s
from phase9_steps import R,rounded


def kinetic(case,given):
    def test(refs,note,*checks):
        case(20,refs,note,*checks)
    def printed(refs,note,*checks):
        case(20,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    ratio=sqrt(R(8,11))
    test('57 61 62 64 66 67 143 146 146.2 173 175 176 177 192.5 196 197 209.5 3164 3177 3178 3186 3194 3214 3215 3215.2 3475 3476',
         'Equate the two pressure scales. At fixed pressure the linear speed postulate makes volume proportional to squared temperature. Solve the 100 degree interval first with ratio √(8/11), then with the linear volume ratio.',
         c*l-d*(c*l/d),((a*sqrt(x))/(a*sqrt(y)))**2-x/y,rounded(100*ratio/(1-ratio),'579.36'),
         rounded(100/(1-ratio),'679.36'),R(1100,3)-R(800,3)-100,rounded(sqrt(R(11,8)),'1.17260'),100+273-373)
    test('84 89 116 128 128.3 128.4 131 133 139 1412 1413 1414 1418 1431 1432 1433 1434 1435 1436 1441 1441.2 1454 1459 1723 1725 1763 1786 1981 1986 1987 1993 3184 3193 3505 3590',
         'Multiply reversed normal momentum by return frequency. For six axial directions two contribute c², four contribute zero. Divide by volume and substitute nm=q/g. The one-direction result is three times isotropic pressure.',
         2*m*u*u/(2*l)-m*u**2/l,n*m*u**2/l/a-n*m*u**2/(a*l),
         n/3*c/(2*x)*2*m*c/y/z-n*m*c**2/(3*x*y*z),2*c**2/6-c**2/3,
         3*p*v/(q/g)-3*g*p*v/q,3*n*m*u*u/3/2-n*m*u*u/2,2*2*5*R(5,6)-R(50,3))
    test('240 302 303 306 307 308 316 334 341.2 361 362 375 377 378 378.2 391 395 481 485 486 487 489 491 492 494 495 512 517 521 522 523 523.2 525 526 596 763 1210 1211 3225 3227 3228 3272 3510 3512 3516 3517 3519',
         'With B=nD restore the plane speed after impact. The return time 2v/(gn) fixes A. Scaling both A and v multiplies tension by the square factor. Half the isotropic normal second moment times twice the impulse factor yields Δ³v²=3gn. With fixed tension v² scales as 448+t.',
         (-v/n+2*(v+v/n)/(n+1))-v/n,(2*v/g/n)*(g*n/2/v)-1,
         2/g*(m*g*n/2/v)*(m*v)-n*m*m,2/g*(v/sqrt(3))**2/2*d**3-v*v*d**3/3/g,
         (3*g*n/d**3)*d**3-3*g*n,2*g*3*h/2-3*g*h,((448+t)*d**3).subs(t,v*v-448)-v*v*d**3)
    b0=-b+2*d*(y+b)/(a+d)
    b1=b+2*d*(y-b)/(a+d)
    y0=y-2*a*(y+b)/(a+d)
    y1=y-2*a*(y-b)/(a+d)
    dp=b0*b0+b1*b1-2*b*b
    dq=y0*y0+y1*y1-2*y*y
    check=(a*b0**2+d*y0**2-a*b*b-d*y*y,a*b1**2+d*y1**2-a*b*b-d*y*y,
           dp+8*d*(a*b*b-d*y*y)/(a+d)**2,dq-8*a*(a*b*b-d*y*y)/(a+d)**2,a*dp+d*dq)
    test('406 406.2 409 410 418 419 423 424 425 426 430 434 439 440 441 442 451 452 453 454 455 460 461 462 463 463.2 463.3 463.4 464 465 474 475 3260 3261',
         'Square the two signed collision maps separately. Each conserves weighted energy. Adding changes gives −8D(Bβ²−Dδ²)/(B+D)² for B and the opposite with B as prefactor for D. Zero mean change gives equality of weighted mean squares under the stated averaging.',*check)
    printed('420 421 433 438','The reported cube and missing factor two are transcription-sensitive historical readings. Squaring the two velocities requires δ₁² and coefficient B in the second expansion. Equilibrium means a sum of twice β².',*check,dp.subs(y,b*sqrt(a/d)))
    test('531 532 534 550 553 557 559 561 562 564 566 567 568 571.2 571.3','Follow the revised assumption separately. Halving β halves the return time and doubles A. With half the directional population and one third of the mean square speed, this gives the revised factor six.',
         v/(n+1)-2*v/(n+1)/2,2*(v/2/n)/g-v/g/n,g*n/v*v/g-n,
         (v/sqrt(3))**2/2/g*d**3-v**2*d**3/(6*g))
    test('577 684 685 687 694 698 731 1173 3526 3527 3631','Use the historical H and speed 2244 to recover gravity. Divide H by six for the height and by 493 for the lapse scale. Convert feet using twelve inches of 0.0254 m.',
         12*R('.0254')-R('.3048'),rounded(R(2244**2,156593),'32.157'),rounded(R(156593,6),'26098.8'),rounded(R(156593,493),'317.6'),2244//2-1122,467+26-493)
    gj=R(193,6)
    printed('904','The printed radical ends before gravity. This gives 6225.70 ft/s, larger than the quoted 6225.',rounded(sqrt(14831712/R('395.938'))*gj,'6225.70'))
    fall=R(6225**2,2)/gj
    test('927 949 950 953 953.3 983 1088 1123 1124 1130 1132 1136 1142 1142.2 1144 1145 1146 1147 1148 1149 1149.3 1208 1209 3286 3287 3288 3298 3301',
         'Divide momentum flux by g for weight units. With P/W=h/L the speed squared is 3gh. Recover the fall with 6225 and divide by 519 then by 770. At fixed pressure the energy per weight scales inversely with the weight of equal volumes.',
         w*(3*g*l*p/w)/(3*l*g)-p,(3*g*l*p/w).subs(p,w*h/l)-3*g*h,
         rounded(fall,'602341.3'),rounded(fall/519,'1160.6'),rounded(fall/519/770,'1.507'),
         (v*v*w/(16*w)/2/g)/(v*v/2/g)-R(1,16),rounded(R('1.506')/16,'0.0941'))
    test('1189 1190 1191 2132 2133 2134 2135 3618 3619','Solve the molar kinetic energy relation. Use kilograms per mole and 273.15 K for the modern hydrogen speed.',
         m*(3*r*t/m)/2-3*r*t/2,rounded(sqrt(3*R('8.314462618')*R('273.15')/R('.002016')),'1838.37'))
    printed('90 91 92 93 95 95.2 1999 2000 2001 2032 2032.2 3608 3611 3611.2','The explicit product gives 235135.746539232. Substituting reciprocal density 1/1.293187 gives 235130.69, whose integer part matches the print. Both square roots round to 485.',
         3*R('9.80896')*10333*R('.7733')-R('235135.746539232'),rounded(3*R('9.80896')*10333/R('1.293187'),'235130.69'),
         rounded(sqrt(R('235135.746539232')),'485'),rounded(sqrt(235130),'485'))
    test('2065 2072 2073 2078 2114 2114.2 2183','For T=273 divide the historically rounded 485 by the square root of each relative density.',
         *[rounded(485/sqrt(R(A)),D) for A,D in zip(['1.1056','.9713','.0692'],['461.26','492.11','1843.69'])])
    printed('1286 1337 1344 1351 1354 1355 1356 1363 1366 1368 1379.2 1442 1443 1449 1724 1759 1760 1777 1778 3318',
            'The round trip takes 2x/c. Using mc per collision and one axial third gives 1/6, doubled impulse gives 1/3, and dropping the coefficient gives 1. These are three conventions in the argument.',
            m*c*c/(2*x)*n/3/y/z-n*m*c**2/(6*x*y*z),(n*m*c**2/v)/(n*m*c**2/6/v)-6)
    test('1465 1466 1470 1471 1472 1473 1475 1476 1477 1479 1481 1484 1485 1486 1489 1490 1491 1492 1492.2 1492.3 1492.4 1492.6 1493 1497 1499 1503 1510 1515 1516 1516.2 1516.3 1521 1522 1523 1524 1525 1659 1660 1662 1663 3312 3342 3571 3572 3586',
         'With t=mc², Q=nt. Solve pv=knt for particle count. Equal pressure and temperature require equal volumes as well for equal counts. At equal count and volume density ratios are mass ratios. Relative to total kinetic energy the multipliers are twice the pressure coefficients.',
         (k*n*t/v)*v/k/t-n,n*m/v/(n*b/v)-m/b,n*m*c**2-n*(m*c**2),
         *[A*n*m*c**2/(n*m*c**2/2)-2*A for A in (R(1,3),R(1,6),1)])
    test('1534 1534.2 1537 1552 1586 1605 1606 3567 3568 3575 3576 3577',
         'With the historical one-sided impulse the flight time 2c/g gives mg/2. For a ceiling at z use s²=c²−2gz and time 2(c−s)/g. The example gives s=3.',
         m*c*g/(2*c)-m*g/2,m*(c-x)/(2*(c-x)/g)-m*g/2,sqrt(25-2*2*4)-3)
    test('1616 1617 1618 1624 1626 1629.2 1629.3 1629.4 1635 1638 1639 3578 3579 3581','At equal mc² with mass ratio 16 the positive speed ratio is four. The light species is the mass unit.',16*m*c*c-m*(4*c)**2)
    A=((a-b)*u+2*b*v)/(a+b)
    B=((b-a)*v+2*a*u)/(a+b)
    test('1696 1697 1698 1699 1700 1701 1702 1703 1704','Solve momentum conservation with reversed relative velocity. Equal masses exchange speeds. The trial masses give −5/3 and 1/3.',
         a*A+b*B-a*u-b*v,A-B+u-v,A.subs(b,a)-v,B.subs(b,a)-u,
         A.subs({a:1,b:2,u:1,v:-1})+R(5,3),B.subs({a:1,b:2,u:1,v:-1})-R(1,3))
    test('1677.5 1677.6 1682 1686 3338 3339 3587','A round trip over half a side takes x/c. Multiplying that time by λ divides the pressure at fixed impulse by λ.',
         1/(x/c)-2*c/(2*x),(1/(l*x/c))/(c/x)-1/l)
    I=s.cos(x)**2*s.sin(x)
    test('1807 1807.2 1819 1821 1834 1844 1856 1859 1872 1873 1875 1876 1877 1877.2 1880 1881 1885 1886 1892 1904 1904.3 1904.4 1905 1914 1921 1924 1925 1930 1930.2 1930.3 1934 1943 1951 3157 3359',
         'The hemisphere measure reduces to sin θ dθ. Multiply the return rate by twice the normal momentum. The mean squared direction cosine is 1/3, also by summing the three squared components. Sum over particles before taking the square root.',
         s.integrate(s.sin(x),(x,0,pi/2))-1,(u*s.cos(x)/(2*h))*(2*m*u*s.cos(x))*s.sin(x)-m*u**2*I/h,
         (-s.cos(x)**3/3).diff(x)-I,s.integrate(I,(x,0,pi/2))-R(1,3),n*m*u**2/(3*h)/a-n*m*u**2/(3*a*h),
         rounded(sqrt(R(500000,3)),'408.25'))
    test('1955 1956 1958 1959 1960 1968 1969 1970 2231 2232 2233 2239 2239.2 2241 2243 2244 2246 2248.3 2248.4 2517 3385',
         'Write pv as a constant times T. Translational energy is 3pv/2, so equal pressure and volume fix nε. For positive factors either equal counts or equal mean energies imply the other.',
         3*(n*m*u*u/3)/2-n*m*u*u/2,2*n*(m*u*u/2)/3-n*m*u*u/3,n*e/e-n,n*e/n-e)
    test('2211 2211.2 2223 2229','Evaluate both weighted counts with the common N retained. Changing the second population weight to two gives 3/2.',
         (n+n)/((2*n+2*n)/2)-1,(n+2*n)/((2*n+4*n)/3)-R(3,2))
    test('2265 2266 2269 2271 2283 2285 2289 2291 2296 2297 2298 2298.2 2298.4 2298.5 2303 2306 2307 2308 2309 2315 2318 2321 2322 2324 2325 2326 2326.2 2326.3 2326.4 2327 2328 2328.2 2329 2330 2330.2 2331 2335 2336 2354 2362 2362.2 2362.3 2362.4 2362.5 2364 2365 2370 2371 2372 2373 2373.2 2377 2377.2 2509 2510 2511 3640',
         'Set H(0)=0 and integrate constant heat capacity. At constant p, dv/dT=v/T. Hence q(c′−c)T/A=pv and K/H=3(c′−c)/(2c). At unit volume q=ρ, so the volume heat capacities differ by Ap/T.',
         (q*c*t/a).diff(t)-q*c/a,(k*t/p).diff(t)-(k*t/p)/t,q*d/a-q*c/a-q*(d-c)/a,
         (3*p*v/2)/(c*p*v/(d-c))-3*(d/c-1)/2,r*d-r*c-r*(d-c),r*(a*p/t/r)-a*p/t)
    frac=lambda r:3*(r-1)/2
    test('6 7 2194 2383 2387 2397 2421 2422 2430 2433 2455 2456 2458 2461 2463 2478 2485 2486 2512 2513 2519 2612 2615 2621 2623 2689 3489 3491 3492 3493 3494 3499 3500 3501 3502 3645',
         'Insert each heat ratio in 3(r−1)/2. The 1.421 value yields 0.6315, or 0.63 to two places. At 1 and 5/3 the limits are zero and unity.',
         *[frac(R(D))-R(F) for D,F in [('1.421','.6315'),('1.354','.531'),('1.4254','.6381'),('1.3492','.5238')]],
         frac(R(5,3))-1,frac(s.Integer(1)),rounded(R(5,3),'1.6667'))
    test('2616 2629 2635 2636 2638 2639 2641 2643 2645 2646 2651 2652 2654 2660 2666 2666.2 2666.3 2671 2672 2673 2692 3401',
         'Keep the integration constant. Divide numerator and denominator by qcT/A to obtain the factor 1/(1+x). At x=±0.1 the ratios are 0.57409… and 0.70166… . The constant does not affect the slope.',
         (3*q*(d-c)*t/2/a)/(q*c*t/a+b)-frac(d/c)/(1+b*a/q/c/t),
         rounded(R('.6315')/R('1.1'),'0.5741'),rounded(R('.6315')/R('.9'),'0.7017'),3*(274-273)-3)
    given(20,'2536','Proposed inverse-power force law. Under reciprocal substitution the successive terms have degrees two through five. No empirical coefficients are inferred.',
          (a/r**2+b/r**3+c/r**4+d/r**5).subs(r,1/x)-x*x*(a+b*x+c*x*x+d*x**3))
    test('2546 2547 2568 2570 2573 2577 2582 2583 2587 2591 2591.4 2597 2603 3028 3029 3033 3036 3039 3411 3471 3472 3714',
         'Independent uniform directions make cross terms vanish. A fixed step contributes l² and an exponential step contributes 2l². Use N=L²/l² for the fixed-step estimate and multiply by l/u. The cosine is uniform by its Jacobian.',
         s.integrate(s.cos(x)*s.sin(x)/2,(x,0,pi)),s.cos(x).diff(x)+s.sin(x),
         s.integrate(x*x*exp(-x),(x,0,s.oo))-2,(l*l*n).subs(n,a*a/l/l)-a*a,
         rounded(R(25*10000,461*120),'4.52'),rounded(R(25*10000,1844*120),'1.13'))
    W=exp(-a*x)
    test('2747 2750 2758 2760 2764 2765 2766 2767 2767.2 2769 2770 2774 2779 2779.2 2780 2793 2794 2794.2 2804 2822 2823 2826 2827 2828 2829 2832 2837 2987 2987.2 2989 2996 2997 3000 3000.3 3001 3009 3024 3064 3069 3070 3129 3130 3443 3444 3451 3452 3664 3665 3666 3668',
         'Differentiate the product rule for survival at zero. The swept cylinder fixes the first-order coefficient πρ²/λ³. Integrate x times the exponential density using the primitive −(x+1/α)W. The median is ln(2)/α.',
         W.subs(x,x+y)-W*exp(-a*y),W.subs(x,0)-1,W.diff(x)+a*W,W.diff(x,2).subs(x,0)-a*a,
         (-(x+1/a)*W).diff(x)-x*a*W,s.limit((x+1/a)*W,x,s.oo),a.subs(a,pi*r*r/l**3)*l**3/pi/r/r-1,
         rounded(exp(-1),'0.3679'),rounded(1-exp(-1),'0.6321'),rounded(exp(-10),'0.000045'),rounded(ln(2),'0.693'),
         W.subs(x,ln(2)/a)-R(1,2))
    test('2857 2857.2 2871.2 2877 2880 2880.2 2881 2887 2890 2891 2892 2893 2894 2895 2895.2 2895.3 2895.4 2897 2899 2902 2907 2909 2926 3114 3131 3434 3466 3467 3468 3672',
         'Use the cosine rule for the relative velocity and average with uniform cosine. Equivalently integrate 4us² over the half-angle sine. Dividing the fixed-target path by the relative speed factor gives three quarters.',
         s.trigsimp((2*u*s.sin(x/2))**2-2*u*u*(1-s.cos(x))),
         s.integrate(u*sqrt(2-2*x)/2,(x,-1,1))-4*u/3,s.integrate(4*u*x*x,(x,0,1))-4*u/3,
         s.sin(x/2).diff(x)-s.cos(x/2)/2,u/(4*u/3)-R(3,4),3*l**3/(4*pi*r*r)/r-l**3/(4*pi*r**3/3))
    scale=(4000*pi/3)**R(1,3)
    test('2923 2923.2 2925 2925.3 2925.4 2925.5 2925.6 2938 2940 2943 2945 2946 2946.2 3044 3067.2 3075 3115 3133 3712 3718',
         'For filling 1/1000 take the positive cube root. Convert both paths from radii to cell lengths before rounding. The fixed-target value rounds to 83 and the moving-target value to 62.',
         rounded(scale,'16.1199'),rounded(R(4000,3)/scale,'82.71'),
         rounded(1000/scale,'62.035'),rounded(1/scale,'0.0620'),R(4000,3)*3/4-1000)
    printed('2924 2924.2 2950 2950.2 3076.2 3134','Historical variant 61 conflicts with 62.035… at the specified filling. A path of 61 requires a reciprocal filling near 975.',
            rounded(1000/scale,'62.035'),rounded(61*sqrt(61*4*pi/3),'975'))
    test('2973 2974 3696 3697 3698','Invert the positive path law by raising to the power 3/2. The reciprocal filling is the path ratio times the cell-to-radius ratio.',
         ((3/4/pi)**R(1,3)*f**(-R(2,3)))**3-3/(4*pi*f*f),
         rounded(sqrt(61*4*pi/3),'15.985'),rounded(61*sqrt(61*4*pi/3),'975'),rounded(62*sqrt(62*4*pi/3),'999'))
    test('3658 3660','Recompute the two page offsets from the cited pairs. These are pagination checks only.',
         239-161-78,241-161-80,250-161-89,258-161-97,324+55-379,325+55-380)
