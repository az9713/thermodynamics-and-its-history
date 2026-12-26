"""Chapter 28. Reversibility, counting, measures and energy shells."""
import sympy as s
from phase9_steps import R,rounded


def ch28(case,given):
    def test(refs,note,*checks):
        case(28,refs,note,*checks)
    def printed(refs,note,*checks):
        case(28,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    fac,binom=s.factorial,s.binomial
    lg=lambda z:ln(z)/ln(10)
    Q=s.Function('Q')
    P=s.Function('P')
    ham=s.Function('H')(q,p**2)
    ref=s.eye(2)-2*s.Matrix([s.cos(x),s.sin(x)])*s.Matrix([[s.cos(x),s.sin(x)]])
    test('4 7 33 33.2 33.3 37 37.2 38 38.2 38.3 38.4 39 42 42.2 43 44 45 48 50 485 485.2 486 488 489 489.2 494 518',
         'Set the reversed trajectory to position at τ−s and negative momentum there. The chain rule reverses only the position derivative. Uniqueness gives the flow identity. Momentum parity of H makes its momentum derivative odd. The orthogonal reflection is involutive.',
         Q(t-x).diff(x)+Q(u).diff(u).subs(u,t-x),
         (-P(t-x)).diff(x)-P(u).diff(u).subs(u,t-x),
         ham.diff(p).subs(p,-p)+ham.diff(p),ham.diff(q).subs(p,-p)-ham.diff(q),
         *(ref*ref-s.eye(2)),m*(-p/m)+p,t-t)
    mode=s.cos(pi*x/l)
    field=s.Function('U')(x,t)
    test('56 56.2 56.3 61 61.2 61.3','The cosine satisfies both Neumann conditions. Twice integrating by parts leaves its eigenvalue and no boundary terms. Integrate the initial two half-intervals separately.',
         mode.diff(x).subs(x,0),mode.diff(x).subs(x,l),mode.diff(x,2)+(pi/l)**2*mode,
         (field.diff(x)*mode-field*mode.diff(x)).diff(x)-field.diff(x,2)*mode+field*mode.diff(x,2),
         (a*s.integrate(mode,(x,0,l/2))+b*s.integrate(mode,(x,l/2,l)))/l-(a-b)/pi,
         exp(-k*(pi/l)**2*t).diff(t)+k*(pi/l)**2*exp(-k*(pi/l)**2*t))
    test('74 81 81.2 87 88 89 90 91 91.2 91.3 91.4','Normalize the binomial expansion. At integral nr, adjacent mass ratios straddle one. Count factors of two and five in the species separation event before taking base-ten logs.',
         (r+1-r)**n-1,(n-n*r)*r/((n*r+1)*(1-r))-n*r/(n*r+1),
         (n-n*r+1)*r/(n*r*(1-r))-1-1/(n*(1-r)),
         R(1,5)**2*R(4,5)**8-R(2**26,10**10),
         rounded((10-26*lg(2))*10**12,'2173220112736.4889'))
    shift=1/(2*n+1)
    test('93 95 97 97.2 97.3','Write the log increment as twice atanh(x), then bound each denominator 2j+1 by 3. The majorant telescopes.',
         (1+shift)/(1-shift)-1-1/n,(n+R(1,2))*2*shift-1,
         shift**2/(3*(1-shift**2))-1/(12*n*(n+1)),
         (s.atanh(x)/x-1).series(x,0,9).removeO()-sum(x**(2*i)/(2*i+1) for i in range(1,5)))
    test('102 103 105 106 107 108 108.2 110 116 117 118 122','Integration by parts gives j I_j=(j−1) I_{j−2}. Induct for even and odd j using B_n/B_{n−1}. Squeezing the two adjacent ratios gives πn B_n²→1. The factorial ansatz then requires exp(2c)=2π. At the binomial mean the exponential powers cancel.',
         s.integrate(s.sin(x),(x,0,pi/2))-1,s.integrate(1,(x,0,pi/2))-pi/2,
         s.combsimp(binom(2*n,n)/(4*binom(2*n-2,n-1)))-(2*n-1)/(2*n),
         ((2*n-1)/(2*n))**-1*(2*n-1)/(2*n+1)-2*n/(2*n+1),
         sqrt(2*pi*n)/(sqrt(2*pi*n*r)*sqrt(2*pi*n*(1-r)))-1/sqrt(2*pi*n*r*(1-r)))
    test('135 135.2 135.3 135.4 138 143 143.2 143.3 143.4 143.5','Conserve population and energy under equal-energy exchanges. At fixed volume pressure follows energy and temperature scales inversely as count.',
         (n+l*(m-100))+(n-l*(m-100))-2*n,
         *(k*(n+sign*l*(m-100))*t*n/(n+sign*l*(m-100))/v-k*n*t/v for sign in (-1,1)),
         2*(x+b-a)/(3*v)-2*x/(3*v)-2*(b-a)/(3*v))
    test('149 150 152 152.2 160 162','Each independent sign contributes cosh(te). The coefficient ratio in (2k)!/(2^k k!) is 2k+1, so a Gaussian bounds the product. Minimize its log bound by differentiation. The three-dimensional chi-square has moments 3 and 15.',
         (exp(x)+exp(-x))/2-s.cosh(x).rewrite(exp),
         (2*k+2)*(2*k+1)/(2*(k+1))-(2*k+1),
         (b*t*t/2-d*u*t).diff(t).subs(t,d*u/b),R(3**2,2*15)-R(3,10))
    test('174 176 178 182 192 193','Use the Maxwell second moment in the concentration rate. Fix the largest floor(N/5)+1 energies and use symmetry on the remainder. The quoted 534 uses a rounded rate, so also check the unrounded logarithmic difference.',
         *(R(3,10)*R(i,5)**2*10000-out for i,out in [(4,1920),(1,120)]),
         s.floor(R(10000,5))+1-2001,rounded(ln(2)/5,'.1386'),rounded((R('.192')-ln(2)/5)*10000,'534'))
    test('212 224','Disjoint forward images under an invariant finite measure force zero mass by letting the number of images grow. For independent trials the first Bonferroni correction relative to kp is (k−1)p/2.',
         s.limit(x/n,n,s.oo),binom(1000,2)*p/1000-R(999,2)*p)
    F=exp(-b*m*(g*z+w*w/2))
    Z=sqrt(2*pi/(b*m))
    density=n*b*m*g*exp(-b*m*g*z)/(a*(1-exp(-b*m*g*l)))
    test('229 232 233 238 241 242 243 244 244.2 247 251 252 252.2 255 290 291 292 293 298 300 300.2 302 305 306 311','Elastic energy conservation fixes the product of velocity factors. Streaming requires the velocity-square coefficient constant and the spatial log derivative equal to 2AMψ′. The height factor cancels in the normalized velocity law. Differentiate the Gaussian integral and normalize the finite column.',
         (a*m*u*(w*w+x*x)+c).diff(u).diff(x)-2*a*m*x,
         w*F.diff(z)-g*F.diff(w),s.integrate(exp(-b*m*w*w/2),(w,-s.oo,s.oo))-Z,
         -2*Z.diff(b)/(m*Z)-1/(b*m),-3*Z.diff(b)/Z-3/(2*b),
         a*(density.subs(z,0)-density.subs(z,l))/(b*m*g)-n,density.diff(z)/b+m*g*density)
    given(28,'276 276.3 278 278.2','Definitions of energy height and of time and crossing averages. Equal masses permit cancelling the common kinetic factor but the two sampling laws differ.',
          (m*g*h-m*g*z)/(m*g)-(h-z),m*x**2/2*2/m-x**2)
    test('324 325 327 328 328.2 328.3','Change variables p=√(2mK), then integrate the square root up to E/(mg).',
         (2*m*x)*sqrt(2*m*x).diff(x)-m*sqrt(2*m*x),
         4*pi*m*sqrt(2*m)*R(2,3)*e**R(3,2)/(m*g)-8*sqrt(2)*pi*sqrt(m)*e**R(3,2)/(3*g))
    power=5*(n-1)/2
    test('333 334 338 340 343 344 346 348 350','Use sum and fraction as coordinates in the product of gamma integrals. Jacobian magnitude equals the sum. The resulting beta factor cancels the previous gamma denominator at each convolution.',
         s.Matrix([t*u,t*(1-u)]).jacobian([t,u]).det()+t,
         s.expand_func(s.gamma(x+1))-x*s.gamma(x),
         power-1+R(3,2)+1-(5*n/2-1),
         (a*s.gamma(R(5,2)))**(n-1)*a/s.gamma(power)*s.gamma(power)*s.gamma(R(5,2))/s.gamma(power+R(5,2))
         -(a*s.gamma(R(5,2)))**n/s.gamma(5*n/2))
    gradient=lambda N:2*R('.0280134')*R('9.81')/(R('6.02214076e23')*R('1.380649e-23')*(5*N-2))
    test('358 358.2 358.3 361 362 363 363.2 366 367 370 371 373 374 375 378 390 392 396 397 398 399 400 429 433 434 440 441','Subtract the fixed particle energy and integrate the remaining shell over K=Wu. The beta mean is (3/2)/(3/2+5(N−1)/2). Use depth from the top for the positive temperature slope. Recompute nitrogen gradients in SI.',
         power-1+R(3,2)-(5*n-4)/2,R(3,2)/(power+R(3,2))-3/(5*n-2),
         sqrt(w*u)*w-w**R(3,2)*sqrt(u),3*(m*g*h-m*g*z)/(5*n-2)-3*m*g*(h-z)/(5*n-2),
         rounded(gradient(10)*1000,'1.38'),rounded(gradient(10**22)*10**24,'1.32'),
         -ln(1-y).diff(y)-1/(1-y),m*g*z/(5*n*k*t/2)-2*(m*g*z/(k*t))/(5*n))
    test('413 413.2 414 414.2 415 416 417 418 424 427','Weight the positive normal velocities by w. In the canonical case the normal second moment doubles. On the finite shell one more square root changes the first beta parameter to 2.',
         s.integrate(w*exp(-c*w),(w,0,s.oo))-1/c**2,s.integrate(exp(-c*w),(w,0,s.oo))-1/c,
         1/(b*m/2)-2/(b*m),2/(power+2)-4/(5*n-1))
    normal=s.Matrix([R(3,5),R(4,5)])
    init=s.Matrix([0,-1])
    transfer=init.dot(normal)*normal
    test('448 449 450 452 453 458 458.2 458.3 458.4 459 460 461 461.2 461.3','Transfer the relative normal component for equal masses. Check both post-impact vectors, the unit normal and energy conservation.',
         normal.dot(normal)-1,*(init-transfer-s.Matrix([12,-9])/25),*(transfer-s.Matrix([-12,-16])/25),
         (init-transfer).dot(init-transfer)+transfer.dot(transfer)-1,R(8,225)-R(4,15)**2/2)
    test('497 498 499 499.2 500 508 529 529.2 537 537.2 538 546 549 549.2 549.3 551 553 553.2 553.3 569 571 571.2 571.3 576 635 639 654','A reversed path negates heat rate at the reflected time, so its weighted integral changes sign. The map RΦ exchanges the endpoint sets and squares to identity. Invariance gives equal measures, opposing entropy increments and the conditional-probability identity.',
         (t-x).diff(x)+1,(t-(t-x))-x,(q-p)+(p-q),a*(x/a)-b*(x/b),
         a*(x/a)-x)
    test('588 590','Average the indicator over the starting measure and time. Markov’s inequality divides the measure by the required occupation fraction.',
         R(1,10**12)/R(1,1000)-R(1,10**9))
    middle=sum(binom(100,i) for i in range(40,61))/2**100
    test('603 605 608 614 614.3','Count all configurations with 40 through 60 successes and specialize the transition binomial to equal probabilities. Then exchange the endpoints using their measure ratio.',
         rounded(middle,'.964800'),rounded(R(10**31,2**100),'7.89'),
         middle*(R(1,2**100)*x/middle)-R(1,2**100)*x)
    from collections import Counter
    from functools import lru_cache
    @lru_cache(None)
    def count(size,total):
        if not size:
            return int(total==0)
        return sum(count(size-1,total-i) for i in range(min(7,total)+1))
    def vectors(size,total):
        if not size:
            if not total:
                yield ()
            return
        for i in range(min(7,total)+1):
            for row in vectors(size-1,total-i):
                yield (i,)+row
    hist=Counter(tuple(row.count(i) for i in range(8)) for row in vectors(7,7))
    for row,total in hist.items():
        assert sum(row)==7 and sum(i*num for i,num in enumerate(row))==7
        assert fac(7)==total*s.prod(fac(num) for num in row)
        remaining=7
        choices=1
        for num in row:
            choices*=binom(remaining,num)
            remaining-=num
        assert choices==total
    test('678 681.2 681.4 681.5 684 686 687 687.3 687.5 694 694.2 694.3 695 695.2 695.3 696 703 704','Enumerate every seven-place composition of seven. Check the number and energy constraints per occupancy, then count label assignments via both a product of successive choices and the multinomial formula.',
         len(hist)-15,sum(hist.values())-1716,binom(13,6)-1716,
         s.combsimp(fac(m)/fac(m-1))-m,s.prod([])-1)
    weights=[sum(total*row[i] for row,total in hist.items()) for i in range(8)]
    test('715 715.3 715.4 720 725 726 728 729 731 741 742 742.2 751','Under pruning, sum first-success probabilities and the last forced draw. Uniform sampling instead weights each digit by the number of admissible suffixes. These probabilities telescope. Compare the exact mean occupancy vector to the stars-and-bars expression.',
         sum(R(1,8**i) for i in range(1,7))+R(1,8**6)-R(18725,131072),
         hist[(6,0,0,0,0,0,0,1)]-7,count(7,7)-1716,count(0,0)-1,count(0,1),
         *(weights[i]-7*binom(12-i,5) for i in range(8)),sum(i*num for i,num in enumerate(weights))-1716*7)
    for N,values in [(7,'.46154 .26923 .14685 .07343'),(700,'.49964 .25018 .12518 .06259'),(7000,'.49996 .25002 .12502 .06251')]:
        prob=R(N-1,2*N-1)
        for i,val in enumerate(values.split()):
            rounded(prob,val)
            prob*=R(N-i,2*N-i-2)
    test('758 763 765 766 767','Cancel factorials in adjacent one-site probabilities. Starting at (N−1)/(2N−1), multiply by (N−j)/(2N−j−2) and check the first four entries at all three sizes.',
         s.limit((n-1)/(2*n-1),n,s.oo)-R(1,2),s.limit((n-j)/(2*n-j-2),n,s.oo)-R(1,2))
    test('774 775 776 781 782','Specialize the multinomial to two cells and check all four values. In Stirling’s leading term the powers cancel against the sampling factors.',
         *(rounded(binom(100,i)*R(i,100)**i*(1-R(i,100))**(100-i),value)
           for i,value in [(50,'.0796'),(90,'.1319'),(99,'.3697'),(100,'1')]),
         sqrt(2*pi*k)/(sqrt(2*pi*k*x)*sqrt(2*pi*k*(1-x)))-1/sqrt(2*pi*k*x*(1-x)))
    import math
    for cap,target in [(7,'.6456'),(100,'.9483'),(10000,'.9990')]:
        def moment(T):
            return math.fsum((j-1)/(1+T*j) for j in range(cap+1))
        lo,hi=0,cap
        assert moment(lo)>0 and moment(hi)<0
        for _ in range(55):
            mid=(lo+hi)/2
            if moment(mid)>0:
                lo=mid
            else:
                hi=mid
        rounded(R(str(1/math.fsum(1/(1+mid*j) for j in range(cap+1)))),target)
    test('788 789 791 792 793 793.2 793.5 795 796 797 798 798.3 799 800 802 805 806 814 815 816','Eliminate the normalization multiplier. Bisect the original mean constraint, avoiding the spurious zero root. The derivative of g at zero sums 1−i. Bound the tail by the harmonic sum divided by t.',
         (1/a)/(1+b*i/a)-1/(a+b*i),i/(1+t*i)-(1-1/(1+t*i))/t,
         p+1-p*(p+1)/2-(p+1)*(1-p/2),
         p-2*(1+ln(p))+1+2*(1+ln(p))-(p+1),s.limit((1+p-2*(1+ln(p)))/(p+1),p,s.oo)-1)
    entropy=x*ln(x)-x
    test('830.2 830.4 830.5 831 836 836.2 842 842.2 848 848.2 849 849.2 849.3 849.4 849.5 850 854 858 862','Differentiate the exact log-gamma objective before taking its leading Stirling part. The latter has diagonal Hessian 1/w and affine log occupancies, hence constant adjacent ratios. Handle empty cells separately by 0!=1.',
         s.loggamma(x+1).diff(x)-s.polygamma(0,x+1),entropy.diff(x,2)-1/x,
         exp(-a-b*(i+1))/exp(-a-b*i)-exp(-b),s.limit(x*ln(x),x,0,dir='+'),fac(0)-1)
    def remainder(num):
        return ln(fac(num))-num*ln(num)+num if num else s.Integer(0)
    row=(0,2,3,5)
    weighted=fac(10)*s.prod((i+1)**num/fac(num) for i,num in enumerate(row))
    hh=-sum(num*ln(R(num,10*(i+1))) for i,num in enumerate(row) if num)
    test('874 874.2 874.3 875 877 878 880 886 890 892 895 1258','In the multinomial expand each log factorial into its leading terms and remainder. The degeneracy terms cancel from the error. Test a row with one empty cell. Bounding the occupied-cell remainders gives the lower bound and the multinomial expansion gives the upper bound.',
         remainder(0),remainder(1)-1,
         s.expand_log(ln(weighted)-hh-remainder(10)+sum(map(remainder,row))))
    kl=z*ln(z)-z+1
    test('903 903.2 903.3 913 914 914.2 914.3 916 919 920 921 922 924 926 928 931 934 1015 1016','Substitute the exponential reference in the entropy difference. Normalization removes the linear and partition terms and the mean energy gives the β term. Convexity makes equality unique. Extremal energies leave only one occupied cell for distinct energies.',
         s.expand_log(ln((g*exp(-b*e)/x)/g))+b*e+ln(x),kl.subs(z,1),kl.diff(z).subs(z,1),kl.diff(z,2)-1/z,
         s.limit(kl,z,0,dir='+')-1,fac(n)/fac(n)-1)
    witness=(2*z+4)*kl-3*(z-1)**2
    test('939 941 942 943 945 945.2 951 952 954 958 958.2 959 994 996 1002 1004 1008 1012','For each floor deficit θ at j, add jθ to the unit cell and subtract (j−1)θ at zero. This conserves mass and energy. In the unequal-energy variant move only the deficit to the first cell. Apply the quadratic relative entropy bound and differentiate the scalar Pinsker witness.',
         j*t-(j-1)*t-t,j*t-j*t, x*(x/y-1)-(x-y)**2/y-(x-y),
         witness.subs(z,1),witness.diff(z).subs(z,1),witness.diff(z,2)-4*ln(z)-4/z+4)
    poly=sum((i-1)*x**i for i in range(8))
    root=R(str(s.nsolve(poly,x,R(1,2),prec=30)))
    dist=[root**i/sum(root**j for j in range(8)) for i in range(8)]
    bound=21**2/dist[0]+27**2/dist[1]+sum(1/qi for qi in dist[2:])
    def exponent(N):
        return 6*ln(N+1)+8*(1+ln(N)/2)+bound/N-R(N,200)
    assert all(exponent(N)<-power*ln(10) for N,power in [(100000,163),(1000000,2107)])
    test('974 975 976 977 978 980 982 985 987','Solve the finite mean equation at seven, then sum the eight reciprocal probability terms and evaluate the concentration inequality at the three stated sizes.',
         rounded(bound,'4256.7'),rounded(exponent(10000),'50.5'),rounded(dist[0],'.4933'))
    test('1024 1025 1026 1027 1028 1028.2 1028.4 1028.5 1030 1035 1036 1037.2 1039 1041 1050 1050.2 1050.3 1051 1052 1063 1063.2 1064 1064.2','Multiply the mean numerator by (1−x)². The extraneous root at unity requires a check in the original mean equation. Verify the finite degree-nine example and the unbounded 13-particle case separately.',
         s.expand(poly*(1-x)**2-(6*x**9-7*x**8+2*x-1)),
         s.expand((x-R(1,2)-7*x**8/2+3*x**9)*2-(6*x**9-7*x**8+2*x-1)),
         s.expand((1-x)*sum(x**i for i in range(8))-1+x**8),poly.subs(x,1)-20,
         13*(1-R(19,32))-R(169,32),R(169,32)-R('5.28125'))
    approx=100*ln(10000)+100-ln(10**6)+ln(100)/2-ln(2*pi)/2
    printed('1080 1089 1091 1092','Compute the exact binomial coefficient by selecting the 99 separators. The corrected asymptotic constant removes the extra −1 from the print.',
            rounded(ln(binom(1000099,99)),'1008.606'),rounded(approx,'1008.602'),rounded(approx-1,'1007.602'))
    test('1097 1100 1101 1101.2 1102 1107 1108 1109 1116','The unbounded geometric law has x=μ/(μ+ε). Divide its mass by cell width and take the exponential limit at fixed E. Compute absolute errors at E=1 and μ=2.',
         (1-u/(u+e))/e-1/(u+e),s.limit(ln(1+x)/x,x,0)-1,
         *(rounded(abs((2/(2+R(1,N)))**N/(2+R(1,N))-exp(-R(1,2))/2)*N*10,goal)
           for N,goal in [(10,'1.09'),(100,'1.13'),(1000,'1.14')]))
    test('1130 1132 1135 1136 1149 1154 1156 1161 1165 1170 1171 1172 1261 1288 1291 1303 1304 1305 1306 1307 1307.2 1308 1310 1311 1312','Substitute q=FΔ and f=nF. The reference volume cancels the cell logarithm. With singleton cells W=n! and the missing remainder stays of order one. Contrast with a fixed grid where the cell count is independent of n.',
         s.expand_log(ln(f*d)-ln(f*u)-ln(d/u)),
         s.expand_log(n*f*ln(n*f)-n*f*ln(f)-n*f*ln(n)),
         rounded(ln(1000)-ln(fac(1000))/1000,'.996'),
         (2*a/x)**3-8*a**3/x**3,s.limit(k*(1+ln(n)/2)/n,n,s.oo))
    test('1200 1207 1216','The Gaussian tail bound follows by replacing one by u/a above a and using the exponential primitive. The three-dimensional mean fixes β.',
         (-exp(-c*u*u)/(2*c*a)).diff(u)-u/a*exp(-c*u*u),3/(2*(3/(2*u)))-u)
    test('1229 1230 1231 1231.2 1231.3 1233 1235 1239 1241 1244 1246 1248 1250 1251 1253 1253.2 1319 1320 1326 1326.2 1330 1330.2 1330.3 1332 1346 1346.2 1347 1348 1348.2 1349 1349.3 1349.4 1352 1356 2525 2527 2528 2529 2530','Square the one-dimensional Gaussian integral and integrate in polar coordinates. Log differentiation gives the kinetic energy. Use the spherical Jacobian to change speed to energy. Subtracting the mean velocity removes its kinetic contribution.',
         s.integrate(2*pi*x*exp(-a*x*x),(x,0,s.oo))-pi/a,
         s.integrate(exp(-a*x*x),(x,-s.oo,s.oo))-sqrt(pi/a),
         -ln((pi/a)**R(3,2)).diff(a)-3/(2*a),3*m/(4*(3*m/(4*u)))-u,
         n/v*(a/pi)**R(3,2)*v*(pi/a)**R(3,2)-n,
         4*pi*(2*e/m)*sqrt(2*e/m).diff(e)-4*pi*sqrt(2)*sqrt(e)/m**R(3,2),
         4*pi*sqrt(2)*sqrt(e)/m**R(3,2)*(b*m/(2*pi))**R(3,2)-2*b**R(3,2)*sqrt(e/pi),
         (w-2*v*v+v**2)*m/2-w*m/2+m*v**2/2)
    test('1267 1269 1279','Elastic scattering reflects the relative velocity while preserving the center velocity. The change into and out of center coordinates has reciprocal determinants and reflection has determinant −1, hence absolute Jacobian one.',
         ref.det().simplify()+1,s.Matrix([[a/(a+b),b/(a+b)],[1,-1]]).det()+1)
    test('1358 1361 1370 1371 1374 1376 2299','Expand ln(f/f_ref) through the reference maximizer. The remaining affine combination of mass and energy integrates to zero. The normalized integrand has a unique minimum at unity.',
         s.expand_log(x*ln(x/r)-y*ln(y/r)-x*ln(x/y)-(x-y)*ln(y/r)),
         y*kl.subs(z,x/y)-x*ln(x/y)+x-y,kl.diff(z,2)-1/z)
    omega=3*n/2+n*ln(v*r/n*(4*pi*u/(3*m))**R(3,2))
    example=omega.subs({n:7,v:3,r:1,u:2,m:1})
    test('1386 1389 1390 1390.2 1394 1395 1396 1405 1416 1417 1418 1419 1420 1421 1422 1423 2535','Insert the normalized Gaussian in Ω. The quadratic term contributes 3N/2. Differentiate with the same fixed reference and evaluate for seven particles.',
         omega.diff(v)-n/v,omega.diff(u)-3*n/(2*u),
         s.expand_log(omega-3*n/2+n*ln(n/v*(3*m/(4*pi*u))**R(3,2)/r)),
         R(3,8)-R('.375'),7*2-14,rounded(example,'26.8873'))
    test('1431 1431.2 1449 1450 1450.2 1450.3 1450.4 1452 1452.2 1460 1461 1464 1464.2 1468 1468.2 1468.3 1468.5 1468.7 1469 1469.2 1508 1509 1510 1511 1513 1515 1515.3 1515.4 2536 2537 2538 2539','Even velocity density makes twice the positive half-space moment the full moment. Isotropy divides it by three. The two paths have different heat but the same integral of reversible heat divided by the mean energy.',
         m*n/v*(2*u/m)/3-2*n*u/(3*v),R(2,3)*omega.diff(u)-n/u,
         R(2,3)*omega.diff(v)-2*n/(3*v),2*n*(3*k*t/2)/3-n*k*t,
         rounded(1+R(4,3)*ln(2),'1.92420'),rounded(1+R(2,3)*ln(2),'1.46210'),
         rounded(R(5,3)*ln(2),'1.15525'),rounded(R(5,2)*ln(2),'1.73287'))
    constant=7+7*ln(4*pi/3)-R(14,3)*ln(7)
    printed('1471 1474 1480 1485 1485.2 1486 1489 1493 1494 1494.2 1495 1496 1497','Differentiate the printed 2/3 exponent and the corrected 3/2 exponent separately. Only the latter returns N/μ. Verify the additive reference constant numerically.',
            (2*n/3*ln(v*u**R(2,3))).diff(u)-4*n/(9*u),
            (2*n/3*ln(v*u**R(3,2))).diff(u)-n/u,
            rounded(ln(2),'.69315'),rounded(R(4,9)*ln(2),'.30807'),
            rounded(constant,'7.9460'),rounded(2*example/3-constant,'9.9789'),rounded(2*example/3,'17.9249'))
    gas=R('8.314462618')
    test('1520 1520.2 1522 1523 1523.2 1523.3 1523.4 1523.5 1523.6 1524 1525 2351 2352 2353 2354 2540 2540.2 2540.3 2541 2541.2 2542 2544','Use SI k_B and N_A to form the molar gas constant. For the half-mole example integrate first at constant volume then at fixed temperature.',
         rounded(R('1.380649e-23')*R('6.02214076e23'),'8.31446'),
         rounded(R('1.380649')*450/100,'6.2129'),
         rounded(gas*ln(2),'5.7631'),rounded(3*gas*ln(2)/2,'8.6447'),rounded(2*gas*ln(2)/3,'3.8421'),
         rounded(gas*300*ln(2),'1728.94'),rounded(450*gas,'3741.5'),
         rounded(gas/2*(ln(3)+R(3,2)*ln(R(3,2))),'7.0956'),rounded(gas*150*R(3,4),'935.38'))
    bath=3*x/2*ln(1+2*ln(2)/(3*x))
    test('1529 1530 1541 1547 1548 1550 1558 1558.2 1562 1562.2 1562.3 1563 2553 2554 2557 2557.2 2558','At fixed energy the volume term alone changes on free expansion. The reversible return has the opposite sign. Insert the energy of compression into a finite bath and expand at large bath size.',
         s.expand_log(omega.subs(v,2*v)-omega-n*ln(2)),rounded(R(2,3)*ln(2),'.46210'),
         rounded(bath.subs(x,10),'.67761'),rounded(bath.subs(x,1000),'.69299'),
         s.limit(bath,x,s.oo)-ln(2),rounded(gas*ln(2)/2,'2.8816'))
    cv=m*w*(1+k)/3
    test('1569 1569.2 1570 1570.2 1579 1586 1586.3 1587 1591 1598 1599 1606 1618 1619.2 1619.3 1620 1628 1630 1631 1632 1633 1639 1640 1643 1644 1645 1655 1656 1658 1662 1803 1804 1814 1815 1818 1819 1820 1821 1822 1853 1857 1858 1859 2143 2144 2147 2147.2 2371 2372 2594 2595 2596 2597 2599 2601 2603 2605 2606 2607 2608 2610',
         'Differentiate the quadratic energy with respect to temperature. The constant-pressure increment is Nk_B. Compare translational kinetic energy to total heat, then invert γ to recover the effective number of terms.',
         (f*n*k*t/2).diff(t)-f*n*k/2,(f/2+1)/(f/2)-1-2/f,
         1+(n-3)/3+e/3-(n+e)/3,(cv+2*w/3)/cv-1-2/(m*(1+k)),
         (n*3*r/2+e*r)/(3*r/2)-n-2*e/3,rounded(2/R('.408'),'4.90196'),
         *(1+R(2,size)-target for size,target in [(3,R(5,3)),(6,R(4,3)),(7,R(9,7)),(13,R(15,13)),(12,R(7,6))]),
         6*(1+R(1,6))-7,rounded(2*R('2.5')*gas*10,'415.72'))
    printed('1649','With ε defined using R, the heat ratio contains 2ε in the denominator. Evaluate n=2, ε=1 to distinguish the printed expression.',
            1+R(2,3)/(n+2*e/3)-(2+3*n+2*e)/(3*n+2*e),R(9,7)-R(5,4)-R(1,28))
    wave=s.sin(2*pi*x/l)*s.cos(2*pi*v*t)
    rho=s.Function('rho')(x,t)
    vel=s.Function('vel')(x,t)
    test('1667 1668 1669 1670 1670.2 1671 1673 1674 1675 1676 1680 1681 1682 1683 1684 1685.2 1685.4 1686 1687 1688 1690 2559 2560 2561 2563 2564 2564.2','Linearize both conservation laws about constant density at rest and differentiate to eliminate the mixed velocity derivative. Along an adiabat use c_P=c_V+R_s. Check the standing wave and its node spacing.',
         (rho.diff(t)+d*vel.diff(x)).diff(t)-(d*vel.diff(t)+c*c*rho.diff(x)).diff(x)-rho.diff(t,2)+c*c*rho.diff(x,2),
         (c+r)/c-1-r/c,wave.diff(t,2)-(l*v)**2*wave.diff(x,2),wave.subs(x,l/2),2*v*l/2-l*v)
    import csv
    from pathlib import Path
    with Path(__file__).with_name('ch28').joinpath('step6-checks/heats/mercury.csv').open() as stream:
        mercury=[list(map(R,line[2:9])) for line in list(csv.reader(stream))[1:]]
    Hg=R('6.9783')
    air=R('1.405')
    def factor(T,L,H,D,Log,*rest):
        return (D/L)**2*Hg*10**(10-Log)*(273+T)/(273+H)
    first=10**R('-.00264')
    sample=10**R('-.00298')
    therm=[2860,2902,2955,3335,3350,3305,3420,3425,3388,3505,3415,3283,3385,3380,3465,3405]
    mean=sum(line[5] for line in mercury)/16
    control=sum(line[5]*(273+line[2])/(273+R(q0,10)) for line,q0 in zip(mercury,therm))/16
    ratio=(x/y)**2*h/d*t/u
    printed('1701 1702 1703 1705 1709 1745 1752 1753 1754 1755 1756 1757 1764 1764.2 1773 1793 1794 1798 1799 2360 2362 2364 2569 2570 2571 2573 2574 2575 2576 2583 2584',
         'The common driving frequency cancels. Convert tabulated logarithms to density factors before applying the squared spacing ratio. Compare the printed mean with the alternate thermometer mean and propagate first-order fractional errors.',
         rounded(first,'.993940'),rounded((R('19.78')/R('35.14'))**2,'.316847'),
         rounded(Hg/first,'7.02085'),rounded(R('295.7')/R('548.4'),'.539205'),
         *(ratio.diff(var)*var/ratio-power for var,power in zip((x,y,d,t,u),(2,-2,-1,1,-1))),
         rounded(mean,'1.18636'),rounded(control,'1.18734'),rounded(air*control,'1.668'),
         rounded(R('1.186')*R('1.3945'),'1.654'),rounded(R('1.186')*air,'1.666'),
         rounded(sample,'.993162'),rounded(Hg/sample,'7.02635'),
         rounded(R('296.2')/R('610.6'),'.485097'),
         rounded((24/R('40.70'))**2*Hg/sample*R('296.2')/R('610.6')*air,'1.6652'))
    gasA=b/(1+a*x)-w/v*(p/(1+a*y)-b/(1+a*x))
    indicated=(p-gasA)/(a*gasA-g*p)
    test('1723 1728 1730 1730.2 1731 1733 1734 1735 1736 1737','Collect the dead volume and calibration terms, cross-multiply and solve the linear equation for the indicated temperature.',
         p*(1+g*indicated)-gasA*(1+a*indicated),
         gasA*v+w*p/(1+a*y)-b*(v+w)/(1+a*x))
    printed('1758 1759 1760 1806 1807 1813','Row 13 gives 1.185273 rather than the printed 1.1843, as the chapter notes. Carry the air multiplier through the heat ratio before rounding.',
            mercury[12][3]-R('23.92'),mercury[12][5]-R('1.1843'),mercury[12][6]-R('1.664'),
            rounded(factor(*mercury[12]),'1.185273'),rounded(R('.169')*(air-1)/R('.666'),'.10277'),
            rounded(R('.169')*(air-1)/(air*R('1.186')-1),'.10272'))
    sphere=s.Matrix([r*s.sin(x)*s.cos(y),r*s.sin(x)*s.sin(y),r*s.cos(x)])
    jac=sphere.jacobian([r,x,y])
    test('1825 1836 1839 1840 1840.2','Change to the center and relative velocity and compute the spherical kinetic metric. Fixing radius suppresses radial motion. The quadratic spring adds a single potential term.',
         a*(v+b*w/(a+b))**2+b*(v-a*w/(a+b))**2-(a+b)*v**2-a*b*w**2/(a+b),
         *(jac.T*jac-s.diag(1,r**2,r**2*s.sin(x)**2)))
    H=s.Function('H')(q,p)
    X=s.Matrix([H.diff(p),-H.diff(q)])
    M=s.Matrix([[a,b],[c,d]])
    B=s.Matrix([[e,f],[g,h]])
    test('1863 1875 1876 1877 1877.2 1877.3 1877.4 1877.5 1878 1879 1883 1884 1891 1894 1894.2 1894.3 1895 1897 1897.2 1899','Fixing one regular energy constraint leaves 2n−1 coordinates. Hamiltonian flow has zero energy derivative and zero divergence by commuting mixed derivatives. In the determinant expansion only replacing a row by itself survives. Check the trace coefficient explicitly in dimension two.',
         X.dot(s.Matrix([H.diff(q),H.diff(p)])),X.jacobian([q,p]).trace(),
         (M+t*B*M).det().diff(t).subs(t,0)-B.trace()*M.det(),s.eye(2).det()-1)
    test('1907 1910 1914 1916 1920 1920.2 1923 1923.2 1923.3 1926 1926.2 1926.3 1932 1938','On a chart where one Hamiltonian derivative is nonzero, implicit slopes are ratios of derivatives. The graph area factor converts its coordinate Jacobian to reciprocal gradient norm. Invariance of every energy band implies equality of continuous shell integrals by differentiating the upper endpoint.',
         sqrt(1+(b/a)**2+(c/a)**2)/sqrt(a*a+b*b+c*c)-1/a,
         (s.integrate(P(x),(x,e,e+t))).diff(t)-P(e+t),x/y*y-x)
    avg=2*sqrt(e)*s.gamma(R(3,4))**2/(s.gamma(R(5,4))*s.gamma(R(1,4)))
    test('1943 1944','At fixed q integrate out both roots for p. Substituting q⁴/(4E) gives B(3/4,1/2)/B(1/4,1/2) times 2√E. The shell weight scales as E to power −1/4, which also determines finite-band means.',
         rounded(avg.subs(e,R('1.3')),'1.041999'),
         *(rounded((avg*(3*((e+t)**R(5,4)-e**R(5,4))/(5*sqrt(e)*((e+t)**R(3,4)-e**R(3,4)))-1)).subs({e:R('1.3'),t:R(1,i)})*10*i,'2.0') for i in [10,100,1000]))
    action=s.Function('A')(x,y,e)
    test('1957 1957.2 1957.3 1958 1967 1968 1970 1982','The endpoint terms enter with opposite signs. Commuting cross derivatives gives transposed blocks up to sign, hence equal absolute determinants. On an energy section use dE/dp₁=q̇₁ with a consistent orientation.',
         action.diff(x,y)-action.diff(y,x),action.diff(x,e)-action.diff(e,x),
         (-M.T).det()-M.det(),(p**2/(2*m)).diff(p)-p/m)
    meanK=e/2-e*(s.sin(2*w*t+2*x)-s.sin(2*x))/(4*w*t)
    test('1990 1992 1993 1998 2002 2003 2374 2375 2380 2381 2612 2613 2618 2633 2634','Integrate the double-angle expression and bound its sine difference by two. Equal phase volume per oscillator per unit energy follows from r dr=dH. The invariant energy split prevents time and shell averages from agreeing generally.',
         s.trigsimp((meanK*t).diff(t)-e*s.sin(w*t+x)**2),
         rounded(meanK.subs({w:1,e:9,t:10000,x:0}),'4.49987'),
         rounded(meanK.subs({w:sqrt(2),e:1,t:10000,x:0}),'.50001'),
         (r*r/2).diff(r)-r,R(3,2)-R('1.5'),R(4,4)-1)
    test('2014 2020 2021 2028 2030 2030.2 2031 2033 2039 2039.2 2039.4 2039.5 2040','Diagonalize the positive quadratic form. Rescaling each eigenvector gives a unit square. The derivative of ball volume scales as energy to n/2−1 and the gamma integral fixes the normalization. Coordinate symmetry divides the fixed kinetic energy equally.',
         a*(sqrt(2/a)*x)**2/2-x*x,(e**(n/2)).diff(e)-n/2*e**(n/2-1),
         pi**(n/2)/s.gamma(n/2)*s.gamma(n/2)-pi**(n/2),n*((e-v)/n)-(e-v))
    test('2049 2054 2055 2055.2 2055.3 2056 2057 2065 2066 2068 2070 2073 2077 2081','The two blocks have beta parameters r/2 and (n−r)/2. Shift the first parameter once and twice to compute moments. Compare the zero-velocity density to its Gaussian limit using the exact gamma ratio.',
         (r/2)/(n/2)-r/n,(r/2)*(r/2+1)/((n/2)*(n/2+1))-r*(r+2)/(n*(n+2)),
         (r*(r+2)/(n*(n+2))-(r/n)**2)/(r/n)**2-2*(n-r)/(r*(n+2)),
         *(rounded(sqrt(R(2,N))*s.gamma(R(N,2))/s.gamma(R(N-1,2)),target)
           for N,target in [(3,'.7236'),(30,'.9748'),(300,'.9975')]),
         rounded(sqrt(R(2,2*10**20+2))*10**10,'1.0'))
    weight=exp(-b*P(x))
    test('2085 2093 2096 2099 2100 2100.2 2100.3 2102 2588 2591 2592','Integrate the derivative of x exp(−βH). The endpoint term vanishes for unbounded quadratic momentum. Dividing by the partition function gives k_BT per xH_x and half as much for the energy.',
         (x*weight).diff(x)-weight+b*x*P(x).diff(x)*weight,
         p*(p*p/(2*i)).diff(p)-p*p/i,1/(1/(k*t))-k*t)
    import mpmath as mp
    with mp.workdps(30):
        def trunc(A):
            return R(str(mp.quad(lambda x:x*x*mp.exp(-x*x/2),[0,A])/mp.quad(lambda x:mp.exp(-x*x/2),[0,A])))
        def angle(Ht):
            prob=lambda x:mp.exp(-Ht*(1-mp.cos(x)))
            return R(str(mp.quad(lambda x:x*Ht*mp.sin(x)*prob(x),[0,mp.pi])/mp.quad(prob,[0,mp.pi])))
        test('2115 2116 2116.2 2118 2120 2122 2124 2129 2131 2132 2137','Verify the finite boundary contribution by quadrature of the observable itself on both bounded domains. Away from the polar coordinate singularities each rotor momentum remains an unbounded quadratic.',
             *(rounded(trunc(A),target) for A,target in [(0.5,'.0806'),(1,'.2911'),(2,'.7737'),(4,'.9989')]),
             rounded(angle(mp.mpf('.1')),'.0974'),rounded(angle(1),'.7094'),
             s.sin(0),s.sin(pi))
    test('2155 2156 2157 2158 2168 2176 2176.2 2177 2190 2198','An invariant function annihilates each translate difference by unitary change of variables. Orthogonality for every test function gives the converse. Only two end intervals remain in the averaged difference. An invariant set of intermediate mass would give a nonconstant steady density by normalization.',
         (P(t+u)-P(u))-(P(t)-P(0))-(P(t+u)-P(t)-P(u)+P(0)),
         s.limit(2*u/t,t,s.oo),a*(1/a)-1)
    test('2206 2211 2212','Invariance reduces the double time integral to the time difference. Each positive lag has length Θ−s, and exchanging the two times doubles that triangle. Verify on every nonnegative monomial lag.',
         2*(t*t**(n+1)/(n+1)-t**(n+2)/(n+2))/t**2-2*t**n/((n+1)*(n+2)))
    test('2230 2252 2253 2333 2412 2419 2427 2433 2437 2439 2440 2441 2442 2443 2454 2455','Use the reciprocal odd index for the log expansion. Rescale the gravitational energy by 5Nk_BT/2. Integrate the four-particle height density and derive both sampling means from the beta recurrence.',
         (1+shift)/(1-shift)-(n+1)/n,m*g*z/(5*n*k*t/2)-2*(m*g*z/(k*t))/(5*n),
         s.integrate((1-y)**8,(y,R(1,2),1))/s.integrate((1-y)**8,(y,0,1))-R(1,512),
         (u**a*(1-u)**b).diff(u)-a*u**a*(1-u)**b/u+b*u**a*(1-u)**b/(1-u),
         R(3,2)/9-R(1,6),2/R(19,2)-R(4,19))
    pos=v*(1-exp(-b*t))/b
    test('2322 2323 2324 2325 2326 2327 2391 2392 2394 2395 2396 2397 2398 2401 2401.2 2402 2403 2406 2407 2407.2 2407.3 2408','Substitute the positive impact root in the ballistic trajectory. For drag, differentiate the exponential solution and apply the same decaying law from the reflected velocity. The time-reflected path instead requires negative friction.',
         R(1,2)**2+R(1,2)-R('.75'),pos.diff(t,2)+b*pos.diff(t),pos.subs(t,0),pos.diff(t).subs(t,0)-v,
         rounded(8*(1-exp(-1)),'5.0570'),rounded(8*(1-exp(-1))**2,'3.1966'),
         -4*exp(-1)**2+4*exp(-2),pos.subs(t,2-u).diff(u,2)-b*pos.subs(t,2-u).diff(u))
    ratio=(sqrt(13)-1)/6
    probs=[ratio**i/(1+ratio+ratio**2) for i in range(3)]
    ent=lambda row:-sum(val*ln(val) for val in row)
    test('2345 2347 2348 2476 2485 2486 2497 2501 2504 2505 2508 2509 2509.2 2509.3 2511 2515 2516 2518 2521 2522','Count the remaining triples with stars and bars. In the twelve-particle exercise solve the geometric mean constraint and compare the entropy maximum to the feasible integer row. The entropy gap is a divergence since the log reference is affine in level.',
         sum(binom(8-i,2) for i in range(7))-84,sum(probs)-1,probs[1]+2*probs[2]-R(1,2),
         *(rounded(val,goal) for val,goal in zip(probs,['.616204','.267592','.116204'])),
         *(rounded(12*val,goal) for val,goal in zip(probs,['7.394','3.211','1.394'])),
         rounded(ent([R(7,12),R(1,3),R(1,12)]),'.887694'),rounded(ent(probs),'.901235'))
