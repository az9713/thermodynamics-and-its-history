"""Chapter 33. Cavities, moving mirrors and resonators."""
import sympy as s
from phase9_steps import R,rounded


def cavity(case,given):
    def test(refs,note,*checks):
        case(33,refs,note,*checks)
    def printed(refs,note,*checks):
        case(33,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    factor=(1-a)*(1-b)
    test('70 70.2 77 78 111 113 118 121 121.2 154 155 221 227 227.2 229 232 234 284 285 288 289 290 291 301 301.2 303 303.2 303.3 420 2021',
         'Sum the returning fraction k as a geometric series. Isolate emission after subtracting reflected background. Reciprocal reflection integrates to 1−A. Two polarizations fill the sphere, while the projected hemisphere has measure π. For zero absorption use balance without dividing by A.',
         1-factor-b*(1-a)-a,b*e/(1-factor)+b*(1-a)*(b*e/a)/(1-factor)-b*e/a,
         a*w+(1-a)*w-w,2*pi*s.integrate(s.sin(x),(x,0,pi))-4*pi,
         2*pi*s.integrate(x,(x,0,1))-pi,-(c/l).diff(l)-c/l**2)
    test('168 171 176 178 179 180 183 184 189 191 193 201 202 205 208 209 2034 2041',
         'Expand sin⁴ and substitute α=2/λ. The double-frequency cosine integral contributes h(α/2)/2 after rescaling. Uniqueness of the cosine transform for integrable densities gives the dilation law. Iteration contradicts boundedness near zero unless h vanishes. The formal 1/α exception is singular.',
         s.trigsimp(8*s.sin(x)**4-s.cos(4*x)+4*s.cos(2*x)-3,method='fu'),
         (2/l).diff(l)+2/l**2,1/(a/2)-2/a,s.limit(2**(-n),n,s.oo))
    test('244 252 253 258 262 263 270 273 273.2','Reciprocal apertures give the same projected area factor in each direction. Zero exchange for each selected ray forces equal intensities. Sum both independent polarizations.',
         s.solve((x-y)*a*b,x)[0]-y,x+x-2*x)
    Q=a+(1-a)*(b+d)
    absorb=a/Q
    test('310 312 318 319 320 321 322 323 324 328 329 1075 1076 1077 1078 1079 2480 2481 2481.2 2482 2483 2485 2564 2565 2565.2 2565.3 2568 2569 2570 2571 2572 2573 2573.2 2574 2575',
         'Substitute the chord cosine to get uniform hit density on the sphere. Sum the return series with termination probability q. Absorption and escape through either opening sum to one. The inverse gives the allowed total opening.',
         (x/2/r)**2/pi/x**2-1/(4*pi*r*r),a+(1-Q)*absorb-absorb,
         absorb+(1-a)*b/Q+(1-a)*d/Q-1,a*(1-absorb)/absorb/(1-a)-b-d,
         *[rounded(absorb.subs({a:R(A),b:R('.01'),d:0}),B) for A,B in [('.5','0.990'),('.1','0.917')]],
         Q.subs({a:R('.1'),b:R('.01'),d:R('.01')})-R('.118'),absorb.subs(a,0))
    base=R('1.0077')
    test('341 345 347 350 353.2 354 355 360 361 364 367 375 388 2058 2078 2489 2577 2579 2580 2581 2581.2',
         'Subtract equal-background cooling balances. Sphere volume over area is r/3. Compare logarithmic slopes at the same absolute temperature using the historical 273 offset. Also fit the two-temperature power exponent.',
         ln(t**4).diff(t)-4/t,ln(a**t).diff(t)-ln(a),a**(x+y)-a**x-a**x*(a**y-1),
         rounded(4/ln(base),'521'),rounded(base**100,'2.153'),rounded(ln(R('11.7'))/ln(R(1473,798)),'4.01'))
    D=373**4-273**4
    rad=8*pi**5*R('1.380649e-23')**4/15/299792458**3/R('6.62607015e-34')**3
    cal=rad*299792458/4*60/10000/R('4.184')
    test('393 398 399 402 403 405 406 408 409 410 411 414 415 416',
         'Solve the fractional background equation before rounding. The emissivity adjustment multiplies the glass result by 1.03. Normalize the historical laws to the same interval. Convert modern flux from J/m²/s to cal/cm²/min.',
         rounded((R('3.16')*R('3.1')-R('6.5'))/R('1.16'),'2.84'),
         rounded(R('135e-12')*R('.45')*273**4,'0.3374'),rounded(R('.3374')*R('1.03'),'0.3475'),
         rounded(1/R('1.146'),'0.87'),rounded(cal*D,'1.12'),rounded(cal*273**4,'0.45'))
    printed('407','The cylindrical result has two transposed digits. Apply the same three percent correction to 0.3054 to get 0.3146.',rounded(R('.3054')*R('1.03'),'0.3146'))
    test('446 452 453 454 455 2706 2707','Double the reflected energy, multiply by 428, divide by 298 million, and convert kilograms to milligrams.',
         rounded(2*R('.293833')*428*10**6/298000000,'0.84'))
    test('434 434.2 434.3 470 470.2 471 476 478 490 497 499 502 503 506 519 519.2 522 530 535 535.2 537 556 556.2 559 561 565 565.2 2115 2122',
         'The historical integrating factor solves (f/T)′=ψ/T². A quartic gives f=ψ/3. The hemispherical average of cos² contributes 1/6 per side. The outgoing flux is cu/4, explaining the normalization correction.',
         ((a*t**4/3)/t).diff(t)-a*t**2,s.integrate(x**2/2,(x,0,1))-R(1,6),
         s.integrate(x/2,(x,0,1))-R(1,4),t*(a*t**4/3).diff(t)-4*a*t**4/3)
    E=a*t**4
    P=E/3+b*t
    test('57 572 575 577 579 580 582 582.2 582.3 583 584 584.2 585 588 589 591 593 594 595 596 599 601 603 604 605 606 2129 2494 2496 2502 2505 2508 2586 2587 2587.2 2589 2591 2593 2594',
         'Exact entropy differential requires Tp′=u+p. With p=wu the nonzero-w solution is a power, exponent (1+w)/w. For w=0 the energy density vanishes. For prescribed quartic u the pressure permits a homogeneous linear term.',
         t*P.diff(t)-E-P,w*t*(t**((1+w)/w)).diff(t)-(1+w)*t**((1+w)/w),
         (4*a*t**3*v/3).diff(t)-v*E.diff(t)/t,(4*a*t**3*v/3).diff(v)-4*E/3/t)
    test('610 2495 2582 2583 2584 2585 2710','Recompute the radiation constant with SI inputs and solve aT⁴=3p for one atmosphere.',
         rounded(rad*10**16,'7.566'),rounded(rad*300**4*10**6,'6.1'),
         rounded(303975/R('7.566e-16')/10**20,'4.018'),rounded((303975/R('7.566e-16'))**R(1,4)/10**5,'1.42'))
    printed('383 384 387 2705','The printed hundred-degree factor 2.146 does not follow from the printed base. Raising 1.0077 to the hundredth power gives 2.1534057.',
            rounded(base**100,'2.1534057'))
    test('10 21 30 35 36 615 618 620 621 622 626 627 627.2 631 631.2 879 880 881 881.2 882 883 886 887 888 889 890 891 892 892.2 892.3 894 898 910 911 911.2 912 913 919 924 1109 1110 1112 1112.2 1727 2139 2235 2513 2514',
         'Integrate ν³g(ν/T) with ν=xT. The absolute Jacobian c/λ² gives T⁵ scaling. A fixed spectral coefficient of T⁴ would require k(ν) proportional to 1/ν, not integrable. For a peak at y=A, λₘT=A.',
         (x*t)**3*t-x**3*t**4,(c/l)**3*c/l**2-c**4/l**5,
         (a/x/t)*t**4-(x*t)**3*a/x**4,ln(n).diff(n)-1/n,
         (t*v**R(1,3))**4-t**4*v**R(4,3))
    mirror=(1-2*b*x+b**2)/(1-b**2)
    test('667 669 681 687 687.2 689 690 690.2 692 699 721 739 747 750 751 751.2 752 753 754 755 756 757 757.2 770 770.2 771 772 777 777.2 779 780 781 783 785 2172 2173',
         'Eliminate the reflected angle via its squared sine and cosine. The nontrivial root gives the same energy and frequency ratio. Its linear term is −2βμ. Average the collision rate times the shift, giving the factor 1/3. Integrate the logarithmic wavelength and energy changes.',
         ((1-a-b*x)**2+b*b*(1-x*x)-a*a*b*b).subs(a,mirror),
         mirror.subs(b,0)-1,mirror.diff(b).subs(b,0)+2*x,
         c*x/(2*l)*2*v*x/c-v*x*x/l,s.integrate(x*x,(x,0,1))-R(1,3),
         ln((a-x)**R(1,3)).diff(x)+1/(3*(a-x)),ln((a/(a-x))**R(4,3)).diff(x)-R(4,3)/(a-x))
    printed('674 674.2','The shift of the weighted sum is valid to first order. Testing φ(λ)=λ² gives a second-order remainder 2h²/9.',
            2*l*l/3+(l+h)**2/3-(l+h/3)**2-2*h*h/9)
    test('794 794.2 795 798 804 811 813 816 817 817.2 827 829 832 833 834 836 838 839 839.2 844 847 849 850 851 853 855 859 870 2189 2595 2595.2 2596 2596.2 2597 2598 2600 2601',
         'Angular integration yields the transport coefficient v/3. On characteristics ν scales as V^(−1/3). The bin-width Jacobian cancels the frequency ratio in the action, giving k³ scaling of spectral density. Mechanical work gives the same energy scaling and T follows for quartic density.',
         s.integrate(c*x*(2*v/c)*x/2,(x,0,1))-v/3,
         (v**(-R(1,3))).diff(v)+v**(-R(1,3))/(3*v),
         (v/k**3)*(k**3*u)*k/(k*n)-v*u/n,
         (a*(t/2)**4*8*v)-a*t**4*v/2,(8*v)**(-R(1,3))-v**(-R(1,3))/2)
    test('927 927.2 935 936 938 975 981 991 1000 1001 1006 1008 1009 1020 1020.2 1031 1034 1045 1045.2 1045.3 1045.4 1045.6 1046 1047 1048 1048.2 1048.3 1049 1067 1070 1116 1118 1123 1123.2 1124 1125 1157 1174 1177 1178 1180 1183 2236 2277 2278 2515 2516 2517 2608 2611 2611.2 2612 2614 2615 2615.2 2616',
         'Taking two values of λT separates the constant and inverse-temperature terms in ln F. Differentiate at fixed T to get the power-dependent peak. Switching densities changes power five to three. Integrate the wavelength form with x=c₂/(λT) to obtain Γ(4)=6.',
         (c/n)**(-5)*c/n**2-n**3/c**4,(-a/l+b/l**2/t).subs(l,b/a/t),
         (3/n-b/c/t).subs(n,3*c*t/b),(b/t/x)**-5*b/t/x**2-x**3*t**4/b**4,
         s.gamma(4)-6,R(14455,5)-2891,rounded(R(14455,3),'4818'),
         (x/t)**(-R(13,2))*t**(-R(3,2))-t**5*x**(-R(13,2)))
    test('944 945 946 947 948 957 958 959 960 963 964 1055 1058 1059 1132 1133 1136 1139 1140 1142 1147 1151 1152 1152.2 1164 1193 1194 1230 1233 1238 1242 1277 1278',
         'For an empirical power α, λₘT=c/α and EₘT^(−α)=C A^(−α) exp(−α). Apply these to the two tabulated means separately. Peak product measurements are inputs.',
         (a**b*exp(b))*a**(-b)*exp(-b)-1,2879*5-14395,rounded(R('5.2')*2876,'14955'),
         rounded(5345*R(1,10**9)*2879**5*exp(5)/10**11,'1569'))
    printed('1141 1141.2','In the printed order A B⁵ exp(5) is less than one. Interchanging A and B gives the quoted 1569×10¹¹ to the reported precision.',
            bool(2879*R('5345e-9')**5*exp(5)<1)-1,rounded(R('5345e-9')*2879**5*exp(5)/10**11,'1569'))
    test('1082 1085 1102 1108 1168 1168.2 1246 1252 1253 1264 1265 1270 1272 1273 2519 2520 2618 2618.2 2619',
         'Subtract the same background and divide by band width. Multiplying both readings by a fixed response adds a log intercept only. A temperature-dependent power changes the inverse-temperature slope by −mT. For the two-temperature ratio the reciprocal difference is 1/3000.',
         (a*(t**4-290**4)-a*(y**4-290**4))-a*(t**4-y**4),
         s.expand_log(ln(k*x))-ln(k)-ln(x),-t*t*ln(t**m).diff(t)+m*t,
         -t*t*ln(exp(-b/l/t)).diff(t)+b/l,R(1,1000)-R(1,1500)-R(1,3000),3000*R('4.96')-14880)
    F=s.Function('F')
    test('1282 1286 1288 1289 1292 1292.2 1292.3 1292.4 1292.5 1293 1293.2 1295 1295.2 1295.3 1296 1297 1298 1299 1309 1310 1311 1312 1313 1314 1314.2 1315 1317 1318 1321 1322 1325 1332 1334',
         'Charge continuity follows by commuting derivatives. Under reversal E, charge and displacement are even and H, current and velocity odd. In Poynting balance the boundary scalar triple product vanishes and field work cancels oscillator work. Positive quadratic energy implies uniqueness for zero data.',
         (-F(t)*F(z).diff(z)).diff(t)+(F(t).diff(t)*F(z)).diff(z),F(-t).diff(t,2)-F(t).diff(t,2).subs(t,-t),
         (-v)**2-v**2,-e*v+v*(k*x+l*(e-k*x)/l),
         s.Matrix([x,y,z]).cross(s.Matrix([a,b,c])).dot(s.Matrix([p,q,r]))-s.Matrix([p,q,r]).cross(s.Matrix([x,y,z])).dot(s.Matrix([a,b,c])))
    test('54 1340 1342 1345 1351 1359 1360 1363 1366 1367 1368 1372 1373 1378 1379 1381 1382 1389 1390 1391 1392 1399 1402 1403 1407 1416 1419 1420 1421 1422 1423 1428 1428.2 1429 1432 1442 1444 2322 2335 2523 2524 2525 2526 2527 2528 2625 2628 2629 2634 2635 2636 2727',
         'Use retarded minus advanced waves to cancel the central singularity. The first and cubic Taylor terms give −2φ′/c and −φ‴/(3c³). The wall condition separated by 2R/c gives the delay. Reverse both the incident and emitted parts. Omitting −f leaves the delayed source.',
         t+r/c-(t-r/c)-2*r/c,2*(-1/(3*c**3))+2/c**3-4/(3*c**3),
         (a-b)/2/r+(a+b)/2/r-a/r,F(-t).diff(t,3)+F(t).diff(t,3).subs(t,-t),
         ((a-b)-x+y).subs(a,b+x)-y,4/(3*c**3)-2*2/(3*c**3))
    test('1448 1449 1464 1465 1469','Unitary phases preserve square amplitudes. For the first N phases Mᴺ+1 samples occupy Mᴺ boxes so two samples share one. Subtract times for recurrence, controlling the remaining norm by its summable tail.',
         exp(s.I*w*t)*exp(-s.I*w*t)-1,m**n+1-m**n-1,y*t-x*t-(y-x)*t)
    test('1482 1485 1486 1487 1489 1490 1490.2 1490.3 1491 1492 1493 1494 1497 2352',
         'Multiply the damped equation by velocity. Reversing velocity requires subtracting twice the damping force from the drive. Hence absorption changes to minus absorption plus twice the emitted power. Cycle averaging gives L⟨v²⟩=U.',
         k*x*v+l*v*((e-g*v-k*x)/l)-e*v+g*v*v,
         -(e-2*g*v)*v+e*v-2*g*v*v,2*d*n*l*u/l-2*d*n*u)
    L=4*pi*pi*n/(3*c**3*d)
    K=4*pi*pi*n*n*L
    J=32*pi*pi/(3*c)*(n*n*u/c**2)
    test('1505 1512 1514 1514.2 1514.3 1518 1524 1525 1527 1528 1528.2 1528.3 1529 1530 1533 1539 1546 1596 1597 1598 1609 1610 1615 1617 1624 2368',
         'Divide by inertia and multiply through by velocity. Balance cycle-averaged loss and input. Summing the two transverse polarizations gives ∫sin²θ dΩ=8π/3. Isotropy assigns one third of field variance to the selected direction.',
         1/L-3*c**3*d/4/pi**2/n,K-16*pi**4*n**3/3/c**3/d,
         2*pi*s.integrate(1-x*x,(x,-1,1))-8*pi/3,
         3*c**3*d*J/16/pi**2/n-2*d*n*u,J-4*pi/3*(8*pi*n*n*u/c**3),
         s.integrate(s.cos(x)**2,(x,0,2*pi))/2/pi-R(1,2))
    width=d*n/pi
    den=(n*n-x*x)**2+width**2*x*x
    test('1549 1550 1554 1554.2 1555 1555.2 1557 1563 1564 1564.2 1569 1570 1574 1577 1579 1580 2389',
         'Insert a harmonic drive. Multiply the squared response by the sum of elastic and kinetic weights. Substitution x↦ν₀²/x interchanges the two numerator terms. With y=x−ν₀²/x the sum is a normalized Cauchy density.',
         (K+4*pi*pi*x*x*L)/2/L**2/(16*pi**4*den)-3*c**3/32/pi**2/n**2*width/pi*(n*n+x*x)/den,
         (1+n*n/x**2)/((x-n*n/x)**2+width**2)-(n*n+x*x)/den,
         (x*x/den).subs(x,n*n/x)*n*n/x**2-n*n/den,
         s.integrate(b/pi/(y*y+b*b),(y,0,s.oo))-R(1,2))
    S=-u/(a*n)*ln(u/(s.E*b*n))
    test('60 1633 1637 1638 1647 1649 1654 1655 1656 1663 1663.2 1663.3 1665 1667 1668 1669 1670 1673 1674 1674.2 1675 1678 1679 1682 1685 1686 1691 1692',
         'Differentiate the logarithmic entropy. Invert its derivative and multiply by the mode density. The production has the sign of (V−U) log(V/U). The frequency integral contributes Γ(4)=6. Multiplying the wavelength density by c/(4π) yields radiance.',
         S.diff(u)+ln(u/b/n)/a/n,S.diff(u).subs(u,b*n*exp(-a*n/t))-1/t,
         2*d*n*(v-u)*(S.diff(u)-S.diff(u).subs(u,v))-2*d/a*(v-u)*ln(v/u),
         (8*pi*n**2/c**3*b*n*exp(-a*n/t)).subs(n,c/l)*c/l**2*c/4/pi-2*c*c*b/l**5*exp(-a*c/l/t),
         s.gamma(4)-6,(64*t**3).diff(t)-(48*t**4).diff(t)/t)
    C=3*10**10
    ratio=R('.01763')*419*10**5*C**2/12/pi/D
    B=R('6.885e-27')
    grav=R('6.685e-8')
    test('1700 1702 1703 1704 1705 1707 2530 2532 2533 2537 2645 2646 2646.2 2647 2647.2 2648 2649 2650 2651',
         'Convert emission difference to erg and wavelength to cm. Compute b/a⁴ before multiplying by the full fourth power of c₂/c. The two wavelength choices produce distinct b values.',
         rounded(ratio/10**15,'1.278'),*[rounded(ratio*(R(I,10000*C))**4*10**27,T) for I,T in [(14395,'6.773'),(14455,'6.8867')]],
         rounded(R(14395,3000),'4.798'),rounded(R(14455,3000),'4.818'))
    printed('1706','The 1899 printed b lies 2.5 parts in ten thousand below the reconstruction from inputs.',
            rounded((ratio*R(14455,10000*C)**4/B-1)*10000,'2.5'))
    length=sqrt(B*grav/C**3)
    test('1723 1724 1724.2 1724.3 1724.4','Build length from bg/c³, mass from bc/g and time from length divided by c. Divide the printed a by that time to get temperature.',
         rounded(length*10**33,'4.13'),rounded(sqrt(B*C/grav)*10**5,'5.56'),rounded(length/C*10**43,'1.38'),
         rounded(R('4.818e-11')*C/length/10**32,'3.50'))
    I2=2*pi*s.integrate(1-x*x,(x,-1,1))
    I4=2*pi*s.integrate((1-x*x)**2,(x,-1,1))
    test('1742 1743 1743.2 1755 1759 1759.2 1760 1761 1762 1763 1763.2 1766 1767 1768 1770 1777 1781 1781.2 1782 1783 1783.2 1798 1802 1803 1804 1805 1806 2441',
         'Rotating polarization preserves summed intensity. The second mixing conserves the combined energy when oscillator exchange is included. Angular averages give 1−I₄/(2I₂)=3/5 in the quadratic entropy production. The linear term cancels by the chain rule.',
         x*s.cos(w)**2+y*s.sin(w)**2+x*s.sin(w)**2+y*s.cos(w)**2-x-y,
         z*s.cos(t)**2+u*s.sin(t)**2-z-(u-z)*s.sin(t)**2,
         I4-32*pi/15,1-I4/2/I2-R(3,5),3*d*n/4/pi*I2-2*d*n,
         (n*n/c**2*F(c*c*x/n**2)).diff(x,2).subs(x,n*n*u/c**2)-c*c/n**2*F(u).diff(u,2))
    test('1826 1846 1849 1854 1856 1859 1862 1881 1883 1884 1885 1893 1899 1902 1903 1905 1909 1913 2539 2542 2555 2556 2557 2558 2559 2560 2654 2655 2656 2659 2660 2661 2662 2665 2669 2672 2673 2674 2676',
         'Differentiate nS(x/n) twice. Extensivity requires Φₙ(x)=Φ(x/n)/n. Only the extra identification Φₙ=Φ enforces inverse-energy scaling for positive rationals and by continuity all positive reals. For inverse square the coefficient grows by n.',
         (n*F(x/n)).diff(x,2).subs(x,n*u)-F(u).diff(u,2)/n,
         g/(x/n)**2/n-n*g/x**2,g/(x/n)/n-g/x,1/(m*u/n)-n/m/u,
         10*R('.01')-R('.1'),10*R('-.001')+R('.01'))
    test('1866 1867 1867.2 1868 1872 1873 1918 1924 1928 1929 1933 1937 1938 1939 1944 1947 1951 1954 1955 1959 1959.2 1960 1961 1963 1964 1965 1967 1968 1985 2467',
         'Write y=ν/T and U=νG(y). Differentiate inverse temperature with respect to U to find 1/(ν²G′). For the counterexample use its log slope. Integrating a universal inverse function leaves a frequency-dependent constant. Inverting the logarithmic entropy gives Wien’s exponential.',
         (-a*u*ln(b*u)).diff(u)+a*ln(s.E*b*u),
         ln(y**(-R(1,2))*exp(-a*y)).diff(y)+a+1/(2*y),
         (y/n).diff(y)/(n*F(y)).diff(y)-1/n**2/F(y).diff(y),
         (F(u/n)).diff(u).subs(u,n*y)-F(y).diff(y)/n,
         8*pi*n**2*(n*g)/c**3-8*pi*n**3*g/c**3,
         s.limit(y**3/(y-k)/y**2,y,s.oo)-1)
    test('2722','Convert hc/k from metre kelvin to micron kelvin using the SI defining values.',rounded(299792458*R('6.62607015e-34')/R('1.380649e-23')*10**6,'14388'))
