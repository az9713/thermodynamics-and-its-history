"""Radiation, resonators, mode counting and fluctuations in Chapter 36."""
from math import isqrt,comb
import sympy as s
from phase9_steps import R,rounded


def radiation(case,given):
    def test(refs,note,*checks):
        case(36,refs,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    light=3*10**10
    gas=83100000
    beta=R('4.866e-11')
    N=617*10**21
    coeff=8*pi*gas*beta/(N*light**3)
    test('28 33 35 40 41 249 250 253 254 254.2 259 262 263 632 633 1128 1134 1146 1147 1148 1149 1218 1221 1770 1939 1940 2234 2235 2236 2237 2238 2239 2301 2304 2307 2358',
         'Eliminate h between the amplitude and exponential constants. The low-frequency limit fixes α/β=8πk/c³. With k=R/N solve for N and compare the two printed powers of ten.',
         r/n*(h/(r/n))-h,(8*pi*h/c**3)/(h/k)-8*pi*k/c**3,
         s.limit(x/(exp(x)-1),x,0)-1,rounded(coeff*10**57,'6.10'),
         rounded(8*pi*gas*beta/(light**3*R('6.10e-57')*10**23),'6.17'),
         rounded(8*pi*gas*beta/(light**3*R('6.10e-56')*10**22),'6.17'))
    case(36,'246 246.2 246.3 266 2389 2390',
         'Keeping −56 in the historical amplitude lowers the inferred molecule count tenfold. Independently, gas constant divided by molecules per mole has units of energy per degree. The inverted relation in the print has reciprocal units.',
         R('6.10e-56')/R('6.10e-57')-10,(r/n)*(n/r)-1,kind='historical')
    modes=8*pi*v*x**3/(3*c**3)
    spectrum=modes.diff(x)*k*t/v
    test('67 102 104 109 114 122 122.2 123 125 125.2 129 136 137 141 146 153 153.2 153.3 153.4 157 280 283 286 286.2 294 459 462 463 463.2 464 465 1391 1402 1402.2 1409 1412 1417 1417.2 1463 1903 2166',
         'Average squared sine and cosine over one period. Each quadratic term contributes kT/2 and independent phases cancel cross terms. Differentiate the leading smooth mode count and multiply by kT per mode. Transform the density with the absolute frequency differential. Its integral grows as the cube of the cutoff.',
         s.integrate(s.cos(y)**2,(y,0,2*pi))-pi,s.integrate(s.sin(y)**2,(y,0,2*pi))-pi,
         s.integrate(s.cos(y),(y,0,2*pi)),s.integrate(spectrum,(x,0,b))-modes.subs(x,b)*k*t/v,
         spectrum.subs(x,c/l)*c/l**2-8*pi*k*t/l**4,
         16*pi*(3*k/2)*t/(3*l**4)-8*pi*k*t/l**4,modes.subs(x,c/l)-8*pi*v/(3*l**3),
         (a/2+modes)*e/(a/2+modes)-e)
    cutoff=light*(R(9,16)*R('2.75e19')/pi)**R(1,3)
    test('170 173 173.2 176 180 181 183 189 550 552',
         'Partition the total energy between translational squares and field modes. Solve for equal contributions per unit volume, convert frequency to wavelength, and separately recover Jeans’s constant from the stated molecule density.',
         (g*k*t+modes*k*t)/(g+modes)-k*t,rounded(cutoff/10**16,'5.1'),
         rounded(light/cutoff*10**7,'5.9'),3*4-12,rounded(R(1013000,273*4*10**19)*10**17,'9.3'))
    energy=(a*k*t+b*u)/(a+b)
    test('198 202 208 209 210 211 212 213 215 223 223.2 224 225 225.2 226 229 230 231 232 233 234 236 238 239 240',
         'Add independent noise intensities and damping rates. The causal velocity response has unit initial value and samples half the symmetric impulse. Stationarity of position squared and position times velocity equates the two energy halves. Set total power to zero, then subtract the gas dissipation from its input.',
         2*d/(2*m)-d/m,(m*a*k*t+m*b*u)/(m*(a+b))-energy,
         a*(k*t-energy)-a*b*(k*t-u)/(a+b),energy.subs(u,k*t)-k*t,
         (m*x*(f/m-g*y-w**2*x)+m*y**2).subs({f:0,y:w*x,g:0}))
    test('301 314 316 321 324 324.2 324.3 328 331 336 417 424 433 436 475 1362',
         'Set lattice radius to twice side over wavelength. The derivative of the full sphere counts all signs, eight times the positive octant. The three zero-coordinate planes have one polarization each, while interior points have two. The shell thickness bound leaves a quadratic error.',
         -s.diff(4*pi*(2*l/x)**3/3,x)-32*pi*l**3/x**4,128*pi*k*t/2-8*8*pi*k*t,
         (r-sqrt(3))**3-(r**3-3*sqrt(3)*r**2+9*r-3*sqrt(3)),
         pi*(2*l*x/c)**3/3-modes.subs(v,l**3),2*l**3*(2*pi*x)**3/(3*pi**2*c**3)-2*modes.subs(v,l**3))
    coords=[x,y,z]
    wave=s.Matrix([a,b,c])
    amp=s.Matrix([d,e,f])
    prod=s.prod(s.sin(X*K) for X,K in zip(coords,wave))
    field=s.Matrix([A*prod.diff(X)/K for X,K,A in zip(coords,wave,amp)])
    div=sum(field[j].diff(coords[j]) for j in range(3))
    def curl(M):
        return s.Matrix([M[(j+2)%3].diff(coords[(j+1)%3])-M[(j+1)%3].diff(coords[(j+2)%3]) for j in range(3)])
    test('341 342 343 344 348 349 350 351 353 354 355 356 357 359 360 361 362 363 364 369 370 373 374 376 380 381 387 392 394 395 396 404 2250',
         'Differentiate each Cartesian mode. Each tangential component vanishes on the appropriate walls. Transversality removes the gradient of the divergence from curl curl. Faraday’s law follows from the time derivative of the potential, and the other curl equation gives the harmonic frequency. Set the first wave number to zero to retain only its normal component.',
         div+wave.dot(amp)*prod,*(curl(curl(field))-s.Matrix([div.diff(X) for X in coords])-wave.dot(wave)*field),
         *(field.applyfunc(lambda V:s.cancel(V).subs(a,0))-s.Matrix([d*s.sin(b*y)*s.sin(c*z),0,0])))
    test('405 408 409 410 410.2 412 414 416 1363 1867',
         'Each nonzero sine or cosine square averages to one half per axis. Unequal harmonics are orthogonal. The curl norm uses the transverse cross product. Normalize the spatial integral to 4πc² to obtain the half factors in the oscillator energy.',
         s.integrate(s.sin(x)*s.sin(2*x),(x,0,pi)),s.integrate(s.sin(x)**2,(x,0,pi))**3-pi**3/8,
         wave.cross(amp).dot(wave.cross(amp))-wave.dot(wave)*amp.dot(amp)+wave.dot(amp)**2,
         4*pi*c**2*(p**2/c**2+q**2*r**2)/(8*pi)-(p**2+(c*r*q)**2)/2,v/8/2-v/16)
    def count(radius):
        lengths=[isqrt(radius**2-i**2) for i in range(1,radius+1)]
        return 3*sum(lengths)+2*sum(isqrt(radius**2-i**2-j**2) for i,L in enumerate(lengths,1) for j in range(1,L+1))
    test('444 447 448 449 450 451 451.2 2253','Enumerate positive integer pairs and triples by the integer square root of the remaining squared radius. Weight coordinate planes once and interior triples twice.',
         count(3)-26,count(10)-1027,count(50)-130751,rounded(3*count(200)/(pi*200**3),'0.99989'),R(2,10)-R('.2'))
    X=s.Function('X')(t)
    osc=X.diff(t)+s.I*w*X
    test('490 491 493 494 494.2 495 496 497 499 501 503 511 518 521 523 538 539 541 542 543 1888 1894 2258 2260 2262 2318 2320',
         'Differentiate the rotating complex velocity. After the pulse its squared modulus gives twice the energy per mass. Close below for positive frequency and take the pole at −iτ. The causal exponential instead has a Laplace integral. Convert angular frequency before squaring amplitudes.',
         (osc*exp(-s.I*w*t)).diff(t)-(X.diff(t,2)+w**2*X)*exp(-s.I*w*t),
         -2*pi*s.I*a**2*exp(-w*a)/(-2*s.I*a)-pi*a*exp(-w*a),
         1/(1/a+s.I*w)-a/(1+s.I*w*a),a/(1+s.I*w*a)*a/(1-s.I*w*a)-a**2/(1+w**2*a**2),
         rounded(2*pi*light/R('5e-5')*R('1e-13'),'377'),rounded(exp(-754)*10**328,'3.5'))
    curve=(e+a*exp(-p*h)/k)*(1-exp(-k*t))
    test('562 562.2','Differentiate at fixed driving term and check the initially unexcited solution.',
         curve.subs(t,0),curve.diff(t)-a*exp(-p*h)+k*(curve-e))
    factor=x/(exp(x)-1)
    test('571 571.2 573 576 578 579 581 584 594 594.2 597 598 599 603 604 605 611 1138 1142 1143 1244 1915',
         'Invert the logarithmic entropy derivative. Bound the exponential series below by its tangent and above for x<2 by a geometric series since n!≥2ⁿ⁻¹. The two endpoint limits differ. For the integrated law expand in positive exponentials and use the fourth zeta value.',
         ln(1+e/(e/(exp(e/(k*t))-1)))-e/(k*t),s.limit(factor,x,0)-1,s.limit(factor,x,s.oo),
         s.integrate(x**3*exp(-n*x),(x,0,s.oo))-6/n**4,6*s.zeta(4)-pi**4/15,
         8*pi*h/c**3*(k*t/h)**4*pi**4/15-8*pi**5*k**4*t**4/(15*c**3*h**3))
    entropy=-u/(b*n)*(ln(u/(a*n**3))-1)
    test('269 624 624.2 662 665 666 667 685 688 689 695 702 702.2 706 708 718 719 719.2 721 722 724',
         'Constrained variations transferring energy between any two frequency bands force equal entropy slopes. The thermodynamic derivative fixes the multiplier to 1/T. Invert Wien’s law, integrate in density, then substitute E/(V dν). Constants independent of volume cancel.',
         entropy.diff(u)+ln(u/(a*n**3))/(b*n),
         entropy.diff(u).subs(u,a*n**3*exp(-b*n/t))-1/t,
         (v*d*entropy.subs(u,e/(v*d))).diff(v)-e/(v*b*n),
         8*pi*n**2*v*d/c**3*h*n-8*pi*h/c**3*n**3*v*d)
    test('729 730 731 731.2 732 737 737.2 741 741.2 748 749 750 751 752 752.2 753 755 756 758 767 768 770 783 783.2 784 785 786 791 794 1963',
         'Independence multiplies probabilities while entropies add. Subtract the value at unity. Passing to negative log probability gives an additive monotone function, fixed on rationals by integer multiples and on reals by rational bounds. Match the ideal-gas reversible expansion to fix the coefficient.',
         ln(x*y)-ln(x)-ln(y),ln(exp(-x))-(-x),s.integrate(n*k*t/y,(y,v,w))/t-n*k*ln(w/v),
         k*ln((v/w)**(e/(h*n)))-e/(h*n/k)*ln(v/w))
    test('815 816 822 832',
         'Subtract the uniform density and use inclusion–exclusion over the unions of disjoint test sets. A tuple missing any set cancels by the binomial theorem. The surviving permutations have equal integrals by symmetry, forcing the difference to vanish almost everywhere off the null diagonals.',
         (x/v)**n-v**(-n)*x**n,*(sum((-1)**j*comb(M,j) for j in range(M+1)) for M in range(1,11)))
    G=(1+x)*ln(1+x)-x*ln(x)
    test('654 839 847 847.2 851 861 862 863 873 876 880 881 882 883 886 887 887.2 892 896 1974 2263 2272 2274 2326 2327 2327.2 2328',
         'Count allocations to the smaller and larger mode sets by stars and bars. Expand the factorial ratio as a rising product. Differentiate Zg(n/Z) at fixed quantum count. Concentration in one ten-thousandth increases occupation from 0.001 to 10, violating dilution.',
         s.expand_func(s.rf(a,4)/s.rf(b,4))-s.prod((a+j)/(b+j) for j in range(4)),
         G-x*G.diff(x)-ln(1+x),s.diff(v*G.subs(x,n/v),v)-ln(1+n/v),
         R(1000,10**6)-R('.001'),(exp(-R(1,10)))**10-exp(-1),rounded(exp(-R(1,10)),'0.905'),
         R('.001')*10000-10)
    quantum=R('6.55e-27')*light/R('5e-5')
    test('899 901',
         'Divide the third exponential moment by the second, restoring h and the thermal frequency scale. Use the book’s h and the wavelength in centimetres for the photon count.',
         quantum-R('3.93e-12'),rounded(1/quantum/10**11,'2.54'),
         s.integrate(x**3*exp(-x),(x,0,s.oo))/s.integrate(x**2*exp(-x),(x,0,s.oo))*h*t/(h/k)-3*k*t)
    test('964 964.2 967 969 970 971 972 978',
         'Solve the two signed readings simultaneously by eliminating the reflected entry. At saturation put the two underlying responses at zero and one.',
         (x-a*y+a*(y-a*x))/(1-a**2)-x,(0-a*1)+a,-(x-a*y)-(a*y-x))
    test('922 1007 1029 1034 1038 1040 1041 1042 1043 1046 1050 1052 1065 1067 1068 1073 1093 1120 2012 2275',
         'Account for absorbed energy as work plus outgoing energy. Divide the maximum kinetic energy by elementary charge and then multiply numerator and denominator by N. A contact potential cancels the emitter contribution. Dividing absorbed power by photon energy gives the rate before applying yield.',
         m*sqrt(2*e/m)**2/2-e,h*x-(h*y+h*z+h*(x-y-z-q/h)+q),
         (h*n-p)/e-(n*h/e-p/e),n*(h*x-p)-n*h*x+n*p,
         (h*n-a)/e-(h*n-b)/e-(b-a)/e,h*(p/h)-p,h*n-a-b+a-(h*n-b),
         v/(r*(h*n/(r/n)))-v/(n*h*n))
    slope=gas*beta/(9600*10**8)
    freq=light/R('2.9e-5')
    case(36,'1074 1075 1076 1079 1080 1080.2',
         'The numerical fraction uses 10⁻⁸ for conversion to volts. That gives 4.34 V and explains the mantissa in the historical line, whose printed power of ten is inconsistent.',
         rounded(slope*R('1.03e15'),'4.34'),kind='historical')
    test('1106 1338 1340 1340.2 1344 1345 1346 2278 2279 2280 2281 2282 2329 2329.2 2330 2332 2333 2334 2334.2 2367 2367.2',
         'Compute the slope in volts per hertz before rounding. Reverse both differences for the alternative sign convention. Invert the two-volt threshold and convert the wavelength from centimetres to micrometres. Repeat for the air cutoff.',
         slope*(x-y)+slope*(y-x),rounded(slope*10**15,'4.21'),rounded(freq/10**15,'1.0345'),
         rounded(slope*freq,'4.36'),rounded(2/slope/10**14,'4.75'),rounded(light*slope/2*10000,'0.632'),
         rounded(slope*light/R('1.9e-5'),'6.65'),rounded(gas*beta*light/R('1.9e-5')/10**12,'6.4'))
    test('1155 1161 1165 1169 1170 1174 1179 1179.2 1187 1189 1190 1190.2 1194 1196 1198 1198.2 1199 1199.2 1201 1206 1207 1208 1209 1210 1211 1372 1378 1383',
         'Rescale velocity and position to a disk in phase space. The energy measure is constant. Convolution gives the simplex volume Hⁿ/n!, whose derivative times shell width gives the thin-shell count. Differentiate its log before taking the large-n limit. For the canonical ensemble the Gaussian integral and its derivative give half kT per square.',
         pi*sqrt(2*e/m)*sqrt(2*e/m)/w-2*pi*e/(m*w),
         (h**n/s.gamma(n+1)).diff(h)-h**(n-1)/s.gamma(n),
         ((n-1)*k*ln(h)).diff(h)-(n-1)*k/h,s.limit((n-1)*k*t/n,n,s.oo)-k*t,
         -a*t*ln(sqrt(pi*t/a)).diff(a)-t/2,-ln(b**(-n)).diff(b)-n/b,
         n*k*t/t+k*ln((k*t)**n)-k*(n+n*ln(k*t)))
    test('1222 1226 1227 1230 1241 1253 1254 1256 1256.2 1257 1260 1263 1264 1265 1272 1273 1273.2 1273.3 1273.4 1273.5 1273.6 1275 2066 2067 2286 2287 2288 2335 2337 2340',
         'Place n−1 separators among P indistinguishable units. The zero-occupation fraction fixes one empty slot. For unit, linear and reciprocal factorial weights take q times the log derivative of the geometric, squared geometric and exponential sums.',
         comb(6,4)-15,R(comb(5,4),comb(6,4))-R(2,6),R(4,3)/(1+R(4,3))-R(4,7),
         *(q*ln(Z).diff(q)-mean for Z,mean in [(1/(1-q),q/(1-q)),((1-q)**-2,2*q/(1-q)),(exp(q),q)]),
         rounded(5/(exp(5)-1),'0.0339'),exp(-x)/(1-exp(-x))-1/(exp(x)-1))
    Z=c*exp(-a*x)/(1-exp(-e*x))
    test('1284 1287 1292 1298 1299 1301 1301.2 1307 1312 1313 1317 2081 2082',
         'Integrate the prescribed negative log derivative and expand the geometric series. After damping by a positive parameter the transformed measures on [0,1] are finite. Their moments are the shifted transforms. Polynomial density determines the measure and the change of variable is injective.',
         -ln(Z).diff(x)-a-e/(exp(e*x)-1),Z*(1-exp(-e*x))-c*exp(-a*x),exp(-e*n)*exp(-e*b)-exp(-e*(b+n)))
    test('1426 1432',
         'Scale time by a/b. The cosine transform of the inverse three-halves power is z K₁(z), with z=ωa/b, by differentiating the inverse-root transform. Insert the leading large-z Bessel asymptotic.',
         (a**2+b**2*(a*x/b)**2)-a**2*(1+x**2),
         (w*a/b)*sqrt(pi/(2*w*a/b))/(a**2*b)-sqrt(pi*w/(2*a**3*b**3)))
    case(36,'1447 1451 1462 1462.2 1462.3','Apply the one-tenth absorption factor to the ratio of the two absolute temperatures. The reciprocal is 51.15 to two decimals, explaining the comparison with the historical 50.',
         rounded(R(14730,288),'51.1'),rounded(R(14730,288),'51.15'),kind='historical')
    # g is the mode density and e the quantum energy.
    planck=g*e/(exp(e/(k*t))-1)
    fluct=e*u+u**2/g
    test('1471 1472 1473 1492 1497 1498 1521 1529 1532 1533 1535 1538 1541 1544 1545 1547 1548 1549 1552 1553 1554 1556 1556.2 1558 1559 1560 1569 1570 1570.2 1575 1576 1576.2 1576.3',
         'Add subsystem and reservoir entropies and expand around the common temperature. Invert the negative curvature to obtain the Gaussian variance with finite-reservoir factor 1−V/V₀. Independently differentiate the mean Planck energy. The dilute limit leaves Poisson variance and the classical limit leaves the wave term.',
         r/(n*(r/n))-1,-k/(a+a*v/(w-v))+k*(1-v/w)/a,
         (k/e*ln(1+g*e/u)).diff(u)+k/fluct,
         k*t**2*planck.diff(t)-fluct.subs(u,planck),
         k*t**2*(g*e*exp(-e/(k*t))).diff(t)-e*(g*e*exp(-e/(k*t))),
         k*t**2*(g*k*t).diff(t)-(g*k*t)**2/g,e**2*m-e*(e*m))
    test('1580 1588 1588.2 1599 1601 1602 1602.2 1603 1605',
         'Convert wavelength intervals using the absolute Jacobian c/λ². Independent Gaussian quadratures have fourth moment three times the squared variance. Sum their centered squares and then add independent mode variances.',
         (u*c/l**2)**2*l**4-c**3*u**2/(c/l)**2*c/l**2,
         s.diff(exp(a**2*x**2/2),x,4).subs(x,0)-3*a**4,
         2*3*a**4+2*a**4-(2*a**2)**2-4*a**4,z*u**2-(z*u)**2/z)
    occ=q/(1-q)
    second=(1-q)*q*s.diff(q*s.diff(1/(1-q),q),q)
    test('1611 1613 1614 1617 1617.2 1617.3 1617.4 1618 1618.2 1619 1620 1623 1623.2 1623.3 1624 1625 1638 1639 1640.2 2174 2291 2292 2293 2346 2347 2348',
         'Apply q d/dq twice to the geometric sum before normalizing. The variance is mean plus mean squared. Equal contributions require unit mean. The alternative mixture reproduces the variance by choosing its nonzero probability from the same mean.',
         second-q*(1+q)/(1-q)**2,second-occ**2-occ-occ**2,
         z*e**2*(x+x**2)-e*z*e*x-(z*e*x)**2/z,exp(ln(2))-2,
         (e*x)**2*(2/(2*x/(2*x+1))-1)-(e*x)**2-e**2*x)
    freq=6*10**14
    number=8*pi*freq**2*R(1,1000)*(freq//100)/light**3
    ratio=exp(beta*freq/1700)-1
    crossing=1700*ln(2)/beta
    test('1626 1627 1630 1631 1730 1731 2294 2295 2349 2349.2 2350',
         'Convert a cubic millimetre to 0.001 cubic centimetre and integrate over the specified narrow band at the center density. Use the stated historical h/k to compute occupation and the frequency where the two contributions agree.',
         rounded(number/10**9,'2.0'),rounded(ratio/10**7,'2.87'),rounded(number/ratio,'70'),
         rounded(sqrt(ratio/number),'0.12'),rounded(10**5/sqrt(number),'2.2'),
         rounded(crossing/10**13,'2.42'),rounded(light/crossing*1000,'1.24'))
    given(36,'1646 1647','Compare the two quoted action scales in the same c.g.s. units. Their ratio is about 857.',
          rounded(R('6e-27')/R('7e-30'),'857'))
    test('1660 1673 1677 1678 1679 1683 1684 1687 2198',
         'Set the mixed impulse term to zero and equate the second moments before and after a kick. Substitute equipartition and take the coefficient linear in the time interval. Multiplying the friction coefficient by 2kT gives the impulse variance.',
         p**2-(1-a)**2*p**2-(2*a-a**2)*p**2,
         ((2*g*t/m-(g*t/m)**2)*m*k*x).diff(t).subs(t,0)-2*g*k*x,
         2*k*t*3/(2*c)*(e*u/(3*k*t))*(1+u/(e*g))-fluct/c)
    L=s.Function('L')
    field=x**3/(exp(b*x)-1)
    test('1698 1699 1700 1701 1710 1712 1712.2 1713 1714 1715 1721 1722 1723 1724 1724.2 1725 2216 2296 2298 2299 2351 2352 2353 2354',
         'Expand the transformed intensity to first order in the projected speed divided by c. The isotropic term cancels between faces. Integrating the remaining angular factor gives π. Differentiate the Planck and Wien spectra separately. A cubic spectrum alone produces no linear drag.',
         (L(x*(1+a))/(1+a)**3).diff(a).subs(a,0)-x*L(x).diff(x)+3*L(x),
         4*pi*s.integrate(x**3,(x,0,1))-pi,
         field-x*field.diff(x)/3-b*x*field*(1+field/x**3)/3,
         x**3*exp(-b*x)-x*(x**3*exp(-b*x)).diff(x)/3-b*x**4*exp(-b*x)/3,
         d*x**3-x*(d*x**3).diff(x)/3)
    test('1740 1752 1753 1753.2 1754',
         'Reflection transfers twice the normal momentum. Multiply its square by the flux projection and two polarizations, then integrate over both faces. Convert the result to the two density terms with the occupation formula.',
         rounded(quantum/light*10**22,'1.3'),2*pi*s.integrate(x**3,(x,0,1))-pi/2,
         2*2*n**2/c**2*(2*h*n/c)**2*pi/2-8*pi*h**2*n**4/c**4,
         fluct.subs({u:8*pi*h*n**3*x/c**3,g:8*pi*n**2/c**3,e:h*n})/c-8*pi*h**2*n**4*(x+x**2)/c**4)
