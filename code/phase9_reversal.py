"""Entropy, elastic scattering, the H theorem and recurrence in Chapter 31."""
from math import comb
import sympy as s
from phase9_steps import R,rounded


def reversal(case,given):
    def test(keys,note,*checks):
        case(31,keys,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    gas=R('8.314462618')
    S=c*ln(t)+r*ln(v)
    T=(z-x-b*ln(w))/d
    test('57 72 72.3 74 75 76 83 100 101 103 103.2 106 106.2 131 146 156',
         'Integrate dU/T and p dV/T for constant heat capacity. The entropy differential vanishes on a reversible adiabat. With the common temperature the exchanged heats cancel. Solve first for log T from gas 2, then for log V₁. At fixed volume the derivative 1/T is positive. The net lift vanishes for equal endpoint energies.',
         S.diff(t)-c/t,S.diff(v)-r/v,s.integrate(r*t/y,(y,a,b))-r*t*ln(b/a),
         S.subs({t:t*(a/v)**(r/c)})-S.subs(v,a),q/t+(-q)/t,d*T+b*ln(w)-(z-x),
         c*T+r*((x-c*T)/r)-x,(u-w).subs(u,w))
    phi=c-r*t*ln(v/a)
    test('164 164.2 165 982 985 995 995.2 999 1004 1005 1007 1009 1009.2 1011 1012 1017 1018 1024 1025 1028 1029 1030 1092 1094 1094.2 1098 1099 1100 1103 2310 2369 2370 2371 2484 2484.2 2485 2486.2 2583 2584 2585',
         'Integrate the pressure separately along the two isotherms. The pressure coefficient has nonzero temperature derivative, so work depends on the path. Differentiate the proposed potential, including its temperature term. In free expansion external work and heat vanish while the equilibrium entropy increases.',
         phi.diff(v)+r*t/v,phi.diff(t)+r*ln(v/a),(r*t/v).diff(t)-r/v,
         (t*S.diff(v)-r*t/v),t*S.diff(t)-c,
         rounded(gas*ln(2),'5.763'),rounded(300*gas*ln(2),'1729'),rounded(300*gas*ln(2),'1728.9'),
         rounded(3*gas/2*300*(1-2**(-R(2,3))),'1384.5'),
         rounded(100*gas*ln(2),'576.3'),rounded(gas*R('373.15')*ln(2),'2150.5'),
         rounded(1-R('273.15')/R('373.15'),'0.268'))
    entropy=c*ln(1-q/(c*a))+d*ln(1+q/(d*b))
    best=c*d*(a-b)/(c+d)
    temp=(a*c+b*d)/(c+d)
    first={a:400,b:300,c:100,d:200}
    second={a:500,b:200,c:200,d:100}
    test('170 172 173 174 174.2 174.3 175 176 177 178 179 181 182 2311 2312 2313 2314 2391 2393 2394 2394.2 2395 2396 2397 2397.2 2398 2399 2400 2401 2402 2404',
         'Integrate C/T for each body, subtracting the heat lost from the heat gained. The second derivative is negative. Equal temperatures maximize the sum. For the second zero exponentiate and take the nonzero root within both positive-temperature domains.',
         entropy.diff(q).subs(q,best),entropy.diff(q,2)+c/(q-a*c)**2+d/(q+b*d)**2,
         a-best/c-temp,b+best/d-temp,rounded(best.subs(first),'6667'),
         rounded(entropy.subs(q,best).subs(first),'2.840'),
         rounded(s.nsolve(entropy.subs(first),q,13000,prec=40),'12915'),
         best.subs(second)-20000,temp.subs(second)-400,rounded(entropy.subs(q,best).subs(second),'24.69'),
         (1-x)**2*(1+5*x)-1-x*(3-9*x+5*x**2),rounded((9-sqrt(21))*10000,'44174'))
    A=x-2*n*(x-y)/(m+n)
    B=y+2*m*(x-y)/(m+n)
    test('15 192 196 201 217 221 221.2 224 228 232 239 242 243 441 444 445 446 450 454 456 456.2 456.3 475 476 623 633 648 655 655.2 656 657 659 659.2 660 661 662 672 674 750 800 803 804 805 813',
         'Resolve velocity along the contact normal. Tangential components stay fixed. Momentum and kinetic energy conservation reverse relative normal speed. This reflection has unit absolute Jacobian and exchanges equal-mass axial velocities. The collision count multiplies the swept volume by both densities. With χ=π−2ϑ the angular element gains a factor 1/4.',
         m*(A-x)+n*(B-y),m*(A**2-x**2)+n*(B**2-y**2),A-B+(x-y),
         s.Matrix([A,B]).jacobian([x,y]).det()+1,A.subs(n,m)-y,B.subs(n,m)-x,
         s.Matrix([(x+y)/2,x-y]).jacobian([x,y]).det()+1,
         s.sin(pi-2*t)/2-s.sin(t)*s.cos(t),((a+b)/2)**2-(a+b)**2/4)
    def collision(X,Y,angle,after,gain):
        normal=s.Matrix([s.cos(angle),s.sin(angle)])
        U,V=s.Matrix([X,0]),s.Matrix([Y,0])
        J=(U-V).dot(normal)*normal
        return [*(U-J-s.Matrix(after)),*(V+J-(U+V-s.Matrix(after))),
                X**4+Y**4-(U-J).dot(U-J)**2-(V+J).dot(V+J)**2-gain]
    test('297 298 299 300 301 302 310 310.2 310.3 310.4 2319 2320 2321 2326 2327 2407 2408 2409 2410 2411 2412 2416 2416.2 2417',
         'Project the relative velocity onto the given normal and transfer that component. Compare sums of fourth powers of speeds before and after. The Maxwell products agree by conservation of energy. Axial impact only permutes the factors.',
         *collision(2,0,pi/4,[1,-1],8),*collision(3,-1,pi/3,[2,-sqrt(3)],24),
         *collision(3,-1,0,[-1,0],0),rounded(exp(8*R(1,4)),'7.39'),rounded(exp(24*R('.1')),'11.02'))
    test('248 249 250 256 275 277 284 285 285.2 295 296 355 356 358 359 362 364 367 368 795 796 815 817 818 819 823 824 825 828 832 833 843 844 844.2 845 1919 1920',
         'Cancel the common cell volume and density factors. Differentiation along energy exchange forces equal log slopes. In vector form, angular constancy makes the gradient difference parallel to the relative velocity. Comparing two independent directions forces one scalar coefficient, with a third direction covering parallel vectors. Integrate, impose evenness and normalize using three Gaussian integrals. Matching moments cancels the log Maxwell term in relative entropy.',
         ((x+q)+(y-q))-x-y,((x+q)**2+(y-q)**2).diff(q)-2*((x+q)-(y-q)),
         (sqrt(pi)*a)**3/(a*sqrt(pi))**3-1,(a+b*x+c*x**2).diff(x)-b-2*c*x,
         (a+b*x+c*x**2)-(a-b*x+c*x**2)-2*b*x,
         (b/pi)**R(3,2)*sqrt(pi/b)**3-1,(x*ln(x/y)-x+y).diff(x,2)-1/x)
    test('314 319 319.2 327 332 333 335 336 339 340 342 344 348 349 349.2 350 350.2 350.3 350.4 411 425 429 433 491 498 500 500.2 500.3 610 611 614 905',
         'Reverse both velocities and the time parameter. Conjugating the flow by reversal gives the inverse, so a stationary law remains stationary under reversal. An even observable has equal forward and backward averages over a reversal-invariant set. A derivative at zero then equals its negative. Even one-body data alone do not enforce independence for an interval.',
         -(-(x-y))-(x-y),exp(-a*(-x)**4)-exp(-a*x**4),
         s.Function('H')(-t).diff(t).subs(t,0)+s.Function('H')(t).diff(t).subs(t,0),
         *(s.diag(1,-1)*s.Matrix([[1,t],[0,1]])*s.diag(1,-1)-s.Matrix([[1,-t],[0,1]])))
    test('379 386 387 387.2 389 389.2 389.3 390 392 393 393.2 399 465 469 479 482 485 489 684 694 695 699 710 711 712 733 739 760 775 776 777 777.2 778 779 782 785 787 788 789 790 1947',
         'On a cycle sum log ratios bounded by ratio minus one. Differences telescope, with equality only for equal weights. In the collision integral exchange the particles and reverse the collision. Average the four terms for one species or the two terms for unlike species. Conservation removes the unit term in the derivative of f log f. Strict increase of log gives equality precisely at equal products.',
         (x*ln(x)).diff(x)-1-ln(x),x*(y/x-1)+y*(z/y-1)+z*(x/z-1),
         (x-y)*(ln(y)-ln(x))+(x-y)*ln(x/y),
         (x*(ln(y)-ln(x))+y*(ln(x)-ln(y)))/2+(x-y)*ln(x/y)/2,
         (x-1-ln(x)).diff(x)-(x-1)/x,ln(x).diff(x)-1/x)
    test('721 723 724 725 726 727 728 729 853 869 870 874 878 879 880 881 883 884 2048',
         'Change radial variable to kinetic energy with dx=mv dv. The density divided by √x is a constant times f. Differentiate the Gaussian normalization in the inverse temperature to evaluate the second moment. Substitute n=N/V in the resulting entropy.',
         (4*pi*v**2/(m*v))/sqrt(m*v**2/2)-4*pi*sqrt(2)/m**R(3,2),
         -a*ln((pi/a)**R(3,2)).diff(a)-R(3,2),
         -n*ln(n/v*t**(-R(3,2)))-n*ln(v*t**R(3,2))+n*ln(n))
    variance=8*v*(n-v)/(6*n-1)+5*v/6
    slope=((n-v)**2/n**2-1+variance/n**2)/(6*v/n)
    def rise(V,offset=1):
        # Condition on the number of ones leaving the window.
        M=6*V
        counts=[comb(M,j)*5**(M-j) for j in range(M+1)]
        return R(sum(comb(2000,j)*comb(4000,M-j)*sum(counts[j+offset:]) for j in range(M+1)),
                 comb(6000,M)*6**M)
    test('520 522 523 524 524.2 524.3 524.4 524.5 527 530 544 551 551.2 555 556 557 573 575 579 581 583 585 586 589 590 592 593 594 2329 2333 2334 2420 2423 2423.2 2431 2434.2 2555',
         'Use the binomial mass at zero and Stirling’s formula at one third. Lost ones follow sampling without replacement from 2n of 6n, independently of new ones with success probability 1/6. Add variances. For each possible loss sum the exact binomial upper tail of gains.',
         rounded(6*ln(R(5,6)),'-1.09'),rounded(-2*ln(2)-4*ln(R(4,5)),'-0.49'),
         variance-6*v*R(2,9)*(6*n-6*v)/(6*n-1)-6*v*R(5,36),
         2*n-6*v/3+6*v/6-(2*n-v),slope+R(1,3)-v/(6*n)-variance/(6*v*n),
         rounded(slope.subs({v:1,n:1000}),'-0.3328'),rounded(slope.subs({v:10,n:1000}),'-0.3313'),
         rounded(rise(1),'0.15'),rounded(1-rise(1,0),'0.64'),rounded(rise(1,0)-rise(1),'0.21'),
         rounded(rise(10),'0.012'),rounded(rise(100)*10**12,'1.4'),
         200-20+10-190,rounded(-R(1,3)+R(10,600),'-0.3167'))
    given(31,'599 600 601','Illustrative H levels on either side of 50. Equal spacing imposes no equality of transition probabilities.',60-50-(50-40))
    Q=exp(-R(2,9))
    given(31,'911 917 942 960 961 2577 2580 2581',
          'The simulation times are inputs. Exact reversal at 0.20 returns to the initial positions at 0.40. The analytic comparison uses the geometric mean index q/(1−q) in the entropy sum. This check does not reproduce individual disk trajectories.',
          2*R('.20')-R('.40'),R('.60')-R('.40')-R('.20'),R(9,2)*R(2,9)-1,
          rounded(ln(1-Q)+Q/(1-Q)*ln(Q),'-2.506'))
    D=c*d-a*b
    rate=lambda F: k*D*(F.diff(a)+F.diff(b)-F.diff(c)-F.diff(d))
    H=lambda vals:sum(V*ln(V) for V in vals)
    vals=list(map(R,['.55','.25','.15','.05']))
    change=-R('.13')*(1-exp(-3))
    test('2351 2352 2353 2356 2357 2359 2437 2438 2438.2 2439 2439.2 2441 2441.2 2442 2443 2444 2445 2447 2448 2451 2452 2454 2457 2460 2460.2 2461 2462 2473 2474 2475 2481',
         'Differentiate the total, pair differences and product imbalance under the four rates. Only the imbalance decays. Integrate its exponential to update each population. At balance solve the difference of products, with positivity requiring |p|+|q|<n in the interior.',
         rate(a+b+c+d),rate(a-b),rate(c-d),rate(D)+k*D*(a+b+c+d),
         rate(H([a,b,c,d]))+k*D*ln(c*d/(a*b)),
         ((n**2+p**2-q**2)/(2*n)-p)-((n-p)**2-q**2)/(2*n),
         D.subs(dict(zip((a,b,c,d),vals)))+R('.13'),rounded(H(vals),'-1.1097'),
         rounded(H([X+change*J for X,J in zip(vals,[1,1,-1,-1])]),'-1.2835'))
    pos=s.Function('X')
    test('1038 1039 1039.2 1039.3 1041 1048 1049 1050 1057 1059 1059.2 1066 1068 1068.2 1069 1071 1071.2 1072 1074 1075 1077 1078 1082 1085 1086 2586',
         'Time reversal flips first derivatives and leaves second derivatives unchanged. Drag changes sign. The column experiences a restoring force proportional to twice its displacement. Heat flux instead damps the temperature difference. Scalar power loses transverse components, whereas arbitrary virtual displacements test each component.',
         pos(-t).diff(t,2)-pos(u).diff(u,2).subs(u,-t), (m*x*v).diff(x)*v-m*v**2,
         rounded(2*pi/sqrt(2*R('9.80665')),'1.419'),
         -k*(a-b)/a+k*(a-b)/b-k*(a-b)**2/(a*b),
         s.Matrix([x,y,z]).cross(s.Matrix([a,b,c])).dot(s.Matrix([a,b,c])),
         (m*v**2/2).diff(v)*a-f*v-v*(m*a-f))
    test('1107 1108','Count complementary choices from each group of fifty. Normalize by all fifty-member subsets and sum the central eleven terms.',
         sum(comb(50,j)**2 for j in range(51))-comb(100,50),
         rounded(R(sum(comb(50,j)**2 for j in range(20,31)),comb(100,50)),'0.973'))
    J=s.Matrix([[0,1],[-1,0]])
    A=s.Matrix([[a,b],[b,c]])
    B=s.Matrix([[d,e],[e,f]])
    Z=s.Matrix([x,y])
    F=(Z.T*B*Z)[0]/2
    test('1116 1117 1119 1123 1125 1126 1129 1133 1139 1149 1149.2 1149.3 1150 1150.2 1152 1155 1162 1163 1164 1165 1166',
         'With the printed order of canonical variables differentiate each quadratic form. The trace vanishes by cancellation of each symmetric pair against the skew matrix. Hence the exponential has determinant one and cannot contract a neighborhood to zero. The indefinite example grows along a hyperbolic flow.',
         *(J*A*Z-J*s.Matrix([a*x+b*y,b*x+c*y])),(J*A).trace(),
         (s.Matrix([F.diff(x),F.diff(y)]).T*J*A*Z)[0]-(Z.T*B*J*A*Z)[0],
         *(J*s.Matrix([x*y]).jacobian([x,y]).T-s.Matrix([x,-y])),
         (x**2-y**2).diff(x)*x-(x**2-y**2).diff(y)*y-2*(x**2+y**2))
    rotation=((sqrt(5)-1)/2).evalf(48)
    width=R(1,10)
    last=0
    returns=[]
    for _ in range(3):
        for multiple in range(1,10000):
            idx=multiple*(last+1)
            distance=abs(idx*rotation-round(idx*rotation))
            if distance<width:
                width=(width-distance)/2
                last=idx
                returns.append(idx)
                break
    def intervals(eps):
        lo,hi=0,eps
        times={}
        for step in range(1,145):
            delta=step*rotation-round(step*rotation)
            left=max(lo,-delta)
            right=min(hi,eps-delta)
            if right>left:
                times[step]=(right-left)/eps
                if left==lo:
                    lo=right
                else:
                    assert right==hi
                    hi=left
            if hi<=lo:
                break
        return times
    small=intervals(R(1,100))
    large=intervals(R(1,10))
    test('1168 1176 1212 1267 1274 1282 1307 1308 1309 1359 1365 1368 1373 1375 1384 1391 1413 1467 1503 1507 1508 1515 1602 1613 1801 1803 2490 2491',
         'With zero divergence the flow preserves volume. Distinct preimages of the never-return set are disjoint by composition, so finite measure forces its measure to vanish. Invariance cancels the integral of an observable difference. The shrinking open intervals omit zero. For the rotation, intersect translates with the remaining interval and separately iterate the middle-half overlap rule.',
         s.exp(0*t)-1,(n-m)+m-n,s.limit(1/x,x,s.oo),
         len(returns)-3,*(a-b for a,b in zip(returns,[5,144,122380])),
         rounded(small[144]*100,'31.6'),rounded(large[13]*100,'45.9'),
         rounded(sum(i*j for i,j in small.items()),'100.000000'),
         rounded(sum(i*j for i,j in large.items()),'10.000000'))
    test('1527 1528 1534 1545 1550 1552 1553 1553.2 1557 1561 1562 1564 1565 1566 1633',
         'Count each impact twice in the particle total. The angular factors integrate over a ball in 3(n−1) components. Match the Gaussian integral in Cartesian and polar coordinates to recover its volume by Gamma recurrence. Insert a²=n·500² into the leading Stirling term. The speed bound is classical.',
         10**18*4*10**9//2-2*10**27,(500*10**9)**2-10**18*500**2,
         (sqrt(pi)**d)*a**d/(s.gamma(d/2)*d/2)-pi**(d/2)*a**d/s.gamma(d/2+1),
         s.gamma(4)-6,rounded(3*ln(2*pi*s.E*500**2/3)/(2*ln(10)),'9.230'))
    test('1640 1640.2 1640.3 1643 1644 1653 1661 1662 1668 1669 1670 1672 1673 1683 1684 1685 1687 1688 2388 2390 2542 2542.2 2542.3 2542.4 2597 2598',
         'Count balls available for each move. Adjacent binomial weights satisfy detailed balance by cancellation of factorials, so reversing a path cancels intermediate weights. Conditional neighbors are independent. Sum both binomial tails and compare to variance over squared deviation.',
         (n-k)/n+k/n-1,(n-k)/(k+1)*(k+1)/n-(n-k)/n,
         *(comb(100,i)*(100-i)-comb(100,i+1)*(i+1) for i in range(100)),
         rounded(R(comb(100,74),comb(100,75)),'2.9'),R(75,100)**2-R(9,16),2*R(75,100)*R(25,100)-R(6,16),
         R(10**18,4*10**30)*10**13-R('2.5'),R(100,4*25**2)-R('.04'),
         rounded(10**7*R(2*sum(comb(100,j) for j in range(26)),2**100),'5.6'),
         R(comb(10,7)*3,10*comb(10,8))-R(8,10))
    P=s.Matrix(5,5,lambda i,j:R(i,4) if j==i-1 else R(4-i,4) if j==i+1 else 0)
    weights=s.Matrix([[1,4,6,4,1]])/16
    def hit(target):
        mat=s.eye(5)-P
        mat[target,:]=s.eye(5)[target,:]
        rhs=s.ones(5,1)
        rhs[target]=0
        return mat.inv()*rhs
    test('1698 1704 1705 1707 1709 1712 1717 1718 1720 1829 1831 2273 2382 2386 2387 2512 2513 2519 2522 2523 2529 2530 2535',
         'Solve first-step hitting equations with zero time at the target. Weighting the return equation by the stationary distribution cancels all hitting times and leaves πₖrₖ=1. Check independently by solving both five-state systems.',
         *(weights*P-weights),hit(2)[1]-hit(2)[3],hit(2)[2],hit(4)[4],hit(4)[0]-R(64,3),
         1+(P*hit(4))[4]-16,1+(P*hit(2))[2]-R(16,6),
         rounded(R(2**100,10**30),'1.27'),rounded(R(2**100,comb(100,50)),'12.6'))
    test('1733 1734 1738 1741 1749 1754 1760 1760.2 1774 1782 1782.2 1782.3 1786 1788 1788.2 1792 1793 1810 1810.2 1811 2544 2546',
         'A moving window loses ℓa/n whites on average and gains ℓ/2. Count monochrome windows on both sides. For the urn chain center at N/2 and iterate the one-step conditional drift. Reversibility gives the backward mean only in stationarity.',
         1-2*(a-l*a/n+l/2)/n-(1-2*a/n)*(1-l/n),2*1000*2**n/2**n-2000,
         k+(n-k)/n-k/n-n/2-(1-2/n)*(k-n/2),
         rounded(50+25*R(49,50)**10,'70.4'),rounded(50+25*R(49,50)**100,'53.3'),
         rounded(50+50*R(49,50)**100,'56.6'),5+3*R(4,5)**2-R('6.92'))
    test('1844 1850 1853 1854 1855 1857 1859 1860','Compare the second-order coefficient 5/8 to unity in the geometric expansion. Insert zero extra energy share and the three mode counts into the heat-capacity ratio.',
         rounded(100*(1-R(5,8))/100,'0.4'),1+R(2,3)-R(5,3),1+R(2,5)-R('1.4'),1+R(2,6)-R(4,3))
