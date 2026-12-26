"""Chapter 39. Emission models, probability and diffusion."""
import sympy as s
from phase9_steps import R,rounded


def quanta(case,given):
    def test(refs,note,*checks):
        case(39,refs,note,*checks)
    def printed(refs,note,*checks):
        case(39,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    U=b/(exp(b/k/t)-1)
    entropy=(1+x)*ln(1+x)-x*ln(x)
    test('22 32 35 65 71 71.2 75 77 77.2 79 81 86 97 97.2 103 103.2 117 119 120 122 125 126 126.2 127 131 137 137.2 138 142 145 146 148 150 151 156 157 162 257 798 798.2 902 903 904 1835 1844 1845 1845.2 1847 1852 1869 1872 1874 1876 1876.2 1878 1879 1880 1881 1883 2001 2580',
         'At constant absorption the fractional remainder is uniform, with mean ε/2 and variance ε²/12. Subtract the remainder before using the mode density. The entropy derivative gives exp(ε/kT)=1+1/β. Only the excited component vanishes at zero temperature.',
         s.integrate(x,(x,0,b))/b-b/2,s.integrate((x-b/2)**2,(x,0,b))/b-b**2/12,
         U+b/2-b/2*(exp(b/k/t)+1)/(exp(b/k/t)-1),entropy.diff(x)-ln(1+1/x),
         1+b/U-exp(b/k/t),s.limit(U,t,0,dir='+'),
         3*c**3*d/(16*pi**2*n)*4*pi/3*(8*pi*n*n*u/c**3)-2*d*n*u,
         3*c**3/(32*pi**2*h*n**3)*4*pi/3*(8*pi*h*n**3*x/c**3)-x)
    test('170 171 172 173 468 469 811 812',
         'Convert 51.2 microns to cm then multiply frequency by historical h/k. The printed h values differ in precision. Using 6.55 gives 285 degrees.',
         rounded(R('6.55e-27')*3*10**10/R('51.2e-4')/R('1.346e-16'),'285'),rounded(R('6.548'),'6.55'))
    Q=exp(-x)
    V=(1+Q)/(1-Q)/(2*x)-1/x**2+1/(2*x)
    test('41 200 203 203.2 209 209.2 217 217.2 218 218.2 219 220 221 224 227 232 236 239 2589 2602 2715 2716 2718 2721 2723 2723.2 2728 2729',
         'Sum independent survival probabilities at fixed phase, then their squares. Integration of exp(−jxs) over one phase gives (1−exp(−jx))/(jx). Add the variance of conditional means. The total is below 1/x since exp(x)>1+x.',
         ((1-Q*Q)/(2*x*(1-Q)**2))-(1+Q)/(1-Q)/2/x,(1-Q)/x/(1-Q)-1/x,
         1/x-(1-Q**2)/(2*x)/(1-Q**2)-1/(2*x),V-(1/x-1/x*(1/x-1/(exp(x)-1))),
         rounded(V.subs(x,1),'0.5820'),rounded(V.subs(x,R(1,100)),'50.08'))
    # Integrate the generating polynomial over phase analytically by expanding
    # product_j (1+(z−1) exp(−s−j)) using elementary symmetric coefficients.
    from math import exp as exponential,comb,log
    coeff=[1.]
    for J in range(1,32):
        coeff.append(coeff[-1]*exponential(1-J)/(1-exponential(-J)))
    dist=[sum((-1)**(j-i)*comb(j,i)*coeff[j]*((1-exponential(-j))/j if j else 1) for j in range(i,32)) for i in range(12)]
    test('245 967 968 969 970',
         'At x=1 expand the independent Bernoulli generating product in powers of z−1. Integrate each exponential coefficient over phase, then extract probabilities. The next symmetric coefficient is below 10⁻²¹⁰.',
         *[rounded(R(str(dist[j])),D) for j,D in enumerate(['0.2618','0.5044','0.2069'])],
         rounded(R(str(-sum(p*log(p) for p in dist))),'1.124'))
    test('84 84.2 93 271 276 278 289 296 302 304 305 305.2 306 310 318 324 326 328 331 332 849 850 851 852 853 854 855 962 962.2 965',
         'The geometric survival tail normalized by mean waiting count gives Pₙ. Differentiate its generating function to obtain the mean and variance. With fixed mean the geometric cross entropy depends only on that mean. Log concavity bounds every competing entropy by it, with equality only for identical probabilities.',
         ((1-q)/(1-q*z)).diff(z).subs(z,1)-q/(1-q),
         ((1-q)/(1-q*z)).diff(z,2).subs(z,1)+q/(1-q)-(q/(1-q))**2-q/(1-q)**2,
         s.expand_log((-ln(1-q)-x*ln(q)).subs(q,x/(1+x)),force=True)-entropy,
         (n/(n+p)).subs(p,n/(exp(x)-1))-(1-Q),n*n*p**i/(n+p)**(i+1)-n*n/(n+p)*(p/(n+p))**i,
         rounded(1/(exp(1)-1)+R(1,2),'1.082'),s.limit(1-Q,x,s.oo)-1)
    S=m-b*b/d
    test('354 361 361.2 361.3 362 381 389 389.2 390 391 391.2 392 394 398 409 409.2 413 439 441 443 579 584 584.2 2041 2075 2083 2606 2613 2614 2731 2732 2733 2734 2735 2736 2737 2738 2745 2746 2749 2757 2762 2762.2 2764',
         'Complete the velocity square before applying equipartition. Block elimination gives S=A−BD⁻¹Bᵀ and P=Sẋ. The triangular momentum shift has unit determinant. Independent Gaussian momenta have variances kTS and kTD, so velocity variance includes the coupling correction.',
         m*u*u+2*b*u*v+d*v*v-S*u*u-(b*u+d*v)**2/d,
         m*u+b*v-b*(b*u+d*v)/d-S*u,(b*u+d*v-b*u)/d-v,
         d*(k*t*d/d**2+b**2*k*t*S/d**2/S**2)/2-k*t/2*(1+b*b/d/S),
         (k*t*d)/2/d+(k*t/a)*a/2-k*t,3*m*(k*t/m)/2-3*k*t/2)
    mass=e**2/(6*pi*c*c*r)
    test('367 367.2 425 436 449 450 451 453 455 456 456.2',
         'Square the mode coupling and divide by its inertia. Combine the average squared shape 1/8 and transverse projection 2/3 with the triple density, counting the polarizations in the projection. Substitution z=2πR/λ and the sinc-square integral π/2 cancel the bare mass at zero cutoff, making the momentum map singular.',
         (l**3*e/(8*pi**3*c**2*r))**2/(v*l*l/(32*pi*pi*c*c))-l**4*e*e/(2*pi**4*c*c*r*r*v),
         l**4*e*e/(2*pi**4*c*c*r*r*v)*4*pi*v/l**4/12-e*e/(6*pi**3*c*c*r*r),
         2*pi*r*pi/2*e**2/(6*pi**3*c**2*r**2)-mass)
    test('466 466.2 467 1077 1078',
         'The parenthesized signs compare dimensions. Substituting electromagnetic mass leaves the dimensionless factor 6π. Recompute the present and historical ratios in cgs.',
         6*pi*c*mass*r-e**2/c,rounded(R('4.8032e-10')**2/29979245800*10**30,'7.7'),
         rounded(R('6.62607e-27')*29979245800/R('4.8032e-10')**2,'861'),
         rounded(R('6.55e-27')*3*10**10/R('4.69e-10')**2,'893'))
    test('478 480 481 487 488 490 492 493 494 495',
         'Expand the intensity boost to first order. Angular averaging gives 1/3. By parts the derivative adds one third when νu vanishes at both ends. Thus Γ has coefficient 8πR²/c. Balance diffusion and drag per component.',
         ((1+x)**3*(a-b*x)).diff(x).subs(x,0)-3*a+b,
         2*pi*s.integrate(z**2,(z,-1,1))-4*pi/3,4*(6*pi*r*r)/3/c-8*pi*r*r/c,2*g*t*k/(4*g*t)-k/2)
    test('502 504 507 520 527 534 538 538.2 539 539.2 540 541 543',
         'The harmonic displacement has acceleration eE/m. Differentiating the cross cosine gives the wave-vector difference. The polarization trace is 1+cos²γ and the mean squared component is 2(1−cos γ)/3. Use |dω/dλ|=2πc/λ² twice for density and once for the measure.',
         -w**2*(-e/m/w**2)-e/m,-s.cos(w*x/c).diff(x)-w/c*s.sin(w*x/c),
         s.integrate((1+z*z)*(1-z)/12,(z,-1,1))-R(2,9),
         e**4/(6*pi*mass**2*c**4)-6*pi*r*r,
         2*pi*pi/3*(6*pi*r*r)*c*c*(l*l/2/pi/c)**2/(2*pi*c/l)**2*(2*pi*c/l/l)-r*r*l**4/2/c)
    I3=pi**4/15
    printed('496 496.2 569 569.2 569.3 570 572','The printed impulse coefficient is five times the angular result. Dividing by drag and summing over three axes gives 15/8 versus 3/8 after the wavelength substitution. Expanding the squared denominator gives I₄=24(ζ(4)−ζ(5)).',
         3*5/(2*4*8*pi)*8*pi-R(15,8),rounded(24*(s.zeta(4)-s.zeta(5))/I3,'0.168'))
    test('562 567 568 623 635 635.2 636 657 658 664 666 666.2 666.3 666.4 680 681 682 803 804 1304 1304.2 1304.3 1608 1609 2879',
         'Set ν=c/λ and scale by y=λT. The wavelength Jacobian gives λ⁻⁵. Integrating with z=ch/(λkT) gives Γ(4)ζ(4). For long waves use z/(exp z−1)→1. A short-wave exponential needs inverse-temperature scaling.',
         8*pi*h*(c/l)**3/c**3*c/l**2-8*pi*c*h/l**5,
         (c/t/x)**-5*c/t/x**2-t**4*x**3/c**4,6*s.zeta(4)-I3,2*pi*h*c*c/(c*h/k)-2*pi*k*c,
         s.limit(x/(exp(x)-1),x,0)-1)
    test('593 594 602 602.2 609 612 615 618 2882 2883','Solve first-order relaxation and the steady balance of gain and loss. At one percent use the two observation times in seconds. Six quadratic terms contribute 3R.',
         (1-exp(-x)).diff(x)-exp(-x),s.limit((1-exp(-x))/x,x,0)-1,
         (t/(t+a))/t-(1-t/(t+a))/a,rounded(30/ln(100),'6.5'),3*60*100-18000,6*r/2-3*r)
    sig=R(731000,373**4-273**4)
    charge=lambda C:sig*(R(C,10000))**3*9654/(R('6.4938')*2*pi*83100000)*10**10
    test('650 667 754 755 758 759 760 762 763 766 2627 2628 2629 2630 2632 2765 2767 2769 2770',
         'Eliminate h and k using integrated emittance and c₂. Convert c₂ to cm and flux to erg, then use the historical integral 6.4938. To invert, take a cube root of the charge ratio.',
         rounded(sig*10**5,'5.296'),rounded(charge(14600),'4.69'),rounded(charge(14200),'4.32'),
         rounded(R(146,142)**3,'1.087'),rounded(146*(R(489,469))**R(1,3),'148'),
         rounded(1460*(R(489,469)/R('1.0045'))**R(1,3),'1478'))
    F=-ln(exp(c/l/t)-1)
    test('690 691 692 692.2 692.3 696 697 698 707 708 714 721 722 725 728 735 737 738 742 742.2 743 744','Differentiate the log spectrum holding its numerator fixed. The two sensitivities have opposite signs. In the Wien limit take the two-temperature log difference, then differentiate at fixed intensity ratio. The peak is the positive root of x=5(1−exp(−x)).',
         t*F.diff(t)-(c/l/t)/(1-exp(-c/l/t)),t*F.diff(t)+c*F.diff(c),
         l*(c/l/x-c/l/y)*x*y/(y-x)-c,y*ln(x*y/(y-x)).diff(y)+x/(y-x),
         rounded(s.nsolve(x-5*(1-exp(-x)),5),'4.9651'),R('0.66')*1600-1056,
         rounded(R(-1273,327),'-3.89'))
    test('344 814 815 815.2 821 828 836 846 859 870 871 872 877 881 882 883 2644 2645 2646 2649 2650 2651 2773 2773.2 2774 2775 2777 2778 2779 2780 2781 2782 2783',
         'The oscillator phase ellipse has area 2πU√(L/K), so one hν interval sweeps h. At constant absorption a passage takes hν/a. Separate the stationary energy premise from linear charging. Invert exp(x)−1=2σνt.',
         2*pi*h*sqrt(k/l)/(2*pi)*sqrt(l/k)-h,
         b/(2*d*n*U)-(exp(b/k/t)-1)/(2*d*n),
         rounded((exp(2)-1)/2,'3.19'),rounded((exp(20)-1)/10**8,'4.85'),rounded((exp(20)-1)/2/10**8,'2.43'),rounded(ln(200000001),'19.11'))
    printed('840','The report count exceeds the divider count by (N+P)/N. Cancel factorials directly.',s.factorial(n+p)*s.factorial(n-1)/(s.factorial(n)*s.factorial(n+p-1))-(n+p)/n)
    nu=R('5.09e14')
    rate=4*pi*pi*R('4.803e-10')**2*nu/(3*R('9.109e-28')*R('2.998e10')**3)
    test('891 892 893 894 895 896 897 898 900','Use the sodium line at 1500 K. Divide the exponential excess by twice damping times frequency.',
         rounded(rate*10**8,'6.3'),rounded(R('6.626e-27')*nu/R('1.381e-16')/1500,'16.28'),
         rounded(exp(R('16.28'))/10**7,'1.18'),rounded((exp(R('16.28'))-1)/2/rate/nu,'0.18'))
    test('917 926 928 932 934 939 940 941 941.2 982 986 993 995 997 998','Exponentiate the log weight up to normalization. Under z′=z² the Jacobian divides the density by 2z. Independent placement in a half volume gives a power of one half per quantum.',
         s.expand_log(ln(w/(2*z)),force=True)-ln(w)+ln(2*z),w/(2*z)*(z*z).diff(z)-w,
         k*ln(exp(-p*z/k/t))+p*z/t,(v/2/v)**10-R(1,1024),(v/2/v)**40-R(1,2**40))
    test('1010 1011 1016 1016.2 1023 1024 1027 1032 1041 1043','Rotate the single oscillation by 45 degrees. Squared amplitudes split equally. The first volume threshold is the cube root of six. Integer exchange permits ratio two while √2 is irrational.',
         s.cos(pi/4)**2-R(1,2),s.sin(pi/4)**2-R(1,2),rounded(s.Integer(6)**R(1,3),'1.82'),
         2*h*n-h*(2*n),int(sqrt(2).is_rational))
    test('1049 1056 1065 2672 2673 2674 2680 2796 2797 2802 2806',
         'Use S=−F′ in E=F+TS. The slope difference is T times the second derivative and vanishes for finite gapped spectra as T tends to zero. A positive latent heat bound makes ln p decrease at least as fast as −λ₀/(2kT). The quoted silver criterion halves 200 K.',
         t*s.Function('F')(t).diff(t)-(s.Function('F')(t)-(s.Function('F')(t)-t*s.Function('F')(t).diff(t))),
         s.limit(t*exp(-b/t).diff(t,2),t,0,dir='+'),(-b/2/k/t).diff(t)-b/2/k/t**2,200//2-100)
    table=list(map(R,'62 68.3 68.8 65 69 75 60 64 62.5 64 71 60 64'.split()))
    share=sum(table[8:12])/sum(table)
    test('1108 1109 1123 1124 1127 1128 1128.2 1128.3 1165 1166 1173 1173.2 1174','Divide the gram-equivalent charge by the particle count. Independently sum the four radioactive rows and divide by all thirteen to find the relative response to common error.',
         rounded(R(29*10**13,67*10**22)*10**10,'4.33'),rounded(share,'0.30'),rounded(share*R('3.4'),'1.0'))
    var=(m*u**2+m*(m-1)*r*u**2)/m**2
    test('1132 1133 1144 1144.2 1151 1152 1154 1159 1160','Count m diagonal and m(m−1) ordered off-diagonal terms. Subtract m times the mean variance to obtain expected centered sum of squares. Independence sets the covariance term to zero.',
         var-u**2/m*(1+(m-1)*r),m*u**2-m*var-(m-1)*u**2*(1-r),var.subs(r,0)-u*u/m,
         rounded(sqrt(R(34,8)),'2.06'))
    Z=x/2/sqrt(d*t)
    F=n*s.erf(Z)
    W=s.Function('w')(x)
    weight=exp(-x/l)
    test('1192 1194 1197 1199 1205 1206 1207 1208 1209 1210 1212 1213 1214 1221 1225 1229 1231 1235 1236 1238 1241 2655 2656 2657 2658 2784 2784.2 2786 2787 2788',
         'Differentiate the error function solution in space and time. It vanishes at the absorbing wall and approaches n as time tends to zero for positive x. Integration by parts gives the weighted energy identity and the missing mass follows by integrating erfc.',
         F.diff(t)-d*F.diff(x,2),F.subs(x,0),s.limit(F,t,0,dir='+')-n,
         (W*W.diff(x)*weight).diff(x)-W.diff(x)**2*weight-W*W.diff(x,2)*weight+W*W.diff(x)*weight/l,
         s.erfc(x).diff(x)+2*exp(-x*x)/sqrt(pi),s.integrate(2*z*exp(-z*z),(z,0,s.oo))-1,
         pi*(2*n*sqrt(d*t/pi))**2/4/n**2/t-d)
    printed('1188','The misprint multiplies by time instead of dividing. Inverting the reported half-count requires 2/t, as the chapter explains.',
            2*(n*sqrt(2*d*t)/2)**2/n**2/t-d)
    test('1179 1183 1187 1187.2 1187.3 1244 1245 1252 1253 1254 1262 1262.2 1263 1265 1268 1268.2 2663',
         'For a Gaussian the mean absolute displacement and rms displacement differ. A symmetric linear gradient uses the second moment by the tail integral. Squaring the two competing count laws gives a ratio 8/π.',
         2*(n*sqrt(2*d*t)/2)**2/n**2/t-d,s.integrate(y,(y,0,x))-x*x/2,(a+g*y)-(a-g*y)-2*g*y,
         s.integrate(2*x*exp(-x*x/(4*d*t))/sqrt(4*pi*d*t),(x,0,s.oo))-2*sqrt(d*t/pi),
         2*(2*n*sqrt(d*t/pi))**2/n**2/t/d-8/pi,rounded(8/pi,'2.55'))
    N=83200000*R('311.85')/(6*pi*R('.52e-4')*165*R('.01002')*R('2.3e-11'))
    given(39,'1271 1272 1275 1276 1293 1299 1303 2665','Reported diffusion inputs. With viscosity 165×0.01002 and radius converted to cm the inferred N lies within one percent of 69×10²². Solving the same relation for R/N gives 6πaζD/T.',
          bool(abs(N/(69*10**22)-1)<R('.01'))-1,6*pi*a*z*(r*t/(6*pi*a*z))/t-r)
    test('1314 1315 1318','One extra charge per two base charges gives the fractional increment β/2. Invert the apparent ratio 4.8/4.2.',
         2*(R(48,42)-1)-R(2,7),1+R(1,2)-R(3,2))
    G=lambda v:v*v*exp(v)/(exp(v)-1)**2
    test('1080 1085 1322 1323 1324 1327 1329 1408 1410 1414 1414.2 1415 1416 1419 1421 1422 1434 1435 2355',
         'The geometric occupation law gives mean energy hν/(exp x−1). Multiply by three for the oscillator and differentiate at fixed frequency. Use 3R=5.955 and compare copper at 33.4 and the two silver frequencies at 35, including the measured Cp correction.',
         (3*U).diff(t)-3*k*G(b/k/t),3*c**3/(8*pi*n*n)*(8*pi*h*n**3/c**3)-3*h*n,
         rounded(R('5.955')*G(240/R('33.4')),'0.233'),
         rounded(R('5.955')*(G(R(221,35))+G(R(221,70)))/2+R('1.58')**2*35*R('2.5e-5'),'1.5953'))
    test('1352 1358 1365 1366 1366.2 1368','The high-temperature limit gives 3RTs/N. Equate to m(2πνr₀)² and use r₀ proportional to the cube root of volume. Multiplication by h/k gives θ. The empirical prefactor is retained.',
         s.limit(x/(exp(x)-1),x,0)-1,4*pi*pi*m*v**R(2,3)*(sqrt(t/(m*v**R(2,3))))**2-4*pi*pi*t,
         h*(28*10**11*x)/k-28*10**11*h/k*x)
    nuP=s.Function('nu')(p)
    Cp=s.Function('Cp')(nuP/t)
    test('1385 1385.2 1386 1387 1388 1394 1395 1397 1398 1398.2 1399 1405 1405.2 2294 2372 2386',
         'By the chain rule Cp,p=−(ν′/ν)T Cp,T. Apply the Maxwell relation for the Gibbs potential and integrate in T with Cp(0)=0. A gapped thermal term and its derivative both vanish.',
         Cp.diff(p)+nuP.diff(p)*t*Cp.diff(t)/nuP,
         s.limit(U.diff(t),t,0,dir='+'),s.limit(ln(1-exp(-b/t)),t,0,dir='+'))
    test('1439 1440 1440.2 1441 1442 1443 1444 1446 1453 1454 1454.2 1454.3 1455 1456','Apply the two by two stiffness matrix to equal and opposite displacements. With isotropic diagonal stiffness all three curvatures equal a and mixed derivatives vanish.',
         (a+b)*x-b*x-a*x,(a+b)*x+b*x-(a+2*b)*x,
         (a*(x*x+y*y+z*z)/2).diff(x,y),(a*(x*x+y*y+z*z)/2).diff(x,2)/m-a/m)
    D2=x*(x*(1/(1-x)).diff(x)).diff(x)
    test('1459 1460 1461 1462 1462.2 1464 1465 1469','Apply x d/dx to the geometric series twice then a third time. Divide the moments and compare with 3x/(1−x). The only positive equality is at the excluded endpoint x=1.',
         x*D2.diff(x)/D2-(1+4*x+x*x)/(1-x*x),2*x*x-x-1-(x-1)*(2*x+1))
    test('1480 1481 1481.2 1490 1491 1492 1493 1494','Divide oscillator entropy times T by thermal energy and isolate the logarithm. A residual entropy R ln 2 gives a divergent correction. Use x=24 in the example.',
         (x/(exp(x)-1)-ln(1-exp(-x)))*(exp(x)-1)/x-1+(exp(x)-1)*ln(1-exp(-x))/x,
         rounded(R('5.955')*240/(exp(24)-1)*10**8,'5.4'),rounded(10*R('1.985')*ln(2),'13.8'),
         rounded(ln(2)*(exp(24)-1)/72/10**8,'2.55'))
    test('1503 1508 1509 1511 1513 1514 1515 1516 1516.2 1517 1518 1519 1520 1525 1528 1528.2 1532 1542',
         'Normalize the square-root resistance model at 273. Differentiate the mean of Z independent modes and divide kT²C by E². The result exp(x)/Z splits into one quantum over E plus 1/Z. Independent weighted fluctuations add with squared coefficients.',
         (t*U/(273*U.subs(t,273))).subs(t,273)-1,k*t*t*(z*U).diff(t)/(z*U)**2-exp(b/k/t)/z,
         exp(b/k/t)/z-b/(z*U)-1/z,(r*x)**2+((1-r)*x)**2-(r*r+(1-r)**2)*x*x)
    test('1555 1574 1575 1576 1578 1579 1589 1591 1595',
         'Solve qν²=nhν. For a slowly varying pendulum divide the work by the energy. The frequency has the same fractional slope. In Hamiltonian mechanics equality of mixed partials cancels phase-space divergence.',
         q*(n*h/q)**2-n*h*(n*h/q),(-m*g*a*a/4)/(m*g*l*a*a/2)+1/(2*l),
         ln(sqrt(g/l)).diff(l)+1/(2*l),s.Function('H')(x,p).diff(p,x)-s.Function('H')(x,p).diff(x,p))
    def finite(P):
        weights=[(1-j/P)**(P-1) for j in range(min(P,100))]
        return R(str(abs(sum(j*w for j,w in enumerate(weights))/sum(weights)-1/(exponential(1)-1))))
    test('1626 1628 1630 1639 1640 1643 1666 1666.2 1666.3 1667 1671 1674 1676 1678 1680 1682 1683 1685 1826 1827',
         'Use the negative log derivative of the Laplace transform. For a power weight the gamma recurrence gives (m+1)/α. Normalize finite reservoir weights (1−j/p)^(p−1), truncating at 100 where the omitted first moment is below 10⁻³⁹. A half-quantum shift multiplies the transform by exp(−αε/2).',
         s.gamma(m+2)/s.gamma(m+1)-m-1,
         -ln(1/(1-exp(-a*b))).diff(a)-b/(exp(a*b)-1),
         -ln(exp(-a*b/2)/(1-exp(-a*b))).diff(a)-b/(exp(a*b)-1)-b/2,
         *[rounded(finite(I),D) for I,D in [(10,'0.056'),(100,'0.0061'),(10000,'0.000061')]])
    test('1698 1699 1702 1707 1708 1711 1711.2 1711.3 1715 1715.2 1722 1731 1743 1749 1761 1765',
         'Divide the displacement spectrum by Kν². Under q=αh′ν both ν³ and dν contribute inverse scale factors. Integrating y=−(ln φ)′ from 1 gives the log difference. By dominated convergence only mass at zero survives as q grows, so a continuous weight has zero limit.',
         n**3*f/(k*n*n)-n*f/k,k*h*(q/a/h)**3/a/h-k*h*q**3/(a*h)**4,
         s.limit(exp(-q*z),q,s.oo),exp(-q*z).subs(z,0)-1)
    test('1772 1775 1778 1779 1780 1792 1802 2691 2693 2696 2696.2 2697 2810 2814 2821 2822 2825 2828 2831 2832',
         'Integrate a power against exp(−qz) by scaling. For the gap integrate from one. Near zero the power m gives Γ(m+2)/q^(m+2) for the negative derivative. With ground mass g the weighted tail is proportional to q^(1−m), logarithmic at two. Without g divide by the continuous transform.',
         s.gamma(6)-120,s.gamma(4)-6,s.integrate(exp(-q*z),(z,1,s.oo))-exp(-q)/q,
         -((s.gamma(m+1)/q**(m+1))).diff(q)-s.gamma(m+2)/q**(m+2),
         -ln(s.gamma(m+1)/q**(m+1)).diff(q)-(m+1)/q,rounded(6*ln(10),'13.8'))
    test('1812 1817 1818 1819 1820 1821 1822','Divide the excess 1/q−δ/(exp(qδ)−1) by the Planck mean, then convert to percentages. The small interval limit is δ/2.',
         *[rounded(100*(R(1,I)-A/(exp(I*A)-1))*(exp(I)-1),D) for A,I,D in
           [(R('.01'),1,'0.9'),(R('.01'),5,'73'),(R('.0001'),5,'0.7'),(R('.0001'),10,'110')]])
    test('1855','Substitute harmonic motion into the homogeneous oscillator equation. The remaining term is the external field forcing.',
         l*s.cos(sqrt(k/l)*t).diff(t,2)+k*s.cos(sqrt(k/l)*t))
    count=67*10**22
    gas=83100000
    speed=sqrt(3*gas*273/R('28.97'))
    energy=R(3*gas*273,2*count)
    kb=R('1.346e-16')
    test('1921 1921.2 1929 1929.2 1930 1930.2 1930.3 1931 1932 1933 1934 1935 1936 1937 1937.2 1937.3 2704 2705 2706 2707 2708 2710 2711 2835 2836 2837 2837.2 2843 2843.2 2844 2848',
         'The incoming hemisphere average of the positive normal cosine is one quarter. Weight the reversed impulse by that flux to get 4mu/3. Substitute thermal energy once via R/N and again via radiation k.',
         s.integrate(x/2,(x,0,1))-R(1,4),s.integrate(2*x*x/2,(x,0,1))*4-R(4,3),
         rounded(energy*10**14,'5.08'),rounded(count*speed/4/22400/10**23,'3.62'),
         rounded(8*energy/3/speed*10**18,'2.79'),rounded(R(gas*273,22400*10**6),'1.013'),
         rounded(R(count,22400*10**19),'2.99'),rounded(count*kb*273/22400/10**6,'1.099'),
         rounded(count*kb/gas,'1.085'),rounded(gas/kb/10**22,'61.7'))
    # Silver. Recompute directly with the hyperbolic form of the heat kernel.
    rows="""35 1.59 1.59 1.58
39.1 1.92 1.92 1.90
42.9 2.22 2.22 2.26
45.5 2.43 2.44 2.47
51.4 2.81 2.82 2.81
53.8 2.97 2.98 2.90
77 4.07 4.11 4.07
100 4.72 4.77 4.86
200 5.60 5.77 5.78
273 5.77 6.02 6.00
331 5.82 6.12 6.01
535 5.90 6.45 6.46
589 5.92 6.57 6.64"""
    cv,cp={},{}
    for row in rows.splitlines():
        T,V,P,M=map(R,row.split())
        heat=R('5.955')/2*sum((y/s.sinh(y))**2 for y in [221/T/2,221/T/4])
        cv[T]=abs((heat-V).evalf(30))
        cp[T]=abs((heat+M*M*T/40000-P).evalf(30))
    test('1335 1336 1337','Compare all thirteen silver rows using the hyperbolic heat kernel and measured Cp in the pressure correction. The largest absolute differences are 0.01516 at 100 and 0.01703 at 273, rounded to five places.',
         max(cv,key=cv.get)-100,max(cp,key=cp.get)-273,rounded(max(cv.values()),'0.01516'),rounded(max(cp.values()),'0.01703'))
