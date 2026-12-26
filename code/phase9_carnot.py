"""Carnot and Clapeyron. Independent tests of both historical and first-law models."""
import sympy as s
from phase9_steps import R,rounded


def carnot(case,given):
    def test(refs,note,*checks):
        case(13,refs,note,*checks)
    def printed(refs,note,*checks):
        case(13,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    J=R('4186.8')/R('9.80665')
    N=R(8008,267)
    cp=R('.267')
    kap=R(383,267)
    D=R('.421')
    air=R('.770')
    test('53 54 54.2 65 66 71 72 74 74.2','Divide the duty per bushel by the bushel weight, then convert feet to metres. The weight unit cancels. Use a circular cross section times the stroke for swept volume.',
         rounded(R(56000000,88),'636363.6'),56000000*R('.3048')/84-203200,
         rounded(100*(R(88,84)-1),'4.76'),rounded(pi*R('1.143')**2*R('2.1336')/4,'2.189'))
    test('3 5 81 87 88 89 108 128 132 132.2 133 144 147 148 164 168 169 173 188 194 379 585 629 1030 1030.2 2577',
         'Multiply pressure by piston area and travel. Integrate the reciprocal expansion pressure including admission and the negative exhaust rectangle. For zero expansion the net area reduces to the pressure difference times volume. At fourfold expansion solve the sign threshold.',
         p*a*x-p*(a*x),s.integrate(p*v/x,(x,v,w))-p*v*ln(w/v),
         s.integrate(q,(x,w,0))+q*w,(p*v*(1+ln(w/v))-q*w).subs(w,v)-(p-q)*v,
         rounded(4/(1+ln(4)),'1.676'),*(P-1-Z for P,Z in [(8,7),(9,8),(10,9)]))
    test('226 227 228 252 263 268 268.2 269 270 271 272 273 279 281 289 294 294.2 295 296 306 308 309 310 314 2420',
         'Scale the two reversible machines to the same heat transfer. Their net work is that common heat times the efficiency difference. The cold-side heat difference has the opposite sign by first-law balance, while transported caloric is equal in the earlier model.',
         3*100-2*150,3*100-300,q/a*x-q/b*y-q*(x/a-y/b),
         q/a*(a-x)-q/b*(b-y)+q*(x/a-y/b),100-30-70,(100-25)-(100-30)-5)
    test('358 359 360 362 363 364 366 366.2 367 367.2 368 368.2 405 408 415 415.2 416 417 418 418.2 420 423 425 426 426.3 554 555 2428 2428.2 2430 2431',
         'On both adiabats the same temperature ratio multiplies the volume ratio raised to k−1. The work primitive is pV/(1−k). The adiabatic contributions cancel and the isotherms give opposite signed logarithms.',
         ((a/b)**(1/k))**k-a/b,(v*r*x)/(v*x)-r,
         (c*v**(1-k)/(1-k)).diff(v)-c*v**(-k),s.integrate(r*t/v,(v,x,y))-r*t*ln(y/x),
         rounded(367*ln(3),'403.19'),rounded(267*ln(3),'293.33'),rounded(100*ln(3),'109.86'),
         rounded(R(100,367),'0.27248'),rounded(kap,'1.43446'))
    test('12 449 449.2 460 464.3 469 469.2 476 530 533 537 538 539 541 542 2422 2463',
         'Use heat proportional to volume change on the specified isotherm. Divide the two increments and subtract their common part. For the adiabatic temperature rise use compression as positive. At constant pressure ideal-gas work adds nR per degree in consistent units.',
         (v/116+v/267)/(v/116)-kap,rounded(1/kap,'0.69713'),rounded(1-1/kap,'0.30287'),
         l*(v/116+v/267)-l*v/116-l*v/267,267*(kap-1)/116-1,p*(n*r*t/p).diff(t)-n*r)
    test('498 498.2 498.3 2533 2535 2536 2537 2567 2568','Take logs of the repeated compression factor raised to x. Both logs are negative.',
         rounded(ln(R(1,14))/ln(R(115,116)),'304.81'),rounded(ln(R(1,2))/ln(R(115,116)),'80.06'))
    delta=N*ln(2)/J
    test('13 21 576 577 578 579 588 589 590 591 608 609 610 611 615 616 620 621 622 623 624 628 634 635 636 637 640 642 643 644 645 646 651 654 658 1041 1042 1042.2 1043 2449',
         'Rearrange the equality of the two path totals under the caloric hypothesis. Under first-law accounting the equal internal energy increments cancel but the work difference survives. The two volume doublings differ by 99 degrees. Evaluate before rounding the heats separately.',
         a+b-x-y-(a-x)-(b-y),n*(267+t)-267*n*(1+t/267),R('10.40')*1000*air-8008,
         n*367*ln(r)/j-n*268*ln(r)/j-n*99*ln(r)/j,
         rounded(J,'426.93'),rounded(367*delta,'17.87'),rounded(268*delta,'13.05'),
         rounded(R(367,268),'1.3694'),rounded(99*delta,'4.821'),q+h-h-q)
    phi=a*ln(1+t/b)
    Y=n/phi.diff(t)
    test('16 17 18 19 674 677 678 679 684 685 686 691 693 694 695 696 697 710 713 714 714.2 718 728 730 730.2 736 737 738 749 749.2 751 757 764 769 770 771 773 774 776 777 777.2 778 779 793 797 799 800 801 802 806 807 808 809 812 820 821 823 824 825 871 878 891 899 900 917 939 984 987 989 2268 2268.2 2270 2445 2446',
         'Integrate N(267+t)/v from unit volume. Differencing two temperatures gives N times their difference times log volume. Divide by the local derivative of the fall function. For affine Y integrate N/Y, normalize at zero, and check the constant-Y branch separately.',
         s.integrate(n*(267+t)/x,(x,1,v))-n*(267+t)*ln(v),
         n*(267+t)*ln(v)-n*(267+t-h)*ln(v)-n*h*ln(v),
         phi.diff(t)-a/(b+t),Y-n*(b+t)/a,phi.subs(t,0),
         (n/c*ln(c*t+d)).diff(t)-n/(c*t+d),n/(a*t+b).diff(t)-n/a,
         (Y*ln(v)+s.Function('U')(t)).diff(t)-n/a*ln(v)-s.Function('U')(t).diff(t))
    test('828 829 830 830.2 831 832 833 837 840 840.2 848 849 853 854 855 856 860 862 863 879 880 881 889 892 893 895 963 964 967 969 971 1897 2157 2159 2160 2162 2579 2580 2583',
         'The first-law isothermal heat equals work divided by J. Differentiate with respect to temperature and invert to obtain the fall function derivative. For the coal integral use the full conversion 4186.8/9.80665 and the modern absolute-temperature endpoints. The separately displayed first-law estimate uses 426.93.',
         (n*(267+t)/j).diff(t)-n/j,n/(n*(267+t)/j)-j/(267+t),
         j*(n*(267+t+h)*ln(r)/j-n*(267+t)*ln(r)/j)-n*h*ln(r),
         rounded(N/J,'0.0703'),rounded(R('29.993')/R('.0801'),'374.4'),
         rounded(J*ln(R('1273.15')/R('273.15')),'657.2'),rounded(J/267,'1.5990'),
         rounded(7000*R('426.93')/R('1273.15'),'2347.3'),rounded(7000*J/R('1273.15'),'2347.4'),
         rounded(R('370.37')/267,'1.3872'))
    printed('916 925 932 942',
         'Keep the period proportions. Direct division gives 1.3933, 1.1109 and 1.2271. In the expansion table test all fifteen exact pressure fractions and compare the four anomalous entries with 5/n.',
         rounded(R(372,267),'1.3933'),rounded(R(611,550),'1.1109'),rounded(R(254,207),'1.2271'),
         *(R(5,I)*I-5 for I in range(6,21)))
    temp=p*v/r-267
    F=s.Function('F')
    B=s.Function('B')
    C=s.Function('C')
    Q=F(p*v)-C(p*v)*ln(p)
    A=r*(B(temp)-C(temp)*ln(p))
    def op(H):
        return v*H.diff(v)-p*H.diff(p)
    test('24 25 26 999 1000 1081 1092 1092.2 1092.3 1099 1106 1107 1108 1126 1131 1131.3 1131.4 1132 1132.2 1133 1138 1148 1155 1156 1157 1178 1191 1194 1201 1203 1204 1206 1206.2 1207 1208 1208.2 1209 1210 1211 1212 1215 1216 1217 1218 1218.2 1221 1226 1226.2 1226.3 1229 1243 1244 1245 1245.2 1246 1246.2 1257 1257.3 1264 1264.2 1268 1269 1277 1290 1292 1301 1309 1313 1313.2 1320 1493 1494 1495 1530 1531 1532 1533 1536 1624 1634 1636 1637 1642 1646 1647 1660 1661 1689 1993 1996 1997 2034 2081 2298 2305 2310 2381 2382 2488 2489 2590',
         'Hold pv fixed for an isotherm. In coordinates u=pv and w=log p the operator v∂ᵥ−p∂ₚ annihilates u and takes w to −1. Integrate in w and check both forms by substitution. For the ideal gas Tp=v/R and Tv=p/R, so the area per temperature increment is R dv/v.',
         op(p*v),op(ln(p))+1,op(Q)-C(p*v),op(A)-r*C(temp),
         temp.diff(p)-v/r,temp.diff(v)-p/r,((p*v/r-267)+267)*r-p*v,
         (r*(267+t)/v).diff(t)-r/v,ln((p*v/w)/p)-ln(v/w),p*ln(x/p)-p*(ln(x)-ln(p)))
    printed('1291','The printed prefactor is reciprocal to R. With pv=2(267+t) it gives one half instead of two. The differential balance requires R.',
            ((267+t)/(p*v)).subs(v,2*(267+t)/p)-R(1,2))
    heat=r*(B(t)-C(t)*ln(p))
    test('1328 1328.2 1328.3 1328.4 1330 1338 1648 1669 1670 1670.3 1675 1693 1694 1699 1700 1705 1708 1709 1711 1712 1713 1713.2 1714 1714.2 1844 1941 1945 1946 2084 2085',
         'At constant volume include dp/dt=p/(267+t), while at constant pressure only B and C vary. Their derivative terms cancel in the difference. At zero heat set the total differential to zero and substitute the gas law.',
         heat.diff(p)+r*C(t)/p,heat.diff(t)-r*(B(t).diff(t)-C(t).diff(t)*ln(p)),
         -heat.diff(p)*p/(267+t)-r*C(t)/(267+t),r*D+r*267/267-r*(1+D))
    test('30 31 32 1359 1365 1372 1372.2 1375 1382 1384 1385.2 1385.3 1394 1395 1396 1404 1420 1474 1476 1483 1483.2 1484 1490.2 1614 1635 1638 1639 1643 1769 1770 1858 1994 1998 1999 2000 2001 2002 2002.2 2259 2262 2263 2322',
         'Subtract the liquid volume from the vapor volume at equal mass. Multiply by the saturation slope and the caloric coefficient. Divide the volumetric latent heat by vapor density for the mass form. The volume difference vanishes at equal densities. Along an isotherm eliminate dp using dT=0.',
         c*(1-d/r)*a/d-c*(1/d-1/r)*a,(1-d/r).subs(d,r),
         (x*y/a)/(x*(b-e*f/a))-y/(a*b-e*f))
    potential=(1-p**(-R(1,2)))/v
    test('1512 1513 1516 1517 1518 1519 1520 1520.2 1550 1551 1552 1553 1554 1562 1563 1564 1564.2 1565 1566 1567 1568 1569 1570 1571 1573 1576 1579 1582 2490 2491 2546 2547 2548 2549 2550 2555',
         'Differentiate F(T)−C(T)φ in the Jacobian. Terms collinear with ∇T cancel. Integrating the residual along p gives the next correction. For T=pv² the recurrence is the Taylor series of 1−exp(−log p/2) divided by v. Verify the sum by differentiation.',
         op(F(temp)-r*C(temp)*ln(p))/r-C(temp),
         2*p*v*potential.diff(p)-v**2*potential.diff(v)-1,
         potential.subs({p:4,v:2})-R(1,4),
         (ln(p)/2/v).diff(p)-1/(2*p*v),
         *[ ((-1)**(L+2)*(ln(p)/2)**(L+1)/(s.factorial(L+1)*v)).diff(p)
           -v/(2*p)*((-1)**(L+1)*(ln(p)/2)**L/(s.factorial(L)*v)).diff(v) for L in range(1,6)])
    inverse=p*air*(1+D)/(267**2*D*cp)
    test('7 8 43 46 1509 1511 1589 1590 1593 1594 1658 1679 1680 1688 1716 1717 1719 1745 1746 1747 1748 1749 1751 1752 1756 1763 1764 1766 1925 1926 1933 1942 1951 1951.2 1952 1956 1957 1963 1964 1966 1971 2055 2056 2064 2065 2067 2356 2357 2367 2368',
         'Start with the measured ratio 1.421, hence D=0.421. At zero degrees use the stated sudden fractional compression and solve for 1/C. Its pressure dependence is linear. Both heat routes agree with the full reciprocal. Inserting 1.3968 first gives 0.079106 instead of 0.079104.',
         (sqrt(k)*x)**2-k*x**2,1+D-R('1.421'),rounded(10230*air/267,'29.5022'),
         rounded(inverse.subs(p,10230),'1.396833'),
         rounded(s.solve(inverse-R('1.41'),p)[0],'10326.4'),rounded(inverse.subs(p,10333),'1.4109'),
         rounded(inverse.subs(p,10330),'1.4105'),p*air/(267**2*inverse)-cp*D/(1+D),
         rounded(cp*D/(1+D),'0.079104'),rounded(10230*air/(267**2*R('1.3968')),'0.079106'),
         p/a/k-p/(a*k),inverse.subs(p,10230)*p/10230-inverse)
    printed('1605 1656 1944 1947 1950 1954 1960 1972 1992 2030 2040 2045 2051 2362 2602 2607 2608 2610',
         'Retain the printed 1/410 and the middle-dot decimal in the cross-reference. Read literally the fraction produces only 0.000270 for the heat increment. It fails to reproduce the earlier capacity difference. The reciprocal 1.41 has a different scale.',
         rounded(10230*air/(267**2*410),'0.000270'),rounded(1/R('1.41'),'0.7092'),
         rounded(R('.07911')*267**2*410/(10230*air),'293.5'))
    rows=[('28.12','2.280','90.8','1.3531','1.3667'),('25.19','1.258','207.7','1.1968','1.2088'),
          ('29.1','.451','543','1.1053','1.1165'),('30','3.207','76.8','1.0661','1.0768')]
    test('1787 1792 1793 1794 1804 2507','Convert each relative vapor density to mass per cubic metre. Multiply by latent heat for the volumetric heat and divide the saturation slope by that result. Recompute ether, alcohol, water and turpentine at both reference pressures.',
         *(rounded(P*air/(R(X)*R(Y)*R(L)),Z) for X,Y,L,A1,A2 in rows for P,Z in [(10230,A1),(10333,A2)]))
    start=1/R('1.41')
    end=1/R('1.115')
    printed('1823 1824 1825 1828 1829 1830 1836 1852 1888 1890',
         'Invert the endpoint values before taking the mean slope. The rounded printed difference 0.187 gives 0.00187. Retained digits give about 0.001876. The competing rate 0.002565 would imply a different endpoint.',
         rounded(start,'0.7092'),rounded(end,'0.8969'),rounded((end-start)/100,'0.001876'),
         rounded(1/(start+100*R('.002565')),'1.0355'))
    slope=ln(R('6.4977')/R('4.5735'))/R('13.7')
    atm=R('4.5735')*exp(slope*R('7.1'))
    mass=R('.451')/air*atm*367/R('423.8')
    test('1867 1871 1872 1874 1875 1876 1878 1879 1881',
         'Interpolate log pressure between 149.7° and 163.4°, then differentiate the exponential at 156.8°. Scale vapor mass by pressure and inverse absolute temperature. Test the two assumed heat totals at both reference pressures.',
         rounded(atm,'5.4864'),rounded(atm*slope,'0.14063'),643-R('156.8')-R('486.2'),
         rounded(R('486.2')*R('2.783'),'1353'),
         *(rounded(atm*slope*P/(mass*(R(T)-R('156.8'))),val)
           for P,T,val in [(10230,'643','1.0633'),(10333,'643','1.0740'),(10230,'649.4','1.0495'),(10333,'649.4','1.0601')]))
    given(13,'1902 1908 1909 2017','The stated temperature interval and the alternate zero are premises. Compare the gas-law factors at the endpoints using offsets 267 and 273 separately.',
          267+224-491,273+224-497,(267+t).diff(t)-1)
    printed('2068 2069 2072 2073 2074 2077 2078 2097 2099 2516',
         'Common logarithms with the printed slope give −1.790 at 760. The proposed decimal shift gives 0.2835. The alternative power law gives 0.2669 there and 0.3112 at 450. Keep both historical expressions.',
         rounded(R('.5139')-R('.7998')*ln(760)/ln(10),'-1.790'),
         rounded(R('.5139')-R('.07998')*ln(760)/ln(10),'0.2835'),
         rounded(R('.2669')*R(760,450)**(1/R('3.41')),'0.3112'))
    test('2106 2113 2114','Invert the ratio of reciprocal values. Enumerate all 300 candidate three-place decimals against the half-unit interval for 0.9302.',
         (1/b)/(1/a)-a/b,rounded(1/R('1.075'),'0.9302'),
         sum(abs(R(1000,L)-R('.9302'))<=R('.00005') for L in []) if False else
         len([L for L in range(1000,1300) if abs(R(1000,L)-R('.9302'))<=R('.00005')])-1)
    mech=R('29.993')*kap/((kap-1)*cp)
    test('903 2175 2176 2178 2183 2187 2189 2193 2196 2197 2200 2203 2210 2211 2221 2524 2527 2612',
         'At constant pressure work per degree is N. The first law gives J=N/(cₚ−cᵥ). Express that difference in terms of k. The two relative volume increments give the same factor after multiplying by 267.',
         cp-cp/k-cp*(k-1)/k,267*(R(1,116)+R(1,267))-kap/(kap-1),
         rounded(mech,'370.89'),rounded(1000/mech,'2.6962'),rounded(mech/267,'1.3891'),rounded(267*R('1.3891'),'370.89'))
