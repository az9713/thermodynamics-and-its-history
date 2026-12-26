"""Chapter 14. Regnault thermometry, steam and calorimetry."""
import sympy as s
from phase9_steps import R,rounded


def regnault(case,given):
    def test(refs,note,*checks):
        case(14,refs,note,*checks)
    def printed(refs,note,*checks):
        case(14,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    av,ap=R('.003665'),R('.003670')
    test('12 37 38 38.2 44 55 59 64 72 79 88 94 95 104 109 113 115 116 118 124 125 127 129 137 138 139 139.2 141 159 160 166 166.2 168 444 445 467 468 469 477 481 485 488 491 494 1449 2300 2301 2306 2410 2411 2452 2460 2702 2719 2738',
         'At fixed pressure or fixed volume invert R=1+αt. A fractional coefficient change divides the inferred temperature by 1+e. The extrapolated zero is −1/α. Include the bulb factor 1+kt before inversion.',
         ((r-1)/a).diff(a)+(r-1)/a**2,((1+a*t)/(1+k*t))*(1+k*t)-1-a*t,
         rounded(R('.3665')/R('.00375'),'97.73'),rounded(1/av,'272.851'),rounded(1/ap,'272.480'),
         rounded(1/R('.00375'),'266.67'),rounded(100*(1/av/R('273.15')-1),'-0.109'),
         rounded(100*(1/ap/R('273.15')-1),'-0.245'))
    series=[36623,36633,36679,36650,36706]
    one=[36556,36626,36659,36579,36625,36549,36673,36634,36689,36610,36671,36591,36641,36673]
    two=[36629,36645,36593,36610,36585,36590,36615,36591,36708,36695,36633,36708,36650,36615,36594,36660,36666,36614]
    printed('134 134.2 134.3 134.4 134.5','Regnault’s summary series. The first fourteen observations give 1.366269 versus printed 1.36623. The third mean is truncated. Check the other three directly.',
            rounded(1+R(sum(one),1400000),'1.366269'),rounded(1+R(sum(two),1800000),'1.36633'),
            rounded(R(410039,300000),'1.366797'),sum([36592,36710,36662,36682,36674,36580])-36650*6,
            rounded(1+R(36693+36698+36714+36718,400000),'1.36706'))
    test('136 136.3 148.2 150 156 157 175 175.2','Compute spreads, offsets and means in integer last-place units. Dalton’s coefficient comes from the quoted volume ratio.',
         max(series)-min(series)-83,R(4*series[-1]-sum(series[:4]),400000)-R('.0005975'),
         rounded(R(sum([3640,3643,3648,3648,3641,3653,3648,3640,3640,3664,3656,3645]),120000),'0.364717'),
         rounded(32500/R('83066.5'),'0.39125'),
         *[A-B-C for A,B,C in zip([36629,36627,36678,36650],series,[6,-6,-1,0])],
         R(36629+36627+36678+36650,400000)-R('.36646'))
    test('180 180.2 181 186 186.3 186.4 190 213 216 219 250 254 255 255.2 259 261 261.2 262 263 264 274',
         'Cancel bulb volume and solve the gas balance. Taking opposite reading errors changes the denominator by twice ε. Subtract the original ratio before linearizing. Here H′−h=570 and 2H+H′−h=2090.',
         h*(1+k*t)/(p*(1+k*t)*h/((p-q)*(r-x)))-(r-x)*(p-q)/p,
         (h+e)/(r-x-2*e)-h/(r-x)-e*(2*h+r-x)/((r-x)*(r-x-2*e)),
         rounded(R(2090,570),'3.667'),rounded(R(209,570),'0.367'),rounded(R(36700,760),'48'))
    test('281 284 286 287 289.2 290 291 291.2 296.2 298 298.2 300 301 303 304 304.2 315','Factor RT/p from the virial volume. At fixed volume subtract B₁ instead. Differentiate both ratios in a common scale for b₀ and b₁ to extract the first-order difference.',
         rounded(R(37315,27315),'1.366099'),(r*(1+x*b)/(1+x*a)-r/(1+x*a-x*b*r)).diff(x).subs(x,0)-r*b*(1-r))
    test('348 350 351 354 359 369 370 380 387 387.2 390',
         'Subtract apparent weighings, add air displaced by the water and separate dry and wet partial pressures. Check both density divisors across all three weighings and expand the control bulb over four degrees.',
         (m+w-r*(g+v))-(m-r*g)-w+r*v,(h-f)+10*f/16-(h-6*f/16),
         R('761.77')-R('4.90')-R('756.87'),
         *[rounded(R(A)/R('.99989'),D) for A,D in zip(['9879.973','9880.026','9880.212'],['9881.060','9881.113','9881.299'])],
         rounded(R('9879.973')/R('.999881')-R('9881.060'),'0.089'),
         rounded(R('9881.086')*(1+4*R('.0000235')),'9882.0148'))
    earth=6366198
    test('399.3 399.4 401 405 409 411 412 414 419 433 433.2 441','Sum the nine air masses, compute the relative range and convert latitude to radians before applying inverse-square height correction. The pressure height is 0.760 m.',
         rounded(R(sum([127744,127800,127809,127764,127795,127775,127808,127759,127790]),90000),'12.778267'),
         rounded(R(127781,65),'1966'),rounded((1-R('.002837')*s.cos(2*pi*(48+R(50,60)+R(14,3600))/180))*R(earth,earth+60)**2,'1.000360'),
         rounded(R(1359599+1359578+1359602,300000),'13.59593'))
    test('506 507 510 511 515 515.2 515.3','Use both the raw expansion and its rounded display. The glass spreads are maximum minus minimum for each temperature.',
         rounded(R('1.097625')/av,'299.488'),rounded(R('1.0976')/av,'299.482'),
         rounded(R('292.70')*R('1.02319'),'299.488'),20125-19970-155,25300-25005-295)
    B=10**R('-3.7471310')
    C=10**R('-7.5980559')
    test('531 535 536 537 538 539 555 556 557 558 559 566 568 570 571 582 595 603 604 605 616 617.3 632 641','Equal column pressures imply h′/h=1+δ. Eliminate the linear term by subtracting twice the 150-degree expansion. Reconstruct the other fit from barred characteristic logs. Normalize the scale by δ₁₀₀ and take differences at successive hundreds.',
         300*b+90000*c-2*(150*b+22500*c)-45000*c,rounded(B*10000,'1.790066'),rounded(C*10**8,'2.523156'),
         *[rounded(100*B+C*10000*i,D) for i,D in zip([1,3,5],['0.018153','0.018658','0.019162'])],
         rounded(R('1557.26')/R('1.25'),'1246'),rounded(R('.018153')/1246*100000,'1.46'))
    test('668 670 673 674 681 692 693 694 701 702 703',
         'Use circular cross section. Balance pressure on the projected diameter against two walls, and on the end plate against the circumference. Evaluate the end load at 27 atmospheres.',
         pi*(d/2)**2*h-pi*d*d*h/4,2*t*l*(p*r/t)-2*p*r*l,2*pi*r*t*(p*r/2/t)-p*pi*r**2,
         rounded(27*10333*pi*R('.17')**2/10,'2533'))
    Q=t+R('.00002')*t**2+R('.0000003')*t**3
    steam=R('606.5')+R('.305')*t
    test('15 16 17 29 706 710 711 712 717 732 735 738 739 740 741 760 764 765 769 777 796 798 799 801 806 812 818 820 822 825 826 828 829 831 832 833 834 837 838 840 841 842 844 849 850 851 852 854 865.2 872 873 874 875 876 971 972 973 975 977 987 1002 1015 1016 1017 1018 1019 1038 1039 1041 1042 1043 1044 1045 1046 1047 1048 1049 1060 1062 1063 1065 1066 1067 1071 2320 2323 2325 2369 2379 2415 2416 2420 2546 2723 2724 2725 2726 2727 2728',
         'Balance heat with condensate cooling included. Subtract the water polynomial to get latent heat, differentiate to separate c(t) from the steam slope. The two-point slope is 29/95. Use the printed rounded steam line for the five predictions.',
         p*(w*r/p+f-f)-w*r,p*((w*d/p+Q)-Q)-w*d,rounded(637-100*R(29,95),'606.474'),
         Q.diff(t)-1-R('.00004')*t-R('.0000009')*t**2,Q.subs(t,200)-R('203.2'),
         *[rounded(steam.subs(t,A),D) for A,D in zip([100,195,10,63,230],['637.000','665.975','609.550','625.715','676.650'])],
         *[rounded(Q.subs(t,A),D) for A,D in zip([10,60,70,80,100,195,230],['10.002','60.137','70.201','80.282','100.5','197.985','234.708'])],
         (steam-Q).subs(t,100)-R('536.5'),rounded((steam-Q).subs(t,195),'467.99'))
    printed('856 857 858 859 860 861 881','At 63 degrees the 606.5 intercept gives 625.715 rather than the reported 625.2. Changing the intercept to 606 gives 625.215 but changes the ten-degree result too.',
            steam.subs(t,63)-R('625.715'),steam.subs(t,10)-R('.5')-R('609.05'))
    import ast
    from pathlib import Path
    rows={}
    for node in ast.parse(Path(__file__).with_name('ch14').joinpath('ep145_numbers.py').read_text()).body:
        if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
            key=node.targets[0].id
            if key.startswith(('TABLE_','M10_')):
                rows[key]=ast.literal_eval(node.value)
    pairs=[(R(T),R(Y)) for key,I in [('I',5),('II',2),('III',2),('IV',2)]
           for row in rows['TABLE_'+key] if I==2 or row[0]>=7 for T,Y in [row[I:I+2]]]
    X,Y=map(lambda col:sum(col)/len(col),zip(*pairs))
    slope=sum((A-X)*(B-Y) for A,B in pairs)/sum((A-X)**2 for A,B in pairs)
    test('884','Read only the raw table literals. Center all 156 observations and divide cross deviations by squared temperature deviations, then restore the intercept.',
         len(pairs)-156,rounded(slope,'0.2921'),rounded(Y-slope*X,'607.251'))
    cp=[R(row.split()[-1]) for row in rows['M10_RIGHT'].strip().splitlines()]
    test('895 936 946 947 956','Equate hot water mass times mean specific heat and cooling to cold water mass times corrected rise. Compare printed endpoints and spread for runs 30–33.',
         ((p-q)*(y-x)/((b-p+q)*(t-y)))*(b-p+q)*(t-y)-(p-q)*(y-x),
         cp[-1]-cp[0]-R('.01344'),max(cp[29:33])-min(cp[29:33])-R('.00305'))
    D=[b*u**i*(u-1)+c*v**i*(v-1) for i in range(4)]
    den=D[1]**2-D[0]*D[2]
    test('1081 1082 1083 1085 1090 1091 1092 1093 1094 1096 1099 1100 1102 1103 1105 1106 1107 1108 1112 1113 1114 1116 1117 1118 1119 1122 1123 1128 1129 1130 1131 1132 1133 1134 1141 1142 2570 2571 2572 2573 2574 2576',
         'Sample the logarithmic model at spacing h. Each exponential gives a geometric first difference. Apply the quadratic to each base, then eliminate one term at a time for distinct nonunit bases.',
         *(D[j+2]-(u+v)*D[j+1]+u*v*D[j] for j in range(2)),
         D[1]-u*D[0]-c*(v-1)*(v-u),D[1]-v*D[0]-b*(u-1)*(u-v),
         (a+b+c)-b-c-a,(u**h)**k-u**(h*k),s.expand_log(ln(u**h))-h*ln(u))
    printed('1086 1086.2 1086.3 1086.4 1089 1097 1143','Cross multiplication gives M equal to the negative of the sum, as the chapter explains. N remains the product.',
            s.expand(D[0]*D[3]-D[1]*D[2]+(u+v)*den),s.expand(D[1]*D[3]-D[2]**2+u*v*den))
    import mpmath as mp
    with mp.workdps(42):
        lg=mp.log10
        def fit(step,data):
            Y=[lg(mp.mpf(w)) for w in data.split()]
            d0,d1,d2,d3=[j-i for i,j in zip(Y,Y[1:])]
            S,P=mp.lu_solve([[d1,-d0],[d2,-d1]],[d2,d3])
            U,V=sorted(mp.polyroots([1,-S,P]),reverse=step==25)
            A,B,C=mp.lu_solve([[1,U**i,V**i] for i in range(3)],Y[:3])
            assert max(abs(A+B*U**i+C*V**i-y) for i,y in enumerate(Y))<mp.mpf('1e-34')
            return [R(str(w)) for w in (-S,P,lg(U)/step,lg(V)/step,B,C,A,lg(abs(B)),lg(abs(C)))]
        mid=fit(25,'4.60 23.55 91.98 288.50 760')
        high=fit(30,'760 2030 4651.6 9426 17390')
        wide=fit(60,'.91 54.91 760 4651.6 17390')
        def compare(values,targets):
            return [rounded(val,target) for val,target in zip(values,targets.split(),strict=True)]
        test('1144 1145 1146 1147 1201 1202 1203 1206 1207 1208 1209 1210 1211 1246 1247 1248 1249 1250','Solve the recurrence from four log differences at 42 digits. Recover weights from three rows and predict the remaining two before rounding.',
             *compare(mid[:7],'-2.312831 1.229576 .006864678 -.0032745 .013553039 -4.0901579 4.7393627'),
             *compare(high[2:4]+high[7:]+high[6:7],'-.002588937 .007642490 .4119788 -2.2582523 5.4574301'))
        def project(step,coeff):
            A,B,C,U,V=map(mp.mpf,coeff.split())
            return [R(str(10**(A+mp.sign(B)*10**(abs(B)-3+U*i*step)+mp.sign(C)*10**(abs(C)-3+V*i*step)))) for i in range(5)]
        near=project(25,'4.738438 1.1340339 -3.6116485 .006865036 -.0032751')
        broad=project(60,'6.2640348 -3.1397743 -3.6924351 -.005950708 -.001656138')
        hot=project(30,'5.4583895 -3.412147 .7448901 -.002587873 .007590697')
        printed('1148 1149 1150 1151 1152 1154 1164 1165 1166 1167 1168 1169 1170 1171 1172 1173 1174 1175 1176 1177 1178 1179 1180 1181 1213 1214 1215 1216 1217 1228 1241 1242 1243 1244 1245 1278 1335 1336 1348',
                'Convert barred characteristics before exponentiating. Replaying the printed constants gives 760.1233 at the middle fit endpoint, 17390.37 on the broad fit and 17381.09 on the upper fit. Both broad bases decay, leaving a finite limit.',
                *compare(near,'4.60 23.55 91.98 288.52 760.12'),
                *compare(broad,'.91 54.91 760.00 4651.62 17390.37'),
                *compare(hot,'760.00 2029.99 4651.55 9424.86 17381.09'),
                rounded(10**R('6.2640348'),'1836686'))
    log=lambda x:ln(x)/ln(10)
    U=R(331,97)
    B=R('.97')/(U-1)
    printed('1156 1157 1158 1159 1161 1162 1163 1182 1183 1184 1192 1193 1194 1195 1196','The ratio of pressure increments determines the sixteenth power. The historical fit ends at 4.610 instead of 4.60.',
            rounded(log(U)/16,'.033316'),rounded(log(B),'-0.395672'),rounded(R('.32')-B,'-.082094'),
            *(rounded(10**(R('-.3975276')+16*j*R('.033398'))-R('.08038'),target)
              for j,target in enumerate(('.320','1.290','4.610'))))
    Y=a-b*10**(u*t)-c*10**(v*t)
    test('1353 1354 1355 1363 1364 1365 1368 1369 1370 1374 1375 1376 1377 1379 1380 1381 1381.2 1382 2585','Take common logs for the geometric model. Differentiate the outer and inner powers of ten separately. Evaluate the fifth power at half the reference temperature.',
         a*q**(t+10)/(a*q**t)-q**10,s.expand_log(log(a*q**t))-log(a)-t*log(q),
         rounded(760*(1-R('.7153')/2)**5,'83.11'),
         (10**Y).diff(t)/10**Y+ln(10)**2*(b*u*10**(u*t)+c*v*10**(v*t)))
    test('1373 1393 1394 1395 1398 1401 1403 1408 1409 2587','For each pressure convention convert the tabulated slope to force per area and divide by latent heat per volume. Equating latent heat to T times slope times volume change gives the modern expression.',
         d*f/R('.770')*R('.770')/f-d,rounded(10333*R('.770')/(R('29.1')*543*R('.451')),'1.12'),
         (d/(t*v))*t*v-d)
    ratio=log(R('11688.96')/R('4.60'))/log(760/R('4.60'))
    M=(2-ratio)/(200*(ratio-1))
    test('1418 1419 1421 1422 1423 1424 1425 1425.2 1430 1431 1432 1436 1436.2 1438 1439 1439.2 1444 2583','Divide log increments from zero, solve the resulting linear equation and recover the slope at zero.',
         200/(1+200*m)/(100/(1+100*m))-2*(1+100*m)/(1+200*m),
         rounded(M,'.004343'),rounded(log(760/R('4.60'))*(1+100*M)/100,'.031814'))
    test('3 6 19 1456 1463 1469 1471 1475 1476 1477 1478 1481 1486 1488 1490 1491.2 1492 1498 1505 1506 1508 1509 1509.2 1514 1520 1526 1527 1528 1529 1653 1655 1657 1658 1684 1777 2328 2329 2330 2384 2590 2734',
         'Write the product ratio as pressure ratio divided by compression. Adjacent ratios telescope. At fixed temperature the ideal product is unchanged. Recompute the first measured ratio and the first curve ordinate separately.',
         (q*w/(p*v))-(q/p)/(v/w),v/w/(q/p)-1/(q*w/(p*v)),
         (p*v/(q*w))*(q*w/(r*x))-p*v/(r*x),rounded(1/R('.76'),'1.3158'),
         rounded(R('1939.69')*R('738.72')/(R('969.26')*R('1476.25'))-1,'.001410'),
         rounded(1/R('1.00122'),'.998781'))
    gases={}
    for node in ast.parse(Path(__file__).with_name('ch14').joinpath('ep147_numbers.py').read_text()).body:
        if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name):
            key=node.targets[0].id
            if key in ('AIR','N2','CO2','H2'):
                gases[key]={idx:(R(val),R(pr)) for idx,val,pr in ast.literal_eval(node.value)}
    bad=[(key,idx,pr-idx*val) for key,table in gases.items() for idx,(val,pr) in table.items() if pr!=idx*val]
    assert bad==[('N2',17,R(1,10))]
    def line(x1,y1,x2,y2):
        slope=(y2-y1)/(x2-x1)
        return y1-x1*slope,slope
    air=gases['AIR']
    def coeff(table):
        return line(7,(1-table[8][0])/7,15,(1-table[16][0])/15)
    A,B=coeff(air)
    test('1540 1542 1543 1547 1548 1556 1557 1559 1560 1561 1562 1563 1564 1589 1590 1597 1598 1600 1605 1606 1607 1608 1618 1619 1620 1621 1622 1623 1624 1625 1626 1661 1664 1665 1666 1667 1669 1670 1675 1680 1681 1689 1690 1691 1692 1693 1778 1783 1784 1785 1786 1787 1788 2631 2635 2636',
         'Fit the deficit divided by m−1 as a straight line through compressions 8 and 16. Reconstruct the table endpoints and locate the first air deficit above one percent.',
         rounded(A*1000,'1.105381'),rounded(-B*100000,'1.9381'),
         rounded(log(coeff(gases['CO2'])[1]),'-5.1361109'),
         min(j for j,(val,pr) in air.items() if val<R('.99'))-13,air[13][1]-R('12.863838'),
         air[20][1]-R('19.71988'),air[16][1]-R('15.80448'),
         *(rounded(1-10**R('-2.956488')*(j-1)+10**R('-4.7126249')*(j-1)**2,str(val))
           for j,(val,pr) in air.items()))
    def inverse(X):
        L=R('7.51936')
        return line(L-1,(8/L-1)/(L-1),X-1,(16/X-1)/(X-1))
    A,B=inverse(R('13.92608'))
    F,G=inverse(R('12.92609'))
    X=R('16.7054')
    printed('1627 1628 1629 1630 1631 1632 1633 1634 1635 1636 1637 1643 1644 1647 1648 1649 1650 1651 1652 1694 1695 1696 1701 2402','Fit (m/x−1)/(x−1) against x−1 with both candidate pressures. Only 13.92608 gives the intended positive intercept. Nitrogen row 17 has a separate 0.1 excess.',
            rounded(A,'.0080580'),rounded(B*10000,'2.6792'),rounded(F,'-.0024'),rounded(G*1000,'1.87'),
            rounded(X*(1+10**R('-2.0937682')*(X-1)+10**R('-3.5720029')*(X-1)**2),'19.92'),
            gases['N2'][17][1]-17*gases['N2'][17][0]-R('.1'))
    V=R('237.7')
    test('1705 1706','Eliminate radius from sphere volume and length from tube volume.',
         rounded((36*pi*V**2)**R(1,3),'185.6'),rounded(4*V/R('.9'),'1056'))
    mu=R('.00000463')
    Z=x-m*((x-R('.76'))**2-R('.76')**2)/2
    test('1717 1719 1721 1722 1723 1724 1726 1727 1730 1733 1734 1735 1737 1740 1741 1749 1750 1752 1754 1755 1757 1758 1759 1761 1762 1764 1771 1772 1773 2627 2717 2729 2730 2745 2746',
         'Integrate reciprocal relative density with zero intercept. Substitute the approximate inverse through first order in compressibility and evaluate the small parameter at 25 m.',
         Z.diff(x)-1+m*(x-R('.76')),Z.subs(x,0),Z-x*(1-m*(x-R('1.52'))/2),
         Z.subs(x,z/(1-m*(z-R('1.52'))/2)).series(m,0,2).removeO()-z,
         rounded(mu*(25-R('1.52'))/2*10**5,'5.4'),16*R('.987780')-R('15.80448'))
    Mc=10**R('2.8222695')
    test('21 1820 1821 1823 1837 1847 1848 1849 1863 1867 2718 2748','Equate the heat lost by the gas to the corrected gain of the calorimeter. Take antilogs before dividing.',
         rounded(Mc,'664.16'),rounded(Mc*R('10.5537'),'7009.3'),
         rounded(Mc*R('10.5537')/(R('152.568')*R('192.83')),'.23825'),
         rounded(Mc/10**R('2.8220372'),'1.00054'))
    M,C,K,H=R('1.293187'),R('.2377'),R('1.3945'),10333
    base=R('13595.93')*R('.76')
    V=sqrt(R('9.8088')*base/M)
    test('4 5 8 34 1898 1899 1902 1906 1907 1908 1909 1915 1920 1923 1927 1930 1932 1932.2 1933 1934 1935 1936 2337 2735',
         'Differentiate p proportional to density to power k. Finite compression uses the binomial expansion of (1−x) to power −m. Rebuild the zero-intensity speed from the mercury column.',
         (a*x**k).diff(x)-k*(a*x**k)/x,
         *((((1-x)**(-m)).diff(x,j).subs(x,0)-s.prod(m+i for i in range(j))) for j in (1,2,3)),
         rounded(base,'10332.91'),rounded(V,'279.9552'),rounded((R('330.6')/R('279.955'))**2,'1.39453'))
    printed('1937 1938 1939 1941 1942 1945 1945.2 1947 1951 1954 1955 2408 2409 2753 2754',
            'The printed 279.95 gives 330.59 before adding the intensity term. The series coefficients change if 1.3935 is used in place of 1.3945.',
            rounded(R('279.95')*sqrt(K),'330.59'),rounded(R('279.95')*R('.334')/sqrt(K),'79.18'),
            rounded(K*(K+1)/2-1,'.6696'),rounded(K*(K+1)*(K+2)/6-1,'.8891'),
            rounded(R('1.3935')*R('2.3935')/2-1,'.668'))
    temp=lambda P,V:(P*V/h-1)/a
    points=[temp(p,v),temp(q,v),temp(q,w),temp(p,w)]
    heats=[n*cap*(points[j]-points[i]) for i,j,cap in [(0,1,d),(1,2,c),(3,2,d),(0,3,c)]]
    net=heats[0]+heats[1]-heats[2]-heats[3]
    area=(q-p)*(w-v)
    test('7 1963 1963.2 1965 1967 1967.2 1968 1968.2 1975 1977 1979 1981 1983 1987 1994 1995 1996 1998 1998.2 2005 2006 2007 2008 2008.2 2015 2016 2016.2 2023 2024 2024.2 2029 2029.2 2030 2032 2047 2054 2054.2 2055 2055.2 2056 2061 2065.2 2065.3 2068 2084 2085 2086 2087 2088 2093 2103 2104 2112.2 2114 2115 2117 2118 2119 2155 2158 2159 2279 2705 2706',
         'Compute temperatures at the four rectangle corners. Weight vertical legs by c′ and horizontal legs by c. Cancel the area to recover the work equivalent. The adiabatic differential follows by differentiating pv to power m on v.',
         *(A-n*B/(h*a) for A,B in zip(heats,(d*v*(q-p),c*q*(w-v),d*w*(q-p),c*p*(w-v)))),
         net-n*(c-d)*area/(h*a),area/net.subs(d,c/m)-h*a/(n*c*(1-1/m)),
         (p*v**m).diff(v)-m*p*v**(m-1),rounded(C-C/K,'.06724'))
    vals={p:H,q:R('1.2')*H,v:1,w:R('1.1'),n:M,h:H,a:ap,c:C,d:C/K}
    E=H*ap/(M*C*(1-1/K))
    test('22 23 32 2124 2125 2126 2127 2128 2131 2132 2133 2134 2135 2143 2144 2145 2146 2148 2150 2151 2202 2203 2204 2205 2239 2241 2258 2268 2273 2364 2424 2425',
         'Keep c′ unrounded on all four legs. Changing the rectangle leaves the ratio unchanged. Log differentiation of m/(m−1) gives the sensitivity and the sound-speed exponent doubles it.',
         *compare([leg.subs(vals) for leg in heats],'12.0126 10.0509 13.2138 8.3758'),
         rounded(C/K,'.17046'),rounded(E,'436.0874'),rounded(H*ap/(M*C*(1-(R('279.955')/R('330.6'))**2)),'436.0601'),
         area.subs(vals)-R('206.66'),(area/net).subs({**vals,q:R('1.5')*H,w:R('1.3')})-E,
         rounded(-1/(K-1),'-2.535'),rounded(-2/(K-1),'-5.070'),
         rounded(1/(1-H*ap*R('9.80665')/(M*C*R('4186.8'))),'1.4064'))
    printed('2169 2179 2191 2191.2 2199 2199.2 2199.3 2199.4 2199.5 2199.6 2199.7 2284 2285 2286 2287 2288 2423 2711','The effective equivalent allows an additive correction. With zero correction the printed data give 436.09 to two decimals. Preserve the source’s 436.08.',
            (e+f)-f-e,rounded(E,'436.09'),rounded(E-R('436.08'),'.0074'))
    test('891','The slope of the linear total heat law is constant.',steam.diff(t)-R('.305'))
    given(14,'2743','The latitude correction uses the stated Earth radius in metres.',earth-6366198)
