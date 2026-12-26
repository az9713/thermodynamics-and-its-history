"""Chapter 22. Maxwell on collisions, viscosity and heat conduction."""
import sympy as s
from phase9_steps import R,rounded


def ch22(case,given):
    def test(refs,note,*checks):
        case(22,refs,note,*checks)
    def printed(refs,note,*checks):
        case(22,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    test('62 65 66 67 67.2 68 68.2 69 70 72','In the center-of-mass frame substitute the two momentum magnitudes into twice the kinetic energy. Positive masses permit cancellation. The nontrivial elastic branch reverses the relative velocity.',
         m*(p/m)**2+n*(p/n)**2-p*p*(1/m+1/n),
         (p*p-q*q)-(p-q)*(p+q),(-p/m-p/n)+(p/m+p/n))
    radius=r*s.sin(t/2)
    test('80 87 88 89 89.2 99 100 2687','Differentiate the impact radius. Divide the annulus area by the impact disk area and integrate the resulting half-sine density over the full angular interval.',
         s.trigsimp(2*radius*radius.diff(t)/r**2-s.sin(t)/2),
         s.integrate(s.sin(t)/2,(t,0,pi))-1)
    norm=x*x+y*y+z*z
    H=s.Function('H')
    gauss=lambda x: exp(-x*x/a**2)/(a*sqrt(pi))
    test('8 126 128 129 135 136 137 139 140 142 146 146.2 152 153 154 155 156 157 168 169 2532 2536 2537 2658 2659','Differentiate log isotropy with respect to independent coordinates. The common derivative ratio must be constant. The resulting quadratic logarithm yields a Gaussian, with negative quadratic coefficient by integrability.',
         H(norm).diff(x)/x-H(norm).diff(y)/y,(b-c*x*x).diff(x)+2*c*x,
         gauss(x)*gauss(y)*gauss(z)-exp(-norm/a**2)/(a*sqrt(pi))**3,
         s.trigsimp((r*s.cos(t))**2+(r*s.sin(t))**2-r*r))
    def moment(j):
        return 2*a**j*s.gamma(R(j+3,2))/sqrt(pi)
    test('186 188.2 191 193 194.2 195 196 522 522.2 2485 2486 2543 2680','Set u equal to squared speed over squared modulus. The normalized radial moment of order j is 2αʲΓ((j+3)/2)/√π. Evaluate the first four relevant moments.',
         (a*sqrt(u))**3*(a*sqrt(u)).diff(u)-a**4*u/2,
         moment(0)-1,moment(1)-2*a/sqrt(pi),moment(2)-3*a**2/2,moment(-1)-2/(sqrt(pi)*a))
    sigma=a*a+b*b
    A=1/a**2+1/b**2
    test('207 208 214 217 221 318 319 320 321 413 428 429 430 492 493 495 500 501',
         'Convolve two component densities by completing the square. The normalization is that of a Gaussian with summed squared moduli. For equal moduli the relative mean is √2 times the single mean.',
         -x*x/a**2-(x-y)**2/b**2+A*(x-y/(A*b*b))**2+y*y/sigma,
         sqrt(pi/A)/(pi*a*b)-1/sqrt(pi*sigma),2*sqrt(sigma)/sqrt(pi)-sqrt(4*a*a/pi+4*b*b/pi),
         sqrt(sigma.subs(b,a))-sqrt(2)*a,
         # Unit scale, u/v ratio between zero and one. Integrate v via Γ(7/2), then set y=x/√(1+x²).
         16*s.gamma(R(7,2))/pi*s.integrate(y**2-2*y**4/3,(y,0,1/sqrt(2)))-2*sqrt(2/pi))
    center=(m*m*u*u+n*n*v*v+2*m*n*d)/(m+n)**2
    rel=u*u+v*v-2*d
    U=center+n*n*rel/(m+n)**2
    V=center+m*m*rel/(m+n)**2
    factor=(m-n)**2/(m+n)**2
    test('226 227 230 231 234 235 236 237 238 239 243 243.2 246 251 253 257 259 261 262 262.2 262.3 266 267 269 270 271 277 278 279 285 286 287 289 290 291 292','After isotropic scattering the centered cross term averages to zero. Use the incoming dot product d until averaging it away. The difference contracts by a factor below one since the denominator exceeds the numerator by 4PQ.',
         m*U-n*V-(m-n)*(center-m*n*rel/(m+n)**2),
         (m*U-n*V).subs(d,0)-factor*(m*u*u-n*v*v),
         (m+n)**2-(m-n)**2-4*m*n,factor.subs(m,n),factor.subs(m,2*n)-R(1,9),
         m**3+m*n*n-2*m*m*n-m*(m-n)**2,2*m*n*n-n**3-m*m*n+n*(m-n)**2)
    test('54 301 302 303 308 316 324 333 334 336 337 378 441 442 443 445 447 448 449 450 451 452 453 454 455 455.2 455.3 459 460 460.2 463 469 470 472 473 486 487 488 489 2496 2549 2618 2619 2683 2699 2705 2706',
         'Solve the constant hazard law. A uniform direction cosine gives the mean relative speed by integrating the square root. Use both signs of u−v. Fixed equal speeds give 4/3 while a Maxwell mixture gives √2.',
         (n*exp(-w*x)).diff(x)+w*n*exp(-w*x),s.integrate(w*exp(-w*x),(x,0,s.oo))-1,
         (-2*(a-b*x)**R(3,2)/(3*b)).diff(x)-sqrt(a-b*x),
         ((u+v)**3-(v-u)**3)/(6*u*v)-v-u*u/(3*v),
         ((u+v)**3-(u-v)**3)/(6*u*v)-u-v*v/(3*u),
         s.integrate(sqrt(2*t)/2,(t,0,2))-R(4,3),rounded(sqrt(2),'1.4142'),rounded(R(4,3),'1.3333'))
    test('338 340 341 343 345 351 351.2 353 353.2 354 355 355.2 356 357 368 371 516 524 524.2 525 2501 2502 2557 2558 2559 2920','The one-sided flux of squared normal speeds doubles on reflection. Equal energy fixes the inverse square root mass dependence of speeds and the opposed flow ratio.',
         2*s.integrate(x*x*gauss(x),(x,0,s.oo))-a*a/2,m*n*moment(2)/3-m*n*a*a/2,
         m*(b*sqrt(n/m))**2-n*b*b,sqrt(m/n)-b/(b*sqrt(n/m)))
    test('514','The differential stopping probability is minus the derivative of the survival function. The printed equality is first order in dn.',exp(-n).diff(n)+exp(-n))
    printed('27 28 528 529','The printed reciprocal and decimal descriptions of the path differ by 0.418 percent. The source gives both.',1/R('.00000256')-390625,rounded(R(390625,389000),'1.00418'))
    printed('530 534 535 536 537 538 539 540','Use β=1.634. Conversion of the path and of the gradient cancel. Gravity cancels on converting pressure from pounds force. The inverse coefficient differs from the printed 40000.',
            rounded(4*772*522*400000/(3*R('1.634')*2116*1505),'41303'))
    test('559 563 567 574 577 577.2 578 580 583 584 585 2734','Square the projected sum and average independent symmetric signs to cancel all mixed terms. This validates a second-moment equality, conditional on the assumptions.',
         sum((a*i*x+b*j*y+c*k*z)**2 for i in (-1,1) for j in (-1,1) for k in (-1,1))/8-a*a*x*x-b*b*y*y-c*c*z*z,
         x+y-z-w-((x-z)-(w-y)),s.integrate(gauss(x),(x,0,s.oo))-R(1,2))
    X=s.Matrix([x,y,z])
    Y=s.Matrix([a,b,c])
    Z=s.Matrix([u,v,w])
    test('587 592 600 600.2 600.3 600.4 606 608 609 610 611 611.2 613 614 615 617 621 622 623 627 628 629 630 631 632 633 634 635 636 637 638 2713','Project the contact velocities by the scalar triple product. Translation and rotation each contribute a diagonal kinetic term. Sum the linear and quadratic impulse changes, choose the nonzero energy root and rescale by square roots of inertia.',
         X.cross(Y).dot(Z)-X.dot(Y.cross(Z)),*((X-Y).cross(Z)+Y.cross(Z)-X.cross(Z)),
         m*((x-j*y/m)**2-x*x)/2+j*x*y-j*j*y*y/(2*m),
         -2*a*a/k+k*(2*a/k)**2/2,a-(2*a/k)*k+a,
         sqrt(m)*(x-j*y/m)-(sqrt(m)*x-j*y/sqrt(m)))
    # A symbolic two-coordinate section in the normal and transverse basis.
    B=s.Matrix([[a,b],[b,c]])
    N=s.Matrix([1,0])
    J=s.eye(2)-2*N*N.T
    Rho=s.diag(x,y)
    contact=s.Matrix([p,q])
    impulse=Rho.inv()*contact
    norm2=contact.dot(impulse)
    U0=Rho**R(-1,2)*contact/sqrt(norm2)
    motion=s.Matrix([f,g])
    post=motion-2*impulse*contact.dot(motion)/norm2
    test('649 650 657 657.2 657.3 657.4 660 661 664 665 666 670 674 675 690 693 694 697 703 714 2668','Use the normal and a transverse direction as a basis. Reflection negates the mixed covariance and leaves the diagonal fixed. Invariance requires every transverse covariance to vanish, making the normal an eigenvector. For diagonal covariance the entries then agree wherever the normal has support.',
         *(J*B*J-s.Matrix([[a,-b],[-b,c]])),*(J*B*J*N-B*N+2*(B*N-N*N.T*B*N)),
         *(Rho**R(1,2)*post-(s.eye(2)-2*U0*U0.T)*Rho**R(1,2)*motion),
         *X.cross(c*X))
    beta=lambda g:2/(3*(g-1))
    test('13 14 15 724 725 729.2 730 731 733 735 739 740 742 743 745 746 747 751 756 757 761 2508 2562 2621 2745 2961 2963 2965','Six equal quadratic terms give twice the translational energy. Add pressure work to cᵥ at constant pressure, then invert the ratio. The two reported ratios imply different β.',
         (3*b*k/2+k)/(3*b*k/2)-1-2/(3*b),beta(R(4,3))-2,
         rounded(beta(R('1.408')),'1.6340'),rounded(beta(R('1.409')),'1.6300'))
    nu=R('.116')**2
    test('7 33 768 771 772 776 779 782 2519 2566 2568','The shear gradient of the linear velocity profile is its slope. Divide by density and square the reported root in inch units.',(a+b*z).diff(z)-b,nu-R('.013456'))
    inner=s.integrate(z+x,(x,0,n*l-z))
    test('16 809 827 836 844 845 851 852 852.2 855 861 862 863 864 865 866 872 873 879 882 883 883.2 884 885 890 2757','Use the opposite signs of the two heights. Integrate their sum over the triangular region and average the remaining n² factor with the flight density. Number density cancels against inverse mean path.',
         m*(a+b*z)-m*(a-b*x)-m*b*(z+x),inner-(n*n*l*l-z*z)/2,
         s.integrate(inner,(z,0,n*l))*v/(2*n*l*l)-n*n*l*v/6,
         s.integrate(n*n*exp(-n),(n,0,s.oo))-2,
         (m*n*v/3)/(sqrt(2)*pi*r*r*n)-m*v/(3*sqrt(2)*pi*r*r),
         sqrt(moment(2))/moment(1)-sqrt(3*pi/8))
    path=3*nu/18060
    printed('30 893 894 896 898 899 900 901 902 908 910 913 915 916 917 917.2 919 919.2 920 921 922 923 924 925 926 927 931 931.2 934 936 2608 2609 2609.2 2611 2614 2615 2615.2 2616 2617 2944 2957 2958 2967 2968 2969 2973','Restore the one-third from the integral. Recompute reciprocal paths using 1505 ft/s and separately the full mean implied by 930. Omitting the third triples the reciprocal.',
            rounded(R('.0254')/447000*10**8,'5.682'),1505*12-18060,rounded(path*10**6,'2.2352'),
            rounded(1/path,'447384'),rounded(930*sqrt(8/pi)*12/(3*nu),'441161'),
            rounded(930*sqrt(8/pi),'1484.07'),rounded(path/3*10**7,'7.4507'),rounded(3/path,'1342152'))
    disk=s.integrate(2*pi*x**3,(x,0,r))
    rate=k+n*disk*m/(2*i*b)
    test('940 944 944.2 948 951 953 955 955.2 956 957 960 962 1090 1095 1096 1097 1098 1100 1103 1106 1107 1108 1109 1110 1112 2800','Integrate torque over rings. Divide by twice the moment of inertia for the added decay rate. Multiply by period and divide by ln 10 to convert the log decrement. The five least squares abscissae have zero sum and squared sum ten.',
         disk-pi*r**4/2,2*i*b*(rate-k)-n*disk*m,
         rate-rate.subs(b,y)-n*disk*m/(2*i)*(1/b-1/y),
         ((rate-k)*t/ln(10)).subs({m:u*(1+t/461)*(1+x),b:b-f})-n*disk*(u/461)*(461+t)*(1+x)*t/(2*i*(b-f)*ln(10)),
         sum(range(-2,3)),sum(j*j for j in range(-2,3))-10)
    xx,yy=s.cosh(u)*s.cos(v),s.sinh(u)*s.sin(v)
    vel=1-2*v/pi
    test('973 975 976 977 978 979 982 986 987 988 991 993 995 996 997 1002 1003 1004 1005 1011 1011.2 1014 1015 1016 1017 1018 1020 1021 1022 1024 1025 1026 1026.2 1027 1027.2 1029 1030 1033 1035 1036 1039 1045 1048 1049 2784','Verify the focal distances by squaring. The Cauchy–Riemann identities make the two coordinate functions harmonic in the regular inverse chart. On the upper sheet the angle lies between 0 and π. The potential uses sinh u plus cosh u equal to exp u.',
         xx.diff(u)-yy.diff(v),xx.diff(v)+yy.diff(u),
         *(s.trigsimp(s.expand_trig((xx+t0)**2+yy**2-(s.cosh(u)+t0*s.cos(v))**2)) for t0 in [-1,1]),
         vel.subs(v,0)-1,vel.subs(v,pi)+1,vel.subs(v,pi/2),
         (s.sinh(u)+s.cosh(u)-exp(u)).rewrite(exp))
    conv=R('64.79891')/R('25.4')
    law=lambda t:R('.00001492')*(461+t)
    met=lambda t:R('.01878')*(1+R('.00365')*t)
    printed('21 23 1068 1070 1071 1072 1073 1074 1075 1076 1077 1078 1081 1306 1475 1495 1590 1590.2 1591 1592 1593 1603 2046 2047',
            'The unit change requires grain/pound in the compensating product. At 62 F the stated slope yields 0.00780316, compared with 0.007802 quoted. At 60 F it yields 0.00777332, compared with 0.007763.',
            R(7000,12*60)*12*60/7000-1,rounded(conv,'2.55114'),
            rounded(R('.007802')*conv,'.019904'),rounded(met(R(50,3)),'.01992'),
            law(62)-R('.00780316'),law(60)-R('.00777332'),law(0)-R('.00687812'),
            12*R('.007802')-R('.093624'),R('25.4')*12/1000-R('.3048'))
    freq=-l+s.I*n
    sig=p+s.I*q
    profile=s.sinh(y*x)/s.sinh(b*x)
    coeff=[s.expand((freq**(j+1))*s.bernoulli(2*j)/s.factorial(2*j)).as_real_imag()[1]/n for j in range(5)]
    printed('1125 1127 1128 1129 1130 1131 1132 1134 1135 1136 1139 1140 1141 1145 1146 1146.2 1148 1150 1154 1155 1156 1160 1161 1162 1164 1165 1165.2 1168 2603 2604 2789 2790 2791',
            'The separated field has curvature σ² times itself. The real part of the temporal exponent is negative, fixing the sign of p²−q². Expand coth using Bernoulli numbers and take the imaginary part termwise.',
            profile.diff(y,2)-x*x*profile,profile.subs(y,0),profile.subs(y,b)-1,
            (sig**2).expand()-p*p+q*q-2*s.I*p*q,s.re(freq)+l,
            s.im(freq*sig)-n*p+l*q,s.re(freq*sig)+l*p+n*q,
            coeff[0]-1,coeff[1]+l/6,coeff[2]-(n*n-3*l*l)/720,
            coeff[3]-R(2,3)*(n*n*l-l**3)/5040,
            coeff[4]-(-3*n**4+30*n*n*l*l-15*l**4)/s.factorial(10))
    cn=sqrt(R('.24866')*720)
    C=36*cn/pi
    L=6*R('.00508')/C
    def response(decay):
        ss=-decay+s.I*pi/36
        root=sqrt(C*ss/4)
        return R(str(s.im((ss*root/s.tanh(root)).evalf(25))*36/pi.evalf(25)))
    printed('1180 1183 1185 1186 1189 3017 3018','Use the third and second terms to recover c and l. Compare the two quartic coefficients to the closed hyperbolic expression for the same data.',
            rounded(C,'153.3'),rounded(L*10000,'1.99'),rounded(cn,'13.38'),
            rounded(R(7,16)*cn**4/s.factorial(10),'.00386'),
            rounded(-3*cn**4/s.factorial(10),'-.0265'),rounded(response(L),'1.2204'))
    rad=R('5.28')
    heights=list(map(R,['1','.5','.683','.425','.1847']))
    thickness=[R('.114')]*2+[R('.038')]*3
    def edge(gap,width):
        B=gap+width
        return 4*rad**3*B*ln(2*s.cos(pi*width/(2*B)))
    test('1205 1206 1207 1209 1210 1212 1213 1214 1215 1218 1219 1222 1223 1223.2 1224 1225 1230 1232 1233 1234 1237 1240 1242 1243 1244 1245 1250 1251 1252 1253 1254 1254.2 1255 1264 1267 1267.2 1269 1271 1272 1284 1285 1296 1297 2601 2980','Use logarithmic polar coordinates and the half-angle complement at the strip boundary. The first two settings have three touching disks. The rim term is the first-order change in the polar area integral.',
         s.trigsimp(s.cos(pi*(1-w)/2)-s.sin(pi*w/2)),disk.diff(r)-2*pi*r**3,
         rounded(disk.subs(r,rad),'1220.83'),
         *(rounded(edge(u0,v0),target) for u0,v0,target in zip(heights,thickness,['446.13','234.99','292.80','186.69','86.12'])),
         rounded(edge(1,R('.038')),'422.62'),rounded(edge(R('.5'),R('.038')),'217.61'))
    tableQ=list(map(R,['.003815','.007398','.015110','.022448','.047640']))
    whole=list(map(R,['1558.9','1347.8','1405.75','1299.5','1198.9']))
    measured=[nn*aa/(2*175337*gap*ln(10)) for nn,aa,gap in zip([2,2,6,6,6],whole,heights)]
    printed('49 1309 1310 1311 1328 1396','With the stated inertia the second setting gives a ratio of 1.108. The other four agree with 1/1.012 within 0.0006. Inverting the uncorrected disk term gives radius 5.159.',
            rounded(tableQ[1]/measured[1],'1.108'),rounded((2*R('1112.8')/pi)**R(1,4),'5.159'))
    assert all(abs(tableQ[i0]/measured[i0]-1/R('1.012'))<R('.0006') for i0 in (0,2,3,4))
    test('1346 1347 1348 1349 1355 1358 1359 1361 1369 2583','Express each wall resistance as a slip length over viscosity. Propagate the reported forty percent probable error and compare fitted slopes.',
         f*(1/x+1/y+a/m)-f*(a+m/x+m/y)/m,rounded(R('.0027')*R('.4'),'.0011'),
         rounded(R('.000015419')/R('.00001492'),'1.0334'))
    import ast
    from pathlib import Path
    data={}
    for node in ast.parse(Path(__file__).with_name('ch22').joinpath('ep226_lecture.py').read_text()).body:
        if isinstance(node,ast.Assign) and getattr(node.targets[0],'id','') in ('ROWS','T4'):
            data[node.targets[0].id]=ast.literal_eval(node.value)
    design=[]
    obs=[]
    for count,idx,coef,group,reading,reported in data['ROWS']:
        row=[R(str(coef)),count if group=='K1' else 0,count if group=='K2' else 0]
        design.append(row)
        obs.append(R(str(reading)))
        assert abs(sum(j0*k0 for j0,k0 in zip(row,map(R,['.00001510','.0000439','.0000524'])))/R(str(reported))-1)<R('.0007')
    mat=s.Matrix(design)
    slope=((mat.T*mat).inv()*mat.T*s.Matrix(obs))[0]
    printed('1413 1430 1431 1432 1433 1434 1435 1436 1437 1438 1439 1440 1441 1443','Rebuild all eight aggregate equations. The printed coefficients reproduce the calculated column within 0.07 percent. Solve exact unweighted normal equations for an independent slope.',
            rounded(slope*100000,'1.5021'),sum(sum(row[1:]) for row in design)-40)
    obs={}
    for no,T,P,period,calc,reading,diff in data['T4']:
        T,P,period,calc,reading=map(lambda item:R(str(item)),[T,P,period,calc,reading])
        adj=R('.0000157' if P<1 else '.000157' if P<10 else '.000486' if P<27 else '.00058')
        obs[no]=(reading/period-R('.0000524'))/(tableQ[-1]*(1-adj)*T)
        assert (reading-calc)*10**5==(298 if no==80 else diff)
    test('1453 1531 1532 1533 1547 1549 1552 1553','Solve each Table IV row for the slope after subtracting the suspension decrement. Use the appropriate pressures for each pair of experiments and divide logarithms of ratios.',
         rounded(max(obs.values())/min(obs.values()),'1.0278'),rounded(obs[75]/obs[77],'1.0042'),
         rounded(ln(obs[80]/obs[65])/ln(R('.56')/R('25.58')),'-.0072'),
         rounded(ln(obs[75]/obs[77])/ln(R('29.90')/R('.50')),'.0010'))
    test('1557 1581 1613 1614 1627 1629 1649 1652 1653 1654 1655 1655.2 1659','An inverse-density path cancels density in viscosity. Compare the pendulum result, viscosity in metre units and the reconstructed path using cm/s then converting centimetres to millimetres.',
         (x*(l/x)*v/3).diff(x),rounded(R('.00417')/R('.007802'),'.5345'),
         rounded(met(18),'.020014'),R('.036')/R('.020')-R('1.8'),
         rounded(10*3*R('.0003')*770/(100*480),'.000144'))
    test('1666 1671 1682','Two measured viscosity ratios at distinct pressures determine the exponent via logarithms.',rounded(ln(R(236,332))/ln(R('251.1')/R('757.5')),'.31'))
    # Use scalar velocity u(x) to avoid confusing molecular speed and the gas flow.
    U=s.Function('U')(x)
    speed=u*sqrt(t/v)
    test('52 1694 1699 1707 1719 1726 1727 1729 1730 1731 1732 1736 1741 1747 1748 1752 1753 1754 1757 1759 1766 2641 2844','The collision inverse path scales with number density. Differentiate the square-root speed and verify the constant-flux cubic. Evaluate the cgs-independent numerical prefactor with the printed specific heat and reference density.',
         ((m/(n*e))*(u+d/2+q*e*s.cos(t)/10)).subs({q:0,d:0})-m*u/(n*e),
         (3/(4*pi*r*r*n))*n/m-3/(4*pi*r*r*m),
         speed**2*speed.diff(t)-u**3*sqrt(t/v)/(2*v),
         (3*c*x+d)**R(2,3)*((3*c*x+d)**R(1,3)).diff(x)-c,
         rounded(R(5,12)*485,'202.1'),rounded(R('202.1')*R('.21803'),'44.06'),
         rounded(R('44.06')/4,'11'))
    test('1782 1784 1785 1790 1793 1794 1799 1807 1810 1815 1817','Substitute Nℓ=N₀ε before applying the product rule. Differentiating speed times energy produces three equal contributions. Differentiating only energy leaves two.',
         -(k*m*n*e*U**3/2).diff(x)/3+k*m*n*e*U**2*U.diff(x)/2,
         -(k*m*U**2/2).diff(x)*U*n*e/3+k*m*n*e*U**2*U.diff(x)/3,
         (m*n*e*U).diff(x)-m*n*e*U.diff(x))
    test('1863 1865 1872 1874 1875 1876 1877 1881 1882 1884 1884.2 1885 1886 1894 1895 1902 1903 1917 2855','Transform one coordinate into center velocity and relative velocity. The Jacobian is −1 in each coordinate and its inverse cancels it. An orthogonal scattering rotation preserves relative length, energy and volume.',
         m*(w+n*x/(m+n))+n*(w-m*x/(m+n))-(m+n)*w,
         m*(w+n*x/(m+n))**2+n*(w-m*x/(m+n))**2-(m+n)*w*w-m*n*x*x/(m+n),
         s.Matrix([(m*u+n*v)/(m+n),u-v]).jacobian([u,v]).det()+1,
         s.trigsimp(s.Matrix([[s.cos(t),-s.sin(t)],[s.sin(t),s.cos(t)]]).det()-1))
    test('1922 1929 1930 1931 1932 1933 1934 1935 1936 1937 1938 1943 1944 1944.2 1944.3 1945 1945.2 1948 1955 1960 1961 1962 1962.2 2323 2883 2884','Take logarithms of detailed balance. An infinitesimal rotation has generator n cross relative velocity. The two energy changes cancel after mass weighting. Varying the independent squared speeds forces both log slopes to be constant multiples of mass.',
         X.dot(Z.cross(X-Y))-Y.dot(Z.cross(X-Y)),
         n*(-c*m*x).diff(x)-m*(-c*n*y).diff(y),
         -c*m*(x+n*d)-c*n*(y-m*d)+c*(m*x+n*y))
    normal4=2*s.integrate(x**4*gauss(x),(x,0,s.oo))
    test('1983 1984 1990 1992 1994 1994.2 1997 1998 2020 2344 2344.2 2345 2345.2 2346 2346.2 2360','Integrate the normalized Gaussian independently in each axis. The fourth moment is three times the product of two second moments. Equal translational energy then gives equal pressure per molecule.',
         (1/(sqrt(pi)*a))**3*pi**R(3,2)*a**3-1,
         normal4-3*(a*a/2)**2,normal4+2*(a*a/2)**2-5*a**4/4,
         gauss(x)*gauss(y)*gauss(z)-exp(-norm/a**2)/(a**3*pi**R(3,2)))
    response0=e*b*u+c*exp(-t/u)
    stress=lambda a,b,c:k/(a**3*b*c)
    test('2022 2025 2027 2029 2032 2066 2068 2073 2074 2075 2077 2078 2080 2081 2083 2084','Verify the stress response to a constant strain rate. In the collisionless rectangular box each component scales inversely with its side, and pressure also includes inverse volume. Linearize volume-preserving shear and uniform compression.',
         response0.diff(t)-e*b+response0/u,
         (stress(1+x,1-x,1)-stress(1-x,1+x,1)).diff(x).subs(x,0)+4*k,
         stress(x,x,x).diff(x).subs(x,1)+5*k,(x**3).diff(x).subs(x,1)-3,
         1+R(2,3)-R(5,3))
    visc=R('.0936')
    p0=477360000
    printed('19 20 45 46 2110 2975 2976 2977','The stationary strain solution has coefficient pT. Divide the stated pressure by viscosity without rounding. The resulting 5.10 billion per second is 900000 above the alternative printed denominator.',
            p0/visc-5100000000,p0/visc-5099100000-900000)
    given(22,'55','The modern viscosity is a supplied comparison value. Independently divide the cited speed by the mean path in SI units to recover the collision frequency.',
          rounded(R('458.94')/R('6.6317e-8')/10**9,'6.9204'))
    expo=(n+3)/(2*(n-1))
    invert=(2*x+3)/(2*x-1)
    test('2088 2089 2090 2091 2099 2111 2112 2113 2115 2121 2125 2132 2135 2136 2138 2640 2992 2994 2995',
         'Scale the impact parameter and its differential by the same speed power. Invert the resulting temperature exponent and differentiate the inverse at unity. A temperature-independent collision rate requires n=5 in this model.',
         expo-1+(n-5)/(2*(n-1)),invert.subs(x,expo)-n,invert.diff(x).subs(x,1)+8,
         expo.subs(n,5)-1,expo.subs(n,3)-R(3,2),expo.subs(n,7)-R(5,6),
         rounded(invert.subs(x,R('1.0023')),'4.98'))
    import mpmath as mp
    # AGM for the elliptic integral, with Gauss–Legendre quadrature.
    with mp.workdps(32):
        def angle(phi):
            return mp.pi/2*(1-mp.sqrt(abs(mp.cos(2*phi)))/mp.agm(1,mp.cos(phi)))
        def integrand(phi,i):
            return (mp.sin(i*angle(phi))/mp.sin(2*phi))**2
        def area(i):
            integral=mp.quadgl(lambda phi:integrand(phi,i),[0,mp.pi/4],maxdegree=5)
            return R(str(integral*4*mp.sqrt(2)*mp.pi/i**2))
        collision=ast.parse(Path(__file__).with_name('ch22').joinpath('ep228_proof.py').read_text())
        rows=next(ast.literal_eval(o.value) for o in collision.body if isinstance(o,ast.Assign) and getattr(o.targets[0],'id','')=='printed')
        trap=0
        pre=prev=0
        bad=[]
        for deg,impact,apse,(dd,mm),c1,c2 in rows:
            phi=mp.radians(deg)
            if deg==45:
                assert abs(1000/mp.sqrt(2)-apse)<1 and impact==0
            else:
                measured=1000*mp.sqrt(mp.cot(2*phi))
                assert abs(measured-impact)<1 and abs(measured/mp.sqrt(1-mp.tan(phi)**2)-apse)<1
            if abs(mp.degrees(angle(phi))*60-60*dd-mm)>1 or max(abs(integrand(phi,i)-j0) for i,j0 in [(1,c1),(2,c2)])>.002:
                bad.append(deg)
            trap+=(pre+c2)*(phi-prev)/2
            pre,prev=c2,phi
        assert bad==[10,35]
        printed('2139 2140 2141 2141.2 2151 2151.2 2152 2152.2 2153 2154 2155 2157 2158 2162 2164 2173 2174 2177 2181 2186 2187 2188 2189 2190 2191 2195 2196 2623','Substitute the turning radius and transform the angular integral. Evaluate the complete elliptic integral by the arithmetic-geometric mean. Independent Gauss–Legendre quadrature gives the two coefficients. Printed trapezoids use the original cells at 10° and 35°.',
                1-(1-x*x)-(1-x*x)**2/(4*((1-x*x)/(2*x))**2),
                rounded(R(str(mp.degrees(angle(mp.radians(10))))),'2.08695'),
                rounded(area(1),'2.6511'),rounded(area(2),'1.3703'),
                rounded(R(str(trap*mp.pi*mp.sqrt(2))),'1.282'))
    width=R('.57')/R('.0254')
    D=ln(10)*width**2/(5000*pi*pi)
    mode=s.cos(n*pi*x/a)*exp(-n*n*pi*pi*d*t/a**2)
    def far(j0):
        import math
        return R(str(.1+math.fsum(2*math.sin(i*math.pi/10)*(-1)**i*10**(-i*i*j0/10)/(i*math.pi) for i in range(1,31))))
    printed('2212 2213 2214 2215 2217 2218 2220 2221 2223 2228 2234 2234.2 2236 2237 2248 2249 2627 2629','Check a reflecting cosine mode and obtain its initial coefficient by integrating over the first tenth. Evaluate thirty modes at the far end. The values differ from the two historical fractions.',
            mode.diff(t)-d*mode.diff(x,2),mode.diff(x).subs(x,0),
            2/a*s.integrate(s.cos(n*pi*x/a),(x,0,a/10))-2*s.sin(n*pi/10)/(n*pi),
            rounded(width,'22.44'),rounded(D,'.0235'),rounded(ln(10)/10,'.2303'),
            rounded(far(1)*100000,'3'),rounded(far(12),'.0876'))
    gas=R('918.6')**2/R('274.6')
    cv=gas/R('.409')
    test('2209 2262 2263 2267 2268 2269 2271 2272 2275 2277 2278 2279 2282 2283 2284 2285 2287 2289 2294 2297 2328','Eliminate the relaxation rate and use β=2/[3(γ−1)]. The resulting conductivity is five thirds of viscosity times specific heat at fixed volume.',
         (R(5,6)*beta(g)/(p/(3*r*m))*p*p/(r*r*t))-5*m*p/(3*r*t*(g-1)),
         1/(3*r*(p/(3*r*m)))-m/p,rounded(R(5,3)*visc*cv,'1172.07'),R(2344,2)-1172)
    P=s.Function('P')(x)
    rho=s.Function('rho')(x)
    test('2337 2342 2347 2348 2350 2351 2352 2353 2353.2 2355 2367 2372 2373 2374 2375 2599',
         'Contract the Gaussian fourth moments in the energy flux. Expand the pressure derivative before applying the ideal gas law. Substituting hydrostatic pressure gives the difference between the two force terms.',
         3*(p/r)**2+2*(p/r)**2-5*p*p/r**2,
         (5*P**2/rho).diff(x)-5*P/rho*P.diff(x)-5*P**2/rho*(P.diff(x)/P-rho.diff(x)/rho),
         (P/(rho*r)).diff(x)*r*rho/P-P.diff(x)/P+rho.diff(x)/rho,
         -2*p/r*(-g*r)+2*b*p/r*(-g*r)+2*(b-1)*p*g)
    betaAir=beta(R('1.409'))
    gradient=R('32.174')/gas*1000/R('.3048')
    test('2390 2391 2392 2395 2399 2400 2403 2404 2417 2422 2423 2429 2996 2999 3000 3002 3003 3023 3026','Add the two relative changes to recover the pressure exponent. Compare the adiabatic and proposed stationary gradients in K/km. The latter vanishes for β=1 but is positive for air, contradicting universality.',
         1+2/(3*b)-(2+3*b)/(3*b),1+2/(3*beta(g))-g,
         rounded(gas,'3072.9'),rounded(betaAir,'1.630'),
         rounded(2*gradient/(3*betaAir+2),'9.97'),rounded(2*(betaAir-1)*gradient/(5*betaAir),'5.31'))
    test('2432 2433 2434 2435 2436 2437 2439 2441 2442 2443 2444 2445 2446 2448 2451 2482 2904','A uniform direction cosine has fourth moment 1/5. Expand the square of the speed squared to fix the mixed moment at 1/15. Radial variance gives the bound 9/5, ruling out unity. The Gaussian gives three.',
         s.integrate(x**4/2,(x,-1,1))-R(1,5),(1-R(3,5))/6-R(1,15),
         R(1,5)/R(1,3)**2-R(9,5),normal4/(a*a/2)**2-3,(1+R(2,3))*r*p*p/n-5*r*p*p/(3*n))
    test('2455 2456 2915','Apply the directional derivative along the force vector to the energy current.',sum(j0*(x*norm).diff(i0) for i0,j0 in zip(X,Y))-2*x*X.dot(Y)-a*norm)
    test('2470','Evaluate the modulus ratio and differentiate with respect to Poisson’s ratio.',
         3*(1-2*R(1,4))/(2*(1+R(1,4)))-R(3,5),(3*(1-2*x)/(2*(1+x))).diff(x)+9/(2*(1+x)**2))
