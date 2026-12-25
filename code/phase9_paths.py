"""Chapter 23. Mean paths, diffusion data and Maxwell's scale."""
from itertools import combinations
import math
import sympy as s
from phase9_steps import R,rounded


def paths(case,given,discrepancy):
    def test(keys,note,*checks):
        case(23,keys,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi=s.pi
    sqrt=s.sqrt
    given(23,'9','Kopp’s empirical coefficients imply two hydrogen contributions per carbon contribution.',2*R('5.5')-11)
    test('37 38 41 42 45 49 54 75 348 376 377 406 1106 1293',
         'Restore the unit on the preceding span. One tenth-metre is 10⁻⁸ cm. Multiply counts per cubic millimetre by 1000. Convert the inch by 25.4 and compute the cube-root scaling directly.',
         R(100,10**10)-R(1,10**8),R(1000,10**10)-R(1,10**7),R(10,10**10)-R(1,10**9),
         rounded(R('25.4')*10**6/447000,'56.8'),866*10**12*1000-866*10**15,10**18*1000-10**21,
         R(5,10**9)-R(1,2*10**8),R(1,20000000*1000)-R(5,10**11),R(1,5000*10**5)-R(1,5*10**8),
         rounded(250*s.Integer(2)**R(1,3),'314.98'))
    kb=R('1.380649')/10**23
    num=lambda temp:101325/(kb*R(temp))
    test('65 66 72 73 251 252 258 331 332 968 969 1264 1315 1316 1317',
         'Divide pressure by thermal energy. At 273.15 K convert cubic metres to cubic centimetres. At 288.15 K take the inverse cube root for spacing and use the specified path for the diameter.',
         rounded(num('273.15')/10**25,'2.68678'),rounded(num('288.15')/10**25,'2.547'),
         rounded(num('288.15')**(-R(1,3))*10**9,'3.40'),
         rounded(10**10/sqrt(sqrt(2)*pi*num('288.15')*R('6.6317')/10**8),'3.65'))
    cl=3/(4*pi*n*d**2)
    mx=1/(sqrt(2)*pi*n*d**2)
    filled=n*pi*d**3/6
    test('15 16 17 76 93 94 99 102 103 105 107 108 120 121 123 124 146 159 162 163 237 243 244 308 318 794 796 798 839 890 1014 1016 1125 1155 1204 1267',
         'For equal speeds integrate the relative speed over uniform cosine. Divide speed by collision frequency. Multiplying each path by the sphere volume fraction yields diameter divided by 8 or by 6√2.',
         s.cos(t).diff(t)+s.sin(t),s.integrate(sqrt(2*(1-u)),(u,-1,1))*v/2-4*v/3,
         s.diff(-R(2,3)*sqrt(2)*(1-u)**R(3,2),u)-sqrt(2*(1-u)),
         v/(pi*d**2*n*4*v/3)-cl,cl/mx-3*sqrt(2)/4,8*filled*cl-d,6*sqrt(2)*filled*mx-d,
         s.solve(filled-e,n)[0]-6*e/(pi*d**3))
    mean=4*pi*2*x**4/(2*pi*x**2)**R(3,2)
    test('127 128 137 137.2 140 141 142 143 1048 1049 1149','Integrate the Gaussian radial first moment. Subtracting independent equal-variance velocities doubles the component variance. The mean relative speed increases by √2.',
         s.integrate(c**3*s.exp(-c**2/(2*x**2)),(c,0,s.oo))-2*x**4,
         mean.subs(x,a/sqrt(2))-2*a/sqrt(pi),mean.subs(x,x*sqrt(2))-mean*sqrt(2),
         mean/(n*pi*d**2*sqrt(2)*mean)-mx)
    eps=R(1,1155)
    test('198 204 227 232 238 240 241 437 442 975 1008 1009 1042 1205 1206',
         'Divide the liquid-to-gas volume ratio by 1.5. Keep the abstract’s 170 and 1.17 distinct from the paper’s 140 and 0.969. Their implied counts are 1.03 and 1.82 quadrillion per cubic millimetre.',
         R(1,770)/R('1.5')-eps,rounded(8*eps*140,'0.9697'),rounded(3000/(4*pi*170*R('1.17')**2),'1.03'),
         rounded(3000/(4*pi*140*R('.969')**2),'1.82'))
    for idx in ('202.1','1124.1'):
        discrepancy(23,idx,8*R('.000866')*R('.000140'),'0.000000969','The quoted millimetre value cuts off the product. Preserve the quotation.')
    spacing=R(73,60)
    test('20 21 22 274 275 276 276.2 296 307 309 312 315.2 316 319 320 321 324 325 325.2 326 329 335 978 1122 1123 1129 1130 1208 1210 1211 1309 1309.2',
         'Divide the 73 nm path by 60. Replace number density by inverse cell volume in each collision law. The volume fraction 1.31×10⁻⁴ uses the Clausius ratio, while the Maxwell diameter is 0.745 tenth-metres.',
         rounded(spacing,'1.2167'),cl.subs({n:x**-3,d:x*sqrt(3/(240*pi))})-60*x,
         mx.subs({n:x**-3,d:x/sqrt(60*sqrt(2)*pi)})-60*x,rounded(1/sqrt(60*sqrt(2)*pi),'0.0612'),
         rounded(spacing*10/sqrt(60*sqrt(2)*pi),'0.745'),rounded(10**4*pi/6*(3/(240*pi))**R(3,2),'1.31'),
         rounded((6*eps/pi)**R(1,3),'0.1183'),rounded(4*pi/3*(6*eps/pi)**R(2,3),'0.0586'))
    test('410 411 436 440 1015','At C=40,000 the diameter limit is l/5000. The number ratio scales as C². Invert the Clausius path for the later example at 10²⁰ per cubic centimetre.',
         R(8,40000)-R(1,5000),rounded((40000*eps)**2/100,'12'),rounded(10**8*sqrt(3/(4*pi*10**15)),'1.55'))
    odd=2*s.Symbol('j',integer=True,nonnegative=True)+1
    mode=s.cos(n*pi*z/l)*s.exp(-n*n*pi*pi*k*t/l**2)
    test('454 464 465 468 474 478 479 479.2 484 484.2 489 490 493 495 498 498.2 501 1053 1186 1189 1229',
         'Differentiate a cosine mode to check the diffusion equation and reflecting ends. Project the lower-half step, subtract the half integrals and divide by L/2. Only odd modes contribute. Their reciprocal squares sum to π²/8.',
         mode.diff(t)-k*mode.diff(z,2),mode.diff(z).subs(z,0),mode.diff(z).subs({z:l,n:odd}),
         2/l*s.integrate(s.cos(n*pi*z/l),(z,0,l/2))-2*s.sin(n*pi/2)/(n*pi),
         s.sin(odd*pi/2)**2-1,(2/(n*pi))*(2*l/(n*pi))/(l/2)-8/(n*pi)**2,
         8/pi**2*(s.zeta(2)-s.zeta(2)/4)-1)
    L=R('.975')
    scale=L**2/pi**2
    fitted=lambda ratio: scale*(s.log(8/(pi**2*ratio))+(pi**2*ratio/8)**8/9)
    def series(x):
        return 8/math.pi**2*sum(math.exp(-j*j*x)/j**2 for j in range(1,60,2))
    test('507 508 509 510 511 512 515 515.2 515.3 515.4 516 519 520 530 551 676 1227 1228 1230 1232',
         'Factor out the first mode and linearize the log of the correction. Substitute the leading exponential only inside that correction. A 30-mode sum at 0.75 shows the truncation error exceeds 0.001 m².',
         s.exp(-9*x)/s.exp(-x)-s.exp(-8*x),s.log(1+x).diff(x).subs(x,0)-1,
         rounded(scale*s.log(10),'0.221781'),rounded(scale*s.log(8/pi**2),'-0.0202286'),
         rounded(scale*(pi**2/8)**8/9,'0.057431'),rounded(R('.0595')*10000/3600,'0.1653'),
         int(series(float((fitted(R('.75'))-R('.001'))/scale))>=.75))
    for keys,lo,hi,want in [('535 536 537 540 540.2 541 544 545 545.2 546',28099,71783,'0.059504'),
                            ('538',28196,72027,'0.059509'),('539',28298,72350,'0.059433')]:
        ratio=R(hi-lo,hi+lo)
        checks=[rounded(fitted(ratio),want)]
        if lo==28099:
            checks.extend([rounded(ratio,'0.43736'),rounded(R('.059510')/scale,'0.6178'),
                           rounded(R(str(series(float(R('.059510')/scale)))),'0.4373')])
        test(keys,'Compute the difference divided by the sum from '+str(hi)+' and '+str(lo)+' in common units. The working formula gives '+want+' m²/h. The printed coefficients are retained for comparison.',*checks)
    test('563 566 569 570','The printed temperature ratio requires 253 K. Replacing it by 252 K changes the squared ratio. Compare the observed coefficient ratio with the square.',
         rounded(R('290.8')/253,'1.14941'),rounded((R('290.8')/253)**2,'1.32114'),
         rounded(R('1.36439')/(R('290.8')/253)**2,'1.033'))
    for key in ('577.1','866.1','1024.1'):
        discrepancy(23,key,R('.03539')/44,'1.557','The p. 476 quotient fails for row VII. The p. 477 equation requires multiplication, yielding 1.55716. The comparison uses that row’s tabulated k′.')
    test('574 581 1023 1174 1327 1328 1329','Eliminate pressure and T between the two expressions for k. Row VII has geometric mean 44. The kinetic relations give N=3βp/(2T) and the product of speeds scales as T divided by the geometric mean.',
         s.solve(a*t**2/p-b*t**2/(p*sqrt(m*n)),b)[0]-a*sqrt(m*n),
         rounded(R('.03539')*44,'1.557'),rounded(R('2.079')/R('1.514'),'1.37'),
         (3*p/(m*u**2)).subs(u,sqrt(2*t/(b*m)))-3*b*p/(2*t),
         sqrt(2*t/(b*m))*sqrt(2*t/(b*n))-2*t/(b*sqrt(m*n)))
    rho=R('.00008954')
    test('289 290 597 605 606 607 609 787 874 878 880 1242 1243 1245 1249 1332 1334',
         'From isotropy one third of the squared speed enters the pressure. Solve for the rms speed. In cgs divide the hydrogen result by 100 for m/s. Scale the historical 1859 separately for ammonia.',
         s.solve(p-m*n*x/3,x)[0]-3*p/(m*n),rounded(sqrt(3*101325/R('1.293')),'485'),
         rounded(485*sqrt(R(288,273)),'498.1'),rounded(sqrt(3*1013250/rho)/100,'1842.5'),
         rounded(1859/sqrt(R('8.5')),'637.6'))
    given(23,'633 633.2 763 900','The table uses 185,900 cm/s as a historical input. With the separately given pressure and density the rms speed is 184,251 cm/s. Their ratio is 1.009.',
          rounded(185900/sqrt(3*1013250/rho),'1.009'))
    A=v/(2*sqrt(6*pi)*n)
    test('628 639 639.2 639.3 644 645 646 655 745 753 754 755 756 757 941 1063 1065 1099 1196 1341 1345 1346 1351',
         'Set the contact distance to the sum of radii and substitute the squared scale a². Cancel N from the path. In the modern hard-sphere expression substitute the reduced mass and hydrogen rms speed, giving 3/8 in place of 1/2.',
         (a*x+a*y)/2-a*(x+y)/2,A*sqrt(1/x+1/y)/(sqrt(A)*z)**2-sqrt(1/x+1/y)/z**2,
         1/(sqrt(2)*pi*n*A*z**2)-sqrt(12)/(sqrt(pi)*v*z**2),
         1/(m*x*m*y/(m*x+m*y))-(1/x+1/y)/m,
         3/(8*n*d**2)*sqrt((v**2*m/3)*(1/x+1/y)/m/(2*pi))-3*v*sqrt(1/x+1/y)/(8*sqrt(6*pi)*n*d**2))
    weights=[1,16,14,22]
    contacts=[]
    for (i,j),D in zip(combinations(range(4),2),[7214,6422,5558,1802,1409,1406]):
        contacts.append((i,j,sqrt(sqrt(1/s.Integer(weights[i])+1/s.Integer(weights[j]))/(R(D,10000)*R('.36')))))
    # Sum the three normal equations incident to each gas, eliminating the total diameter.
    total=sum(z for i,j,z in contacts)/3
    fitted_d=[sum(z for i,j,z in contacts if h in (i,j))-total for h in range(4)]
    test('636 677 678 679 680 699 703','Convert six coefficients to metre-hour units. For each gas sum its three pair diameters and subtract one third of the six-pair sum. Check all four normal-equation residuals.',
         *[rounded(y,z) for y,z in zip(fitted_d,['1.7394','2.2832','2.4607','2.7753'])],
         *[sum((fitted_d[i]+fitted_d[j])/2-z for i,j,z in contacts if h in (i,j)) for h in range(4)])
    test('729 730 732 736 737','Fixed-length isotropic steps contribute l²/3 per coordinate. For diffusion integrate twice by parts with vanishing boundary terms and unit mass. The second derivative of x² is two.',
         v*t/l*l**2/3-l*v*t/3,k*s.diff(x**2,x,2)*1-2*k,s.integrate(2*k,(x,0,t))-2*k*t)
    binary=sqrt(1/x+1/y)/((a+b)/2)**2
    split=(sqrt(2/x)/a**2+sqrt(2/y)/b**2)/2
    test('767 770 772 775 777 778 779 779.2 780 780.2 943',
         'The arithmetic-mean relation is conditional. Equal weights and diameters give equality. With both weights one and diameters one and two the two expressions differ.',
         a**2*sqrt(2/w)/(a*d)**2-sqrt(2/w)/d**2,(binary-split).subs({x:y,a:b}),
         (binary-split).subs({x:1,y:1,a:1,b:2})-sqrt(2)*(R(4,9)-R(5,8)),
         rounded(rho*sqrt(2)/(R('.6')*R('1.739'))**2,'0.000116'))
    N=s.Integer(19)*10**18
    test('56 619 828 829 838 849 851 930 1111 1136 1236',
         'The quoted count gives spacing 37.48 tenth-metres. Its implied hydrogen diameter at path 965 is 3.50. The printed 5.8 implies a volume fraction of 0.001941 at the quoted count.',
         rounded(10**8/N**R(1,3),'37.48'),rounded(10**8/sqrt(sqrt(2)*pi*N*965/10**8),'3.50'),
         rounded(1000*pi*N*(R('5.8')/10**8)**3/6,'1.94'))
    test('809 812 812.2 813 814 815 819 830 830.2 873 873.2 912 912.2 1102 1113',
         'Multiply the hydrogen density by the listed volume parameter. This predicts oxygen diameter 1.03. Invert the path formula independently for the fractions required by the printed oxygen and hydrogen diameters.',
         rounded(10**4*rho*R('2.7'),'2.42'),rounded(6*sqrt(2)*rho*R('2.7')*500,'1.03'),
         rounded(1000*R('7.6')/(6*sqrt(2)*500),'1.79'),rounded(10000*R('5.8')/(6*sqrt(2)*965),'7.08'))
    test('842 899 903 914 917 918.2 919 931','Convert the length scale from metre-hour units with 0.6. Use inverse-square path ratios and recover number density both from a and from the hydrogen row.',
         *[rounded(965*(R('1.739')/R(y))**2,w) for y,w in [('2.283','559.9'),('2.461','481.8'),('2.775','379.0')]],
         sqrt(R(3600,10000))-R('.6'),rounded(R('3.35')/R('.6'),'5.58'),
         rounded(185900/(2*sqrt(6*pi)*R('5.58')**2*100),'6.9'),rounded(10**6/(sqrt(2)*pi*R('5.8')**2*965),'6.93'))
