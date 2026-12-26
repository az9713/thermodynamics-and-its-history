"""Chapter 37. Brownian motion and suspension viscosity."""
import sympy as s
from phase9_steps import R,rounded


def brownian(case,given):
    def test(refs,note,*checks):
        case(37,refs,note,*checks)
    def printed(refs,note,*checks):
        case(37,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    A=R('0.00005')
    drag=6*pi*R('.011')*A
    D=R('1.380649e-16')*290/drag
    test('5 17 38 40 97 103 103.2 104 104.2 120 122 123 129 134 136 136.2 141 149 151 153 154 156 156.2 160 173 174 174.2 180 192 193 197 198 199 203 209 210 313 314 349 421',
         'Constant positional weight gives a volume factor per grain. Differentiate free energy at fixed particle number. Substitute the pressure force into the zero-flux condition, then insert the sphere drag in cgs units.',
         -(-k*t*ln(j*v**n)).diff(v)-k*t*n/v,(n*k*t*x/n/g-d*x)-(k*t/g-d)*x,
         r*t/(m*g)-(r/m)*t/g,rounded(drag*10**5,'1.04'),rounded(D*10**9,'3.9'))
    # Use a formal radial variable with dr/dx_i=x_i/r.
    X=s.Matrix([x,y,z])
    U=s.Matrix([b,c,d])
    def partial(F,j):
        return s.sympify(F).diff(X[j])+s.sympify(F).diff(r)*X[j]/r
    def grad(F):
        return s.Matrix([partial(F,j) for j in range(3)])
    def reduce(F):
        return s.rem(s.cancel(F).as_numer_denom()[0],z**2-r**2+x**2+y**2,z)
    def stokes(flow,pressure):
        return [reduce(sum(partial(flow[j],j) for j in range(3))),
                *(reduce(h*sum(partial(partial(flow[i],j),j) for j in range(3))-partial(pressure,i)) for i in range(3))]
    phi=U.dot(X)/r**3
    flow=3*a*(U/r+phi*X)/4+a**3*grad(phi)/4
    pressure=3*h*a*phi/2
    jac=flow.jacobian(X)+flow.diff(r)*X.T/r
    traction=((h*(jac+jac.T)-pressure*s.eye(3))*X/r).subs(r,a)
    test('215 215.2 216 218 219 223 224 224.2 225 230 231 234 236 237 238 241 242 242.2 244 245 246 248 249 250 252 252.2 259','Differentiate the three Cartesian velocity components using the radial chain rule. Reduce modulo the sphere equation. Surface stress is constant and its integral gives the drag.',
         *stokes(flow,pressure),*(flow.subs(r,a)-U),
         *(reduce(sum(partial(partial(F,j),j) for j in range(3))-target) for F,target in [(1/r,0),(phi,0),(r**-3,6/r**5)]),
         *(s.rem(s.cancel(F).as_numer_denom()[0],z**2-a**2+x**2+y**2,z) for F in traction+3*h*U/(2*a)),
         4*pi*a**2*3*h/(2*a)-6*pi*h*a)
    J=s.Matrix([[b,c,d],[e,f,g],[i,j,-b-f]])
    E=(J+J.T)/2
    W=s.Function('W')(x,y,z)
    test('260 261 266 267 269 270 271 272 273 273.2 275 278 279 284 285 286 286.2 289 290 291 292','Contract the stress with a trace-free gradient. The no-slip and decay conditions kill both boundary terms so positive dissipation forces zero strain. Commuting derivatives kills the Hessian. Decay removes rigid motions and fixes the pressure constant.',
         sum(s.matrix_multiply_elementwise(2*h*E-q*s.eye(3),J))-2*h*sum(s.matrix_multiply_elementwise(E,E)),
         W.diff(x,y)-((W.diff(x)+b).diff(y)+(W.diff(y)+c).diff(x))/2)
    printed('294 296 297 305 311 320 321 322 329 331','A grain of density 1.2 gives the quoted relaxation scale. The historical expression using molar R needs the particle conversion. The slip factor tends to 1 and 3/2 at the two extremes.',
            rounded(4*pi*A**3*R('1.2')/3/drag*10**8,'6'),
            s.limit((x+3)/(x+2),x,0)-R(3,2),s.limit((x+3)/(x+2),x,s.oo)-1,(21/R('.7'))**3-27000)
    P=exp(-x**2/(4*d*t))/sqrt(4*pi*d*t)
    test('52 344 344.2 364 364.2 378 380 385 386 391 393 394 395 396 396.2 398 405 407 409 409.2 411 411.2 412 414 420 426 431 431.2 431.3 431.4 437 440 451 459 476 478 479 484 487 492','Symmetry removes the odd Taylor term. Independence makes cross terms vanish. Sum the variances, integrate twice by parts with vanishing tails and check the normalized heat kernel directly.',
         P.diff(t)-d*P.diff(x,2),P.diff(x,2)/P-x**2/(4*d**2*t**2)+1/(2*d*t),
         2*s.integrate(P,(x,0,s.oo))-1,2*s.integrate(x*x*P,(x,0,s.oo))-2*d*t,
         (x*x*P.diff(x)-2*x*P).diff(x)-x*x*P.diff(x,2)+2*P,
         t/u*(2*d*u)-2*d*t,3*2*d*t-(sqrt(3)*sqrt(2*d*t))**2)
    test('496 499 500 502 503','A jump of magnitude L with probability τ/τ₀ has both second and absolute third moment proportional to τ.',
         (t/u)*l**2/t-l**2/u,(t/u)*l**3/t-l**3/u)
    test('507 508 509 510 511 512 513 514 518 520 532 533 534','For a 1 µm diameter convert the radius to centimetres. Evaluate one-second displacements for both viscosities. Solve the one-axis variance for the particle count.',
         *(rounded(sqrt(2*83100000*290/(6*10**23*6*pi*eta*A))*10000,target)
           for eta,target in [(R('.0135'),'.8'),(R('.011'),'.88')]),
         t*r*k/(3*pi*h*a)/(2*r*k*t/(6*pi*h*a*n))-n,sqrt(2*d*t)/t-sqrt(2*d/t))
    strain=s.diag(b,c,-b-c)
    M=X.dot(strain*X)
    vel=(1-a**5/r**5)*strain*X-R(5,2)*(a**3/r**5-a**5/r**7)*M*X
    test('73 540 540.2 540.3 559 560 573 573.2 574 575 576 578 579 580 581 581.2 581.3 581.4 582 584 584.2 584.3 585 586 589 593 595 597 603 606 607 611 612','Insert the two disturbance modes separately into incompressible Stokes flow and evaluate their superposition on the sphere. Trace-free imposed strain makes M harmonic.',
         *stokes(X*M/r**5,2*h*M/r**5),*stokes(grad(M/r**5),0),
         *vel.subs(r,a),*stokes(vel,-5*h*a**3*M/r**5),sum(M.diff(i,2) for i in X))
    Ir=pi*(r**4+2*r**2*b**2/3-b**4/15)
    Ii=2*pi*(r**2-b**2/3)
    lap=lambda F:F.diff(b,2)+2*F.diff(b)/b
    anis=lambda F:sum(strain[j,j]*partial(partial(F,j),j) for j in range(3))
    test('636 638 642 643 644 645 646 656 657 658 662 665 666 669 683 684 684.2 687 688 691 700 701 701.2 709 709.2','Integrate the polar cosine powers on the sphere. Trace cancellation leaves 8π/15. Verify the displaced-ball potentials by radial Laplacians and central values. Contract their derivatives with the traceless strain.',
         *(s.integrate(2*pi*r**2*(r*x)**j,(x,-1,1))-4*pi*r**(j+2)/(j+1) for j in (2,4)),
         4*pi*(b/5+(-b)/15)-8*pi*b/15,
         reduce(anis(1/r)-3*M/r**5),reduce(partial(anis(r),0)/3-2*b*partial(1/r,0)/3-x*M/r**5),
         lap(Ir)-2*Ii,lap(Ii)+4*pi,Ir.subs(b,0)-pi*r**4,Ii.subs(b,0)-2*pi*r**2,
         -16*pi/45+8*pi/9-8*pi/15)
    printed('549 557 558 618 618.2 619 620 624 625 629 728 729 730 731 732 761 787','The original dissipation calculation gives coefficient one. With the corrected excess dissipation of φ/2 at fixed far-field strain the same division gives 5/2.',
            ((1-x)/(1-2*x)).diff(x).subs(x,0)-1,
            ((1+x/2)/(1-x)**2).diff(x).subs(x,0)-R(5,2),
            R('1.0245')-1-R('.0245'))
    shape=15*x**2/(4*(1+x*x)**R(3,2))
    test('718 721 723 724 725','Insert the three aspect ratios in the shape term. The two extreme geometries suppress it.',
         rounded(shape.subs(x,1),'1.326'),rounded(shape.subs(x,10),'.369'),rounded(shape.subs(x,R('.1')),'.037'))
    printed('553 553.2 737 738 739 740 746 747 748 748.2 763 764 765 770 770.2 771 772 773 774 780','Eliminate the molecular radius via X/Y. The second rounded pair gives 4.11 in units of 10²³, compared with the historical 4.15.',
            sqrt((n*a)**3/(n*a**3))-n,sqrt(n*a**3/(n*a))-a,
            *(rounded(sqrt(R(X0,Y0))*10**8,at) for X0,Y0,at in [(200,208*10**14,'9.8'),(194,320*10**14,'7.8')]),
            rounded(sqrt(R((320*10**14)**3,194))/10**23,'4.11'))
    thermal=R('8.31e7')*290/(4*10**23)
    F=exp(-b*x*x/(2*k*t))
    test('798 801 805 819 820 826 834 852 859 879 880 881 883 897 900 902 912 912.2 913 914 915 916','Normalize the Boltzmann weight with the coordinate density of states. For constant density, Gaussian integration by parts gives variance kT/b and a linear potential gives an exponential height distribution.',
         F.diff(x)+b*x*F/(k*t),s.integrate(F*(x**2-k*t/b),(x,0,s.oo)),
         rounded(thermal/(4*pi*A**3/3*R('.1')*981)*10**4,'11.7'))
    test('930 934 936 941 941.2 943 944 948 948.2 949 950 951 954 955 971 974 977 979 982 985 986 988 989','Subtract the linear Taylor terms on the two sides. Interchange the tail integrals and use symmetry to obtain a quarter of the variance. Balance with the drift and verify zero stationary flux.',
         s.integrate(x,(x,0,u))-u*u/2,-2*F.diff(x)*(2*k*t*d*u)/4-d*b*x*u*F,
         b*x*F/g+k*t*F.diff(x)/g,2*k*t*u/(6*pi*h*a)-k*t*u/(3*pi*h*a))
    rot=U.cross(X)*a**3/r**3
    test('995 995.2 996 999 1000 1004 1008 1012 1014 1015 1016 1019 1019.2 1020 1022 1028 1029 1030','The rotational flow is a curl of the harmonic inverse radius. Evaluate shear on the sphere and integrate its moment using the sine cubed angular weight.',
         *stokes(rot,0),*(rot.subs(r,a)-U.cross(X)),
         (r*(a**3/r**3).diff(r)).subs(r,a)+3,
         s.integrate(6*pi*h*a**3*s.sin(x)**3,(x,0,pi))-8*pi*h*a**3,
         rounded(sqrt(thermal/(4*pi*R('.0135')*A**3))*180/pi,'96.6'))
    G=exp(-g*t/m)
    var=2*k*t/g-2*k*m*(1-G)/g**2
    test('1035 1039 1046 1046.2 1049 1050 1051 1055 1058 1058.2 1058.3 1060 1061 1063 1066 1067 1068 1072 1074 1075 1076 1076.2 1077 1087 1092','The integrating factor yields exponential relaxation. Balance the decaying initial variance against the integrated noise. Check the double time integral by two differentiations and both zero initial conditions.',
         m*G.diff(t)+g*G,G.subs(t,0)-1,
         4*pi*a**3*d/(3*6*pi*h*a)-2*d*a*a/(9*h),
         k*u/m*G**2+2*g*k*u*(1-G**2)/(2*g*m)-k*u/m,
         var.diff(t,2)-2*k*G/m,var.subs(t,0),var.diff(t).subs(t,0))
    test('1103 1114 1122 1123 1128 1128.2 1129 1131','The binomial count has variance n/4. Split the signed sum at the midpoint and telescope adjacent binomial coefficients. Check n=100 by direct enumeration.',
         sum((2*i-100)**2*s.binomial(100,i) for i in range(101))/2**100-100,
         sum(abs(2*i-100)*s.binomial(100,i) for i in range(101))-100*s.binomial(100,50),
         n*(m/n-(n-m)/n)-(2*m-n))
    printed('1143 1143.2 1145 1149 1150 1160 1160.2','Equipartition gives the inverse square root mass ratio. At unit density the calculated speed is 0.48 cm/s compared with the quoted 0.4.',
            n*(c*sqrt(m/n))**2-m*c*c,rounded(sqrt(3*R('1.380649e-16')*293/(4*pi*A**3/3)),'.48'))
    L=lambda N:N*(1+p)/(1-p)-2*p*(1-p**N)/(1-p)**2
    test('1165 1173 1174 1180 1185.2 1185.4 1186 1188 1189 1195 1199 1200 1204 1204.2 1210 1212 1213 1215 1216 1223 1225 1226 1227 1228 1229 1229.2 1235 1236 1238 1239 1240 1246 1247 1248 1249 1250 1252 1255 1256 1268 1269 1271 1275 1278 1278.2 1327 1328 1330 1332 2628 2629 2630 2631 2633 2634 2745 2746 2747 2749 2754 2755 2755.2 2756 2843',
         'Condition each step on its predecessor. The mean transverse increment vanishes. Check the geometric sum by adding the last row and column, then take the leading small-angle term. Compare the two friction laws at fixed collision frequency.',
         L(1)-1,L(n+1)-L(n)-1-2*p*(1-p**n)/(1-p),
         s.limit((1-s.cos(x))/x**2,x,0)-R(1,2),
         2*(c**2*m/n)*t/(v*R(9,32)*m/n)-64*c*c*t/(9*v),
         R(2,3)/R(9,32)-R(64,27),2*m*c*c/(2*v*m/3)-3*c*c/v,
         R(32,243)*3*6-R(64,27),R(4,3)**3-R(64,27),
         (c*exp(-v*d*t)).diff(t)+v*d*c*exp(-v*d*t))
    test('1283 1290 1293 1298 1299 1300 1307 1308 1309','Expand the relative-speed vector to linear order. The direction cosine squared averages to one third. Compare one-second lengths in water.',
         (sqrt(u*u-2*u*x*b+x*x)*(u*b-x)).diff(x).subs(x,0)+u*(1+b*b),
         s.integrate(1+b*b,(b,-1,1))/2-R(4,3),
         *(rounded(sqrt(scale*R('1.380649e-16')*293/(pi*R('.010')*A))*10000,target)
           for scale,target in [(1,'1.6'),(R(64,27),'2.5')]))
    vol=4*pi*R('2.12e-5')**3/3
    height=R('8.32e7')*293/(vol*R('.2067')*981)
    test('1346 1347 1369 1374 1379 1380 1382 1385 1386 1393 1397 1399 1400 1407 1410 1411 1412 1414 1428 1434 1441 1442 1443 1444 2635 2636 2637 2638 2764 2765 2765.2 2767',
         'Integrate the buoyant weight balance. Halving requires a log drop of ln 2. Center the four logged counts to refit the slope. The inferred count varies inversely as the radius cubed.',
         (v*g*d*x/(k*t)).diff(x)-v*g*d/(k*t),a*(a**-3).diff(a)*a**3+3,
         rounded(98*981*(1-1/R('1.35'))*R('.01')/ln(2),'359.6'),
         rounded(83100000*290/R('42.5e-15')/10**23,'5.7'),
         rounded(vol*10**14,'3.991'),rounded(height*R('236.4')/10**23,'7.12'),
         rounded(height*R('236.4')/R('1.01')**3/10**23,'6.91'),
         rounded(-sum((i-50)*ln(R(value)) for i,value in zip((5,35,65,95),('100','47','22.6','12')))*10000/4500,'236.4'))
    test('79 1445 1446 1458 1459 1460 1463 1819 1843 2112 2116 2159',
         'Multiply elementary charge by the number per mole for the Faraday constant. Divide the historical value by Perrin’s count and compare the modern product.',
         rounded(290/R('70.5'),'4.11'),rounded(R('6.022')*R('4.803'),'28.92'),(f/e)*e-f)
    radial=r*exp(-r*r/(2*x*x))/x**2
    test('1473 1481 1500 1501 1501.2 1505 1513 1515 1515.2 1517 1517.2 1522 1532 1546 1547 1549 1551 1566 1570 1575 1576 1583 1585 1589 1594 1595 1597 1599 1602 1603 2642 2645 2647 2648 2772 2773 2774 2774.2 2779 2782',
         'Use the planar Gaussian with its polar Jacobian. Integrate the first and second radial moments separately. Two independent endpoint errors add twice their variance. The expected sum for n subintervals scales as the square root of n.',
         (1-exp(-r*r/(2*x*x))).diff(r)-radial,
         s.integrate(r*radial,(r,0,s.oo))-x*sqrt(pi/2),s.integrate(r*r*radial,(r,0,s.oo))-2*x*x,
         rounded(2*R('15.2')**2/pi,'147'),rounded(2*R('6.4')/sqrt(pi),'7.2'),
         n*sqrt(t/n)/sqrt(t)-sqrt(n),rounded(50/R('50.5'),'.990'),rounded(R(50,52),'.962'),
         rounded(2*R('.52')**2*R('1.063')/(9*R('.01')),'6.4'))
    printed('1518 1519','The mistaken identification of squared mean and mean square would underestimate the variance by the factor π/4.',(x*sqrt(pi/2))**2/(2*x*x)-pi/4)
    printed('1615 1615.2 1615.3 1615.4 1615.5 1628 1631 1631.2 1631.3 1631.4 1636 1646 1648 1649 1650 1655 1655.2 1657 1662 1665','Divide charge by capacity before converting statvolts. The small-aperture expansion gives the geometry factor 1.296 rather than the printed 1.25 in units of 10⁸.',
            rounded(R('1.46e-5')/50*10**7,'2.9'),rounded(R('1.46e-5')/50*R('299.792458')*100000,'8.8'),
            s.limit((1-1/sqrt(1+x**2))/(2*x**2),x,0)-R(1,4),
            rounded(4*350**2/R('.0615')**2/10**8,'1.296'),rounded(R('3.28')*R('1.03'),'3.4'))
    pg=(1-p+p*x)**n
    test('1675 1681 1681.2 1683 1685 1696 1697 1703 1704 1707 1708 1713.2 1720 1721','Differentiate the binomial generating function for factorial moments. The limit at fixed mean is Poisson. Differentiate zero-count survival for the waiting density. Fitting one mean costs one degree of freedom.',
         pg.diff(x).subs(x,1)-n*p,pg.diff(x,2).subs(x,1)+n*p-(n*p)**2-n*p*(1-p),
         s.limit((1-z/n)**n,n,s.oo)-exp(-z),exp(-v*t).diff(t)+v*exp(-v*t),
         rounded(sqrt(34000000)/10,'583'),9*R('3.5')-R('31.5'))
    printed('1731 1731.2 1738 1744 1749 1752 1758 1770 1780 1783 1785 1785.2 1786 1788 1795 1796 1797 1811 1812 1813 1816 1822 1825 1829 1831 1837 1838','Average opposite currents to cancel the offset. Divide by the collection fraction and rate. Compare historical charges under both integer assignments and use each experiment’s Faraday value.',
            (i+n*e+n*e-i)/2-n*e,(R('9.2')+R('9.4'))/2-R('9.3'),
            rounded(R('1.09e-11')*R('2.88e14')/(226*R('3.4e10'))*10**10,'4.1'),
            rounded(R('9.3')/R('4.1'),'2.27'),R('9.58')/2-R('4.79'),
            rounded(R('28.8')/R('4.65'),'6.19'),rounded(R('28.96')/R('4.69'),'6.175'))
    def stress(U0,P0):
        jac=U0.jacobian(X)+U0.diff(r)*X.T/r
        return h*(jac+jac.T)-P0*s.eye(3)
    outer=strain*X-R(5,2)*a**3*X*M/r**5
    surf=stress(outer,-5*h*a**3*M/r**5)*X/r
    printed('1854 1862 1865 1866 1866.2 1868 1868.2 1873 1873.2 1884 1884.2 1887 1889 1890 1891 1893 1894 1896 1897 1898 1898.2','Differentiate before setting the radius constant. Symmetrization supplies the missing second strain component. Contract with the normal, discard terms beyond cubic order in radius and average second and fourth angular moments.',
            *(reduce(F) for F in surf-2*h*strain*X/r+5*h*a**3*strain*X/r**4-20*h*a**3*X*M/r**6),
            reduce(s.expand(outer.dot(surf)).coeff(a,3)+5*h*(strain*X).dot(strain*X)/r**4-15*h*M*M/r**6),
            -5*4*pi/3+15*8*pi/15-4*pi/3)
    inner=stress(vel,-5*h*a**3*M/r**5)*X/r
    test('1846 1848 1905 1907 1908 1914 1916 1920 1921 1923 1925 1926 1927 1928 1929 1930 1931 1932 1934 1934.2 1935 1936 1943 1945 1946 1947 1950 1952 1952.2 1953 1953.2 1960 1961 1962 1964 1965 1967 1969 1970 1973 1974 1978 1979 2109 2261 2274 2502 2860',
         'At the inner boundary the stress moment has coefficient 5. The background strain subtraction contributes −4 to the power correction. Divide by the mean strain squared and keep first order.',
         *(reduce(F.subs(a,r)) for F in inner-5*h*strain*X/r),
         2*(v-2*f)+5*f-2*(v+f/2),((1+x/2)/(1-2*x)).diff(x).subs(x,0)-R(5,2))
    RT=83100000*R('282.5')
    denom=6*pi*R('.0135')*R('.384')/86400
    Y0=RT/denom
    X0=3*342*R('.0245')/(4*pi*R('.01'))
    printed('1849 1983 1984 1987 1988 1988.2','Reconstructed sugar inputs give 6.50 against 6.56 in print.',rounded(sqrt(R('3.204e16')**3/(R('194.4')/R('2.5')))/10**23,'6.50'))
    test('2605 2606 2607 2610 2611 2717 2717.2 2717.3 2717.4 2718 2718.2 2719 2721 2722 2723 2724 2725 2726 2727 2728 2729 2730 2731 2733','Convert days to seconds before forming Y. Use the unrounded X and Y in both square roots.',
         rounded(RT/10**10,'2.348'),rounded(denom*10**6,'1.131'),rounded(Y0/10**16,'2.0757'),
         *(rounded(val,target) for C,Xt,at,Nt in [(1,'200','9.8','2.11'),(R('2.5'),'80','6.2','3.34')]
           for val,target in [(X0/C,Xt),(sqrt(X0/(C*Y0))*10**8,at),(sqrt(C*Y0**3/X0)/10**23,Nt)]))
    def fit(points):
        mat=s.Matrix([[1,x] for x,y in points])
        return (mat.T*mat).inv()*mat.T*s.Matrix([y for x,y in points])
    rows=[(R(i,10000),R(j,100000)) for i,j in zip([0,24,33,53,66,105,211],[1016,1023,1025,1029,1033,1044,1074])]
    I,S=fit(rows)
    printed('1991 1994 1995 1996 1998 2543 2649 2652 2653 2789 2790 2791 2792 2793 2794','Recompute both regressions from seven rows. Fixing the intercept gives 2.67, freeing it gives 2.70. Retain the historical 2.9 separately.',
            rounded(sum(i*(j/rows[0][1]-1) for i,j in rows)/sum(i*i for i,j in rows),'2.67'),
            rounded(I,'.010156'),rounded(S,'.02744'),rounded(S/I,'2.70'))
    from pathlib import Path
    raw=Path(__file__).with_name('ch37').joinpath('ep3710_drops.py').read_text().split('R = """')[1].split('"""')[0]
    drops=[tuple(map(R,line.split())) for line in raw.splitlines()]
    def charge(data):
        q0,b0=fit([(xx,yy**R(2,3)) for xx,yy,_ in data])
        return q0**R(3,2),b0/q0
    val,sl=charge(drops)
    avg=sum(i[2] for i in drops)/25
    test('2032 2032.2 2033 2034 2036 2049 2051 2052 2052.2 2055 2058 2063 2064 2068 2073 2074 2074.2 2074.3','Balance drag and buoyant weight. The inferred charge scales with radius cubed. Regress the two-thirds power on the mean-free-path ratio, then apply both corrections to the mean printed charge.',
         6*pi*h*a*(2*a*a*d*g/(9*h))-4*pi*a**3*d*g/3,
         (sqrt(1+x))**3-(1+x)**R(3,2),
         rounded(val,'4.893'),rounded(sl,'.837'),rounded(avg*R('.9994')*R('.9986'),'4.891'),
         rounded(9655*3/R('4891'),'5.922'))
    test('2654 2655 2656 2657 2797 2798 2799 2800 2804 2806 2806.2 2808 2809','Fit the transformed first and twenty-third rows again with the second charge increased by 0.3 percent.',
         rounded(R('.1686')/R('.0735'),'2.294'),
         *(rounded(val,goal) for fac,targets in [(1,['4.906','.794']),(R('1.003'),['4.926','.765'])]
           for val,goal in zip(charge([drops[0],(drops[22][0],drops[22][1]*fac,0)]),targets)))
    slip=a*(U/r+phi*X)/2
    tr=stress(slip,h*a*phi)*X/r
    test('2587 2588 2589 2590 2592 2593 2594 2669 2670 2670.2 2671 2672 2672.2 2673 2674 2677 2680 2681 2683 2684 2685 2687 2688 2689 2692 2693','Test the slip field directly. On the sphere its normal velocity matches and traction is purely normal. Homogeneous differences therefore have zero boundary work, so the same dissipation argument gives uniqueness.',
         *stokes(slip,h*a*phi),reduce(((slip-U).dot(X)).subs(a,r)),
         *(reduce(F.subs(a,r)) for F in tr+3*h*X*phi),4*pi*a**2/3*3*h/a-4*pi*h*a)
    test('2598 2602 2694 2694.2 2695 2696 2697 2700 2702 2709 2711','Count both orientations of the adjacent pairs. The common innovation has covariance θ in units of the innovation variance.',
         n*x+2*(n-1)*q*x-(n*(1+2*q)*x-2*q*x),1+2*R(-1,2),((1+t)**2-1-t*t)/2/(1+t*t)-t/(1+t*t))
    test('2612 2613 2616 2621 2736 2739 2741 2741.2','The generalized force is voltage and the friction is resistance. Use one megohm in SI units.',
         -(-v*q).diff(q)-v,rounded(2*R('1.381e-23')*290/10**6*10**27,'8.0'))
    test('2818 2819 2820 2821 2827 2828 2840','Return to the empirical cubic relation and solve the variance for the count per mole.',
         (21/R('.7'))**3-27000,(t*r*k/(3*pi*h*a))/(2*t*r*k/(n*6*pi*h*a))-n)
