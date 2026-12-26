"""Chapter 35. Gibbs ensembles and Einstein fluctuations."""
import sympy as s
from phase9_steps import R,rounded


def gibbs(case,given):
    def test(refs,note,*checks):
        case(35,refs,note,*checks)
    def printed(refs,note,*checks):
        case(35,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    H=s.Function('H')(q,p)
    D=s.Function('D')(q,p)
    test('69 83 95 95.2 100 100.2 104 104.2 106 120 124 141 156 158 166 167 168 169 170 170.2 179 183 185 186 187 188 190 191 192 194 196 225 228 229 229.2 230 1504 1505 1506 1517 1520 1531 1537 1543 2721 2722 2777 2777.2 2779 2780 2781',
         'Read Gibbs’s time derivative at fixed coordinates. The two mixed partials cancel in the divergence. Differentiate the transported determinant by columns to get J′=J div X. Conservation transports DJ, and stationary functions of autonomous energy have zero derivative along the flow.',
         (D*H.diff(p)).diff(q)-(D*H.diff(q)).diff(p)-D.diff(q)*H.diff(p)+D.diff(p)*H.diff(q),
         (a*x+b*y)*w+x*(c*w+d*z)-(a*z+b*w)*y-z*(c*y+d*x)-(a+c)*(x*w-z*y),
         H.diff(p)*s.Function('f')(H).diff(q)-H.diff(q)*s.Function('f')(H).diff(p))
    test('199 200 201 202 203 207 212 213 214','Invariance of the momentum pairing requires the inverse transpose. Its determinant cancels the configuration determinant. In polar variables the two velocity factors multiply to m²r².',
         (a*d-b*c)*s.Matrix([[a,b],[c,d]]).inv().T.det()-1,(m*x).diff(x)*(m*r*r*y).diff(y)-m*m*r*r)
    import cmath
    w0=cmath.sqrt(1-.3j)
    point=cmath.cos(6*w0)+.5j*cmath.sin(6*w0)/w0
    vel=-w0*cmath.sin(6*w0)+.5j*cmath.cos(6*w0)
    test('109 110','Combine the two real coordinates into one complex oscillator of squared frequency 1−0.3i. The exact solution gives final energy 3.350 despite zero phase divergence.',
         rounded(R(str((abs(point)**2+abs(vel)**2)/2)),'3.350'))
    from math import sin as sine,exp as exponential
    def driven(N):
        dt=4/N
        Q,P=1.,0.
        for j in range(N):
            P-=dt/2*(1+.5*sine(j*dt))*Q
            Q+=dt*P
            P-=dt/2*(1+.5*sine((j+1)*dt))*Q
        return R(str(exponential(-(P*P+(1+.5*sine(4))*Q*Q)/2)))
    test('235 238 239 241 242','Integrate the time-dependent oscillator independently with kick-drift-kick splitting at two resolutions. Instantaneous Boltzmann weight differs from the transported initial value.',
         rounded(exp(-R(1,2)),'0.607'),rounded(driven(2000),'0.685'),rounded(driven(4000),'0.685'))
    test('245 246 246.2 249 254 256 257 259 2727 2728 2729 2784 2785 2786 2787 2788 2789 2790 2791',
         'Each damped momentum contributes −γ to the trace. Multiply initial area by exp(−nγt). A coordinate-only drive leaves the trace unchanged. In three dimensions the exercise factor is exp(−3).',
         (p*p/2-s.cos(q)).diff(q)-s.sin(q),exp(-n*g*t).diff(t)+n*g*exp(-n*g*t),
         rounded(exp(-3),'0.0498'),rounded(exp(3),'20.1'),rounded(exp(-2)/4,'0.0338'))
    test('23 26 30 36 53 56 57 217 217.2 262 266 267 268 269 270 271 271.2 271.3 274 276 278 282 451 474 485 489 490 491 492 493 512 514 515 518 519 519.2 519.3 519.4 520 521 522 522.2 564 567 575 576 577 589 594 594.2 595 599 599.2 600 600.2 607 609 610 614 615 615.2 616 713 714 714.2 714.3 717 719 749 773 774 2278 2280 2359 2376 2377',
         'Normalize D by N and exp(−βε) by Z. Differentiate under the local exponential integrability bounds. The first log derivative gives minus mean energy, the second its variance. The parameter derivative gives mean generalized force and its covariance correction. Set β=1/Θ and kB=2κ.',
         exp(((-t*ln(z))-e)/t)*z-exp(-e/t),ln(z).diff(z)-1/z,
         (exp(-b*e)).diff(b)+e*exp(-b*e),
         ln(s.Function('Z')(b)).diff(b,2).subs({s.Function('Z')(b).diff(b,2):z*y,s.Function('Z')(b).diff(b):-z*x,s.Function('Z')(b):z})-y+x*x,
         (1/t).diff(t)*(-t*t)-1,(-t*ln(z)-t*((-t*ln(z)-e)/t))-e,
         (a*exp(-b*e)).diff(e)+b*a*exp(-b*e),(-b*H).diff(q)+b*H.diff(q))
    import mpmath as mp
    def core(N):
        with mp.workdps(32):
            return R(str(mp.quad(lambda z:mp.exp(z)/z**4,[1,N])))
    test('304 310 310.2 311 313 315 317 321 323','Substitute z=1/r and integrate exp(z)/z⁴ from 1 to each reciprocal cutoff. A logarithmic potential gives a power instead.',
         rounded(core(10),'5.7'),rounded(core(20)/1000,'3.9'),rounded(core(50)/10**14,'9'),
         exp(-c*ln(r)/t)-r**(-c/t))
    test('335 359 363 365 367 368 369 385 392 392.2 393 396 399 422 448 449 2341','Logging the product shows that each increment depends only on its step. The increments add, hence are linear first on rational multiples and then by continuity. Substitute the common exponential slope back.',
         exp(-b*x)*exp(-b*y)-exp(-b*(x+y)),(-b*(x+u)+b*x)-(-b*(y+u)+b*y),
         -b*(u+v)+b*u+b*v,(-b*u)*m/k+b*(m*u/k))
    test('454 456 457 458 458.2 459 459.2 460 462 465 471 1115 1118 1128 1131 1138 1142 1143 1144 1147 1148 1285 1286 1288 1289 1290 1292 1293 1294 1294.2 1339 1969 1970 1996 1997 1998 2016 2016.2 2023 2040 2041 2042 2053 2060 2350 2351 2825 2826',
         'Normalize both densities. Subtract the linear tangent from r log r to obtain a convex remainder with minimum zero at one. Use the cell average or product of marginals as reference. The fine joint integral is invariant by unit Jacobian. Product logs add at independence.',
         (r*ln(r)-r+1).diff(r,2)-1/r,(r*ln(r)-r+1).subs(r,1),s.limit(r*ln(r),r,0,dir='+'),
         s.expand_log(ln(a*b))-ln(a)-ln(b),rounded(ln(4),'1.386'),ln(1))
    psi=-t*ln(2*pi*t/w)
    test('476 523 524 525 527 527.2 527.3 528 528.2 529 530 530.2 536 538 538.2 2731 2734 2738 2738.2 2797 2801 2802 2802.2 2804 2805 2805.2 2806 2806.2 2807 2808',
         'Integrate the two Gaussians to obtain 2πΘ/ω. Differentiate ψ for entropy and generalized force. For the power well, substitute (q/a)^s/Θ and use the gamma recurrence. Its log derivative in a remains 1/a.',
         psi-t*psi.diff(t)-t,-psi.diff(w)+t/w,t*(-psi.diff(t)).diff(t)-1,
         s.gamma(1+1/x)-s.gamma(1/x)/x,ln(a*t**(1/x)).diff(a)-1/a,
         rounded(-ln(2*pi),'-1.838'),rounded(-ln(2*pi)-1,'-2.838'))
    gas=-t*n*(ln(v)+3*ln(2*pi*m*t)/2)
    test('548 548.2 548.3 550 551 553 554 554.2 555 555.2 558 559 763 764 765 766 1107 1108 1110 1110.2 1465 1466 1469',
         'Use a factor v(2πmΘ)^(3/2) per particle. Differentiate in volume and modulus for pressure and energy. Holding entropy fixed gives Θv^(2/3) constant. For f active quadratic coordinates the heat ratio is 1+2/f.',
         -gas.diff(v)*v-n*t,gas-t*gas.diff(t)-3*n*t/2,
         gas.diff(t,v)-gas.diff(t,2)*2*t/3/v,
         *[1+R(2,A)-B for A,B in zip([6,5,7],[R(4,3),R(7,5),R(9,7)])])
    test('621 624 627 628 630 633 636 637 638 638.2 640 640.2 640.3 643 647 650 651 651.2 651.3 664 889 891 892 2811 2812',
         'Scaling q by Θ^(1/4) adds a quarter power to the Gaussian half power of Θ. Standardized Gaussian second and fourth moments from integration by parts are Θ and 3Θ². Independent components add variances. Divide the energy variance by the squared heat derivative for temperature fluctuations.',
         t*t*ln(t**R(3,4)).diff(t)-3*t/4,(3*t*t-t*t)/4-t*t/2,
         t*t*c/(n*t/2)**2-4*c/n**2,2*t*t/n*(n/2/c)-t*t/c,R(2,20000)-R('.0001'))
    prob=1/(1+exp(n*(1/t-1)))
    test('728 729 729.2 730 731 732','Differentiate the two-state mean. Multiply by Θ² to add the Bernoulli contribution to kinetic variance. At coexistence both weights are one half.',
         t*t*(n*t/2+n*prob).diff(t)-n*t*t/2-n*n*prob*(1-prob),prob.subs(t,1)-R(1,2))
    test('42 43 51 51.2 672 677 684 693 694 700 701 702 706 1482 1482.2 1495 1556 1557 1564 1567 1567.2 1569 1574 1581 1582 1584 1585 1586 1591 1597.2 1862 1868 1872 1879 2069 2069.2 2075 2075.2 2076 2076.2 2076.3 2079 2081 2083 2084 2085 2086 2088 2422 2589 2761 2839 2840 2841 2841.2 2842 2842.2 2846',
         'The shell density is the derivative of enclosed volume. Stationarity of its exponentially tilted form sets 2h=ω′/ω. For n squares this gives (n−2)/(2E). Integrate the gamma law for the mean. Use the logarithmic Taylor series near its mode and Stirling’s first terms for large shape.',
         (ln(s.Function('V')(x).diff(x))).diff(x)-s.Function('V')(x).diff(x,2)/s.Function('V')(x).diff(x),
         ln(a*x**(n/2-1)).diff(x)-(n-2)/2/x,2*k*((n-2)/2/x)-k*(n-2)/x,
         s.gamma(n/2+1)/s.gamma(n/2)/2/h-n/4/h,ln(1+x).series(x,0,3).removeO()-x+x*x/2,
         *[s.gamma(J+R(1,2))-s.factorial(2*J)*sqrt(pi)/4**J/s.factorial(J) for J in range(6)])
    test('1600 1601 1604 1605 1606 1607 1608 2590',
         'Expand a log(1−u) to second order with a=(n−2)/2. For βε=1 evaluate the unexpanded power using logarithms.',
         -a*(b*e/a)**2/2+(b*e)**2/(2*a),
         *[rounded(exp(A*ln(1-1/A)),V) for A,V in zip(map(s.Integer,[4,499,49999]),['0.3164','0.36751','0.367876'])])
    volume=pi**(m/2)*y**(m/2)/s.gamma(m/2+1)
    test('780 783 784 789 795 795.2 814 827 833 835 842 843 846 922 925 935 939 946 947 947.2 954 956 971 976 982 985 986 1003 1003.2 1003.3 1005 1006 1007 1008 1009 1010 1011 1012 1089 1091 1092 1094 1095 1096 1100 1617 1623 1623.2 1624 1635 1639 1641 1649 2436 2437 2745 2749 2750 2816 2817 2818 2819 2819.2 2820 2821 2823 2824',
         'Differentiate the ellipsoid volume at fixed coordinates. Shell conditioning weights subsystem states by the bath density. Parameter differentiation inserts −∂H/∂a on the boundary. V/ω=2E/m, while the inverse log-density slope is 2E/(m−2). The former averages to Θ by parts.',
         volume.diff(y)-pi**(m/2)*y**(m/2-1)/s.gamma(m/2),volume/volume.diff(y)-2*y/m,
         ln(volume.diff(y)).diff(y)-(m-2)/2/y,2*(m*t/2)/m-t,
         (volume*exp(-y/t)).diff(y)-exp(-y/t)*(volume.diff(y)-volume/t),
         *[R(M,M-2)-B for M,B in [(3,3),(6,R(3,2)),(1,-1)]])
    def marginal(M):
        A=R(M,2)
        return s.gamma(A+R(1,2))/s.gamma(A)/sqrt(A+R(1,2))*(1-3/(A+R(1,2)))**(A-1)*exp(3)
    test('852 856 857 860 863 865 867 868 871 877 879 881 883 2448',
         'Scale x by Θ and expand the log bath ratio in 1/m. At half the total energy the ratio is 2^(1−m/2)exp(m/4). Normalize the single coordinate by a beta integral, then compare at u²=3Θ.',
         ((1/(2*x)-1)*ln(1-2*t*x)+t).series(x,0,2).removeO().expand()-x*(2*t-t*t),
         *[rounded(exp(M/4-(M/2-1)*ln(2))*10**P,V) for M,P,V in zip(map(s.Integer,[10,100,1000]),[0,4,42],['0.761','1.3','2.3'])],
         *[rounded(marginal(M),V) for M,V in zip([10,100,1000],['0.797','0.992','0.9992'])])
    test('898 909 913 914 919 921','A shift by πℓ reverses the sine. The extra density ratio is one at a zero and one third at a crest.',
         s.sin(x-pi)+s.sin(x),R(1,2)/R(3,2)-R(1,3))
    test('957 960 961 963 965 966','The ellipse area is π times its semiaxes. Differentiation gives constant shell density. The averaged force cancels the parameter term in the log-volume differential.',
         pi*sqrt(2*e)*sqrt(2*e/a**2)-2*pi*e/a,e*ln(2*pi*e/a).diff(a)+e/a)
    def gap(M):
        with mp.workdps(35):
            A=M//2
            return R(str(A-A*mp.log(A)+mp.loggamma(A+1)))
    test('1015 1017 1019 1021 1023 1025','Cancel the common temperature and π factors before taking the log gamma difference. The remaining expression is k−k ln k+ln Γ(k+1).',
         *[rounded(gap(M),D) for M,D in zip([2,20,200,20000],['1.000','2.079','3.222','5.524'])])
    V=x+x*x
    test('1033 1036 1036.2 1037 1039 1047 1048 1049 1051 1052 1053 1065 1066 1067 1068 1068.2 1069 1663 1670 1675 1675.2 1682 1683 1684 1685',
         'Convolve shell densities. Replacing one density by its volume gives the integrated convolution. For powers the conditional fraction is beta distributed. Set its log derivative to zero and compare the mode with its mean and standard deviation.',
         s.integrate(V.diff(x)*V.diff(x).subs(x,2-x),(x,0,2))-R(46,3),
         s.integrate(V.diff(x)*V.subs(x,2-x),(x,0,2))-10,
         rounded(R(2,12),'0.167'),rounded(R(2,14),'0.143'),
         rounded(sqrt(R(27,144*13)),'0.120'),rounded(R(2999,11998),'0.249958'),
         rounded(sqrt(R(27,144*12001)),'0.0040'))
    test('1152 1155 1159 1163 1172 1172.2 1189 1190 1193 1194 1198 1199 1199.2 1203 2483','Rigid angular transport within each ring gives a shift st. Subtract the quarter-circle mean before integrating so the remaining periodic primitive is bounded. At fixed cells its endpoint term vanishes. Resolving the fine density first retains log 4.',
         s.diff(s.Function('G')(t*x)/t,x)-s.Function('G')(y).diff(y).subs(y,t*x),
         rounded(4*(2*ln(2)+4*ln(4)+2*ln(2))/32,'1.040'))
    test('1208 1210 1211 1212 1213 1213.2 1214 1217 1221 1226 1228 1228.2 1228.3 1229 1230 1232 1233 1235 1237 1238 1252 1274 2495 2498 2499',
         'Substitute sin(q/2)=k sin φ on a libration. The Jacobian gives the elliptic time integral. Hamilton’s equations give the area determinant Hq qE+Hp pE=1. Changing to angle and action cancels T/(2π). A nonconstant monotone frequency permits phase averaging of integrable densities.',
         2*k*k*s.cos(x)**2-1+2*k*k*s.sin(x)**2-(2*k*k-1),
         (2*s.asin(k*s.sin(x))).diff(x)/(2*k*s.cos(x))-1/sqrt(1-k*k*s.sin(x)**2),
         t/2/pi*2*pi/t-1)
    test('1303 1309','Halving a momentum reduces its mean kinetic term from Θ/2 to Θ/8. The map contracts phase volume and invalidates the work bound.',
         t/8-t/2+3*t/8)
    xi=exp(u/t)
    Z=s.Function('Z')(u)
    test('1328 1358 1360 1362 1363 1373 1374 1375 1378 1384 1386 1387 1387.2 1389 1389.2 1392 1392.2 1394 1395 1397 1397.2 1397.3','Account for each factorial in the generic measure. Independent grand sums multiply. Log differentiation in chemical potential gives mean and scaled variance. For the ideal gas the exponential generating function yields a Poisson law.',
         exp((x+u*n-e)/t)*exp((y+u*m-a)/t)-exp((x+y+u*(n+m)-e-a)/t),
         t*(t*ln(Z).diff(u)).diff(u)-t*t*(Z.diff(u,2)/Z-(Z.diff(u)/Z)**2),
         t*ln(exp(v*w*xi)).diff(u)-v*w*xi,t*(v*w*xi).diff(u)-v*w*xi)
    from math import comb
    test('1411 1412 1416 1420 1423 1427 1428 1429 1430 1431 1441 1444 1447 1463 2543 2544 2756 2831',
         'Double the available volume and subtract the log central binomial coefficient for identical species. The Wallis recursion bounds the latter by its leading form at mole scale. Different species keep the full volume term.',
         s.expand_log(2*n*ln(2*v)-2*n*ln(v))-2*n*ln(2),rounded(20*ln(2),'13.863'),
         *[rounded(ln(R(4**N,comb(2*N,N))),D) for N,D in [(10,'1.736'),(1000,'4.026')]],
         rounded(2*R('6.022')*ln(2),'8.35'),rounded(ln(pi*R('6.022e23'))/2,'27.95'),
         *[s.integrate(s.sin(x)**(2*J),(x,0,pi/2))-pi*comb(2*J,J)/2/4**J for J in (1,2,3)])
    test('1687 1689 1692 1703 1706 1706.2 1724 1726 1726.2 1728 1739 1745 1746 1747 1752 1752.2 1755 1758 1759 1761 1763 1764 1765 1768 1770 1772 1774 1775 1777 1779 1897 1907 1909 1910 1911 1915 1916 1918 1918.2 1918.3 1919 1920',
         'Rotate quadratic coordinates orthogonally. Differentiate the Gaussian normalization to get 1/(4h) per coordinate. With β=2h and kB=2κ, the product rule for ln Z+βE cancels E dβ, leaving β times reversible heat.',
         -ln(sqrt(pi/(h*a))).diff(h)/2-1/(4*h),n/(4*h)/(n*k)-1/(4*k*h),
         (n/4/x).diff(x)+n/4/x**2,(-e*x-b*f*y)+(e*x+b*z)-b*(z-f*y))
    printed('1771','The printed shift has the opposite sign to that required by E*=E+E₀. Solve Z exp(−2hE₀)=N, giving E₀=ln(Z/N)/(2h).',
            z*exp(-2*h*ln(z/n)/(2*h))-n)
    test('1788 1788.2 1802 1807 1808 1808.2 1809 1811 1811.2 1814 1818 1820 1821 1824 1826 1826.2 1826.3 1831 1832 1835 1836 1838 1838.2 1840 1841 1842 1844 1846 1848 1849 1851 1852 1854 1855 1856 1857 2764 2765 2766 2767 2848 2851 2856 2859 2860 2862 2865 2866 2868',
         'Expand div(DX)=0. Along trajectories d ln D/dt=−div X and on a closed orbit the integral must vanish. At the fixed point of the contracting flow this fails. For the positive quadrant example logs have Jacobian 1/(xy) and the transformed divergence vanishes.',
         (-x*y).diff(x)+y,(x-ln(x)+y-ln(y)).diff(x)*x*(1-y)+(x-ln(x)+y-ln(y)).diff(y)*y*(x-1),
         ((1-y)/y).diff(x)+((x-1)/x).diff(y),ln(x).diff(x)*ln(y).diff(y)-1/(x*y),
         (a/(x*exp(-t)))*exp(-t)-a/x)
    E=n/2*(1/b+1/(b+l))
    test('1923 1923.2 1923.3 1925 1926 1927 1932 1935 1939 1940 1940.2 1945',
         'The Gaussian change in phase measure cancels the speed factor. The two resulting Gaussian precisions differ by λ. Mixed derivatives of β dE fail to agree by n/[2(β+λ)²].',
         exp(-l*x*x/2)*exp(l*x*x/2)-1,(b*E.diff(b)).diff(l)-(b*E.diff(l)).diff(b)-n/2/(b+l)**2)
    test('1961 1961.2','Count sequences of specified occupancy by choosing successive subsets. Stirling logarithms cancel all linear occupancy terms at fixed total. The log expression is leading order.',
         comb(9,3)*comb(6,2)-s.factorial(9)/s.factorial(3)/2/s.factorial(4))
    test('2097 2097.2 2102 2105 2109 2109.2 2115 2118 2136 2141 2144 2146 2147',
         'Replace the density of states by the exponential entropy and differentiate the log weight. The common energy term cancels at fixed total. Volume preservation bounds each target probability by its relative measure. Use log1p precision for the small fractional exchange.',
         ln(x**(n/2-1)*exp(-x/2/k/t)).diff(x).subs(x,(n-2)*k*t),
         (1-x)*(1+x)-1+x*x,rounded(-(10**20//2-1)*ln(1-R(1,10**16)),'5000'))
    test('2151 2152 2155 2155.2 2162 2163 2164 2168 2180 2184 2186 2192 2194 2196 2196.2 2197 2198 2255 2681',
         'The three Gaussian components give 3κT, hence R=2Nκ. Differentiate the normalized energy balance. The mean-centered first moment is zero, leaving Var(E)=2κT²d⟨E⟩/dT. Convert with Θ=2κT.',
         2*n*(3*k*t)/3-2*n*k*t,rounded(R(83100000,2*64*10**22)*10**17,'6.49'),
         rounded(R('1.380649')*5,'6.90'),(2*k*t)**2/2/k-2*k*t*t,
         exp(-e/2/k/t).diff(t)-e*exp(-e/2/k/t)/2/k/t**2)
    ratio=R('6.49e-17')/R('7.06e-15')
    test('2209 2209.2 2211 2212 2214 2215 2215.2 2219 2221 2228 2229 2231 2232 2233 2236 2237 2238 2239 2245 2246 2249 2769 2773 2774 2775 2776 2869 2871 2872 2873 2874 2876 2877',
         'Differentiate cvT⁴ at fixed volume and equate variance to q times mean squared. The edge is 2(κ/qc)^(1/3)/T. Compare the two q choices and modern inputs. This fixes the inverse-temperature scaling but does not give the measured wavelength constant.',
         2*k*t*t*(c*v*t**4).diff(t)-8*k*c*v*t**5,(8*k*c*v*t**5-q*c*c*v*v*t**8).subs(v,8*k/q/c/t**3),
         rounded(1000*ratio,'9.19'),rounded(2*ratio**R(1,3),'0.419'),rounded(2*(10*ratio)**R(1,3),'0.90'),
         rounded(2*(R('6.90e-17')/R('7.566e-15'))**R(1,3),'0.42'))
