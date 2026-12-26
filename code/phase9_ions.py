"""Electrolytes, solution equilibria and reaction rates, Chapter 30."""
import sympy as s
from phase9_steps import R,rounded


def ions(case,given):
    def test(refs,note,*checks):
        case(30,refs,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    far=96485
    gas=R('8.31446')
    test('15 22 27 40 83 84 102 103 103.2 107 108 110 111 112 119 122 123 126 161 167 187 188 191 192 192.2 201 208 208.2 210 211 212 283 285 291 292 362 364 367 371 372 374 1714',
         'Multiply each ion flux by its charge. Electrical neutrality makes the two stoichiometric charge factors equal, so their common concentration and degree of splitting cancel from transport numbers. Divide conductivity by formula concentration before taking ratios. Subtract blank conductance, using reciprocal resistances.',
         a*u/(a*u+a*v)-u/(u+v),1-u/(u+v)-v/(u+v),
         (1-u/(u+v))*q/f-v*q/((u+v)*f),l/(c*d)*c*d-l,
         (x*c*f*(a*u+a*v))/c-x*f*a*(u+v),x*f*a*(u+v)/(f*a*(u+v))-x,
         10000/w-10000/v-10000*(v-w)/(w*v),
         rounded(R('911e-8')*1063*1000,'9.68'),rounded(R(far,10000),'9.65'))
    test('132 133 136 140 142','Take logs twice in the common doubling count with positive logarithms. Molar conductivity gains the volume factor and loses the measured conductivity factor.',
         ln(ln(x**p))-ln(ln(2**p))+ln(ln(2))-ln(ln(x)),(c/x*2*v)/(c*v)-2/x)
    I=far*R('1e-7')*10*R('1e-4')/R('.1')*10
    test('2227 2228 2229 2232 2233 2234 2289 2292 2292.2 2293 2296 2296.2 2297 2297.2 2298 2302 2302.2 2303 2304 2305 2308',
         'Convert cell area and spacing to SI, combine both mobilities and apply Ohm’s law. Keep the unrounded current through the one-hour charge calculation. Assign losses by the transport number of the migrating counterion.',
         rounded(I*1000,'0.965'),rounded(I*3600,'3.47'),I*3600/far*1000-R('.036'),
         4*R(1,10)-R('.40'),I*3600/far*600-R('.0216'),I*3600/far*400-R('.0144'))
    test('243 246 250 250.2 251 252 253','Form products of stoichiometric amounts remaining and produced. For equal initial amounts and equal coefficients only the half-converted root lies within the reaction interval.',
         (p+x)*(q+x)-a*d/(b*c)*(1-x)*(n-x)-((p+x)*(q+x)*b*c-a*d*(1-x)*(n-x))/(b*c),
         s.solve(x**2-(1-x)**2,x)[0]-R(1,2))
    count=1+(g-1)*a
    test('273 274 278 287 293 294 376 378 381 387 388 389 390 391 392 395 396 397 402 407 412 416 417 418 419 423 427 460 468 470 471 479 480 481 482 483 485 486 487 494 499 505 505.2 507 508 509 523 524 525 526 531 532 535 539 542 546 547 548 558 559 878 884 885 886 893 1135 2414',
         'Count intact and separated units. Invert only for g>1. Compare the two corrections by expansion. For two stages weight the three populations separately. Independent errors add in variance. For additive salt properties the four single-ion terms cancel in the crossed difference and only intact fractions remain.',
         (m+g*n)/(m+n)-count.subs(a,n/(m+n)),(count-1)/(g-1)-a,
         p*count-(1+(g-1)*a*b)-(p-1)*count-(g-1)*a*(1-b),
         1-a+2*a*(1-b)+3*a*b-(1+a+a*b),a*((1-b)*(h+u)/(2*h+2*u)+b)-a*(1+b)/2,
         g*a+(1-a)/2-(count-(1-a)/2),g*a+(1-a)/((1-a)/(i-g*a))-i,
         1+3*R('.44')-R('2.32'),(R('1.24')-1)/3-R('.08'),
         (a+c)-(b+c)-(a+d)+(b+d),rounded(sqrt(5**2+5**2),'7'),
         rounded(50/R('18.5'),'2.70'),(R('2.70')-1)/2-R('.85'))
    given(30,'448 472 475','At zero split fraction the count cannot identify the number of ions. For the barium example the printed fraction gives 2.68 versus 2.67 from the table.',
          count.subs(a,0)-1,count.subs({a:R('.84'),g:3})-R('2.68'))
    test('2239 2245 2250 2251 2252 2254 2310 2312.2 2314 2314.3 2317 2321 2323 2324 2325',
         'Divide the measured lowering by the ideal one, propagate the absolute thermometer error, and separately combine independent relative conductivity errors. With sulfate the required paired share exceeds one. Pairing all remaining intact units gives the smallest count allowed by dimers.',
         rounded(R('.189')/R('.186')-1,'0.016'),rounded(R('.005')/R('.186'),'0.027'),
         rounded(R('.016')*sqrt(2)*R('.005'),'0.00011'),1+2*R('.62')-R('2.24'),
         rounded(2*(R('2.24')-R('1.91'))/R('.38'),'1.74'),3*R('.62')+R('.38')/2-R('2.05'))
    T=R('273.15')
    M=R('.018015')
    K=R('8.3145')*T**2*M
    test('296 300 306 311 312 313 314 318 322 326 329 329.2 330 331 332 333 335 336 337 343 346 347 348 776 778 779 782 783 784 788 793 795 800 804 810 811 813 817 818 819 820 1093 2255 2256 2257 2334 2335 2336 2339 2339.2 2343',
         'Differentiate the dilute mixing free energy with respect to solvent count. The logarithmic solute term gives −RT times particle ratio, as does Gibbs–Duhem. Balance against pressure times solvent volume or the first-order fusion free energy. Convert molecular constants to molar ones before inserting each quoted heat of fusion.',
         (n*ln(n/w)-n).diff(w)+n/w,n*(r*t*ln(n/w)).diff(n)-r*t,
         (i*n*r*t/v)*(v/w)-i*n*r*t/w,(l/t)*(r*t**2*i*m*a/l)-r*t*i*m*a,
         (n*k)*t**2/(n*l)-k*t**2/l,rounded(K/R('6009.5'),'1.860'),rounded(K/6010,'1.860'),
         rounded(10*K/R('6009.5'),'18.60'),rounded(R(2*273**2,7900),'18.87'),
         rounded(6010/R('8.3145'),'722.8'),rounded(R('2.70')*R('.1')*M,'0.004864'),
         rounded(R('.004864')/R('.009688'),'0.502'))
    radius=(R(3,4000)/pi)**R(1,3)
    charge=R('96485.332e-6')
    test('351 351.2 353 354','Compute the charge of one micromole, then obtain radius from a litre of volume and sum two spherical field energies.',
         rounded(charge,'0.096'),rounded(100*radius,'6.2'),
         2*charge**2/(8*pi*R('8.8541878e-12')*R('78.4')*radius)-charge**2/(4*pi*R('8.8541878e-12')*R('78.4')*radius))
    test('579 582 583 587 588 589 589.2 592',
         'Cancel common ionic terms in the concentration product. For one calcium and two bicarbonate ions take logs of 4c³. Compare with the empirical reciprocal coefficient and infer the three-ion split fraction.',
         rounded(R('2.26')/R('2.11'),'1.07'),c*(2*c)**2-4*c**3,
         rounded(1/R('.37866'),'2.641'),rounded((1/R('.37866')-1)/2,'0.82'))
    mixing=-n*ln(n/(n+w))-w*ln(w/(n+w))
    test('596 596.2 612 622 634 643 649 649.2 650 703 703.2 709 710 717 718 728 731 731.2 734 738 739 742 745 746 748 749 750 750.2 753 754 764 764.2 765 766 767 769 770 2417',
         'Write Φ=−G/T. At fixed composition the first law cancels internal energy and volume derivatives, leaving H/T² and −V/T. Differentiate the full mixing term, including the denominator. Multiply each partial by its signed stoichiometric coefficient and exponentiate to get the equilibrium product.',
         (a+p*b)/t-(a+p*b)/t+(u+p*v)/t**2-(u+p*v)/t**2,
         ((a+p*b)/t-(a+p*b+v)/t)+v/t,mixing.diff(n)+ln(n/(n+w)),
         mixing+n*ln(n)+w*ln(w)-(n+w)*ln(n+w),exp(a*ln(x)+b*ln(y))-x**a*y**b,
         -r*t*(f-ln(c))-(-r*t*f+r*t*ln(c)))
    def log10(Y):
        return ln(Y)/ln(10)
    t1,t2=R('300.1'),R('373.5')
    H=lambda X,T:log10((1-X**2)/X**2*T/R('755.5'))
    slope=(H(R('.1996'),t1)-H(R('.8923'),t2))/(1/t1-1/t2)
    root=2/(1+sqrt(1+4*a))
    test('657 658 661 669 671 672 673 674 675 691 700 702','Solve each dissociation polynomial on the positive branch. Fit a straight line in reciprocal absolute temperature to the two logarithms at fixed pressure, using the historical offset 273.4. Planck’s original constants give 0.428 at low pressure. The separate twelve-row fit gives 0.400.',
         ((1-x**2)/x**2).subs(x,1/sqrt(1+a))-a,1-root-a*root**2,
         rounded(slope,'2869'),rounded(H(R('.1996'),t1)-slope/t1+9,'0.421'),
         rounded((1+10**(R('-8.579')+2869/R('295.9'))*101/R('295.9'))**(-R(1,2)),'0.428'))
    test('826 827 828 829 833 835 836 837 841 844 845 846 847 850 861 867 868 869 871 1072 1086 2420',
         'Expand the solvent log fraction at infinite dilution and the difference between phase potentials at coexistence. Multiply the mole ratio by molecular mass for a one-percent solution. Retain the period choice of heat units and compare rounded and exact solvent counts.',
         ln(1+x).diff(x).subs(x,0)-1,t**2/q*(n/w)-t**2*n/(w*q),
         rounded(273**2/R('730.2'),'102.07'),rounded(102/R('5.6'),'18.2'),
         rounded(273**2/R('730.2')*18/100,'18.4'))
    from math import log
    rows=[(26.7,.1996),(35.4,.2565),(39.8,.2923),(49.6,.4004),(60.2,.5284),(70,.6557),
          (80.6,.7661),(90,.8483),(100.1,.8922),(111.3,.9267),(121.5,.9623),(135,.9869)]
    A,B=-8.579,2869.
    for _ in range(12):
        aa=ab=bb=ay=by=err=0.
        for C,Y in rows:
            temp=273.4+C
            fit=(1+755.5/temp*10**(A+B/temp))**-.5
            gradient=-log(10)*fit*(1-fit**2)/2
            aa+=gradient**2
            ab+=gradient**2/temp
            bb+=(gradient/temp)**2
            ay+=gradient*(Y-fit)
            by+=gradient*(Y-fit)/temp
            err+=(Y-fit)**2
        A+=(bb*ay-ab*by)/(aa*bb-ab**2)
        B+=(aa*by-ab*ay)/(aa*bb-ab**2)
    test('689 690','Solve the twelve-observation least-squares problem with the analytic Jacobian and repeated two-variable normal equations. The rounded constants yield 0.400 at 101 mm, where the text quotes the original model.',
         rounded(R(str(A)),'-8.945'),rounded(R(str(B)),'2998'),rounded(sqrt(R(str(err))/12),'0.0071'),
         rounded((1+10**(R('-8.945')+2998/R('295.9'))*101/R('295.9'))**(-R(1,2)),'0.400'))
    law=x**2/(1-x)
    def split(value):
        return 2/(1+sqrt(1+4/value))
    test('896 902 908 909 911 913 917 923 924 926 927 928 933 933.2 934 935 936 937 945 946 946.2 949 957 958 959 960 962 965 966 967 971 971.2 1017 1020 1021 1022 1023 1052 1055 1059 1071 1115 1117 1119 1120 2262 2263 2264 2344 2347 2347.2 2348 2350 2351 2352 2352.2 2354 2355',
         'Substitute the stoichiometric concentrations into the activity product with the intact unit in the denominator. The binary law increases from zero to infinity. Select its positive root, then differentiate log K at fixed volume for the condition number. The square-root approximation overstates dissociation.',
         law.subs(x,split(a))-a,x*law.diff(x)/law-(2-x)/(1-x),law.subs(x,R(1,2))-R(1,2),
         (sqrt(1+2*k*p)-1)/(k*p)-split(2/(k*p)),
         rounded(10**(R('5.25')-10)*10**5,'1.78'),
         rounded(split(R('.00178')),'0.0413'),rounded(1/sqrt(1-split(R('.00178'))),'1.021'),
         R('1.78e-5')*2-R('3.56e-5'),
         *(rounded(100*(1/sqrt(1-R(X))-1),Y) for X,Y in [('.0071','0.36'),('.109','5.9'),('.69','80')]))
    def old(mu,V,limit=360):
        return 10000*law.subs(x,R(mu)/limit)/R(V)
    test('440 974 981 984 989 990 994 1037 1038 1043 1044 1045',
         'Restore the percentage factor 10⁴ in Ostwald’s constant. The acetic table gives K near 1.30×10⁻⁵. Distinguish this from the later acid constant used with mass concentrations. For butyric acid correct both mobility and volume.',
         rounded(old('39.28',1024),'0.1305'),rounded(old('7.271',32),'0.1301'),
         rounded(R('1.30e-5')*R('.1')/R('.81')*10**6,'1.6'),
         rounded(split(R('1.78e-5')*60),'0.032'),rounded(split(R('1.78e-5')*6),'0.010'),
         rounded(R('.1538')/R('.1152'),'1.335'))
    case(30,'1004 1005 1006 1007 1008 1009 1010 1048 1125 1126 1127 1130',
         'Recompute percentages with the appropriate limiting conductivities 360 and 350. The printed 15.30 follows the printed 69.32 percent. For butyric acid 22.06 gives 0.1563 and 12.06 gives 0.0454, against the printed 0.1560. For the last dilute solutions compute the fraction from K and recover K from 96.3 percent respectively.',
         rounded(100*R('252.1')/360,'70.03'),rounded(100*R('260.2')/350,'74.34'),
         rounded(old('69.32',1024,100),'15.30'),rounded(old('22.06','255.9'),'0.1563'),rounded(old('12.06','255.9'),'0.0454'),
         rounded(100*split(10**(-R('4.75'))*15000),'40.0'),
         rounded(law.subs(x,R('.963'))/20700*1000,'1.21'),kind='historical')
    data=[(.0467,.88),(.117,.84),(.194,.82),(.324,.79),(.539,.74)]
    def fit_salt(K,scale=None):
        pred=[2/(1+(1+4*C/K)**.5) for C,Y in data]
        if scale is None:
            scale=round(sum(X*Y for X,(_,Y) in zip(pred,data))/sum(X*X for X in pred),4)
        diffs=[abs(scale*X-Y) for X,(_,Y) in zip(pred,data)]
        return sum(D*D for D in diffs),K,scale,max(diffs),diffs.index(max(diffs))
    _,constant,scale,worst,index=min(fit_salt(i/200) for i in range(200,800))
    after=fit_salt(2.2,.89)
    test('1143',
         'For each candidate K solve for the scale by projecting the five observations onto the predicted fractions. Round to the original grid and minimize squared error. At K=2.16 and scale 0.8915 the largest residual is 0.00783. At 2.2 and 0.89 it exceeds 0.008.',
         R(str(constant))-R('2.16'),R(str(scale))-R('.8915'),index-1,after[-1],
         rounded(R(str(worst)),'0.00783'),rounded(R(str(after[3])),'0.00813'))
    test('1158 1174 1175 1177 1177.2 1182 1183 1186 1186.2 1216 1217 1222',
         'Insert the osmotic equation into the pressure-gradient flux. Alternatively take minus the gradient of the logarithmic chemical potential, divide by friction and multiply by concentration. Adding charge times potential gives the drift term.',
         -q*z*(p*c).diff(c)/k+q*z*p/k,-c*(r*t*ln(c/a)).diff(c)/f+r*t/f,
         (r*t/f).subs(f,z*k/u)-r*t*u/(z*k))
    J=1/(R('1.063e-5')*R('.1037')*981000*R('1.037e-4'))
    case(30,'1192 1193 1202 1232 1233',
         'Use 86,400 seconds per day. The mercury-unit conversion gives a reciprocal friction factor of about 1.121×10⁻⁴. Combining rounded constants at 18 degrees gives 0.04766 against the historical 0.04768.',
         rounded(R(23080*86400,10**9),'1.99'),rounded(R('1.99')*(1+R('.00367')*R('7.5'))/R('.81'),'2.5'),
         rounded(J/10000,'0.8917'),rounded(10000/J,'1.121'),
         rounded(R('1.121e-4')*86400*2*23080*(1+18*R('.00367'))/10**7,'0.04766'),kind='historical')
    den=a*u+b*v
    D=u*v*(a+b)/den
    grad=-(u-v)/den
    test('1227 1229 1231 1235 1239 1241 1242 1243 1244 1246 1247 1248 1249 1252 1253 1254 1254.2 1256 1272 1294 1299 1303 1304 1305 1317 1317.2 1318 1319 1320 2051',
         'Neutrality fixes the signed charge factors. Enforce equal charge fluxes and solve for the reduced potential gradient. Either species gives the same salt flux. Inversion gives the weighted harmonic mean, reducing to the ordinary harmonic mean for equal charges. Reversing the historical potential sign reverses its gradient.',
         u*(1+a*grad)-v*(1-b*grad),u*(1+a*grad)-D,v*(1-b*grad)-D,
         1/D-b/(a+b)/u-a/(a+b)/v,D.subs(b,a)-2*u*v/(u+v),
         a*u/den/a-b*v/den/b+grad,grad.subs(u,v),
         (-u*c*(x-y))/(-v*d*(x-y))-u*c/(v*d))
    thermal=gas*R('291.15')/far
    length2=80*R('8.8541878e-12')*thermal/(2*far*10)
    test('1276 1278 1280 1280.2 1281 1285',
         'Apply Poisson’s equation to the logarithmic concentration profile. The largest curvature uses max |tanh s| sech²s=2/(3√3). Use 10 mol/m³ at the dilute end and a millimetre length scale.',
         (x*(1-x**2)).diff(x).subs(x,1/sqrt(3)),rounded(sqrt(length2)*10**9,'3.0'),
         rounded(thermal*R(2,3)*ln(10)*500,'19'),
         rounded(2*length2*R(2,3)*ln(10)*2/(3*sqrt(3))*10**17,'1.1'))
    test('2269 2357 2358 2359 2360 2361 2363 2367 2367.2 2369 2370 2373 2375 2377',
         'Divide mobility by valence before forming diffusivity ratios. Compare the two explicitly incorrect alternatives, then compute the transport numbers and liquid potential with the correct charges.',
         rounded(R(15,54),'0.278'),rounded(D.subs({a:2,b:1,u:15,v:54})/54,'0.536'),
         rounded(R(30,84),'0.357'),rounded(R(15-54,84),'-0.464'),rounded(1000*thermal,'25.09'),
         rounded(1000*thermal*R(-39,84)*ln(10),'-26.8'),rounded(R(90,114),'0.79'),rounded(R(60,84),'0.71'))
    test('1308 1310 1331 1334 1343 1344 1350 1355 1356 1371 1373 1374 1375 1378 1381 1382 1384 1388 1394 1394.2 1400 1411 1422 1423 1426 1427 1428 1431 1432 1434 1438 1438.2 1439 1440',
         'Integrate dp/p with the declared orientation of the cell. Electrode terms cancel the common reference concentration. Combine the junction and electrode terms using t₊+t₋=1. Equal stoichiometric charge products give g divided by that product as the sum of the inverse valences.',
         s.diff(q*ln(p/x),x)+q/x,ln(p/x)-ln(p/y)+(u-v)/(u+v)*ln(x/y)-2*v/(u+v)*ln(y/x),
         1+(u-v)/(u+v)-2*u/(u+v),1/b+t/a-(1-t)/b-t*(1/a+1/b),
         (z/a+z/b)/z-1/a-1/b,rounded(gas*291000/far,'25.08'),
         rounded(R('.02347')*ln(1000),'0.162'),rounded(R('.000086')*291*ln(1000),'0.173'))
    case(30,'1443',
         'With ln 10 kept in full the product is 0.0607362 volt. Inserting 2.302 gives 0.06072. Neither gives the printed last digit in 0.0608.',
         rounded(R('.000086')*291*2*R('.527')*ln(10),'0.0607362'),
         rounded(R('.000086')*291*2*R('.527')*R('2.302'),'0.06072'),kind='historical')
    test('2276 2277 2378 2379 2380 2382 2385 2386 2387',
         'Use 291 K for this example. The electrode difference contains the logarithm of one tenth, and the total cell potential includes twice the nitrate transport number.',
         rounded(1000*gas*291/far,'25.077'),rounded(-1000*gas*291/far*ln(10),'-57.74'),
         1-R('.527')-R('.473'),rounded(-gas*291/far*2*R('.527')*ln(10)*1000,'-60.86'))
    V=ln((a+c)/(b+c))
    test('1454 1462 1464 1466 1467 1468 1469 1470 1472 1473 1476 1477 1478 1479 1480 1481 1482 1482.2 1483 1483.2 1485 1486 1487',
         'Count two particles per fully split salt unit in the dilute vapor-pressure lowering. Add the two cation flux equations and impose zero current. At fixed total concentration the anion flux fixes a constant potential gradient. An integrating factor solves each linear equation. The two end concentrations give the logarithmic voltage.',
         1-(1-2*n/m)-2*n/m,-(x+a*p)-(y+b*p)+(x+y)+(a+b)*p,
         s.diff(s.exp(p*x)*s.Function('C')(x),x)*s.exp(-p*x)-s.Function('C')(x).diff(x)-p*s.Function('C')(x),
         a*exp(-V)-b-c*(1-exp(-V)),a*exp(-V)/(1-exp(-V))-b/(1-exp(-V))-c)
    test('1491 1493 1497 1503 1507 1508 1518 1524 1531 1532 1533 1534 1536 1550 1551 1561 1562 1563 1577 1577.2 2431',
         'Differentiate the reciprocal-time solution and the exponential decay. Integrate the inverse-square temperature dependence and invert the two-temperature ratio. Subtract the mean quadratic curvature over a symmetric interval before computing the RMS difference.',
         (b/(a+t)).diff(t)+(b/(a+t))**2/b,exp(-k*t).diff(t)+k*exp(-k*t),
         (-a/t).diff(t)-a/t**2,a*(1/x-1/y)-a*(y-x)/(x*y),
         (1/(t+x)).series(x,0,3).removeO()-1/t+x/t**2-x**2/t**3,
         s.integrate((x**2-d**2/3)**2,(x,-d,d))/(2*d)-4*d**4/45,
         rounded(7695*121*sqrt(R(4,45))/294**3,'0.011'),rounded(R(100,596),'0.17'))
    case(30,'1537 1593 1594 1595 1596',
         'Compare the published temperature constants with the slopes from the rounded rows. Hood’s endpoints give about 7694 K versus 7695. The inversion rows give 12790 K versus 12820. Keep the historical factor two separate from 1.987.',
         rounded(R(287*301,14)*ln(R('5.08')/R('1.46')),'7694'),
         rounded(R(298*323,25)*ln(268/R('9.67')),'12790'),
         12820*2-25640,rounded(12820*R('1.987'),'25473'),kind='historical')
    active=exp(d/r-h/(r*t))
    reaction=active/(1+active)*c*exp(-e/(r*t))
    test('1584 1585 1587 1587.2 1590 1599 1602 1610 1611 1613 1614 1615 1616 1619 1623 1631 1633 1638 1639 1641 1643 1646 2167',
         'Conserve total substrate to obtain the active fraction. Differentiate the log rate as a sum of the activation and reaction contributions. For a thermal sum, the negative log derivative is the weighted mean energy, so normalization subtracts the full ensemble mean.',
         active*n/(1+active)+n/(1+active)-n,
         ln(reaction).diff(t)*r*t**2-h/(1+active)-e,s.limit(h/(1+x)+e,x,0)-h-e,
         (1/(k*t)).diff(t)+1/(k*t**2),
         -ln(a*exp(-x*t)+b*exp(-y*t)).diff(t)-(x*a*exp(-x*t)+y*b*exp(-y*t))/(a*exp(-x*t)+b*exp(-y*t)))
    tail=s.erfc(sqrt(x))+2*sqrt(x/pi)*exp(-x)
    test('1657 1659 1660 1661 1661.2 1663 1665 1667 1669',
         'Integrate the Maxwell tail by parts after the square-root substitution. Check by differentiation and the zero-threshold normalization. Differentiate the logarithm of the leading high-threshold term.',
         tail.diff(x)+2*sqrt(x/pi)*exp(-x),tail.subs(x,0)-1,
         *(rounded((tail*exp(x)).subs(x,X),Y) for X,Y in [(1,'1.56'),(5,'2.76'),(20,'5.17')]),
         ln(sqrt(a/t)*exp(-a/t)).diff(t)-(a/t-R(1,2))/t)
    rate=a*exp(-x*l)+b*exp(-y*l)
    weight=a*exp(-x*l)/rate
    share=1/(1+exp(50000*(1/t-R(1,300))/gas))
    test('1674 1675 1676 1677 1678 1679 2279 2280 2393 2395 2397 2398 2400 2401 2403 2404',
         'Differentiate the log of the sum, retaining the varying weights. The curvature is the energy variance, strictly positive for two distinct active channels. Normalize the rates to equal shares at 300 K and recompute all three weighted energies.',
         ln(rate).diff(l)+weight*x+(1-weight)*y,weight.diff(l)+weight*(1-weight)*(x-y),
         ln(rate).diff(l,2)-weight*(1-weight)*(x-y)**2,
         *(rounded(F.subs(t,T),Y) for T,W,E in [(280,'0.193','59.6'),(300,'0.500','75.0'),(320,'0.778','88.9')]
           for F,Y in [(share,W),(50*(1+share),E)]))
    test('1687 1699 1700 1707 1707.2 1708','Subtract the enthalpy of the added solvent. Each unit of dissociation removes one parent and adds both products. With fixed partial enthalpies the residual vanishes at zero extent.',
         (w+m)*h+(n-x)*a+(p+x)*b+(q+x)*c-w*h-n*a-p*b-q*c-m*h-x*(b+c-a))
