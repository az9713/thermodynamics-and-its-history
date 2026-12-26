"""Chapter 29. Chemical dynamics and osmotic pressure."""
import sympy as s
from phase9_steps import R,rounded


def ch29(case,given):
    def test(refs,note,*checks):
        case(29,refs,note,*checks)
    def printed(refs,note,*checks):
        case(29,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    def log10(X):
        return ln(X)/ln(10)
    def checkseq(seq,targets):
        return [rounded(s.N(Z,32),D) for Z,D in zip(seq,targets.split(),strict=True)]
    given(29,'3 50','Clapeyron’s temperature offset and the older mechanical conversion are historical conventions. At the ice point the gas product is 267 R.',(r*(267+t)).subs(t,0)-267*r,423*R(1,423)-1)
    G=s.Function('G')(t)
    test('65 73 73.2 73.3 76 78 85 86 87','Differentiate C₀g(t) at the origin. A concentration-independent decay fraction then forces a linear rate. Solve with the initial concentration and convert from natural to common logarithms.',
         (c*G).diff(t).subs(t,0)-c*G.diff(t).subs(t,0),exp(-k*t).diff(t)+k*exp(-k*t),log10(exp(k*t))/t-k/ln(10),rounded(ln(10),'2.303'))
    titre=a*c*(2*(1-x)+3*x)
    frac=3-2*y/u
    test('91 96 96.2 97 98 101 102 106 107 122','One hydrogen and one bromine leave the molecule together. Count the acid equivalents, normalize by the initial titre and differentiate the logarithm for the titre sensitivity.',
         *(s.Matrix([4,4,4,2])-s.Matrix([0,1,0,1])-s.Matrix([4,3,4,1])),
         titre-a*c*(2+x),frac.subs({y:titre,u:2*a*c})-(1-x),
         (-log10(frac)/t).diff(y)-2/(t*u*frac*ln(10)),
         rounded(-log10(frac.subs({u:R('10.21'),y:R('10.53')}))/2,'.0141'))
    test('114 116 117 118 119 123 127 127.2 128','Multiply the power law by the derivative of C to power 1−n and normalize at time zero. Insert 1.05 and 0.0318 into the finite-time quotients.',
         (c**(1-n)).diff(c)*(-k*c**n)-(n-1)*k,
         (1+(n-1)*k*c**(n-1)*t)*c**(1-n)-c**(1-n)-(n-1)*k*t,
         *checkseq([20*log10(1+R('.0318')*i/20)/i for i in (2,90)],'.0138 .0129'))
    test('146 147 156','The decomposition frees three hydrogen atoms per arsine, hence three halves of a gas molecule. Solve the pressure balance for fraction left.',
         3-2*((1-x)+3*x/2)-(1-x))
    m1,m2=R('8.375'),R('3.66')
    test('159 159.2 160 169 174 176.2 176.3 176.4 179 181 182 194 195','Use unrounded differences per minute to infer the exponent. At second order the exact finite difference uses the product of endpoint concentrations. The extra surface-density ratio contributes additively on taking logarithms.',
         rounded(ln(R(101,95)/R(30,132))/ln(m1/m2),'1.864'),
         (x-y)/(1/y-1/x)-x*y,x*y-((x+y)**2-(x-y)**2)/4,
         rounded(1-(R('1.01')/(2*m1))**2,'.9964'),rounded(1-(R('.30')/(2*m2))**2,'.9983'),
         s.expand_log(ln((a/v*x**m)/(b/u*y**m))-m*ln(x/y)-ln((a/v)/(b/u))))
    C=x*exp(-a*t)+y*exp(-b*t)
    W=x*exp(-a*t)/C
    app=a*W+b*(1-W)
    test('203 204 206 207 208 209 209.2 210 210.2 211 211.2 211.3 212 215 215.2 216','For two independent exponential decays differentiate their log sum. The derivative of the apparent constant is minus weighted variance. Its endpoint is therefore no larger than its time average.',
         s.cancel(-C.diff(t)/C-app),s.cancel(W.diff(t)-W*(app-a)),s.cancel(app.diff(t)+W*(1-W)*(a-b)**2),
         (G/t).diff(t)-(G.diff(t)-G/t)/t)
    slow=lambda i:10**(-R('.0001133')*i)
    fast=lambda i:10**(-R('.00081')*i)
    shares=[(3-2*R(value)/R('9.87')-fast(i))/(slow(i)-fast(i)) for i,value in [(60,'10.31'),(155,'10.76'),(300,'11.23')]]
    mix=lambda i:fast(i)+shares[0]*(slow(i)-fast(i))
    test('221 222 225 227 229','Correct the second initial reading for elapsed reaction. Infer the slow fraction separately from all three mixture titres, then use the first to predict the last two.',
         rounded(log10((3*R('9.83')-2*R('9.94'))/(3*R('9.83')-2*R('10.45')))/60,'.00081'),
         *checkseq(shares,'.185 .33 .43'),*checkseq([-log10(mix(i))/i for i in (155,300)],'.00067 .00065'))
    inter=a/b*(1-exp(-b*G))
    test('242 243 243.2 244 245 246 247 248 253 254','Use integrated reactant concentration as clock. The intermediate deficit decays exponentially so the reactant loss tends to twice the initiation rate.',
         inter.subs(G,0),inter.diff(t)-G.diff(t)*(a-b*inter),a+b*inter-a*(2-exp(-b*G)))
    given(29,'258','A quoted equals sign illustrates the notation change for reversible reactions. There are no operands.',s.Integer(0))
    test('268 269 269.2 272 272.2 272.3 276 292 292.2 303 304 306 308 309 309.2 309.3 314 314.2 317 318 319 320 321 322 322.2 323 323.2 324 325 326 332 332.2 336 336.2 336.3','Balance reaction events. One reactant yields two products, so the conserved concentration is c₁+c₂/2. Squaring c₂=2C″ introduces a factor four. Divide by the standard concentration for a dimensionless equilibrium quotient.',
         (a*x**m-b*y**n)/(b*x**m)-(a/b-y**n/x**m),
         (-a*x+b*y*y)+(2*a*x-2*b*y*y)/2,(2*y)**2/x-4*y*y/x,b*(2*y)**2-4*b*y*y,
         (a/(b*c))/((y/c)**2/(x/c))-a*x/(b*y*y))
    lam=sqrt(a*a+16*a*b*c)
    yp,ym=[(-a+sign*lam)/(8*b) for sign in (1,-1)]
    flow=a*(c-y)-4*b*y*y
    root=(1-exp(-sqrt(17)*t))*(sqrt(17)-1)/(8*(1-(1-sqrt(17))/(1+sqrt(17))*exp(-sqrt(17)*t)))
    test('341 342 343 344 346 346.2 346.3 351 352 353 354 355 357 357.2 362 362.2 369 370 371 372 373 374 375','Substitute concentrations from the extent, factor the quadratic and differentiate the logarithm of the root ratio. The unit-rate solution starts at zero. Check both reported times.',
         flow+4*b*(y-yp)*(y-ym),4*b*(yp-ym)-lam,
         s.cancel(flow*(1/(y-yp)-1/(y-ym))+lam),root.subs(t,0),
         *checkseq([(sqrt(17)-1)/8,sqrt(17),root.subs(t,R('.5')),root.subs(t,1)],'.3904 4.123 .3162 .3803'))
    Q=s.Matrix([[-3,1,2],[2,-3,1],[1,2,-3]])
    test('376 382 382.2 382.3 385 386 387','The rate matrix conserves total concentration and admits equal concentrations. Yet detailed balance would force the three ratios to multiply to eight while concentration ratios telescope to unity.',
         *(Q*s.ones(3,1)),*(Q.T*s.ones(3,1)),(y/x)*(z/y)*(x/z)-1,Q[1,0]*Q[2,1]*Q[0,2]-8)
    F=n*(u-t*h+r*t*ln(n/(v*c)))
    chem=F.diff(n)
    test('391 393 394 401 401.2 405 408 409 410 411 411.2 413 416 420 420.2 430 430.2 431 431.2 432 436 449 450.2','Differentiate one ideal component of the free energy. Each extent derivative multiplies by its stoichiometric number. Summation gives a positive second derivative. The log of the reverse/forward ratio has the opposite sign to the current.',
         F.diff(v)+n*r*t/v,chem-u+t*h-r*t*(1+ln(n/(v*c))),
         F.diff(n,2)*j*j-r*t*j*j/n,s.expand_log((a-b)*ln(b/a)+(a-b)*ln(a/b)))
    test('451 453 455 457 457.2 461 462 463 466 467','For each species substitute p=cRT. The standard-state factor has exponent equal to the net stoichiometric change. The historical quotient has an extra factor four for the dimer.',
         (x*r*t/p)**n-(x/c)**n*(c*r*t/p)**n,(2*y)**2/x-4*y*y/x)
    test('473 480 481 482 484','Balance the two condensed potentials against the gas contribution. Integrate the molar volume correction at fixed temperature and compare with RT.',
         (x+y-z)+r*t*(-(x+y-z)/(r*t)),R('.00004')*300000-12,rounded(12/(R('8.31446')*1000),'.0014'))
    H=s.Function('H')(t)
    P=s.Function('P')(t,v)
    test('487 494 498 499 507 509 512 513 514 514.2 515 518','Take the logarithmic derivative of the forward/reverse rate ratio. The factor four in the historical quotient is temperature independent.',
         (ln(G/H)).diff(t)-G.diff(t)/G+H.diff(t)/H,ln(G/4).diff(t)-ln(G).diff(t),
         (2*y)**2/(4*x)-y*y/x)
    test('521 523 530 535 536 538 541 542 543 559 559.2 559.3 562 563 564 565','Cancel the heat divided by temperature for opposite reversible exchanges. Work is their sum times the conversion. Subtract the isothermal work and differentiate P/T with conversion J retained.',
         q-q*(t-d)/t-q*d/t,t*t*(P/t).diff(t)-t*P.diff(t)+P,
         (h*(a+(b-a)*G)/v).diff(t)-h*(b-a)*G.diff(t)/v)
    LK=b*ln(x)-a*ln(1-x)-(b-a)*ln(v)
    den=b/x+a/(1-x)
    test('570 570.2 571 575 575.2 577 577.2 578','Implicit differentiation of the log quotient gives the volume response and temperature response with a common divisor Λ. Cancel it for unequal molecularities. The historical gas constant rounds to two in these units.',
         LK.diff(x)-den,LK.diff(v)+den*(b-a)/(v*den),
         q*(b-a)/(v*den)-j*h*t*t*(b-a)*q/(v*den*j*h*t*t),
         rounded(R('845.05')/R('423.55'),'1.995'))
    test('595 596 602 603 604 605 606 607 608 610 610.2 610.3 613 615 616 619 622 624 625 626 627 628 629 629.2 629.3 630 630.2 633 634','Differentiate potential divided by temperature, using the entropy derivative at fixed volume or pressure. Converting the logarithmic quotient adds Δν/T, exactly the ideal enthalpy correction.',
         (G/t).diff(t).subs(G.diff(t),-h)+(G+t*h)/t**2,
         s.expand_log(ln(p/(r*t*c))-ln(u/(r*t*c))-ln(p/u)),
         (-G/(r*t)-n+n*ln(c*r*t/p)).diff(t).subs(G.diff(t),-h)-(G+t*h+n*r*t)/(r*t*t))
    test('658 658.2 665 669 670 671 675 675.2 682 683 684 688 689 690 692 693 694 707 707.2 708','Integrate isothermal work on the two pistons with opposite directions. Combine logs with the one-mole work increment. Differentiating heat divided by temperature and subtracting the heat-capacity term gives the work slope.',
         (r*t*ln(v)).diff(v)-r*t/v,s.expand_log(ln(c/x)+2*ln(y/c)-ln(y*y/(c*x))),
         ((G+H)/t).diff(t)-G.diff(t)/t+G/t**2-(H/t).diff(t),
         (H/t).diff(t).subs(H.diff(t),(G+H)/t)-G/t**2)
    T1,T2=R('299.7'),R('384.3')
    X1,X2=[R('3.179')/D-1 for D in [R('2.65'),R('1.65')]]
    gradient=1/T1-1/T2
    eta=ln(X2**2*(1-X1*X1)/(X1**2*(1-X2*X2)))
    slope=(eta-ln(T2/T1))/gradient
    gas=R('8.31446261815324')
    test('728 730 731 732 732.2 732.3 735 735.2 745 747 749 750 751','Substitute the total volume before taking the temperature slope. Use D₀/D−1 without rounding either dissociation fraction. Compare the historical coefficient two with the gas constant in joules.',
         (n*x/v)**2/(n*(1-x)/v)-n*x*x/(v*(1-x)),
         n*x*x/((1+x)*n*r*t/p*(1-x))-p*x*x/(r*t*(1-x*x)),
         rounded(2*slope,'12901'),rounded(gas*slope/1000,'53.6'))
    test('763 764 765 765.2 769 772 772.2 773 775 776','The reciprocal-temperature weight integrates a linear heat to a weighted mean. Removing the extra temperature factor converts the enthalpy slope to energy.',
         (1/t).diff(t)+1/t**2,(-a/t+b*ln(t)).diff(t)-(a+b*t)/t**2,
         *checkseq([ln(T2/T1)/gradient,gas*eta/(1000*gradient),gas*slope/1000],'338.5 56.45 53.63'))
    dx=1-R('.2015')
    printed('788 792 793 794 795 799.3 800 803 806 810 812 813 815 816 819 820','Subtract the printed sensible heat and expansion work. Compare the temperature inferred from 577 with the midpoint and with decomposition at 300 K.',
            *checkseq([R('16.86')*123,9969/dx,577/(2*dx),723*dx,600*dx,10546/dx-600],
                      '2073.8 12485 361.3 577.3 479 12607'))
    test('826 833 845 852 852.2 854 855 857 860 863 864 865 866 868','The van ’t Hoff constraint fixes the difference of log slopes. Integrate a constant heat and add an arbitrary common function. Both slopes can be negative at 300 K.',
         (G-q/(2*t)).diff(t)-G.diff(t)-q/(2*t*t),rounded(R('-.2')+R(12900,180000),'-.128'))
    test('894 900 902 904 904.2 904.3 914 916 919 920 920.2 920.3 921 922','Differentiate the reciprocal and linear temperature models after converting common logs. Multiply by T² to compare the constant and quadratic coefficients.',
         rounded(ln(10),'2.3026'),rounded(2*ln(10),'4.605'),
         ((a-b/t+c*t)*ln(10)).diff(t)-(b/t**2+c)*ln(10),
         (R('.0412')*(t-273)-R('6.02219')).diff(t)-R('.0412'),
         (R('.0404')*(t-273)-R('5.91554')).diff(t)-R('.0404'))
    test('946 946.2 959 960 961 965 966','The concentration increments cancel. Differentiate along (−1,1) and set the first exponent to zero for a pure condensed reactant.',
         ((b*ln(y)-a*ln(x)).diff(y)-(b*ln(y)-a*ln(x)).diff(x))-b/y-a/x,
         (b*ln(G)).diff(t)-b*G.diff(t)/G)
    test('973 975 978 979 981 982 984 985 986 993','Differentiate stationarity. Replace the mixed derivative by minus the entropy derivative, then use zero first derivative of F to remove entropy.',
         -u/t+f*(u/(t*f)),(r*t*ln(n/(c*v))).diff(n)*j*j-r*t*j*j/n)
    mixG=x*ln(x/(x+y))+y*ln(y/(x+y))
    dir1=lambda f:a*f.diff(x)+b*f.diff(y)
    test('997 999 1000 1001 1002 1003 1005 1010 1011 1012 1013 1019','At fixed pressure normalization by total moles contributes the negative rank-one term. Check two arbitrary species and rewrite the resulting curvature as a weighted square.',
         mixG.diff(x)-ln(x/(x+y)),s.cancel(dir1(dir1(mixG))-a*a/x-b*b/y+(a+b)**2/(x+y)),
         (a*a/x+b*b/y-(a+b)**2/(x+y))-(a*y-b*x)**2/(x*y*(x+y)))
    test('1025 1032 1033 1034 1035 1035.2','At coexistence with negligible volume correction, equal Helmholtz potentials imply the stated entropy jump. Apply the negative-entropy slope.',
         -q-t*(-q/t),-(-q/t)-q/t)
    matrix=s.Matrix([[1,R('.8')],[R('.8'),1]])
    drive=s.Matrix([R('.1'),1])
    response=matrix.inv()*drive
    test('1045 1046 1046.2 1048 1049 1049.2 1050 1050.2 1051 1052 1053 1054','Invert the positive two-by-two curvature matrix. Its first response is negative while the contracted response is positive.',
         *(matrix*response-drive),*checkseq(response,'-1.94 2.56'),matrix.det()-R('.36'),drive.dot(response)-R(85,36))
    test('1061 1073 1082 1087 1095 1100 1103','Use ln ξ→−∞ for an incipient ideal product. Compare constant, quadratic and linear heats by differentiating their primitives. At unit equilibrium quotient the free-energy difference vanishes.',
         s.limit(exp(ln(x)),x,0,dir='+'),(-q/(2*t)).diff(t)-q/(2*t*t),(c*t/2).diff(t)-c/2,(c*ln(t)/2).diff(t)-c/(2*t),h-(h/u)*u)
    test('1112 1120 1123','Insert the reversible heat bound into the first law and use the entropy gap at coexistence.',
         q+t*(x-y)-((b-t*y)-(b-q-t*x)),q+t*(-q/u)-q*(u-t)/u)
    trans=R('323.4')
    ratio=ln(R('46.3')/R('40.1'))
    test('1142 1143 1145 1145.2 1149 1150 1151 1152 1153 1154 1156 1158 1158.2 1163 1163.2 1169 1171','Integrate the pressure differential from the equal-tension state. Convert volume and mechanical units before comparing the logarithmic work coefficients. Recompute the 40.2 °C row.',
         (R('4.55')*t*ln(x/y)).diff(y)+R('4.55')*t/y,
         *checkseq([R('4.55')*ln(10),R('82.06')/18,1100*10333*R('.018')/100,10333*R('.018')*R('4.55')/423,
                    R('4.55')*R('313.2')*ratio,2*R('313.2')*ratio],'10.5 4.56 2046 2.0006 204.9 90.05'))
    test('1174 1177 1177.2 1178 1179 1181 1184 1185 1187 1195 1196 1196.2 1199 1199.2 1200 1200.2 1214','Subtract solubility slopes. Match the integration constant at the transition and integrate the inverse-volume pressure. Equal endpoint PV terms cancel.',
         (q/2*(1/t-1/u)).diff(t)+q/(2*t**2),2*t*q/2*(1/t-1/u)-q*(1-t/u),
         (n*r*t*ln(v)).diff(v)-n*r*t/v,q*t-u*(q-q*(1-t/u)))
    work=q*(1-t/u)+b*t*(ln(u/t)-(u/t-1))
    test('1225 1227 1228 1229 1230 1232 1233 1236 1237 1240 1241 1242 1245 1248 1250 1251 1253 1255 1256 1257 1260 1261','Differentiate work divided by temperature, verify both constant and linear heat laws against the transition boundary, and expand the logarithm near coexistence.',
         (work/t).diff(t)+(q+b*(t-u))/t**2,work.subs(t,u),
         (ln(1+x)-x).series(x,0,3).removeO()+x*x/2,work.subs(b,0).subs(t,0)-q)
    test('1275 1276 1277 1282 1285','Invert the 40.2 °C work for the implied heat. Add pressure-volume work to the constant-heat form and solve the zero.',
         rounded(90*trans/(trans-R('313.2')),'2854'),rounded(2860*(1-R('313.2')/trans),'90.2'),
         (-q*d/u+v*p).subs(d,p*u*v/q))
    test('1293 1294 1295 1296','Equate the two linear transition works. Compare the root with the independent curved-triangle estimate.',
         (a*(1-t/u)-b*(1-t/v)).subs(t,(a-b)/(a/u-b/v)),
         rounded((19-15)/(19/R('387.5')-R(15,393))-273,'95.2'),
         rounded(s.nsolve(R('387.5')-x-R('5.5')*R(15,4)*x*x/393**2,x,369)-273,'96.3'))
    printed('1303 1304 1307','The printed denominator W−q gives a plus sign. Reversing it restores zero work at coexistence.',
            q/(q*(1+t/u)-q)-u/t,(q*(1-t/u)).subs(t,u))
    test('1316 1316.2 1316.3 1319 1321 1322 1324 1324.2 1326 1327 1328 1328.2 1332 1333 1334 1335','Differentiate the electrical work, invert the heat-to-work relation using both subtractions and exponentiate the bromine tension at 331.6 K.',
         z*f*G-t*z*f*G.diff(t)-z*f*(G-t*G.diff(t)),131600-117500-14100,99200-97000-2200,
         rounded(R(14100*273,11900),'323.5'),rounded(760*exp(-85000/(2*R('331.6')))*10**53,'1.7'))
    test('1338 1339 1343 1344 1348 1352','Eliminate rejected heat using the two reservoir reversible balance. If work vanishes the net heat vanishes for finite nonzero conversion.',
         q+(-u*q/t)-q*(t-u)/t,423*R(1,423)-1)
    test('1357 1364 1367 1369 1369.2 1373 1380 1384 1384.2 1384.3 1384.4 1389','An infinitesimal load imbalance controls the direction of flow. Differentiate inverse-volume work with a finite opposing imbalance. Its correction vanishes linearly.',
         (p*v*ln(w/v)-e*(w-v)).diff(w)-p*v/w+e,l*(p-(p+e))+l*e)
    test('1412 1412.2 1415 1416 1417 1419 1422 1423 1423.2 1424','For the narrow cycle cancel the temperature and volume increments. The assumed isothermal heat gives the ODE T P′=P, so P/T is constant.',
         (G/t).diff(t).subs(G.diff(t),G/t),j*(p/t)*d*x-j*p*x*d/t)
    O=s.Function('O')(t,v)
    test('1433 1436 1437 1440 1443 1445 1446 1447 1448 1450 1452 1453 1454','Differentiate F+p₀V−n₁μ*. The reservoir cancels the solvent increment. Use mixed derivatives and set the excess energy volume derivative to zero. Dilute proportionality then gives the concentration law.',
         -h*x-(p+y)*z+u*w+p*z-u*w+n*b*x+(h-n*b)*x+y*z,
         (O-t*O.diff(t)).diff(v)+t*O.diff(v,t)-O.diff(v),
         (b*n*t/v)/t-b*n/v)
    test('1458 1458.2 1460 1468 1470 1479 1480 1480.2 1485 1486','At equal concentration pressure ratios follow absolute temperature ratios. At equal pressure concentration varies inversely with absolute temperature. Cancel the common RT in the integrated work.',
         (p*(273+x)/(273+y))/(273+x)-p/(273+y),293*c-353*c*R(293,353),
         (r*t*ln(a/b)+i*r*t*ln(d/e))/(r*t)-ln(a/b)-i*ln(d/e))
    test('1514 1515 1516 1517 1518.2 1519 1520 1527 1537 1538 1539 1540 1541 1542 1543 1544','Take logs of the powers. Identical nonunit concentration ratios force equal coefficients. In the six-step version four endpoint terms cancel, leaving the same result for equal fractional dilations.',
         s.expand_log(p*ln(a/b)+q*ln(c/d)-ln((a**p/d**q)/(b**p/c**q))),
         p*ln(r)+q*ln(1/r)-(p-q)*ln(r),-q+p-p+q+p*x/v-q*(w*x/v)/w-(p-q)*x/v)
    act=s.Function('f')(x)
    solute=ln(k*x*exp(act))
    test('1555 1556 1557 1557.2 1559 1562 1567 1568 1569 1569.2 1573 1574 1575 1577 1579 1580 1583 1584 1585 1585.2 1586','Integrate the solvent pressure derivative. For constant partial volume solve for the osmotic pressure. Apply Gibbs–Duhem to the Henry activity and integrate the first two terms of the solvent slope.',
         r*t*ln(a)+v*(-r*t*ln(a)/v),s.simplify(solute.diff(x)-1/x-act.diff(x)),
         (1-x)*(-1/(1-x)-x*act.diff(x)/(1-x))+x*solute.diff(x),
         ((1+x*d)/(1-x)).series(x,0,2).removeO()-1-(1+d)*x)
    V=v*(1-x)+v*y*x
    test('1589 1590 1593 1594 1595 1597 1599 1600 1601','Expand mole fraction divided by the mixture volume and take the pressure ratio through first order. Convert sugar and water gram amounts to moles first.',
         (x/V).series(x,0,3).removeO()-x*(1+(1-y)*x)/v,
         ((1+(1+d)*x/2)*V/v).expand().coeff(x,1)-y-(d-1)/2,
         rounded(R('18.015')*10000/(R('18.015')+34230),'5.3'))
    test('1610 1612 1613 1615 1617 1620 1620.2 1625 1628','For Henry behavior the activity correction vanishes. Differentiate −R ln a₁/V̄₁ in temperature, retaining the partial-volume derivative. In the dilute limit use V≈n₁V₁*.',
         (-r*G/H).diff(t).subs(G.diff(t),-h/(r*t**2))-h/(t*t*H)-r*G*H.diff(t)/H**2,
         (r*t*x/v)/(x/v)-r*t)
    Rh=R('845.05')
    printed('1631 1634 1636 1636.2 1637 1637.2 1637.3 1637.4 1638 1638.2 1638.3 1638.4 1639 1640 1640.2 1643 1645 1646 2856','Substitute both printed hydrogen densities. Only 0.08958 yields 845.05. Keep the printed 846.05 in the source note and compute its different quotient.',
            *checkseq([20666/(273*R('.08958')),20666/(273*R('.08956')),Rh*R('9.80665')/1000,
                       Rh/423,Rh/R('423.55'),R('846.05')/R('423.55')],
                      '845.0506 845.24 8.2871096 1.997754 1.995160 1.998'))
    test('1651 1651.2 1651.3 1663 1663.2 1663.3 1664 1675 1675.2 2871','Apply pressure and thermal-volume corrections before subtracting the exterior column. Reconstruct sugar solution density per liter, then the millimeter multiplier using the stated 101 mL convention.',
         (v*(b+d-c)/(1+a*t))*(1+a*t)/v-b-d+c,
         rounded(R(2,342)/R('.1006'),'.0581'),rounded(R('.0581')/R('.08956'),'.649'),
         rounded(R(10333,760)*342*R('.101')/845,'.556'))
    test('1682 1683 1684 1685 1686 1692 1692.2 1692.3','The pressure difference times the displacement vanishes for any nonzero displacement at isotonicity. Divide both sides by the same RT.',
         (i*x*r*t-j*y*r*t)/(r*t)-i*x+j*y,(p-q)*v/v-p+q)
    test('1694 1700 1700.2 1712 1717 1720 1723','Use the stated total solution mass to convert specific volume. Equate the first-order vapor work to 2T and solve for the Raoult constant.',
         ((2*t*d*100*m/(p*u)).subs(d,p*u/(100*m)))-2*t,
         (i*h*t/(R('.101')*m/x))*18/(1000*x)-18*i*h*t/(101*m))
    test('1728 1728.2 1735 1736 1738 1739 1740 1742 1744 1746 1749 1750 1752 1753 1754 1758 1759 1759.2 1765 1774','Subtract solvent equilibrium pressures after integrating the vapor contribution. The first term of −ln(1−δ) is δ. In the dilute limit substituting mass ratios cancels the solute mass.',
         (-ln(1-d)).series(d,0,2).removeO()-d,
         1-x/(x+y)-y/(x+y),m*(p/m)/(100/u)/p-u/100,
         rounded(100*(R('.185')/R('.18')-1),'3'))
    test('1781 1795 1806 1809 1811 1813 1815 1816 1825 1827 1827.2','Use 101 parts of solution in the first calculation and 100 parts of solvent in the dilute limit. Compare the resulting freezing-point coefficients.',
         rounded(20666/(R('423.55')*101*R('.08956')*273),'.01976'),
         100*l*(R('.02')*t*t/l)/t-2*t)
    test('1831 1832 1833 1834 1835 1837 1839 1840 1843 1847 1848 1849 1850 1850.2 1850.3 1852 1853 1857 1859 1861 1862 1862.2 1862.3 1864 1865 1866','Integrate the fusion Gibbs potential divided by temperature from coexistence. Independently subtract the two ideal-vapor Clapeyron slopes. The heat difference is the fusion enthalpy.',
         (-h/r*(1/t-1/u)).diff(t)-h/(r*t*t),
         h/r*(1/t-1/u)-h*(u-t)/(r*t*u),(l+h)/(r*t*t)-l/(r*t*t)-h/(r*t*t))
    test('1871 1874 1875 1876 1876.2 1878 1885 1896 1897 1897.2','Convert the latent heat per gram to molar heat and cancel the solvent molecular weight. Compare the Raoult ratio and invert the measured depression.',
         m/p*2*t*t*p*u/(100*m*u*l)-R('.02')*t*t/l,
         R('.02')*t*t/l/(u/100)-2*t*t/(u*l),rounded(R('.01976')*R('280.92')**2/R('117.9'),'13.23'))
    test('1904 1909 1913 1917 1919 1921 1928 1930 1937 1940 1941 1942','Scale the ideal osmotic law by i. For equal osmotic pressure equate ic. Taking logs of the concentration powers weights each stoichiometric coefficient by its factor.',
         (i*n*r*t/v)*v/(n*r*t)-i,rounded(100/R(18),'5.6'),
         s.expand_log(ln(x**(a*i)*y**(b*j))-a*i*ln(x)-b*j*ln(y)))
    test('1953 1953.2 1966 1968 1972 1972.2 1974 1975 1978 1980 1981 1986 1991 1992 1995 2477 2507','For fixed factor the PV endpoint terms cancel. Substitute V=|ν|/c and differentiate the weighted log concentration.',
         (i*x*r*t)*(a/x)-a*i*r*t,i*x*r*t*(a/x).diff(x)+a*i*r*t/x,
         (a*i*ln(x/c)).diff(x)-a*i/x)
    test('2008 2009 2011 2012 2013 2014 2015 2020 2030 2033 2034 2034.2 2035 2039 2042 2048 2049 2050 2050.2','For variable factor include the endpoint work. Integrate by parts to obtain dΠ/c. Apply Gibbs–Duhem with V≈n₁V̄₁ and compare with the derivative of i ln c.',
         (x*act).diff(x)/x-act/x-act.diff(x),(act*ln(x)).diff(x)-act/x-ln(x)*act.diff(x),
         (G*H).diff(t)-G*H.diff(t)-H*G.diff(t),n*v/y-1/(y/(n*v)))
    test('2060 2067 2073 2074 2084 2086 2087 2088 2089 2099 2100 2101 2105 2106 2107 2108','Count the undissociated and split particles. Divide log balance coefficients by the product-side factor sum. At unit exponent the normalized expression is independent of volume.',
         1-x+g*x-1-(g-1)*x,rounded(R(226,211),'1.07'),
         rounded(R(396,357),'1.11'),s.expand_log(ln(x)+ (r-1)*ln(v)-r*ln(y)-(ln(x/v)-r*ln(y/v))))
    ideal=lambda X,V:X/sqrt((1-X)*V)
    weighted=lambda X,V:X*V**R('.02')/(1-X)**R('1.02')
    A,B=R('.0238'),R('.0241')
    test('2114 2115 2116 2118 2119 2125 2126 2128 2134 2135 2136','With unit factors the quotient is the square of x/√((1−x)V). Compare both model functions across the extreme volume rows. Implicit differentiation gives the opposite sign to the volume exponent.',
         (x/v)**2/(y/v)-x*x/(y*v),rounded(R(206,202),'1.02'),
         rounded(ideal(A,2)/ideal(B,16),'2.8'),rounded(100*(weighted(B,16)/weighted(A,2)-1),'6'),
         (ln(x)+c*ln(v)-(1+c)*ln(y)).diff(v)-c/v)
    test('2138 2139 2140 2143 2144 2147 2150 2874 2875','Normalize the sulfate coefficients by their stoichiometric factors. Replacing factors by unity recovers the corresponding bare stoichiometric ratios.',
         R('.98')/2-R('.49'),rounded(2*R('2.06')/(3*R('.98')),'1.40'),
         *checkseq([100*(coef/R(found)-1) for coef,found in [(R(100,256),'.37866'),(R(100,266),'.38045'),
                    (R(100,264),'.37'),(R('.49'),'.438'),(R(412,294),'1.58')]],'3 -1 2 12 -11'))
    given(29,'2291','Kronecker symbol on the diagonal.',s.KroneckerDelta(i,i)-1)
    gas=R('8.31446')
    test('2536 2636 2637 2639 2639.2 2640 2640.2 2641 2651 2652 2653 2654 2655 2656','Use the second-order concentration 1/30 before rounding. The six-decimal approximation 0.033333 would give 0.000416675. Geometric endpoint means yield the exact exponent whereas arithmetic means bias it down.',
         R(20-10,40)-R('.25'),1/(20+R('.25')*40)-R(1,30),
         (R('.05')-R('.033333'))/40-R('.000416675'),
         rounded((R('.05')-R(1,30))/40,'.00041667'),rounded(ln(3)/ln(R('1.8')),'1.869'),
         ln(3)/ln(sqrt(3))-2,1/(R('.25')*R('.1'))-40,1/(R('.25')*R('.05'))-80)
    plus,minus=R('.2'),R('.4')
    rate=sqrt(plus**2+16*plus*minus)
    y1,y2=[(-plus+sign*rate)/(8*minus) for sign in (1,-1)]
    solution=y1*(1-exp(-rate*t))/(1-y1/y2*exp(-rate*t))
    at=solution.subs(t,1)
    test('2542 2544 2545 2546 2549 2660 2661 2663 2663.2 2665 2667 2669.3 2670 2671 2672 2672.2 2672.3 2673 2674 2674.2 2675 2676 2678 2679 2680 2682 2683 2684 2685','Derive the extent roots and the rate from the factored polynomial. Substitute the exact positive root in both equilibrium quotients and propagate through one second.',
         plus*(1-y)-4*minus*y*y+4*minus*(y-y1)*(y-y2),
         4*minus*(y1-y2)-rate,solution.subs(t,0),y1*y1/(1-y1)-R('.125'),4*minus-R('1.6'),
         *checkseq([rate,y2,1-y1,2*y1,at,1-at,2*at],'1.14891 -.421535 .703465 .59307 .16561 .83439 .33122'))
    K1,K2=R('.004'),R('.07')
    dT=R(1,300)-R(1,350)
    mid=R(1,300)-R(1,325)
    U=gas*ln(K2/K1)/dT
    kp1,kp2=K1*gas*3,K2*gas*R('3.5')
    average=ln(R(350,300))/dT
    test('2534 2535 2553 2555 2561 2562 2686 2687 2688 2691 2693 2696 2698 2699 2700 2701 2704 2705 2707 2709 2709.2 2711 2714 2714.2','Convert the standard concentration to SI before forming the pressure quotient. Fit the reciprocal-temperature slope from the two concentration quotients and use the same temperature weights for the enthalpy correction.',
         *checkseq([U,kp1,kp2,ln(kp2/kp1),average,gas*average,K1*exp(U*mid/gas)],
                   '49975 .099774 2.0370 3.01635 323.72 2692 .01868'),
         s.expand_log(gas*ln(kp2/kp1)/dT-U-gas*average))
    K=K1*exp(50000*dT/gas)
    Km=K1*exp(50000*mid/gas)
    A=1/(R('1.581')*sqrt(1+16/K1))
    B=1/(R('.2125')*sqrt(1+16/K))
    af=log10(B/A)/dT
    ab=log10((B/K)/(A/K1))/dT
    inv=A*(B/A)**(mid/dT)
    lin=sqrt(A*B)
    test('2568 2571 2575 2576 2715 2716 2716.2 2717 2718 2720 2721 2722 2723 2724 2725 2726 2727 2731 2732 2733 2734 2737 2737.2 2738 2745','Eliminate the reverse rate using equilibrium and invert the two relaxation times. Compare log-rate interpolation in 1/T against interpolation in T, keeping the same equilibrium ratio at 325 K.',
         *checkseq([K,A,A/K1,B,B/K,af,ab,50000/(gas*ln(10)),inv,Km,1/(inv*sqrt(1+16/Km)),lin,1/(lin*sqrt(1+16/Km))],
                   '.07010 .0100 2.50 .3108 4.434 3134 523 2612 .06363 .01869 .537 .05575 .613'))
    w1,w2=[2*96485*R(vv) for vv in ['.0012625','.0006396']]
    slope=(w1-w2)/10
    linear=310+w2/slope
    model=lambda T:q*(1-T/u)+10*T*(ln(u/T)+1-u/T)
    heat,Ttr=s.nsolve([model(300)-w1,model(310)-w2],[q,u],[3900,321],prec=40)
    out=model(330).subs({q:heat,u:Ttr})
    test('2585 2586 2591 2592 2750 2750.2 2752 2753 2755 2756 2756.2 2757 2760 2763 2764 2767 2768 2768.2','Compute the two electrical works directly. Extrapolate their secant, then solve both nonlinear work equations simultaneously and evaluate at 330 K.',
         *checkseq([w1,w2,linear,slope*linear,Ttr,heat,out,1000*out/(2*96485)],'243.62 123.42 320.27 3850 320.00 4000 -126.6 -.656'))
    n1=1000/R('18.015')
    X=1/(2*n1+1)
    vol=R('18.07e-6')
    ratio=R('210e-6')/vol
    RT=R('298.15')*gas
    osm=-RT/vol*ln(1-X)
    conc=X/(vol*(1+(ratio-1)*X))
    test('2597 2599 2600 2601 2608 2771 2773 2774 2778 2779 2781 2782 2784 2784.2 2785 2785.2 2786 2786.2 2787 2788 2788.2 2794','Use the solvent activity for the logarithmic pressure and both partial volumes for the concentration. Expand the exact pressure ratio and compare the compressibility correction.',
         *checkseq([osm/10**6,RT*X/vol/10**6,conc,conc*RT/10**6,ratio,1+(ratio-R('.5'))*X,R('4.5e-10')*osm*5000],
                   '1.2302 1.2247 451.24 1.1186 11.62 1.0993 2.8'),
         ((-ln(1-x))*(1+(y-1)*x)/x).series(x,0,2).removeO()-1-(y-R('.5'))*x)
    constant=gas*300**2/(1000*150)
    molar=20*constant/R('.90')
    X=2/(molar+2)
    test('2609 2612 2797 2798 2799 2804 2805 2806 2810 2811 2811.2 2811.3 2813 2813.2 2813.3 2814 2815 2817 2818 2820 2821 2822 2823 2825 2827 2829 2829.2','Convert fusion heat to a molar basis. Invert the dilute depression for molecular mass and solve the exact constant-enthalpy relation at the resulting mole fraction.',
         *checkseq([10*constant,molar,X,300-1/(R(1,300)-gas*ln(1-X)/15000),1800/(150/R('4.184')),10*constant/111],
                   '49.89 110.86 .017721 .88933 50.21 .449'))
    B1,B2=R('.020'),R('.050')
    fact=lambda x:R('1.8')-2*x
    primitive=R('1.8')*ln(x)-4*x
    jump=2*(primitive.subs(x,B2)-primitive.subs(x,B1))
    test('2618 2619 2620 2622 2623 2625 2627 2628 2629 2831 2832 2837 2838 2839 2840 2841 2842 2846 2847 2848 2849 2850 2851','Differentiate the activity primitive and evaluate the two endpoints. Contrast the integrated law with substituting the endpoint factors, freezing the initial factor, and taking unit factors.',
         primitive.diff(x)-(x*fact(x)).diff(x)/x,
         *checkseq([jump,exp(jump)/100,fact(B1),(B2**fact(B2)/B1**fact(B1))**2/100,
                    (B2/B1)**(2*fact(B1))/100,(B2/B1)**2/100],'3.059 .213 1.76 .3605 .2516 .0625'))
