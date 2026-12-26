"""Chapter 26. Real gases, criticality and coexistence."""
import sympy as s
from phase9_steps import R,rounded


def ch26(case,given):
    def test(refs,note,*checks):
        case(26,refs,note,*checks)
    def printed(refs,note,*checks):
        case(26,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    alpha=R('.00366')
    air=R('.3123')*R('1.0394')/R('.006757')
    gauge=c*h*(1+a*t)/(760*v*(1+a*u))
    test('54 58 59 63 73 73.2 73.3 73.4 76 76.3 76.5 95 96 96.2 105 108 116 119','Reduce the air charge to the standard temperature and pressure. Subtract the mercury head from the air ratio. At equal temperatures the expansion correction cancels. Check logarithmic sensitivities before rounding.',
         rounded(air,'48.040'),rounded(air-R(178,760),'47.806'),
         rounded(R('.3095')*R('1.0489')/R('.004211'),'77.092'),
         rounded(17000*R('.004211')/R('.3095'),'231.3'),
         gauge.subs(t,u)-c*h/(760*v),s.expand_log(ln(gauge))-s.expand_log(ln(c)+ln(h)+ln(1+a*t)-ln(760)-ln(v)-ln(1+a*u)))
    test('123 125 130 131 132 136','Divide two real gas equations with a common charge. Extrapolate the mean deficit only under the stated slope assumption.',
         (n*r*t*x/v)/(n*r*t*y/w)-w*x/(v*y),rounded(1-R('.0125')*(R('31.67')-1)/19,'.980'))
    test('146 147 148 149 156 158 162 163 164 165 166 167 169 170 172 176 180 181','Use the residual volume fraction relative to saturation in both impurity models. Divide pressure differences by logarithmic interval for the secant stiffness.',
         *(rounded(R('80.90')*((R('220.3')-R('37.8'))/(R(L)-R('37.8'))-1)/N,res)
           for L,targets in [('92.7',['.19','.38']),('168.2',['.03','.06']),('125.5',['.09','.17'])]
           for N,res in zip([1000,500],targets)),
         rounded(100*(1-R('60.9')/R('108.7')),'44'),(p-q)/(x-y)*(x-y)-p+q)
    frac=(r-y)/(x-y)
    test('186 198 199 205 205.2 210 227 236 238 239','Solve volume additivity for the liquid fraction. Evaluate both pure endpoints. At critical filling, a 2 to 1 asymmetry in the density offsets gives one third.',
         x*frac+y*(1-frac)-r,frac.subs(r,x)-1,frac.subs(r,y),frac-R(1,2)-(r-(x+y)/2)/(x-y),
         frac.subs({x:r+2*t,y:r-t})-R(1,3))
    given(26,'247 248','Critical temperature and density are inputs. Convert to kelvins and grams per cubic centimeter.',R('30.98')+R('273.15')-R('304.13'),R('467.6')/1000-R('.4676'))
    cap=pi*R('.1942')**2*R('.143')/3
    raw=R('1.8493')+R('9.97')*R('.01183')+cap
    test('264 266 267 268 270 270.2 270.3 270.4 271 271.2 271.3 271.4','Compute the meniscus before applying the thermal and pressure factors. Subtract the two tare masses separately.',
         rounded(cap,'.00565'),rounded(raw,'1.97289'),rounded(raw*(1+R('.0000277')*R('115.6'))*(1+R('1.74')*R('.00004')),'1.9793'),
         rounded(R('1.6353')/R('2.6873'),'.60853'),rounded(R('1.0657')/R('1.7523'),'.60817'))
    given(26,'272 275.2','The historical critical-point criteria set capillarity and latent heat to zero. The latent heat limit is consistent with coincident volumes and a bounded saturation slope.',(t*(x-y)*p).subs(x,y))
    X=s.Function('X')(t)
    moment=m*X**2
    test('282 288 292 305 307 308 309 310 310.2 311 315 318 319 509 509.2 514','Differentiate the second moment twice and integrate the total derivative over a finite interval. A full number of periods cancels endpoint velocities.',
         moment.diff(t)-2*m*X*X.diff(t),moment.diff(t,2)-2*m*X.diff(t)**2-2*m*X*X.diff(t,2),
         (moment.diff(t)/2).diff(t)-m*X.diff(t)**2-m*X*X.diff(t,2))
    osc=a*s.cos(w*t)
    end=pi/(4*w)
    scale=m*a*a*w*w
    test('335 337 338 339 341 342 345 345.2 345.3','Evaluate the sine- and cosine-square integrals at a quarter of a half-period and compare with the endpoint term.',
         *(s.integrate(scale*trig(w*t)**2/2,(t,0,end))/end-scale*(R(1,4)+sign/(2*pi)) for trig,sign in [(s.sin,-1),(s.cos,1)]),
         (m*osc**2).diff(t).subs(t,end)/(4*end)+scale/pi)
    test('350 352 356 361 366 374 375 376 379 380','On each constant-amplitude block the velocity is sinusoidal. The geometric lengths of the large-amplitude blocks yield two different subsequential means.',
         osc.diff(t)+w*a*s.sin(w*t),2*(4**(n+1)-1)/3-2*(4**n-1)/3-2*4**n,
         s.limit(2*(4**n-1)/(3*4**n),n,s.oo)-R(2,3),R(1,3)/4+R(2,3)-R(3,4))
    test('387 389 394 395 397 398 399 400 401 402 403 409 414 415 417 417.2 417.3 419 420 421 422','Differentiate the scaling law at unity. Average inverse radius in eccentric anomaly weighted by the elapsed time. Apply the degree separately to each inverse power.',
         (x**k*u).diff(x).subs(x,1)-k*u,(1-e*s.cos(x))/(a*(1-e*s.cos(x)))-1/a,
         -k/a+k/(2*a)+k/(2*a),r*(a*r**-12-b*r**-6).diff(r)+12*a*r**-12-6*b*r**-6)
    dist=sqrt((x-y)**2+z*z)
    U=s.Function('U')
    test('34 427 427.2 431 432 433 433.2 439 441 444 445 446 447 452 452.2 452.3 453 456 924 924.2 927','Take the pair gradient with opposite signs at the two endpoints. Contract with positions or displacements, obtaining −rφ or −du. The work term cancels the kinetic increment.',
         -U(dist).diff(x)-(y-x)/dist*U(r).diff(r).subs(r,dist),
         ((x-y)*(y-x)-z*z)*f/dist+dist*f,dist*dist.diff(x)-(x-y))
    test('3 461 467 467.2 470 471 471.2 477 479 480 484 488 489 490 492 493 504 518 519 520 525 526 526.2 526.3 527 532 532.2 536 537 538 539 930','The divergence of position is three. The Laplacian of squared distance is six. Opposite normals cancel translations. Divide the one-dimensional impact impulse by the round-trip time.',
         sum(i.diff(i) for i in (x,y,z))-3,sum((x*x+y*y+z*z).diff(i,2) for i in (x,y,z))-6,
         l*2*m*w/(2*l/w)/2-m*w*w/2,2*(n*m*u*u/2)/(3*v)-n*m*u*u/(3*v),
         2*(3*n*k*t/2)/3-n*k*t)
    scaled=v**R(1,3)*x
    test('548 549 550 553 555 557 560 561 564 566 572 583 584 586 587 589','Each particle contributes one volume factor. Differentiate the rescaled configurational integrand and count unordered pairs by halving the radial shell multiplicity.',
         scaled.diff(v)-scaled/(3*v),ln(v**n).diff(v)-n/v,
         r*f*n*(n/v)*4*pi*r*r/2-2*pi*n*(n/v)*r**3*f)
    test('597 601 602 603 605 613 615 616 617 618 618.2 620 621','Translate ordered rod centers into a point simplex of length L−Nd. Differentiate its log volume. Equal contact forces produce the same pressure mechanically.',
         ln((l-n*d)**n).diff(l)-n/(l-n*d),p*(l-d)-(n-1)*d*p-p*(l-n*d),
         (r/(1-d*r)).series(r,0,3).removeO()-r-d*r*r)
    pressure=s.Function('P')(v,t)
    test('627 635 636 652 652.2 662 668 679 679.2 693 694 697 697.2 700','Implicit differentiation on a regular isobar gives −p_T/p_v. For a piston, force and displacement each bring one area factor. Positive slope gives exponential growth. At criticality the derivative instead starts quadratically.',
         pressure.diff(v)*(-pressure.diff(t)/pressure.diff(v))+pressure.diff(t),
         exp(t*a*sqrt(p/m)).diff(t,2)-a*a*p/m*exp(t*a*sqrt(p/m)),
         (p*x**3/6).diff(x)-p*x*x/2)
    quart=x**4/4-x*x/2+d*x
    test('708 709 710 715 721 721.2 724 725 726 729 729.2 730 733 733.2 737 738 739 740 757 758 764 765 765.2 768 768.2 768.3 769 770','At fixed T the total entropy equals minus the pressure-shifted free energy divided by T, up to a constant. Successive derivatives give the slope, curvature and quartic criterion at the degenerate point.',
         z-(u+p*v)/t+(u-t*z+p*v)/t,1/(v*(-1/(v*r)))+r,
         (x**4/24).diff(x,4)-1)
    test('771 772 774 775 776 777 778 779 780 811 812 817 818 819 820 821 831 831.2','Differentiate the quartic and classify its three stationary points. At 0.8 the local curvature is positive but the mixture of endpoints lies lower.',
         quart.diff(x)-(x**3-x+d),*(quart.diff(x,2).subs(x,point)-val for point,val in [(-1,2),(0,-1),(1,2)]),
         quart.diff(x,2).subs(x,R('.8'))-R('.92'),
         (quart.subs(d,0)+R(1,4))-(x*x-1)**2/4,(1-x)*v+x*w-v-x*(w-v))
    given(26,'847 881','The path construction assumes a rectangle with the upper edge above the end of the saturation curve. No point of the graph has that upper temperature. The vertical difference T₂−T_c is positive by hypothesis.',(x+y)-x-y)
    ext=a-b*t-(a-b*u)*((t-80)/(u-80))**3
    test('898 900 901 904 904.2 915','Extrapolate the two linear fits and check the counterexample at the join and at its independently chosen zero.',
         rounded(R('15.33')/R('.0282'),'543.62'),rounded(R('5.35')/R('.0280'),'191.07'),
         ext.subs(t,u),*(ext.diff(t,i).subs(t,80)-(a-b*t).diff(t,i).subs(t,80) for i in range(3)))
    test('932 937 940 942 944 946','Integrate the force across the film. The first moment lies between zero and h times the zeroth moment for nonnegative force. Multiply by the area and the virial factor. For a sphere the surface to volume ratio is 3/r.',
         s.integrate(y*p/h,(y,0,h))-p*h/2,rounded(3*R('.00005'),'.00015'),R(3,2)*(n*k*t/v)*v-3*n*k*t/2)
    tail=-e*(d/r)**6
    test('951 955 959 961 962 976 976.2 976.3 976.4 977 978 979 983','Differentiate the Boltzmann weight, then differentiate the mean field attraction at fixed particle number. Change from particle density to molar volume. Integrate the inverse sixth tail outside contact.',
         exp(-b*tail).diff(r)+b*tail.diff(r)*exp(-b*tail),(-a*n*n/v).diff(v)-a*(n/v)**2,
         a*(m/v)**2-a*m*m/v**2,-2*pi*s.integrate(r*r*tail,(r,d,s.oo))-2*pi*e*d**3/3)
    mu=(2*r*z+z*z+f*f)/(2*(r+z)*f)
    test('988 988.2 988.3 989 989.2 1006 1007 1016 1027 1037 1037.2 1047 1048 1050 1050.2 1055','Use the cosine theorem on the sphere and average the two principal curvatures in azimuth. Reverse the depth and radius integrations in the plane limit. The two depth moments differ by half a radius, yielding half the weighted mean distance. Mass factors cancel.',
         (r+z)**2+f*f-2*(r+z)*f*mu-r*r,
         s.integrate(s.cos(t)**2/x+s.sin(t)**2/y,(t,0,2*pi))/(2*pi)-(1/x+1/y)/2,
         s.integrate(f,(z,0,f))-f*f,s.integrate(f*z,(z,0,f))-f**3/2,
         (m*n)**2*(-w/m**2)+n*n*w)
    core=n*pi*d**3/6
    path=3*v/(4*pi*d*d*n)
    test('1060 1061 1061.2 1064 1065 1065.2 1068 1068.2 1068.3 1078 1087 1087.2 1089 1094 1094.2 1094.3 1106','Divide the path corrections by the uncorrected mean path. Weight contact projections by incident flux on a hemisphere and average the independent second velocity to zero. Normalize the equal speed direction law and integrate its rear half.',
         d/path-8*core/v,d/(2*path)-4*core/v,
         s.integrate(x*x,(x,0,1))/s.integrate(x,(x,0,1))-R(2,3),
         R(2,3)*pi*d**3*n/v-4*core/v,
         *(s.integrate(3*(1+x)**2/8,(x,-1,L))-P for L,P in [(1,1),(0,R(1,8))]))
    test('8 1117 1121 1122 1126 1131 1132 1134 1134.2 1135 1138 1141 1150 1152','In the impulsive virial use mass times incident normal speed for the exchanged momentum. The pair count contributes one half and independence doubles the mean squared relative speed compared with one particle. Expand the free volume correction at low density. Rescale the temperature constant.',
         (n/v)**2/2*m*d**3*2*u*2*pi*s.integrate(x*x,(x,0,1))/3-(n/v)*m*u/3*4*core/v,
         (1/(1-x)).series(x,0,2).removeO()-1-x,r*alpha*(t+1/alpha)-r*(1+alpha*t))
    density=x*(ln(x*l**3)-1)+c*x*x/2
    test('39 1165 1167 1168 1168.2 1170 1171 1178 1182 1190 1191 1192 1195 1197 1197.3 1205 1209 1237 1237.2 1244 1247 1248 1249 1252 1253 1254 1255 1255.2 1257 1261 1262 1263 1264 1264.2 1264.3','Integrate the radial Mayer derivative by parts with vanishing endpoint term. In the insertion product each single factor integrates to −C. The number of overlapping supports is bounded by packing disjoint core balls into the enlarged ball. Expand the logarithm to first order, integrate chemical potential from zero density and differentiate the extensive free energy for pressure. The excluded interval has length 2d in one dimension.',
         (r**3*U(r)).diff(r)-r**3*U(r).diff(r)-3*r*r*U(r),
         ((r+d/2)/(d/2))**3-(1+2*r/d)**3,
         (-ln(1-c*x)).series(x,0,2).removeO()-c*x,density.diff(x)-ln(x*l**3)-c*x,
         s.limit(density,x,0),x*density.diff(x)-density-x-c*x*x/2,
         -(v*density.subs(x,n/v)).diff(v)-(x+c*x*x/2).subs(x,n/v),
         s.integrate(4*pi*r*r,(r,0,d))/2-2*pi*d**3/3)
    def virial(beta):
        return 1-sum(beta**idx/(s.factorial(idx)*(2*idx-1)) for idx in range(1,31))
    test('1267 1270 1273 1274 1275 1282 1282.2 1284 1286 1289 1291','Expand the exponential term by term outside the core. Integrating 3r² times the nth inverse sixth power in diameter units supplies 1/(2n−1). The remainder through unit coupling is below 3/31!. Compare the first two nonconstant coefficients with the geometric series.',
         *(rounded(virial(R(num)),value) for num,value in [('.1','.8983'),('.5','.4538'),('1','-.207')]),
         (1/(1-x)).series(x,0,3).removeO()-1-x-x*x,
         (1/R(5,8)-1)*100-60,*(1/(1-X)-1-X-X**2/(1-X) for X in [R(1,10),R(1,2)]))
    diam=2*b*l/(v-b)
    test('1306 1307 1308 1309 1310 1311 1319 1321 1332','Insert b equal to four times occupied volume into the mean path. Invert for diameter. The core hemisphere centroid differs from the contact surface mean. Count particles by dividing the occupied fraction by one sphere volume.',
         (v-b)*diam/(2*b)-l,rounded(10**6*diam.subs({l:R('.00007'),b:R('.00197'),v:1}),'.276'),
         s.integrate(x*(d*d-x*x),(x,0,d))/s.integrate(d*d-x*x,(x,0,d))-3*d/8,
         b/(4*v)/(pi*diam**3/6)-3/(16*pi)*(v/b)**2/l**3*(1-b/v)**3)
    law=c/(v-b)-a/v**2
    poly=v**3-(b+c/p)*v**2+a*v/p-a*b/p
    pc=a/(27*b*b)
    cc=8*a/(27*b)
    test('1359 1362 1366 1369 1373 1374 1375 1375.2 1375.3 1378 1379 1381 1381.2 1388 1390 1398 1402 1402.2 1402.3 1405 1405.2 1405.3 1405.4 1414 1417','Clear denominators on v>b. The nonzero multiplier preserves root multiplicity. Match all coefficients of the translated cube and check the horizontal inflection directly.',
         law-p+p*poly/(v*v*(v-b)),poly.subs({c:cc,p:pc})-(v-3*b)**3,
         *(law.diff(v,idx).subs({v:3*b,c:cc}) for idx in (1,2)),pc*3*b/cc-R(3,8))
    spin=2*a*(v-b)**2/v**3
    test('1419 1419.2 1422 1422.2 1424 1428 1429 1437 1438 1443 1444 1455 1456','The stationary temperature function vanishes at both ends and its derivative changes from positive to negative only at 3b. Hence below criticality the two simple stationary points separate three monotone branches. Their pressure signs follow from v−2b.',
         spin.diff(v)-2*a*(v-b)*(3*b-v)/v**4,spin.subs(v,3*b)-cc,
         law.diff(v)-(spin-c)/(v-b)**2,law.subs(c,spin)-a*(v-2*b)/v**3)
    red=8*t/(3*v-1)-3/v**2
    cub=3*p*v**3-(p+8*t)*v**2+9*v-3
    disc=s.discriminant(cub,v)
    def root(eq,var,guess):
        return R(str(s.nsolve(eq,var,guess,prec=32,solver="mnewton")))
    test('1481 1482 1483 1484 1487 1488 1489 1490 1491 1492 1494 1496 1497 1499 1499.2','Scale by critical constants. Compute the discriminant from the cubic resultant. Check the zero pressure boundary, both stationary volumes and the three real roots by the sign of the discriminant.',
         law.subs({c:t*cc,v:3*b*v})/pc-red,
         disc+12*(p**3+(54+24*t)*p*p+(729-1080*t+192*t*t)*p+t*t*(512*t-432)),
         disc.subs({t:1,p:1}),disc.subs({t:R(27,32),p:0}),
         *(rounded(root(red.diff(v).subs(t,R('.9')),v,guess),val)
           for guess,val in [(.7,'.71859719'),(1.5,'1.52850496')]),
         s.sign(disc.subs({t:R('.9'),p:R('.6')}))-1)
    A,B=R('.00874'),R('.0023')
    K=(1+A)*(1-B)
    test('1501 1503 1506 1507 1510 1510.2 1513 1515 1516 1519 1527','For zero pressure clear the pole and take the quadratic discriminant. At its zero the two roots merge at 2b. Compare that threshold with the critical temperature.',
         s.discriminant(c*v*v-a*(v-b),v)-a*(a-4*b*c),a/(4*b)/cc-R(27,32),
         (a/(2*c)).subs(c,a/(4*b))-2*b,2*B-R('.0046'))
    P=R('.758')
    V=root((P+R('.0115')/v**2)*(v-R('.003'))-R('1.0115')*R('.997'),v,1.3)
    printed('1534 1538 1539 1539.2 1551 1552 1554','Subtract the reference equation at fixed volume. Recover the two attraction parameters from the expansion coefficients and the gas root. Both differ from the original reported estimates.',
            (law.subs(c,(p+a/v**2)*(v-b)*(1+alpha*t))-p)/(p*t)-alpha*(1+a/(p*v*v)),
            *(rounded((R(slope)/alpha-1)*P*V**2,res) for slope,res in [('.0036856','.0093'),('.003695','.0127')]))
    given(26,'1555 1556 1558','Other pressure series enter as reported fits. Their original expansion slopes are absent. A positive attraction term raises the isochoric coefficient.',s.sign(alpha*a/(p*v*v))-1)
    printed('1560 1563 1564 1567 1570 1571 1573 1575 1576 1577 1578 1586 1587 1588 1589 1595 1597 1599','Expand the compression equation and compare the fitted parameter differences. The unit reference state fixes the normalization exactly. Preserve the printed constants where their last digits disagree.',
            (law*v-c+a/v-a*b/v**2-b*law),
            R('.0037')-R('.0026')-R('.0011'),R('.0115')-R('.003')-R('.0085'),
            R('1.0115')*R('.997')-R('1.0084655'),K-R('1.006419898'))
    printed('1600 1620 1622 1623 1624 1625 1626','Solve explicitly for excluded volume and recompute the pressure correction and reduced volume before historical rounding.',
            v-c/(law+a/v**2)-b,rounded(A/R('.0020527')**2/10,'207'),
            rounded((1+R('.00368')*R('13.2'))/R('76.16'),'.0137681'))
    tc=(cc/((1+a)*(1-b))-1)/alpha
    sens=8/(27*alpha*K)
    test('1638 1640 1641 1642 1651 1653 1656 1657 1659 1669 1670','Convert the critical temperature back to Celsius. Hold the normalization fixed for the linear sensitivity and recompute it for each alternative attraction constant.',
         rounded(tc.subs({a:A,b:B}),'32.44'),rounded(sens*A/B,'306'),
         *(rounded(tc.subs({a:R(val)*R('.76'),b:B}),ans) for val,ans in [('.0107','11'),('.0127','64')]))
    V=R('.0066')
    theta=1+alpha*R('30.9')
    fac=3*theta/8
    printed('1675 1676 1681 1683 1684 1686 1687 1688','Recover attraction pressure by subtraction. Compare the short critical formula with the exact linear equation retaining the normalization factor.',
            rounded(K*theta/(V-B)-70,'190.5'),rounded(fac/V,'63.2'),
            rounded(fac*(1-V/3)/(V-3*V**2*fac*(1-V/3)),'63.6'))
    for refs,temp,pres,targets in [('1691 1692 1693 1694 1695','187.5','37.5',['.0338','.0058','.0173']),
                                    ('1697 1698','262.5','78',['.022','.0032','.0096'])]:
        P=R(pres)
        beta=root((1+27*b*b*P)*(1-b)*(1+alpha*R(temp))-8*b*P,b,.005)
        printed(refs,'Eliminate a using the critical pressure. Solve the normalization equation on the small excluded volume branch and recover attraction parameter and critical volume. Compare the recomputed values with the quoted estimates.',
                *(rounded(val,res) for val,res in zip([27*P*beta**2,beta,3*beta],targets)))
    given(26,'1699','The two reported ether ratios bracket the model value.',s.sign((R('.30')-R(3,8))*(R('.66')-R(3,8)))+1)
    dynamic=c/(v-U(v))-a/v**2
    slope=1-U(v).diff(v)
    gap=v-U(v)
    elim=c*slope*v**3/(2*gap**2)
    test('1713 1717 1718 1719 1720 1721 1725 1725.2 1726','Differentiate at variable excluded volume. Remove attraction with the first derivative and normalize the second. The constant case restores the original critical volume.',
         dynamic.diff(v).subs(a,elim),dynamic.diff(v,2).subs(a,elim)*v*gap**2/(2*c*slope)
         -v*slope/gap-v*U(v).diff(v,2)/(2*slope)+R(3,2),3*b/(3*b-b)-R(3,2))
    printed('1732','Evaluate the stated radical before rounding. The quoted decimal is slightly high.',rounded(3/sqrt(2),'2.121'))
    boyle=a*(1-x)**2/b
    bp=27*x*(1-2*x)
    test('1741 1747 1756 1758 1769 1769.2 1771 1772 1772.2 1773 1775 1776 1777 1778 1779 1780 1781 1784','Set the derivative of pv to zero. Substitute the resulting temperature into pressure and its slope. Check both pressure zeros and maximize the resulting parabola.',
         (law*v).diff(v)-a/v**2+b*c/(v-b)**2,(law*v).diff(v).subs({c:boyle,v:b/x}),
         law.subs({c:boyle,v:b/x})/pc-bp,(law.diff(v)+c*(1-2*x)/(v-b)**2).subs({c:boyle,v:b/x}),
         bp.subs(x,0),bp.subs(x,R(1,2)),bp.diff(x).subs(x,R(1,4)),bp.subs(x,R(1,4))-R(27,8),
         *(boyle.subs(x,X)/cc-Y for X,Y in [(0,R(27,8)),(R(1,2),R(27,32)),(R(1,4),R(243,128))]))
    aa,bb=R('.002812'),R('.001976')
    C=(1+aa)*(1-bb)*(1+alpha*15)
    V=bb/(1-sqrt(bb*C/aa))
    printed('1788 1792 1793 1796 1802','Use the physical root for the minimum, then equate pv to its dilute limit C. Recompute both critical coordinates from the air parameters.',
            rounded(V/bb,'7.21'),rounded(V,'.01425'),rounded(C/(V-bb)-aa/V**2,'72.2'),
            rounded(1/(1-bb*C/aa),'3.87'),rounded(tc.subs({a:aa,b:bb}),'-158.1'),
            rounded(pc.subs({a:aa,b:bb}),'26.7'))
    printed('1818 1819 1820 1823 1829 1830 1833 1834','In the first density correction replace inverse volume by ideal pressure over the temperature factor. Add the internal energy contribution, giving twice the attraction term. Recompute the three cooling coefficients from the printed conversion factors.',
            *(rounded(10334/(R('1.293')*R(D)*424*R(cp))*(2*at/(1+alpha*R(temp))-ex),val)
              for at,ex,D,cp,temp,val in [(aa,bb,'1','.2377','17','.263'),(A,B,'1.525','.2163','18','.806'),(A,B,'1.525','.2163','91.5','.617')]))
    inv=27*x*(2-3*x)
    ti=27*(1-x)**2/4
    test('1841 1844 1846 1847 1848 1850 1851 1852 1855 1856 1858 1859 1863 1870.2 1871 1872 1874 1876 1883','Use mixed derivatives of Gibbs energy to replace the entropy pressure derivative. Set dh to zero and differentiate the equation of state at fixed pressure. The numerator vanishes on the inversion locus. Differentiate its pressure to locate the maximum.',
         -c*law.diff(c)/law.diff(v)-v-(2*a*(1-b/v)**2/c-b)/(1-2*a*(v-b)**2/(c*v**3)),
         red.subs({t:ti,v:1/(3*x)})-inv,inv.diff(x).subs(x,R(1,3)),inv.subs(x,R(1,3))-9,
         ti.subs(x,0)*cc-2*a/b)
    H=8*t*ln(3*v-1)/3+3/v
    area=H.subs(v,g)-H.subs(v,l)-p*(g-l)
    def solve(system,variables,guess):
        return tuple(R(str(num)) for num in s.nsolve(system,variables,guess,prec=34))
    X,G=solve([(red.subs(v,g)-p).subs({t:ti,p:inv}),area.subs({l:1/(3*x),t:ti,p:inv})],(x,g),(.66,5))
    test('1885 1886','Impose equal areas and gas pressure at the liquid inversion volume. Solve jointly for inverse liquid volume and gas volume.',
         rounded(ti.subs(x,X),'.77870'),rounded(inv.subs(x,X),'.33799'),s.sign(G-1)-1)
    printed('1887 1888 1889 1890 1891 1893 1894 1896 1897 1901 1902 1903 1906 1907 1908 1910 1911 1912','At the critical volume attraction pressure is three critical pressures. In the historical constant cohesion approximation neglect external pressure and eliminate the free volume using compressibility. Evaluate alcohol with and without thermal correction.',
            a/(3*b)**2-3*pc,((v-b)/(v*u))**2-(v-b)**2/(v*u)**2,
            rounded(sqrt(302*R('.7365')/R('.000111')),'1416'),
            *(rounded(sqrt(486*(1+alpha*T)*R('.8095')/(R('1.0137')*R('.0000904'))),target)
              for T,target in [(R('13.1'),'2121'),(0,'2072')]))
    test('1919 1919.2 1922 1923 1924 1925 1928 1928.2 1931 1933 1934 1938 1939','Differentiate internal energy in volume. After division by the temperature factor the cross derivatives vanish. For an arbitrary multiplier of temperature alone exactness requires a constant product with temperature.',
         (-a/v).diff(v)+law.subs(c,r*t)-r*t/(v-b),(U(t)/t).diff(v)-(r/(v-b)).diff(t),
         (U(t)*r*t/(v-b)).diff(t)-r*(t*U(t).diff(t)+U(t))/(v-b))
    crit=red.subs({t:1+y,v:1+x})
    leading=s.limit(crit.diff(x).subs({x:z*u,y:-z*z})/z**2,z,0)
    test('1945 1946 1947 1949 1953 1954 1955 1956 1959 1960 1961 1962 1963 1964 1965 1966 1969 1969.2 1974 1974.2 1977 1979 1981','Expand the reduced isotherm in volume, retaining total degree four. Balance the leading terms of the stationary equation after square root scaling. Both limiting roots are simple, so continuation applies. Evaluate the critical mixed and third derivatives.',
         crit.series(x,0,5).removeO()-1-4*y+6*y*x-9*y*x*x+3*x**3/2+27*y*x**3/2-21*x**4/4-81*y*x**4/4,
         leading-6+9*u*u/2,leading.subs(u,2/sqrt(3)),leading.diff(u)+9*u,
         crit.diff(x).subs(x,0)+6*y,crit.diff(x,3).subs({x:0,y:0})+9)
    maxima=[]
    for T in (0,R('-25.5')):
        C=K*(1+alpha*T)
        V=root(spin.subs({a:A,b:B})-C,v,.012)
        maxima.append(C/(V-B)-A/V**2)
    test('1987','Solve for the large stationary volume and reinsert it in the pressure law at the two temperatures.',
         rounded(maxima[0],'43.47'),rounded(maxima[1],'33.56'))
    test('1991 1999 2002 2003 2010 2011 2012 2014 2019 2028 2031 2037 2041 2045 2053 2053.2 2054','Take the number density ratio before passing to the dilute limit. Equal limiting densities require equality of the mass weighted gas constants. Convert the reciprocal molecular weight formula using metres of mercury, litres and milligrams.',
         (1/(v*a*m))/(1/(w*b*m))-p*w*b/(p*v*a),r*(1+alpha*t)-alpha*r*(t+1/alpha),
         (p*v*a/(62*(c+t)))*(c+t)/(p*v*a)-R(1,62),rounded(R(62*133322,10**6),'8.266'))
    rows=[(16098,'273.15'),(16085,'272.5'),(16020,'272.5'),(16032,'272.6'),(15939,'269.5'),(16079,'272.5')]
    first=[R(133322,val) for val,_ in rows]
    second=[val*R(temp)/R('273.15') for val,(_,temp) in zip(first,rows)]
    test('2057 2064 2064.2 2066 2067 2068 2071 2072 2073 2074 2074.2 2077 2079 2080 2085 2085.2 2087 2088','Convert gravitational units. Recover the hydrogen constant from its mass and volume, then compute both sets of extrema using the six tabulated constants, first directly and then on a common temperature scale.',
         rounded(845*R('9.80665')/1000,'8.287'),rounded(R('89.578')*R('273.15')/R('1.52'),'16097.52'),
         rounded(R(sum(val for val,_ in rows),6),'16042'),rounded(min(first),'8.282'),rounded(max(first),'8.365'),
         rounded(min(second),'8.253'),rounded(max(second),'8.302'),rounded(R(133322,16000),'8.333'))
    test('2095 2096 2097 2098 2099 2099.2 2104 2105 2105.2 2106.2 2108','Sum the individual gas laws, divide by total mass and identify the mole fractions with the partial pressure and partial volume fractions. Apply the arithmetic mole average to air.',
         (x/a+y/b)/(x+y)-x/(x+y)/a-y/(x+y)/b,(x*r*t/a)/(p*v)-x*r*t/v/a/p,
         R('.209')*32+R('.791')*28-R('28.836'))
    test('2114 2117 2126 2127 2129 2130 2132 2137 2138 2139 2143 2143.2 2144 2145','Normalize the virial by the ideal gas energy term, solve for the effective excluded volume and take the dilute limit with x inverse volume.',
         (2*(3*n*k*t/2)/3-w/3)/(n*k*t)-(1-w/(3*n*k*t)),
         z*(v-v*(1-1/z))-v,s.limit((1-1/(1+b*x+c*x*x))/x,x,0)-b)
    zm=1-2*ln(1-8*x+17*x*x)
    test('2147 2152 2152.2 2154 2155 2164 2170 2171 2171.2 2173 2173.2 2179 2180 2189 2189.2 2189.4 2193','Compare the logarithmic and geometric expansions through second order with the hard sphere coefficients in packing fraction. Complete the square for the maximum of Z and solve for the subsequent pressure maximum.',
         (n*m/v)/(m/u)-n*u/v,zm.series(x,0,3).removeO()-1-16*x-30*x*x,
         (1/(1-4*x)).series(x,0,3).removeO()-1-4*x-16*x*x,
         2*pi*n*d**3/3-4*n*pi*d**3/6,1-8*x+17*x*x-17*(x-R(4,17))**2-R(1,17),
         rounded(zm.subs(x,R(4,17)),'6.666'),rounded(root((x*zm).diff(x),x,.26),'.260'))
    bound=17000/R('220.3')
    test('2207 2212 2213 3428 3430 3433','Divide the standard partial volume fraction by the compressed volume. Compare with the saturation bound and invert for the crossing.',
         rounded(bound,'77.2'),rounded(bound,'77.17'),rounded(3/R('7.05')/bound,'.00551'),
         rounded(3/R('7.05')/R('.00495'),'86.0'))
    test('2219 2229 2230 2232','The pressure extrema are the two physical roots of the stationary temperature equation. Its maximum occurs at 3b.',
         law.diff(v).subs(c,spin),spin.diff(v).subs(v,3*b))
    steam=R('4.525')*10**(R('11.4')*t/(273+t))*(1+t/273)**(-R('6.277'))
    printed('2235 2240 2241','With ideal vapor volume, integrate the linear latent heat divided by absolute temperature squared. Compare the logarithmic coefficient with the quoted one and evaluate the printed fit at two temperatures.',
            rounded(424*R('.695')/R('47.05'),'6.26'),rounded(steam.subs(t,100),'726'),rounded(steam.subs(t,-32),'.303'))
    eqs=[red.subs(v,l)-p,red.subs(v,g)-p]
    def sat(temp,guess,offset=0):
        return solve([eq.subs(t,temp) for eq in eqs+[area-offset]],(l,g,p),guess)
    T=R('.9')
    L,G,P=sat(T,(.6,2.35,.65))
    change=1/(g*g*red.diff(v).subs(v,g))-1/(l*l*red.diff(v).subs(v,l))
    _,_,peak=solve([eq.subs(t,T) for eq in eqs+[change]],(l,g,p),(.69,3.4,.518))
    test('2255 2255.2 2260 2267 2271 2272 2273 2275 2282 2283 2285 2287 2289 2290','Reverse the work integral and differentiate the energy difference along both outer roots by implicit differentiation. Solve the stationary condition jointly with equal pressure. At half critical temperature the lower stationary pressure is negative. On an isothermal reversible cycle the entropy integral gives zero net heat and thus zero work.',
         H.diff(v)-red,rounded(peak,'.51798'),rounded(P,'.64700'),
         s.sign(red.subs({t:R(1,2),v:R(2,3)}))+1)
    F=-r*t*ln(v-b)-a/v
    D=R('4.938')*(1-t)**3
    test('2295 2298 2299 2300 2301 2326 2327 2328 2331 2331.2 2331.3 2333 2334 2334.2 2339 2345 2351 2355 2366 2367 2369 2372 2374 2377 2378 2378.2 2381 2383 2384 2411 2415 2415.2 2418 2418.2 2418.3 2423','Differentiate the Helmholtz primitive. Its undetermined functions depend on temperature alone. Their difference has second derivative −Δc/T. Double integration with zero value and slope at criticality gives the stated kernel, and the common tangent subtracts the work rectangle.',
         F.diff(v)+law.subs(c,r*t),F-t*F.diff(t)+a/v,F.diff(t,2),
         s.integrate((x-t)*D.diff(t,2).subs(t,x),(x,t,1))-D,
         F.subs(v,g)-F.subs(v,l)+r*t*(ln(g-b)-ln(l-b))+a/g-a/l)
    _,_,shift=sat(T,(.6,2.35,.65),D.subs(t,T))
    test('2389 2390 2394','Insert the cubic offset into the area equation. The chosen coefficient approximates 400/81. Check the heat capacity difference to the precision of this coefficient and recompute the pressure shift.',
         T*D.diff(t,2).subs(t,T)*3/8-R('.999945'),rounded(D.subs(t,T),'.00494'),
         rounded(shift,'.64419'),rounded(100*(shift/P-1),'-.43'))
    _,_,boundary=sat(R(27,32),(.55,3,.49))
    test('2443 2446 2447 2463 2466 2471 2472 2473 2474 2475 2476','Endpoint contributions vanish because both roots have the trial pressure. The remaining derivative is strictly negative. At zero pressure the gas root diverges, leaving a divergent logarithm since pressure times gas volume remains finite. Solve again at the double zero threshold.',
         area.diff(p)+g-l,area.diff(g)-eqs[1],area.diff(l)+eqs[0],
         s.limit(v*law,v,s.oo)-c,spin.subs(v,2*b)-a/(4*b),rounded(boundary,'.4882'))
    middle=(P+8*T)/(3*P)-G-L
    test('2485 2486 2487 2488 2489 2491 2494 2496 2497 2497.2 2497.3 2498 2746 2746.2 2746.3 2747 2749 2752 2753 2756 2756.2 2759 2764 2764.2 2764.3 2766 2767 2768 2769','Change pressure and volume units in the work integral. A common positive factor cancels. Solve equal pressure and equal areas simultaneously and recover the middle volume by the sum of roots.',
         law.subs({c:cc*t,v:3*b*v})/pc-red,H.diff(v)-red,rounded(P,'.64699835'),rounded(L,'.60340190'),
         rounded(G,'2.34884238'),rounded(middle,'1.09052663'),rounded(P,'.646998'),rounded(G,'2.34884'))
    lever=(v-l)/(g-l)
    excess=-H+H.subs(v,l)+p*(v-l)
    test('2502 2503 2516 2520 2521 2554 2556 2559 2560 2561 2562 2589','Apply the tangent lower bound to each phase and sum with positive weights. Only contact points give equality. Solve the volume constraint and compare with the homogeneous free energy.',
         (1-lever)*l+lever*g-v,excess.diff(v)-p+red,excess.diff(v,2)+red.diff(v),
         rounded((1-L)/(G-L),'.2272'),rounded(excess.subs({v:1,l:L,p:P,t:T}),'.0597'))
    test('2598 2601 2603 2604 2605 2606 2606.2 2607 2607.2 2609 2611 2612 2617 2630 2631','Differentiate the area in temperature at fixed endpoints. Both endpoint terms vanish along the solution. Divide by the volume jump to obtain the saturation slope. Multiply by temperature to recover latent heat.',
         area.diff(t)-8*(ln(3*g-1)-ln(3*l-1))/3,t*area.diff(t)-area-3*(1/l-1/g)-p*(g-l),
         F.diff(t,v)+r/(v-b),spin.subs(v,2*b)/cc-R(27,32),3*pc*(3*b)**2-a)
    # Parametrize the exponentials by z and its reciprocal.
    co,si=(z+1/z)/2,(z-1/z)/2
    left,right=1+1/(z*f),1+z/f
    den=1+2*f*co+f*f
    tau=2*f*(f+co)/den**2
    ps=f*f*(1-f*f)/den**2
    phi=(y*co-si)/(si*co-y)
    test('2645 2646 2646.2 2646.3 2646.4 2647 2653 2655 2655.2 2659 2660 2661 2662 2663 2663.2 2663.3 2664 2665 2667 2668 2669 2671 2672 2673 2673.2 2673.3 2675 2676 2678 2684 2685 2687 2688 2688.2 2689','Measure volumes in b and write z=exp(y), f=Φ. Multiply out the product and sum of volumes. Substitute the parametric pressure and temperature into both endpoint equations. The area residual reduces to a linear equation for f. Check the common critical limit at unit z and f=1/2.',
         co**2-si**2-1,left*right-den/f**2,left+right-2*(f+co)/f,
         (right-1)/(left-1)-z*z,tau*f**2-(left+right)/(left*right)**2,
         *(s.cancel(tau/(V-1)-1/V**2-ps) for V in (left,right)),
         (right-left)/2*(1/left-1/right)**2-4*si**3/(f**3*(left*right)**2),
         s.cancel(2*y*tau-(right-left)*(1/(left*right)+ps)-4*f*(y*(f+co)-si*(1+f*co))/den**2),
         y*(phi+co)-si*(1+phi*co),phi+co-si**3/(si*co-y),
         tau.subs({z:1,f:R(1,2)})-R(8,27),ps.subs({z:1,f:R(1,2)})-R(1,27))
    def trunc(fn,var,order):
        return fn.series(var,0,order).removeO().expand()
    ch,sh=s.cosh(y),s.sinh(y)
    phi4=trunc((y*ch-sh)/(sh*ch-y),y,5)
    den4=trunc(1+2*phi4*ch+phi4**2,y,5)
    drop=trunc(1-27*phi4*(phi4+trunc(ch,y,5))/(4*den4**2),y,5)
    press=trunc(27*phi4**2*(1-phi4**2)/den4**2,y,5)
    test('2700 2701 2705 2706 2708 2708.2 2712 2713 2714 2715 2715.2 2716 2716.2 2717 2718 2722 2723 2725','Divide the hyperbolic series after cancelling cubic zeros. Revert the temperature series in y². Use the sum and difference of endpoint volumes, the entropy jump and the spinodal curvature for the leading amplitudes.',
         phi4-R(1,2)+y*y/20-19*y**4/8400,drop-y*y/9+y**4/75,
         trunc(drop.subs(y**2,9*x+243*x*x/25),x,3)-x,
         trunc(press-1+4*drop-24*drop**2/5,y,5),
         trunc((1+ch/phi4)/3-1-18*drop/5,y,3),s.limit(sh/(3*phi4*y),y,0)-R(2,3),
         2*cc*3/(pc*3*b)-16,red.diff(t).subs(v,1)-4,
         trunc(((3*v-1)**2/(4*v**3)).subs(v,1+z),z,3)-1+3*z*z/4)
    test('2729 2730 2731','Use the historical normalization and 273 degree offset in the inflection equations before solving the area rule.',
         rounded(pc.subs({a:A,b:B}),'61.2'),rounded(273*(cc.subs({a:A,b:B})/R('1.00646')-1),'32.4'),
         rounded(area.subs({g:G,l:L,p:P,t:T}),'0.00000000'))
    dim=t/(x-1)-1/x**2
    test('2771 2773 2779 2782 2784 2784.2 2786 2787 2793 2796 2802 2803 2804 2806 2806.2 2807 2808 2809 2810 2812 2814 2815 2816 2820 2822','Choose reciprocal volume scale and b/a thermal scale in the homogeneity relation. The pressure scale is a/b². Volume derivatives gain powers of 1/b, preserving criticality. Implicit differentiation yields the inversion condition. Check against the dimensionless rational law.',
         law.subs({v:l*v,c:k*c,a:k*l*a,b:l*b})-k*law/l,dim.subs({x:v/b,t:b*c/a})-law*b*b/a,
         *(dim.diff(x,idx).subs({x:3,t:R(8,27)})-(R(1,27) if idx==0 else 0) for idx in range(3)),
         (t*dim.diff(t)+x*dim.diff(x)).subs(t,2*(x-1)**2/x**2),
         pc/(cc/r)-r/(8*b))
    cl=r*t/(v-a)-c/(t*(v+b)**2)
    gamma=a+b
    values={r:R('1.00682')/273,c:R('2.0935'),a:R('.000843'),b:R('.000977')}
    CT=sqrt(8*c/(27*r*gamma))
    CP=c/(27*CT*gamma**2)
    CV=3*gamma-b
    test('2739 2828 2834 2835 2838 2839 2841 2841.3 2841.4 2842 2844 2845 3329 3485 3486 3487','Translate volume by the second shift and use temperature dependent attraction. Check the two critical derivatives and evaluate all coordinates from the printed constants.',
         cl-law.subs({c:r*t,v:v+b,b:gamma,a:c/t},simultaneous=True),
         *(cl.diff(v,idx).subs({v:CV,t:CT}) for idx in (1,2)),CP*CV/(r*CT)-R(3,8)+b/(8*gamma),
         *(rounded(fn.subs(values),val) for fn,val in [(CT,'304.00'),(CP,'77.0'),(CV,'.004483'),(CP*CV/(r*CT),'.3079')]))
    modified=8*t/(3*v-1)-3/(t*v**2)
    T85=R('.85')
    L85,G85,P85=sat(T85,(.55,3,.5))
    _,_,P72=sat(T85**2,(.47,7,.24))
    test('2851 2852 2853 2854 2855 2856 2857 2857.2 2860 2875 2881 2883 2884 2888 2889','In shifted reduced volume, multiplication by reduced temperature converts the whole curve and area rule to the ordinary law at squared temperature. Compare two choices of shift and differentiate the critical isochore.',
         modified*t-red.subs(t,t*t),rounded(modified.subs({t:R('1.2'),v:2}),'1.295'),
         rounded(modified.subs({t:R('1.2'),v:R(5,3)}),'1.5'),rounded(P72/T85,'.277'),
         rounded(P85,'.504'),modified.diff(t).subs({v:1,t:1})-7)
    frac=R('71.45')/R('78.9')
    printed('2895 2896 2897 2898 2913 2915 2916 2917 2918 2923 2924 3319','Reduce pressure by each critical pressure and convert Celsius to absolute temperature. Check the transferred ether pressure, the spread between the two reported temperature ratios and the historical rounded extrapolation.',
            rounded(frac,'.9056'),rounded(frac*R('36.9'),'33.42'),R('.832')-R('.821')-R('.011'),
            rounded(R('.625')*R('303.9')-273,'-83'),rounded(R('36.9')*760/73,'384'),
            rounded(R('36.9')*760/72,'389.5'))
    printed('2946 2953 3477','Invert the proposed critical ratio. Its reciprocal rounds to the reported value, while the volume multiple of the gas parameter differs from the printed 2.125.',
            rounded(8*sqrt(2)/3,'3.77'),rounded(3/sqrt(2),'2.121'))
    test('2970 2985 2986 2990 2995 2997 2999','Use the dilute Boyle and inversion factors and eliminate attraction between critical pressure and temperature. Substitute the normal volume gas constant. Invert at both trial pressures.',
         rounded(R(27,8)*R('5.3'),'17.9'),rounded(R(27,4)*R('5.3'),'35.8'),pc-cc/(8*b),
         273*8-2184,rounded(5/(2184*R('.0005')),'4.58'),rounded(R('5.5')/(2184*5),'.0005'),
         rounded(R('5.5')/(2184*7),'.00036'))
    test('3028 3029 3030 3037 3038','At fixed charge and volume divide the compressibility factors to recover the temperature ratio. Estimate excluded volume using the liquid root of the reduced coexistence equations and the normal volume fraction.',
         p/q*(q*v/(n*r*u))/(p*v/(n*r*t))-t/u,rounded(3*L85,'1.66'),
         rounded(2*R('2.01')/(22410*R('.15')*3*L85),'.00072'),rounded(G85/L85,'5.7'))
    test('3052 3053 3054 3055 3055.2 3055.3 3055.4 3055.5 3055.6 3057 3100','Hold the assumed helium attraction constant fixed and sweep all three excluded volumes in the critical formulas.',
         *(rounded(fn.subs({a:R('.00005'),b:R(volume)}),val)
           for volume,tcval,pcval in [('.0007','5.8','3.8'),('.001','4.0','1.9'),('.0008','5.1','2.9')]
           for fn,val in [(273*cc,tcval),(pc,pcval)]))
    scaled=m*m*e*l**3
    excluded=m*l**3
    test('3063 3069 3075 3077 3078 3080 3082 3082.2 3084 3084.2 3088 3089 3091 3092 3093','Each of the 3N coordinate differentials contributes a length factor. At fixed temperature the Jacobian drops out of the logarithmic derivative, leaving the inverse volume scale. Substitute molar parameters and R=N_A k.',
         s.diff(ln(l**(3*n)*exp(U(v/l**3))),v)*l**3-U(x).diff(x).subs(x,v/l**3),
         scaled/excluded**2-e/l**3,excluded/(m*v/n)-n*l**3/v,excluded*m*k*t/scaled-k*t/e)
    given(26,'3105 3121 3186 3187 3202 3220','Glossary conventions for gauge head, log length, offsets and excluded volume. Invert each change of variable. The virial coefficient counts unordered pairs.',
          (h-d)+d-h,exp(ln(l))-l,(v-u)+u-v,(p-q)+q-p,4*pi*d**3/6-2*pi*d**3/3,2*(c/2)-c)
    rho=R('1.2')*R('467.6')
    test('3342 3375','Use the specified overfill and density lever rule. The mean exceeds critical density, so the tube fills with liquid. Subtract the table offset from critical temperature.',
         rounded(rho,'561.1'),rounded((rho-R('97.6'))/(R('927.4')-R('97.6')),'.559'),
         R('30.98')-R('.42')-R('30.56'))
    spring=c*(y-x)**2/2
    test('3344 3381 3382 3385 3385.2 3386 3391 3392','Contract the spring forces with both positions. The time averaged total derivative vanishes for bounded motion. Only the right wall at L contributes to the wall virial. Removing that term gives equipartition and removing the spring gives the free result.',
         -x*spring.diff(x)-y*spring.diff(y)+2*spring,2*(u+f*l/2)-2*u-f*l)
    tilt=x**4/4-x*x/2
    X=R('.7')
    test('3352 3353 3354 3355 3356 3393 3394 3399','Integrate the pressure departure. Check local stiffness and compare the uniform energy to the volume preserving split between both minima.',
         -tilt.diff(x)+x*(x*x-1),-tilt.diff(x,2).subs(x,X)+R('.47'),(1+X)/2-R('.85'),
         tilt.subs(x,-1)-tilt.subs(x,1),tilt.subs(x,X)-tilt.subs(x,1)-R('.065025'))
    shell=R(3,2)**3-1
    beta=ln(1+1/shell)
    test('3404 3405 3406 3406.2 3406.3 3409 3410 3411 3412 3413 3414 3415','Integrate the spherical shell exactly. The Mayer factor in this interval is constant. Compare the exact zero of the second virial with the linearized zero.',
         s.integrate(3*r**2,(r,d,3*d/2))/d**3-shell,shell-R('2.375'),
         1-shell*(exp(beta)-1),rounded(beta,'.351'),rounded(1/beta,'2.85'))
    zero=8*t*v*v-9*v+3
    small=root(zero.subs(t,R('.8')),v,.54)
    test('3363 3364 3417 3422 3423 3426 3427','Clear the denominator and impose zero pressure. The quadratic discriminant gives the threshold. At the stated lower temperature choose the smaller root by its negative pressure derivative.',
         red*v*v*(3*v-1)-zero,s.discriminant(zero,v)-81+96*t,
         zero.subs({t:R(27,32),v:R(2,3)}),rounded(small,'.5430'),s.sign(red.diff(v).subs({v:small,t:R('.8')}))+1)
    top=root(red.diff(v).subs(t,T),v,1.53)
    high=red.subs({t:T,v:top})
    Y=ln((3*G-1)/(3*L-1))/2
    test('3367 3368 3369 3370 3371 3437 3438 3441 3442 3443 3444 3444.2 3483','Apply the lever rule to the outer coexistence roots. Compare the trial pressure with the plateau and the vapor spinodal. Use the logarithm of the free volume ratio to obtain latent heat.',
         rounded((R('1.5')-L)/(G-L),'.5137'),rounded(P,'.64700'),rounded(high,'.72401'),
         s.sign((P-X)*(high-X))+1,rounded(Y,'1.0050'),rounded(16*T*Y/3,'4.824'))
    diet=t*exp(-1/(t*x))/(x-1)
    loglaw=ln(t)-1/(t*x)-ln(x-1)
    test('3372 3449 3450 3451 3451.2 3452 3454 3454.2 3455 3456 3457 3458 3459 3459.2','Scale the exponential equation and take the logarithm on x>1. Divide the second critical derivative condition by the first after rearrangement. Check both derivatives at the resulting point and evaluate critical compressibility.',
         diet.subs({t:b*c/a,x:v/b})*a/b**2-c*exp(-a/(c*v))/(v-b),
         loglaw.diff(x)-1/(t*x*x)+1/(x-1),loglaw.diff(x,2)+2/(t*x**3)-1/(x-1)**2,
         *(diet.diff(x,idx).subs({x:2,t:R(1,4)}) for idx in (1,2)),
         diet.subs({x:2,t:R(1,4)})-exp(-2)/4,rounded(2*exp(-2),'.2707'))
