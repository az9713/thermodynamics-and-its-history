"""Chapter 24. Boltzmann, collisions and probability."""
import sympy as s
from phase9_steps import R,rounded


def ch24(case,given):
    def test(refs,note,*checks):
        case(24,refs,note,*checks)
    def printed(refs,note,*checks):
        case(24,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    def avg(*values):
        return R(sum(values),len(values))
    test('14 17 18 20 21 22 23 26 27 32 32.2 32.3 32.4 32.5 40 52 56 57 58 59 60 61 62 64 65 69 70 71 71.2 71.3 73 74 77 77.2 77.3 77.4 77.5 78 79 80 81 82 84 87 92 94 95 98 102 103 104 105 105.2 105.3 105.4 105.5 105.6 105.7','Track squared speeds and populations separately. Moving 2 out and 5 in transfers 3, above the initial gap of 1. Recomputing after one passage changes both denominators.',
         avg(2,6)-4,avg(1,5)-3,avg(5,6)-R(11,2),avg(1,2)-R(3,2),
         avg(1,9)-5,avg(2,2,1)-R(5,3),avg(2,4)-3,avg(4,5)-R(9,2),
         avg(1,2,5)-R(8,3),avg(2,5,6)-R(13,3),(n*x+d)/n-x-d/n,(m*y-d)/m-y+d/m)
    # Resolve the normal and tangential components in an orthonormal basis.
    C=((m-n)*x+2*n*y)/(m+n)
    D=((n-m)*y+2*m*x)/(m+n)
    J=s.Matrix([C,D]).jacobian([x,y])
    test('117 119 120 121 123 124 128 129 143 143.2 143.3 143.4 219 231 231.2 238 240 241 242 249 250 251 252 257 257.2 590 592 593 594 597 598 602 605 606 607 607.2 608 609 610 611 616 617 617.2 617.3 948 949 950 951 952 954 955 957 957.2 958 958.2 959 961 961.2 962 964 973 973.2 973.3 976 978 979 980 983 983.2 983.3',
         'Tangential components stay fixed. On the normal line the two-body map reverses relative velocity and preserves mass-weighted momentum and energy. The determinant for the full map is the determinant on that line. Changing to energy coordinates multiplies the absolute Jacobian by the outgoing to incoming speed ratio.',
         C-D+x-y,m*C+n*D-m*x-n*y,m*C*C+n*D*D-m*x*x-n*y*y,J.det()+1,
         *(J**2-s.eye(2)),(m*x*x/2).diff(x)-m*x,
         R(1,9)+2*R(4,9)-1,*(J.det().subs({m:i,n:j})+1 for i,j in [(1,2),(1,1),(3,5),(2,7)]))
    theta=s.Function('theta')
    cond=theta(x)+theta(y)-theta(z)-theta(x+y-z)
    phi=2*h*x*exp(-h*x*x)
    test('115 136 137 141 146 147 150 151 152 153 153.2 154 155 156 157 163 164 165 166 167 173 177 179 180 181 182 185 187 188 192 192.2 192.3 194 195 196 197 198 200 202 203 203.2 211.2 211.3',
         'Divide the planar speed density by circumference. Cancel the equal normal fluxes for reversible encounters. Differentiating the logarithmic relation at fixed outgoing energy forces a constant slope. Continuity also makes the shifted additive function linear. Normalize on positive speeds.',
         cond.diff(x)-cond.diff(y)-theta(x).diff(x)+theta(y).diff(y),
         (b-h*x)+(b-h*y)-(b-h*z)-(b-h*(x+y-z)),
         s.integrate(phi,(x,0,s.oo))-1,s.integrate(x*x*phi,(x,0,s.oo))-1/h)
    speed=sqrt(2*h**3/pi)*x*x*exp(-h*x*x/2)
    normal=sqrt(h*m/(2*pi))*exp(-h*m*x*x/2)
    test('253 254 261 261.2 262 265 267 268 272 289 289.2 290 291 292 295 298 301 301.2 307 315 315.2 323 323.2 621 622 623 627 627.2 627.3 631 632 633 633.2 633.3 633.4 635 642 643 645 649 651 658 659 660 660.2 660.3','Use conservation in the product of exponentials. The period cancels against residence time. Normalize the Gaussian and radial density separately. For the two springs, sum all four squared speeds and both extensions before exchanging the contacting velocities.',
         -h*(m*x*x/2-z)-h*(z-m*x*x/2),2*s.integrate(m*x*x/2*normal,(x,0,s.oo))-1/(2*h),
         s.integrate(speed,(x,0,s.oo))-1,s.integrate(speed*x*x/2,(x,0,s.oo))-3/(2*h),
         (3*(R(3,2)**2+R(11,2)**2)+4+1+9+R(49,4))/2-R(495,8),
         (m**2/(m*h)+n**2/(n*h))/(m+n)**2-1/(h*(m+n)),m*(2*h/m)/2-h)
    tail=(1-x/(n*k))**(n-1)
    test('327 333 334 338 340 340.2 355 355.2 355.3 360 365 369 375 383 391 392 393 394 396 397 398 401 406 406.2 406.3 406.4 423 425 428 430 432 434 436 438 440 446 448 450 452 454 455 456','Redistribution at fixed pair sum leaves the remaining simplex unchanged. Count nonnegative compositions of p−1 by separators. Translate the simplex by the threshold and differentiate its volume ratio for the marginal. Take logarithms for the exponential limit.',
         s.summation(i,(i,1,p))-p*(p+1)/2,
         s.summation(i*(i+1)/2,(i,1,p))-p*(p+1)*(p+2)/6,
         -tail.subs(n,3).diff(x)-2*(3*k-x)/(3*k)**2,-tail.subs(n,4).diff(x)-3*(4*k-x)**2/(4*k)**3,
         rounded(R(800*200,600*601),'.44370'),rounded(R(401*200,601*602//2),'.44334'),
         s.limit((n-1)*ln(1-x/(n*k)),n,s.oo)+x/k)
    test('463 464 466 467 475 479 479.2 489 490 491 493 500 503 504 513 765 765.2 766 768 769 770 770.2 772 773 776 780 782 788 797 801 801.2 805','Eliminating the last velocity from the fixed energy introduces inverse absolute speed. Rescaling the remaining coordinates by √E gives degree 3λ/2−1 after that factor. Constancy of the weighted density still requires the stated independence assumption.',
         (m*w*w/2).diff(w)-m*w,(sqrt(x)**(3*n-1)/sqrt(x))-x**(3*n/2-1),
         sqrt(2*(z-x)/m).diff(x)+1/(m*sqrt(2*(z-x)/m)))
    test('532 545 546 547 549 551 555 555.2 557 559 563 563.2 565 566 572 580 581 585 681 683 684 689 695 695.2 696 696.2 696.3 696.4 698 700 701 702 703 706 707 708 709 716 716.2 716.3 717 718 719 720 721','The free-flow Jacobian has zero first-order trace because the two diagonal derivative blocks vanish. Liouville transport then preserves volume. Damping contributes trace −c, so density grows by the reciprocal contraction.',
         (s.eye(2)+t*s.Matrix([[0,1],[-s.cos(x),0]])).det()-1-t*t*s.cos(x),
         s.trace(s.Matrix([[0,1],[-1,-c]]))+c,exp(-c*t)*exp(c*t)-1,
         rounded(exp(-R('.7')*R('1.3')),'.4025'))
    test('663 664 665 667 668 669 671 673 676 680 680.2 680.3 680.4 680.5','Differentiate energy and add the unit gas constant for constant-pressure heat capacity. Invert the ratio at 1.41.',
         (3*b*t/2).diff(t)-3*b/2,(3*b/2+1)/(3*b/2)-1-2/(3*b),
         rounded(2/(3*R('.41')),'1.6260'),rounded(1/(3*R('.41')),'.8130'))
    printed('723 729 730 731 732 736 739 740 742 749 753 754 756 757 762 763 764 764.2 764.3','Use the double-angle identity at A=2. The two quadratic roots account for both branches. At zero time the second coordinate must start at 5, whereas the misprinted index gives 3.',
            s.trigsimp(s.sin(2*t)**2-4*s.sin(t)**2*(1-s.sin(t)**2)),
            *(4*q*(1-q)-x*x for q in [(1+sqrt(1-x*x))/2,(1-sqrt(1-x*x))/2]),5-3-2)
    printed('810 820 822 826 839 842 843 844 845 846 847 848 849 850 851 852 856 857 858 859 860 863 866 867 870 873 875 877 878 878.2 879 879.2 882 888 888.2 892 894 894.2 897','Normalize the shell weight by the same integral. The exponent of the translated weight has a negative linear term. Differentiating log f gives the finite-size slope and explains the sign correction in the text.',
            s.integrate((1-x)**2,(x,0,R(1,2)))-R(7,24),
            ln(x**(R(3,2)-1/n)).diff(x)-(R(3,2)-1/n)/x,
            s.limit((3*n/2-1)*ln(1-x/(n*r)),n,s.oo)+3*x/(2*r),
            rounded(exp(R('1.05')),'2.857651'),rounded(exp(R('-1.05')),'.349938'))
    import itertools
    import math
    def disk():
        # Enumerate by projections. Keep both orientations for direct and reverse sums.
        f={(i,j):math.exp(-(i-2)**2-j*j)+.8*math.exp(-(i+2)**2-(j-1)**2)+.001
           for i,j in itertools.product(range(-3,4),repeat=2)}
        df=dict.fromkeys(f,0.)
        sym=[]
        for nx,ny in [(1,0),(0,1),(1,1),(1,-1)]:
            for (i,j),(k,l) in itertools.product(f,repeat=2):
                proj=(i-k)*nx+(j-l)*ny
                shift,rem=divmod(proj,nx*nx+ny*ny)
                if rem or not proj:
                    continue
                X,Y=i-shift*nx,j-shift*ny
                K,L=k+shift*nx,l+shift*ny
                if (X,Y) not in f or (K,L) not in f:
                    continue
                assert X*X+Y*Y+K*K+L*L==i*i+j*j+k*k+l*l
                old=f[i,j]*f[k,l]
                new=f[X,Y]*f[K,L]
                rate=abs(proj)*(new-old)
                df[i,j]+=rate
                sym.append(rate*math.log(old/new)/4)
        for func in (lambda i,j:1,lambda i,j:i,lambda i,j:j,lambda i,j:i*i+j*j):
            assert abs(math.fsum(func(*v)*df[v] for v in f))<1e-10
        return len(sym),R(str(math.fsum(math.log(f[v])*df[v] for v in f))),R(str(math.fsum(sym)))
    count,direct,quarter=disk()
    test('992 993 994 997 998 999 1000 1005 1010 1013 1013.2 1013.3 1013.4 1404 1405 1406 1409 1409.2','Enumerate the four normals on 49 lattice sites. Check all retained events for energy, and the four summed invariants independently. Compare the entropy derivative from the population vector with its symmetrization.',
         count-5320,rounded(direct,'-299.655957'),rounded(quarter,'-299.655957'))
    test('908 926 934 939 939.2 1060 1060.2 1069 1088 1091 1092 1097 1112 1118 1119 1124 1129 1136 1136.2 1152 1157 1158 1163 1163.2 1163.3 1164 1165 1169 1170 1173 1173.2 1174 1175 1176 1176.2 1177 1177.2 1181 1182 1182.2 1189 1189.2 1414 1418 1419 1420 1423 1424 1426 1427 1429 1431 1432 1433 1436 1436.2 1440 1448 1456 2469 2476 2519 2532 2560 2561 2572 2574',
         'At fixed total kinetic energy the complementary coordinate has unit absolute Jacobian. Apply the assumed reverse kernel weight. Factoring out the square-root density of states leaves a multiplicative exponential whose pair product is unchanged. The converse uses additivity and regularity at zero.',
         (m*v*v/2).diff(v)-m*v,(x+y-z).diff(y)-1,
         sqrt(z*(x+y-z))*sqrt(x*y)/sqrt(z*(x+y-z))-sqrt(x*y),
         exp(-h*z)*exp(-h*(x+y-z))-exp(-h*x)*exp(-h*y),
         (x+y-z).diff(z)+1,s.integrate(z,(z,0,x+y))-(x+y)**2/2)
    test('1028 1032 1032.2 1032.3 1032.4 1033 1034 1035 1036 1037 1038 1038.2 1039 1048 1051 1051.2 1205 1207 1208 1209 1212 1213 1214 1215 1217 1218 1218.2 1219 1220 1221 1222 1223 1223.2 1223.3 1225 1232 1233 1237 1240 1243 1246 1535 2166 2167 2668 2670 2672 2673 2674 2675 2736 2738 2792 2793',
         'The vector (−1,2,−1) annihilates both conserved sums. Its entropy contraction is log(y/x). For products the rate is 0.01, for the alternative count it is −0.10. Monotonicity of log gives the sign only in the first case.',
         R('.5')*R('.2')-R('.3')**2-R('.01'),-1+4-3,-1+2-1,
         rounded(R('.01')*ln(R('.9')),'-.001054'),rounded(-R('.10')*ln(R('.9')),'.010536'),
         (x*ln(x)).diff(x)-ln(x)-1)
    def run(initial,weighted):
        weights=[math.sqrt(i) if weighted else 1 for i in (1,2,3)]
        def entropy(values):
            return math.fsum(w*x*math.log(x) for w,x in zip(weights,values))
        def mass(values,power):
            return math.fsum(w*x*i**power for i,(w,x) in enumerate(zip(weights,values),1))
        v=initial
        for _ in range(4000):
            stages=[]
            for step in (0,.005,.005,.01):
                point=[x+step*dx for x,dx in zip(v,stages[-1])] if stages else v
                flux=point[0]*point[2]-point[1]**2
                stages.append([-flux,2*flux/weights[1],-flux/weights[2]])
            new=[x+.01/6*(a+2*b+2*c+d) for x,(a,b,c,d) in zip(v,zip(*stages))]
            assert min(new)>0 and entropy(new)<=entropy(v)+1e-12
            v=new
        for power in (0,1):
            assert abs(mass(initial,power)-mass(v,power))<1e-12
        return list(map(lambda x:R(str(x)),[entropy(initial),entropy(v),*v,mass(v,0),mass(v,1),v[0]*v[2]-v[1]**2,v[2]-v[1]**2/v[0]]))
    plain=run([.7,.05,.25],False)
    weighted=run([.1,.9,.9],True)
    test('1247 1248 1252 1253 1257 2685 2686 2743','Repeat 4000 fourth-order steps. Check both sums and monotonicity at every step. The tiny product residual refers to the full binary trajectory, not the rounded endpoint.',
         *(rounded(X,Y) for X,Y in zip(plain[:7],['-.74603','-.94041','.58469','.28062','.13469','1.000000','1.550000'])),
         rounded(plain[7]*10**15,'1.36'))
    test('2708 2711 2758 2759 2816 2820','Repeat with square-root weights and evaluate the two weighted sums, entropy change and final ratio residual at full precision.',
         rounded(weighted[0],'-.52860'),rounded(weighted[1],'-.75837'),rounded(weighted[5],'2.931638'),rounded(weighted[6],'7.322122'),
         rounded(weighted[8]*10**15,'-8.7'))
    mean=(1+2*x+3*x*x)/(1+x+x*x)
    test('1260.2 1261 1262 1263 1270 1271 1272 1273 1277 1277.2 2559 2678 2679 2680 2684 2739 2740 2741 2742','Normalize the geometric triple. The derivative has positive numerator. Evaluate the mean at the two outer ratios, the three interior values and the independently integrated endpoint.',
         mean.diff(x)-(1+4*x+x**2)/(1+x+x**2)**2,
         *(rounded(mean.subs(x,X),Y) for X,Y in zip([R('1e-6'),R('.5'),1,2,10**6,R('.47996')],['1.0000','1.5714','2.0000','2.4286','3.0000','1.5500'])),
         rounded(plain[3]/plain[2],'.47996'),rounded(plain[4]/plain[3],'.47996'))
    test('1286 1287 1287.2 1292 1293 1294 1295 1296 1297 1308 1309 1323 1324 1335 1336 1337 1338 1356 1357 1357.2 1360 1363 1368 1389 1389.2 1391 1393 1402','Changing incoming to outgoing coordinates has unit absolute determinant. The reverse kernel premise preserves the weighted measure. Add the four relabelings to get the negative product of the two differences, with equality on active channels only for equal products.',
         s.Matrix([z,x+y-z,x]).jacobian([x,y,z]).det()+1,
         (x*ln(x/sqrt(y))-x).diff(x)-ln(x/sqrt(y)),
         s.expand_log((ln(a)+ln(b)-ln(c)-ln(d))*(c*d-a*b)+(a*b-c*d)*ln(a*b/(c*d))))
    Z=v*(4*pi*t/(3*m))**R(3,2)
    test('1465 1472 1474 1476 1477 1478 1480 1482 1483 1484 1485 1486 1486.2 1488 1489 1489.2 1490 1491 1492 1492.2 1494 1495 1496 1497 1498 1499 1500 1500.2 1505 1506 1512 1512.2 1519 1521 1523 1523.2 1525 1526 1526.2 2527 2547 2638 2687 2688 2690 2691 2692 2693 2694 2744 2745 2747 2749 2800 2801','Multiply three Gaussian integrals by the configuration volume. Integrate the logarithm with the normalized density. Restoring the total count adds N log N. Differentiate the per-particle expression.',
         v*(sqrt(pi/(3*m/(4*t))))**3-Z,3*m/(4*t)*2*t/m-R(3,2),
         ln(Z).diff(v)-1/v,ln(Z).diff(t)-3/(2*t),
         s.expand_log(n*ln(n*x)-n*ln(x)-n*ln(n)),Z.subs(t,2*t)/Z-2*sqrt(2),Z.subs(v,2*v)/Z-2)
    test('1546 1547 1554 1555 1556 1569 1580 1583 1583.2 1586 1587 1588 1589 1590 1593 1594 1598 1599 1600 1601 1603 1603.2 1627 1640 1641 1643 1644 1644.2 1645 1646 1647 1657 1660 1661 1661.2 1662 1663 1664 1665 1666 1667 1668 1673 1674 1675 1675.2 1678 2197 2591','For the energy mesh put x=kε. The complementary energy has index k+l−m. The reverse kernel condition supplies a symmetric B after removing the common ε. The substitution w_k=√k u_k then removes both square roots from each product.',
         k*e+l*e-m*e-(k+l-m)*e,sqrt(k*e*l*e)-e*sqrt(k*l),
         sqrt(k)*u*sqrt(l)*v/sqrt(k*l)-u*v,(sqrt(2)*v)**2/2-v**2)
    import random
    rng=random.Random(24)
    for size in [3,4,5,8]:
        indices=range(size)
        pairs=itertools.combinations_with_replacement(indices,2)
        channels=[(ij,kl) for ij,kl in itertools.combinations(pairs,2) if sum(ij)==sum(kl)]
        for _ in range(200):
            rates=[rng.random() for pair in channels]
            levels=[rng.uniform(.01,2) for i in indices]
            updates=[[] for i in indices]
            loss=[]
            for ((i0,i1),(i2,i3)),rate in zip(channels,rates):
                before=levels[i0]*levels[i1]
                after=levels[i2]*levels[i3]
                flow=rate*(before-after)
                for index,sign in [(i0,-1),(i1,-1),(i2,1),(i3,1)]:
                    updates[index].append(sign*flow)
                loss.append(flow*math.log(before/after))
            changes=list(map(math.fsum,updates))
            assert abs(math.fsum(changes))<4e-14
            assert abs(math.fsum((j+1)*delta for j,delta in enumerate(changes)))<4e-14
            dot=math.fsum(math.log(value)*delta for value,delta in zip(levels,changes))
            assert dot<=1e-12 and abs(dot+math.fsum(loss))<1e-10
    test('1681 1682 1697 1698 1699 1700 1702 1703 1704 1705 1706 1706.2 1707 1708 1708.2 1711 1713 1714 1721 1721.2 1722 1725 1727 1728 1734 1734.2 1735 1742 1748 1758 1759 1762 1769 1770 1770.2 1771 1771.2 1772 1773 1774 1775 1775.2 1776 1777 1777.2 1778 1779 1781 1782 1784 1785 1800 1804 1805 1806 2111 2114 2115 2815','Each channel adds two particles and removes two with the same index sum. Contract its four signed increments with log u. Test both conserved sums and the entropy identity in 200 seeded trials for each of four sizes.',
         (sqrt(q)*u*ln(u)).diff(u)-sqrt(q)*(ln(u)+1),
         s.expand_log(ln(a*b/(c*d))-ln(a)-ln(b)+ln(c)+ln(d)),
         -1+2-1,-1+2*2-3,-1-4+2+3,-2-4+3+3)
    for size in (10,100,1000,10000):
        root_sum=math.fsum(map(math.sqrt,range(1,size+1)))
        assert size**1.5<=1.5*root_sum<=(size+1)**1.5-1
    test('1816 1817 1818 1819 1820 1828 1829 1830 1836','The positive second derivative makes the stationary point the global minimum. Bound the weight sum between the left and right integrals of square root.',
         (u*ln(u)).diff(u,2)-1/u,(u*ln(u)).diff(u).subs(u,exp(-1)),exp(-1)*ln(exp(-1))+exp(-1))
    for size in (3,4,6,9):
        for target in (1.5,2,2.5,size-1/3):
            j0=math.ceil(target)-1
            assert all((i-target)*(i-1-j0)>=0 for i in range(1,size+1))
            low,high=-40,40
            for _ in range(90):
                ratio=math.exp((low+high)/2)
                weights=[math.sqrt(i)*ratio**(i-1) for i in range(1,size+1)]
                value=sum(i*w for i,w in enumerate(weights,1))/sum(weights)
                if value<target:
                    low=math.log(ratio)
                else:
                    high=math.log(ratio)
            assert abs(value-target)<1e-10
    test('1841 1842 1844 1846 1852 1853 1854 1857 1859 1860 1861 1865 1866 1867 1867.2 1867.3 1868 1870 1871 1872 1872.2 1872.3 1873 1874 1878 1878.2 1879 1880 1884 1885 1886 1889 1890 1893 1893.2 1894 1903 1907 1908 1909 1909.3 1911 1911.2 1912 1916 1920 1920.2 1924 1929 1935 1940 1950 1951 1952 1954 2609 2610 2622',
         'Positive rates on adjacent channels force zero second differences in log u. The normalized mean index increases with log γ because its derivative is a positive variance. Recover each target by bisection and check the rescaled polynomial signs.',
         (u*g**(k-2))*(u*g**k)-(u*g**(k-1))**2,
         u*g**(k-1)*u*g**(l-1)-u*g**(m-1)*u*g**(k+l-m-1),
         (g**(k-1-j)).diff(g)-(k-1-j)*g**(k-2-j))
    test('1965 1965.2 1966 1967 1968 1970 1975 1976 1977 1977.2 1985 1985.2 1987 1988 1989 1990 1991 1992 1993 1994 1994.2 1997 1999','Subtract the constant mass correction. The constrained first derivative is affine in index after taking logs. Substitute the geometric ratio and separate the two conserved sums.',
         s.expand_log(ln(u/e**R(3,2))-ln(u)+3*ln(e)/2),
         s.expand_log(ln(u*g**(k-1)/e**R(3,2))-ln(u/(g*e**R(3,2)))-k*ln(g)),
         ln(exp(-h*e))+h*e)
    C,H=1.7,.9
    import mpmath as mp
    zeta=float(mp.zeta(-.5))
    mass=C*math.gamma(1.5)/H**1.5
    limit=mass*(math.log(C)-1.5)
    for dx,goal,scaled in zip([.4,.2,.1,.05,.025],['.0409','.0157','.0057','.0021','.0007'],['.861','.933','.967','.984','.992']):
        grid=[i*dx for i in range(1,int(40/(H*dx))+1)]
        values=[dx*C*math.sqrt(pt)*math.exp(-H*pt) for pt in grid]
        difference=math.fsum(v*(math.log(C)-H*pt) for v,pt in zip(values,grid))-limit
        rounded(R(str(abs(difference))),goal)
        rounded(R(str(difference/(zeta*C*dx**1.5*math.log(C)))),scaled)
    test('2004 2004.2 2004.3 2004.4 2005 2006 2006.2 2007 2007.2 2009 2009.2 2014 2015 2016 2020 2021 2022 2023 2024 2026 2027 2028 2029 2048 2048.2 2052 2053 2054 2062 2063 2064 2065 2068 2069 2070 2070.2 2070.3 2072 2075 2076 2076.2 2078 2079 2079.2 2082 2084 2120 2121 2621 2696 2697 2698 2700 2754 2757',
         'Substitute hx in both integrals. The gamma recurrence fixes the mean energy. Sum the five meshes directly with the printed cutoff and check both absolute errors and the scaled zeta estimate. The estimate is numerical.',
         s.gamma(R(3,2))-sqrt(pi)/2,s.gamma(R(5,2))-3*sqrt(pi)/4,
         rounded(R(str(limit)),'-1.710490'),rounded(R(str(zeta)),'-.2079'),
         rounded(R(str((math.fsum(values)-mass)/(C*dx**1.5))),'-0.2073'))
    test('2186 2206 2208 2209 2211 2212 2213 2215 2217 2219 2245 2248 2250 2251 2272 2312 2325 2326 2331 2384 2385 2411 2424 2649 2651 2652 2653 2656 2657 2658 2721 2784',
         'For the recap, normalize the planar density, count the p=12 compositions and invert the heat ratio. Compare the finite shell with its exponential limit at the stated density.',
         s.integrate(phi.subs(h,R(1,4)),(x,0,s.oo))-1,s.binomial(14,3)-364,
         2/(3*(1+2/(3*b)-1))-b,rounded(R('.7')*R('1.5'),'1.05'),
         rounded((1-R('.7')/1000)**R(2995,2)-exp(-R('1.05')),'.00048'))
    test('2275 2279 2281 2282 2378 2391 2432 2479 2487 2500 2661 2775 2776 2778 2783 2786 2787 2788',
         'Check the normal projection in arbitrary dimension using P²=P. The reflected component changes sign. In the flow multiplier the logarithmic derivative of the exponential recovers the integrand. For fixed kinetic energy use dk/dc=mc.',
         J.det()+1,*(J**2-s.eye(2)),(m*c*c/2).diff(c)-m*c,
         (exp(t*x)).diff(t)/exp(t*x)-x,s.sin(t).diff(t)-s.cos(t))
