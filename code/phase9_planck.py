"""Chapter 34. Radiation laws, combinatorics and Planck's constants."""
from decimal import Decimal
from math import comb
import sympy as s
from phase9_steps import R,rounded


def planck(case,given):
    def test(refs,note,*checks):
        case(34,refs,note,*checks)
    def inputs(refs,note,*checks):
        given(34,refs,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    C=3*10**10
    inputs('15 89 90 91 1327 2131 2147 2148 2149 2169','Use c in cm/s and the quoted wavelength constant in micron degrees. At 60 microns and 1000 degrees the exponent is 0.2409167. At 51.2 and 1500 it is 0.188216.',
           rounded(R(14455,60000),'0.241'),rounded(R(14455,76800),'0.18822'),C//100-300000000)
    test('84 84.2','Over a period the two squared phases both average one half. Their sum gives the full oscillator energy.',s.integrate(s.sin(x)**2-s.cos(x)**2,(x,0,2*pi)),2*s.integrate(s.cos(x)**2,(x,0,2*pi))-2*pi)
    test('14 101 102 104 105 133 134 138 142 143 149 501 502 503 731 889 1225 1454',
         'Each standing wave component is an integer over twice the side length. Differentiate one octant of the sphere of radius 2Lν/c, divide by L³ and double for transverse modes. The absolute wavelength Jacobian is c/λ².',
         sum((i/(2*l))**2 for i in (a,b,d))-(a*a+b*b+d*d)/(4*l*l),
         (2*l*q).diff(q)-2*l,-(1/l).diff(l)-1/l**2,
         (pi*(2*l*n/c)**3/3).diff(n)*u/l**3-8*pi*n*n*u/c**3,-(c/l).diff(l)-c/l**2)
    inputs('124 126','Positive octant test radii. Count admissible third components by the integer square root of the remaining squared radius.',
           *[sum(int(s.integer_nthroot(B*B-I*I-J*J,2)[0]) for I in range(1,B) for J in range(1,B) if I*I+J*J<B*B)-V for B,V in [(20,3719),(100,511776)]])
    test('146 155 160 161 162 163 164 169 349 2125 2130 2187 2188 2189 2190 2192 2193 2196 2197 2198','Set x=c₂/(λT). Reversing limits gives T⁴x² exp(−x)/c₂³ with integral factor Γ(3)=2. For either power the log slope vanishes at λT=c₂/power.',
         t*(c/t/x)**-4*c/t/x**2-t**4*x**2/c**3,s.gamma(3)-2,
         *[(-A/l+c/l**2/t).subs(l,c/A/t) for A in [4,5]],t*(x/t)**-4-t**5/x**4)
    inputs('190 194 198 199 226 229 230 232 233 250 251 284 286 288 312 313 314 315 316 338 340 341 344 345 573 574 576 603 613 614 616 617 704 707 708 710 1326 2167 2186 2268',
           'Quoted fit parameters, peak products, shutter temperature and trial constants. The isolated E= is a fragment of the formula label. For μ=4 and ν=1.3 the peak condition gives c=(40/13)(λₘT)^1.3. The shutter subtracts its own signal.',
           *[13*(R(40,13)*A**R(13,10))/A**R(13,10)-40 for A in [2890,2940]],(a-b).subs(a,b))
    test('206 219 223 239 249 605 609 609.2 677 679 679.2 682 683 684 684.2 692 1933 2200',
         'Cancel the common detector factor after subtracting the shutter. Normalizing at 1273 gives 132. A straight line loses its intercept. For Wien divide by the shutter exponential to get exp[u(1/293−1/T)]−1 and differentiate the log to get p.',
         a*(x-b)/(a*(y-b))-(x-b)/(y-b),132*((t-b)-(293-b))/((1273-b)-(293-b))-132*(t-293)/980,
         exp(-u/t)/exp(-u/293)-exp(u*(R(1,293)-1/t)),ln(exp(u*z)-1).diff(u)-z/(1-exp(-u*z)),
         exp(-c/l/y)/exp(-c/l/x)-exp(c/l*(1/x-1/y)),l*(c/l/x-c/l/y)/(1/x-1/y)-c)
    L=(c/y)**(1/n)/t
    E=t**(5-m)*l**(-m)*exp(-c/(l*t)**n)
    test('178 189 259 260 261 261.2 265 266 272 273 274 275 276 282 289 290 297 297.2 318 319 320 322 331 1847 1848 1849',
         'Factor out T⁵, differentiate at fixed T for the unique peak, then at fixed λ in inverse temperature for the local slope. At long wavelengths the exponential tends to one. Substituting y=c/(λT)^ν gives the gamma integral for μ>1.',
         E.subs(l,x/t)-t**5*x**(-m)*exp(-c/x**n),l*E.diff(l)/E+m-c*n/(l*t)**n,
         c*n/(c*n/m)-m,x**(-m)*exp(-m/n)*x**m*exp(m/n)-1,
         s.limit(exp(-c/x**n),x,s.oo)-1,-L.diff(y)*t**(5-m)*L**(-m)-t**4*y**((m-1)/n-1)/n/c**((m-1)/n),
         l*t**2*E.diff(t)/E-(5-m)*l*t-c*n*(l*t)**(1-n))
    S=lambda y:(1+y)*ln(1+y)-y*ln(y)
    B=b/(exp(b/k/t)-1)
    test('347 374 378 378.2 379 383 386 391 399 399.2 399.3 1870','With κ=5γ/3 integrate the curvature and impose zero inverse temperature at infinite energy. Equate the frequency scaling forms at fixed ν/T. The Jacobian adds two inverse powers of wavelength.',
         -R(3,5)*(-5*g/3/u**2)-g/u**2,(k/u+a).diff(u)+k/u**2,s.limit(k/u,u,s.oo),k/(k*t)-1/t,
         8*pi*n**2*k*t/c**3/n**3-8*pi*k/c**3/(n/t),a*(c/l)**2*t*c/l**2-a*c**3*t/l**4)
    test('358 359 359.2 359.3 407 407.2 431 433 446 447 449 450 451 453 461 462 464 465 494 504 504.2 508 723 723.2 947 947.2 994 1009 1071 1071.2 1073 1074 1190 1191 1192 1192.2 1192.3 1193 1194 1195 1196 1197 1198 1865 1866 1883 1884 2133 2143 2144 2152 2233 2234',
         'Differentiate k g(U/β) twice. Its first derivative vanishes at infinity and equals 1/T at U=β/(exp(β/kT)−1). The poles coalesce at β=0. Substitute β=hν and transform per frequency to per wavelength. The constant term beyond kT is −β/2.',
         (k*S(u/b)).diff(u)-k/b*ln(1+b/u),(k*S(u/b)).diff(u,2)+k/u/(u+b),
         u*(u+b)/k-b*u/k-u**2/k,(u*(u+b)).subs(u,-b),s.limit(k/b*ln(1+b/u),u,s.oo),
         1+b/B-exp(b/k/t),s.limit(1/(exp(z)-1)-1/z,z,0)+R(1,2),
         (8*pi*n*n*B/c**3).subs(b,h*n).subs(n,c/l)*c/l**2-8*pi*c*h/l**5/(exp(c*h/k/l/t)-1))
    phi=lambda u:3*k/5/u/(u+b)
    test('516 517 517.2 518 520 521 1871 2136 2139 2141 2142 2207 2208 2209 2210','Test the earlier scaling requirement directly. The new curvature gives a ratio (β+U)/(β+nU), only 2/11 at n=10 and U=β, so it violates the requirement.',
         n*phi(n*u)/phi(u)-(b+u)/(b+n*u),10*phi(10*b)/phi(b)-R(2,11))
    test('528 528.2 529 538 540 540.2 540.3 544 550 560 560.2 563 564 565','At p=1 recover the original curvature. Change variable to w=β/x, reversing limits. Normalizing 1 and w by their p-norm makes their p-powers sum to one, hence smaller positive powers sum to more. At p=2 integrate by asinh.',
         (1/(b**p+u**p)**(1/p)).subs(p,1)-1/(b+u),
         w**p*(b**p+(b/w)**p)-b**p*(1+w**p),(b/w**2)/(b/w)-1/w,
         (1+w**p)/((1+w**p)**(1/p))**p-1,ln(z+sqrt(1+z*z)).diff(z)-1/sqrt(1+z*z),b/(b/s.sinh(z))-s.sinh(z))
    G=u*s.cosh(u)-s.sinh(u)
    H=(u*u+3)*s.sinh(u)-3*u*s.cosh(u)
    test('632 635 649 653 654 656 657 658 661 662 663 663.2 668 670 1930 1932','Factor T⁵ from the spectrum. With u=x/2 rewrite coth in exponentials. The auxiliary functions vanish at zero and their derivatives u sinh(u) and ug(u) are positive for u>0.',
         t**5*(l*t)**-5-l**-5,(1/(exp(2*u)-1)+R(1,2)-s.coth(u).rewrite(exp)/2).simplify(),
         G.subs(u,0),H.subs(u,0),G.diff(u)-u*s.sinh(u),H.diff(u)-u*G)
    test('472 474 481 482 485 485.2 491 491.2 1082 1094 1098 1106 1115 1118 1120 1121 1122 1123 1126 1128 1131 1133 1134 1135 1137 1138 1140 1141 1143 1163 1164 1165 1170 1174 1175 1177 1224 1895 2009 2010 2019',
         'The Jacobian gives T⁵c/ν²=ν³c(T/ν)⁵. Dividing by the mode density gives U=νG. Integrating G inverse divided by ν permits a frequency constant, fixed by zero entropy. For a universal curvature both polynomial coefficients must agree. At large y the scaled slope fixes k, then strict monotonicity fixes ν/ε.',
         t**5*c/n**2-n**3*c*(t/n)**5,n**3*f/c**3/(8*pi*n*n/c**3)-n*f/(8*pi),
         s.Function('F')(u/n).diff(u,2).subs(u,n*y)-s.Function('F')(y).diff(y,2)/n**2,
         (u*(b+u)/a/n**2).subs(u,n*y)-b*y/a/n-y*y/a,
         k*y*S(a*y).diff(y)-k*a*y*ln(1+1/(a*y)),s.limit(y*a*ln(1+1/(a*y)),y,s.oo)-1,s.limit(S(x),x,0,dir='+'))
    def count(N,P):
        return comb(N+P-1,P)
    def parts(N,P):
        A=[1]+[0]*P
        for I in range(1,N+1):
            for J in range(I,P+1):
                A[J]+=A[J-I]
        return A[P]
    test('715 765 770 771 772 775 784 785 787 788 804 810 810.2 844 845 846 847 848 849 949 1054 1945',
         'Place N−1 dividers among N+P−1 slots. Sorting each weak composition into occupancies gives multinomial orbit sizes. Independently extract the partition coefficient by successively allowing parts 1 through N. The distinct tuple 0 through 8 and 64 attains M=10!. Incrementing P multiplies the labelled count by (N+P)/(P+1).',
         count(3,4)-sum(5-j for j in range(5)),count(10,100)-s.prod(R(10+i,i+1) for i in range(100)),
         parts(10,100)-6292069,sum(range(9))+64-100,rounded(ln(s.factorial(10)),'15.10'),rounded(ln(count(10,100)),'29.08'),
         *[count(N,P+1)*(P+1)-count(N,P)*(N+P) for N,P in [(3,4),(10,100),(30,300)]])
    test('836 836.2 836.3 839 841','Expand −log(1−q) by integrating the geometric series. All terms are positive. Sum first over j, bound exp(ms)−1 below by ms and use ζ(2). Minimize Ps+π²/(6s), of order √N at fixed P/N.',
         (-ln(1-q)).diff(q)-1/(1-q),exp(-m*x)/(1-exp(-m*x))-1/(exp(m*x)-1),s.zeta(2)-pi**2/6,
         (p*x+pi**2/6/x).diff(x).subs(x,pi/sqrt(6*p)))
    test('850 851 852 853 859 863 864 870 870.2 871 872 873 874 875 876 878 879 880 2037',
         'Consecutive binomial terms have ratio (N+P−i)N/((i+1)P), crossing unity at the term indexed N. Bound the sum by its largest term times the number of terms. The extra log factors divided by N vanish. Compare with exact integer counts at x=10.',
         ((n+p-i)*n-(i+1)*p).subs(i,n)+p,((n+p-i)*n-(i+1)*p).subs(i,n-1)-n,
         s.limit(ln(n*(1+x)+1)/n,n,s.oo),rounded(S(s.Integer(10)),'3.351'),
         *[rounded(R(str(Decimal(count(A,10*A)).ln()))/A,D) for A,D in zip([10,1000,10000],['2.908','3.344','3.350'])],
         rounded(100*(1000*S(s.Integer(3))/R(str(Decimal(count(1000,3000)).ln()))-1),'0.25'))
    case(34,'1055 1056 1057 1064 1064.2','Historical leading approximation. Already 3! is 6 versus 27. Stirling exponential factors cancel in the quotient. The log of the remaining powers gives N g(P/N), as a leading term only.',
         s.factorial(3)-6,3**3-27,exp(-n-p)/exp(-n)/exp(-p)-1,
         s.expand_log(n*S(p/n),force=True).expand()-s.expand_log((n+p)*ln(n+p)-n*ln(n)-p*ln(p),force=True).expand(),kind='historical')
    test('24 25 747 758 758.2 883 887 888 892 902 910 911 913 913.2 915 920 933 934 943 943.2 944 1015 1016 1022 1022.2 1023 1024 1026 1027 1028 1043 1049 1065 1068 1150 1154 1216 1217 1219',
         'E=NU=Pε gives P/N=U/ε. Independent classes add energies and log counts. The derivative of Ng(E/Nε) decreases strictly and equals κ at the stated allocation. Tangent terms cancel at fixed total energy. Differentiating the sum constraint gives one, hence the optimized derivative is κ.',
         n*(p*b/n)-p*b,S(x).diff(x)-ln(1+1/x),S(x).diff(x,2)+1/x/(1+x),
         1+n*b/(n*b/(exp(k*b)-1))-exp(k*b),
         k*(x-y)+k*((e-x)-(e-y)),k*(x+(e-x)).diff(e)-k,
         (n*S(e/n/b)).diff(e)-ln(1+n*b/e)/b)
    test('970 978 979 980 981 983 984 987 990 992 992.2 1985 2232',
         'Fix n quanta in the first box and divide the remaining composition count by the total. Cancel factorials for the adjacent ratio. At fixed P/N the geometric limit has mean x and entropy −log(1−q)−x log q.',
         *[R(count(2,4-I),count(3,4))-R(5-I,15) for I in range(5)],
         *[count(9,99-I)*(108-I)-count(9,100-I)*(100-I) for I in range(100)],
         s.limit((n-1)/(n+n*x-1),n,s.oo)-1/(1+x),s.limit((n*x-i)/(n+n*x-i-2),n,s.oo)-x/(1+x),
         rounded(R(1,11),'0.091'),(q/(1-q)).subs(q,x/(1+x))-x,
         s.expand_log((-ln(1-q)-x*ln(q)).subs(q,x/(1+x)),force=True)-S(x))
    K=16*pi**4*n**3/3/c**3/d
    L=4*pi**2*n/3/c**3/d
    test('39 727 946 1005 1038 1147 1161 1183 1271 1274 1279 1281 1282 1286 1286.2 1291 1298 1310 1588',
         'Insert the coefficients of (33.423). With canonical momentum the energy ellipse has area U/ν. One cell of area h therefore corresponds to hν. Removing the factor L to use velocity restores the dependence on damping.',
         K/L-4*pi*pi*n*n,(L*v)**2/2/L-L*v*v/2,
         pi*sqrt(2*u/K)*sqrt(2*u*L)-u/n,2*pi*u/sqrt(K*L)-3*c**3*d*u/4/pi**2/n**2,h*n/n-h)
    test('1228 1229 1230 1231 1233 1235 1236 1237 1238 1242 1242.2 1243 1249 1250 1250.2 1266',
         'Product counts and additive entropy give the functional equation. Differentiate in both arguments to obtain (Wf′)′=0. Exact additivity fixes f(1)=0. Prime factors add with multiplicity but give equal values at 2 and 3. For monotone f, trapping a^m between adjacent powers of b bounds the slope error by f(b)/m.',
         s.expand_log(ln(a*b))-ln(a)-ln(b),b*k/(a*b)-k/a,(w*ln(w).diff(w)).diff(w),ln(1),
         s.primeomega(6)-s.primeomega(2)-s.primeomega(3),s.primeomega(2)-1,s.primeomega(3)-1,s.limit(f/m,m,s.oo))
    Z=lambda z:z/(exp(z)-1)
    test('1201 1204 1205 1206 1208 1209 1210 1211 1212 1213 1214 2153 2154 2156 2157 2235 2237 2239 2240 2241',
         'Expand g at large occupation. At small z the energy ratio tends to one, at large z the ratio to the Wien term tends to one. Evaluate the exact ratio for the three trial exponents.',
         s.limit(S(x)-ln(x),x,s.oo)-1,s.limit(Z(z),z,0)-1,s.limit(Z(z)/z*exp(z),z,s.oo)-1,
         *[rounded(Z(A),D) for A,D in zip([R(1,10),1,5],['0.9508','0.582','0.0339'])])
    hp,kp=R('6.55e-27'),R('1.346e-16')
    short=hp*C/(R('0.5e-4')*kp*1000)
    long=C/R('51.2e-4')
    test('954 957 958 961 962 963 964','Use printed h and k, converting microns to 10⁻⁴ cm. Invert exp(z)−1 for the short wave. Ten elements per resonator require exp(z)=1.1.',
         rounded(short,'29.2'),rounded(10**13/(exp(short)-1),'2.1'),rounded(long/10**12,'5.86'),
         rounded(hp*long*10**14,'3.84'),rounded(1/ln(R('1.1')),'10.5'))
    test('2202 2206 2218 2219 2223 2224','Use 14455 for the wavelength constant. Bound the inferred Wien constant using the smallest numerator and largest denominator and round it to tens.',
         rounded(14455/R('12.3'),'1175.2'),rounded(440*R('12.3')*ln(R(1955,1295)),'2229'),
         rounded(14455/R('51.2'),'282.32'),rounded(14455/R('102.4'),'141.16'),rounded(R(14455,76800),'0.18822'))
    D=373**4-273**4
    A,B0,E0=map(R,['3.533','3.196','18.94'])
    r2=E0**2+(A*A+B0*B0)/4
    # Average the binomial expansion of (1+r²/e²)^−2 over the rectangular strip.
    def term(I):
        return (-1)**I*(I+1)*sum(comb(I,J)*(A/2/E0)**(2*J)*(B0/2/E0)**(2*(I-J))/(2*J+1)/(2*(I-J)+1) for J in range(I+1))
    J1=R('4.065')/2/R('279.2')
    J2=R('4.065')/2/(R('29.2')+R(250*230,480))
    W=R('8.095')*(1+R('.0034')/5)
    flux=(J2**2-J1**2)*W*R('.240')*J2/J1*r2/(R('11.29')*R('1.005')*(R('1.993')/2)**2)
    test('1328 1349 1353 1355.2 1361 1366 1367 1372 1373 1393 1395 1396 1397 1398 1399 1400','Cancel the common angular integral. Bound the projected area by successive alternating binomial sums integrated over the strip. Rebuild both bridge currents, correct the resistance and multiply differential power by the current ratio, calorie factor and geometry for run 8.',
         (m*y*x)*r/(r*x*y)-m,*[rounded(r2/E0**2*sum(term(I) for I in range(T)),'1.0052') for T in (6,7)],
         rounded(1000*J1,'7.280'),rounded(1000*J2,'13.642'),rounded(W,'8.101'),rounded(flux,'0.01568'),(373**4*m-273**4*m)/D-m)
    case(34,'1402 1404 1404.2','The printed flux 0.0731 is below both 0.07343 from the Stefan coefficient and 0.07346 from the calorie value. Keep the historically used input.',
         rounded(R('5.32e-12')*D,'0.07343'),rounded(R('.01763')/R('.240'),'0.07346'),kind='historical')
    Z4=pi**4/90
    test('1419 1420 1421 1424 1426 1427 1427.2 1430 1433 1437 1439 1440 1447 1449 1450 1559 2159 2161 2162',
         'Change variable to hν/kT and sum positive exponentials. Each integral is Γ(4)/n⁴. Parseval for y² gives 2π⁴/5=2π⁴/9+16ζ(4). Integrating cosine over the outgoing hemisphere and dividing by 4π gives 1/4.',
         8*pi*h*(k*t/h)**4-8*pi*k**4*t**4/h**3,exp(-x)/(1-exp(-x))-1/(exp(x)-1),
         s.gamma(4)-6,s.zeta(4)-Z4,(R(2,5)-R(2,9))*pi**4/16-Z4,rounded(Z4,'1.082323'),
         bool(sum(R(1,i**4) for i in range(1,11))<Z4<sum(R(1,i**4) for i in range(1,11))+R(1,3000))-1,
         s.integrate(s.sin(x)*s.cos(x)/2,(x,0,pi/2))-R(1,4))
    def peak(N):
        root=s.nsolve(N*(1-exp(-x))-x,N,prec=45)
        return R(str(root))
    xm=peak(5)
    P=(1-x/5)*exp(x)
    test('1455 1455.2 1460 1462 1465 1465.2 1465.3 1466 1467 1469 1470 1472 1480 1482 1483 1484 1486 1487 1488 1488.2 1488.3 2163 2164','Differentiate the log spectrum. The auxiliary function rises to x=4 and falls through 1 before 5. Solve the positive roots independently for powers five and three. Convert microns to cm before solving for h/k.',
         ln(x**5/(exp(x)-1)).diff(x)-5*(P-1)/x/(exp(x)-1),P.diff(x)-(4-x)*exp(x)/5,
         P.subs(x,0)-1,P.subs(x,5),P.diff(x).subs(x,4),rounded(xm,'4.965114'),rounded(peak(3),'2.821'),
         rounded(xm*R('.294')/C*10**11,'4.866'))
    def constants(sig,wave):
        X=sig*C**2/(12*pi*Z4)
        ratio=xm*wave/10000/C
        return X,ratio,X*ratio**4,X*ratio**3
    sigma=R(731000,D)
    X,r0,H0,K0=constants(sigma,2940)
    X5,r5,H5,K5=constants(R('5.45e-5'),2940)
    X2,r2,H2,K2=constants(R('5.32e-5'),2898)
    test('753 756 896 1322 1322.2 1451 1452 1452.2 1452.3 1452.4 1489 1496 1498 2185',
         'Convert watts to erg/s and divide the measured flux by the difference of fourth powers. With X=σc²/(12πζ(4)) and r=xₘλₘT/c recover k=Xr³ and h=Xr⁴ without intermediate rounding.',
         rounded(sigma*10**5,'5.30'),rounded(4*sigma/C*10**15,'7.062'),rounded(X/10**15,'1.1682'),
         rounded(H0*10**27,'6.5485'),rounded(H0*10**27,'6.55'),rounded(K0*10**16,'1.346'))
    test('1551 1552 2165 2242 2243 2243.2 2244 2244.2 2244.3 2244.4 2245 2249 2250','Repeat the inversion with 5.45×10⁻¹² W, converting to cgs. The peak product is unchanged.',
         rounded(4*R('5.45e-5')/C*10**15,'7.267'),rounded(X5/10**15,'1.2021'),rounded(r5*10**11,'4.8658'),
         rounded(K5*10**16,'1.385'),rounded(H5*10**27,'6.739'))
    gas=83100000
    test('2175 2176 2177 2178 2256 2256.2 2257 2258 2259 2260 2260.2 2262 2263','With 2898 microns degrees and 5.32×10⁻¹² W invert the two laws again. Use unrounded k to divide R.',
         rounded(4*R('5.32e-5')/C*10**15,'7.093'),rounded(X2/10**15,'1.1735'),rounded(r2*10**11,'4.7963'),
         rounded(K2*10**16,'1.295'),rounded(gas/K2/10**23,'6.418'))
    a0=R(14455,10000*C)
    flux99=R('.01763')*419*10**5
    b0=flux99*C**2*a0**4/(12*pi*D)
    _,_,Hs,Ks=constants(sigma,2891)
    test('1558 1562 1563 1563.2 1564 1564.2 1564.3 1566 1570 1576 1578 1579 1580 1581',
         'The Wien integral lacks ζ(4). Take the ratio of fluxes and fourth power of the peak scale ratio. Then replace 2940 by 2891 with the Planck root to isolate the effect of the wavelength choice.',
         rounded(b0*10**27,'6.8867'),rounded(a0*10**10,'0.4818'),rounded(H0/b0,'0.9509'),
         H0/b0-731000/flux99*(r0/a0)**4/Z4,rounded(1/Z4,'0.9239'),rounded(731000/flux99,'0.9896'),
         rounded((r0/a0)**4,'1.0400'),rounded(xm*2891,'14354'),rounded(Hs*10**27,'6.123'),rounded(Ks*10**16,'1.280'))
    inputs('1532 1533 2181 2182 2183 2184','Modern comparison inputs. Round the cgs constants directly. With modern light speed the same peak and flux equations give 2898 and 5.670 in the stated units.',
           rounded(R('6.62607015'),'6.62607'),rounded(R('1.380649'),'1.381'),rounded(R('6.02214076'),'6.022'),
           rounded(29979245800*R('6.62607015e-27')/R('1.380649e-16')/xm*10000,'2898'),
           rounded(12*pi*Z4*R('1.380649e-16')**4/R('6.62607015e-27')**3/29979245800**2*10**5,'5.670'))
    omega=K0/gas
    test('1596 1604 1604.2 1620 1620.2 1626 1630 1631 1631.2 1636 1649 1651 1653 1655 1656 1657 1658 1666 1667 1670 1739 1740 1744 1744.2 2109',
         'Write k=ωR on the oxygen mass scale. The factors 3/2 and 2/3 cancel in the entropy integral. Add log weights and differentiate with respect to radiation energy at fixed total. At stationarity 3n/(2Eg)=1/(kT). The charge ratio cancels ω.',
         R(3,2)*w*r*R(2,3)-w*r,s.expand_log(ln(a*b))-ln(a)-ln(b),
         (3*n*ln(e-x)/2).diff(x)+3*n/2/(e-x),3*n/2/(3*n*w*r*t/2)-1/(w*r*t),
         n/v*R(2,3)*(3*w*r/2)*t*v-n*w*r*t,3*w*r/2/(w*q)-3*r/2/q)
    test('1595.3 1601 1673 1681 1681.2 1681.3 1681.4 1681.5 1681.7 1681.8 1683 1684 1688 1691 1714',
         'Use the unrounded radiation k for ω. Then calculate hydrogen mass, number density, kinetic coefficient and charge using 9654 electromagnetic units. The printed k instead gives 6.174×10²³.',
         rounded(1/omega/10**23,'6.175'),rounded(gas/kp/10**23,'6.174'),rounded(R('1.01')*omega*10**24,'1.64'),
         rounded(1013200/K0/273/10**19,'2.76'),rounded(3*K0/2*10**16,'2.02'),rounded(9654*C*omega*10**10,'4.690'))
    inputs('1723 1732 1747 1754','Historical comparison data. Divide film area by molecular area, check Drude’s density from the kinetic coefficient, and compare the air charge with Planck’s. The isolated approximation sign quotes a convention.',
           rounded(R(18400,300),'61'),rounded(3*1013200/2/R('2.65e-16')/273/10**19,'2.1'),rounded((R(650,469)-1)*100,'39'))
    inputs('1555 1556','The 1899 printed constants are rounded. With printed b the ratio is 0.9511. Rebuilding b from the underlying inputs instead gives 6.8867 in these units.',rounded(H0*10**27/R('6.885'),'0.9511'),rounded(R('6.885')/R('0.4818')/10,'1.429'))
