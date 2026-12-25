"""Chapter 32. Reconstruct gas comparisons from weighing, separation and sound data."""
import sympy as s
from phase9_steps import R, rounded


def argon(case,given,discrepancy):
    def test(keys,note,*args):
        case(32,keys,note,*args)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    test('51 53 54 58 59 60 60.2 60.3 61',
         'Subtract the dummy balance in each state. A smaller empty globe displaces less air, so add ρ′ΔV. Common tare cancels in a second difference.',
         s.solve((g+m-a*v+x)-(d+c-a*v)-((g-b*(v-h)+y)-(d+c-b*v)),m)[0]-(y-x+b*h),
         s.diff(a*v,a)-v,rounded(R('.437')*R('.00122'),'0.000533'),
         (y-x+a*h)-(q-p+b*h)-(y-x-q+p+(a-b)*h))
    scale=760/R('762.511')*R('1.002700')*R('980.939')/R('981.193')
    test('63 63.2 64 68 68.2 117','Divide water mass by density. At 51°47′ the gravity expression gives 981.193. Combine pressure, thermal and gravity ratios before multiplying mass per volume.',
         rounded(R('1836.30')/R('.99988'),'1836.52'),rounded(R('1836.30')/R('.99988'),'1836.5'),
         rounded(R('980.6056')-R('2.5028')*s.cos(s.pi*R(3107,5400)),'981.193'),rounded(scale,'0.99914'))
    mix=(1-a)*x+a*y
    am=R(2,3)/(R(2,3)+R(79,21))
    test('73 75 76 79 81 83 87 88 89 92 94 95 98 102 103 105 106',
         'Subtract the pure weight from the two-component mean and solve for the replacing fraction. The ammonia fraction is 14/93. Residual oxygen per original oxygen is 79y/[21(1−y)].',
         am-R(14,93),rounded(1/am,'6.6'),rounded(R('.1')/am,'0.66'),(x-mix)/x-a*(x-y)/x,mix.subs(a,1)-y,
         s.solve(mix-w,a)[0]-(w/x-1)/(y/x-1),rounded(R('.1')/R('.1382'),'0.72'),
         rounded(R('.001')/(1-R('.0716')),'0.0011'),rounded(R('2.62760')*R('1.005')/R('2.31082')-1,'0.1428'),
         rounded(R('.1428')/R('.005'),'28.6'),rounded(R(21,79)*R('27.6'),'7.3'),rounded(R(21,79)*29,'7.7'))
    test('112 113 115 126 128 996','Two Faradays yield one mole of hydrogen. A split fraction ξ produces 1+ξ times as many particles at fixed mass. Calibrate the corrected globe weight against 2.3108 g.',
         R(22414,2*96485)*2*96485-22414,(x-mix)/x-a*(1-y/x),
         (m/(n*(1+x)))/(m/n)-1/(1+x),rounded(R('2.3102')/R('2.2990')-1,'0.00487'),
         (R('2.3102')+R('.0006'))*R('1.2572')/R('2.3108')-R('1.2572'))
    test('135 147 150 152 153 156 166','Subtract the means to cancel additive bias. Independent variances add for the difference. Centering removes n times the squared mean, costing one degree of freedom. Only one label ordering out of the binomial count separates the two groups in the specified direction.',
         (1+k)*(x+e)+b-((1+k)*(y+f)+b)-(1+k)*(x-y+e-f),
         m*(a/m)**2+n*(-b/n)**2-a**2/m-b**2/n,q-2*e*(n*e)+n*e**2-(q-n*e**2),
         (n*x-n*x/n)/(n-1)-x,s.combsimp(s.factorial(m)*s.factorial(n)/s.factorial(m+n)-1/s.binomial(m+n,m)))
    delta=R('.00487')
    D=R('19.9')/R('14.003')
    test('170 175 186 188 189 193 195 199 200 224 225 228 229 230 237 238 239 239.2 273 274 275 312 313 327 328 329 330 973 975 1001',
         'At common p,V,T the particle number is fixed. Dividing the excess weight by the nitrogen weight gives a(D−1). Solve for either unknown. The means give 0.00487168 and the inferred argon share is 1.16 percent.',
         s.solve(p*v-n*r*t,n)[0]-p*v/(r*t),mix.subs(y,d*x)/x-1-a*(d-1),s.solve(a*(d-1)-e,a)[0]-e/(d-1),
         rounded(R('2.3102')/R('2.2990')-1,'0.00487'),rounded(delta,'0.0049'),
         rounded(100*R('.0049')/(2-1),'0.49'),rounded(100*delta/(R(16,14)-1),'3.4'),
         rounded(1+150*delta,'1.73'),rounded(1+120*delta,'1.58'),rounded(D,'1.421'),
         rounded(delta/(D-1),'0.01156'),rounded(delta/(D-1)*100,'1.16'))
    test('202 204 212 216 220 221 292 297 298 304 309 314',
         'Invert the weighted mean. The excess density varies inversely with share. A tenfold volume change producing tenfold residue forces zero intercept. Use the unrounded 65/(0.79×7925) for the globe result.',
         s.solve(mix-w,y)[0]-x-(w-x)/a,a*s.diff((w-x)/a,a)/((w-x)/a)+1,s.solve(b+5*k-(b+50*k)/10,b,check=False)[0],
         rounded(R('19.075')/R('14.003'),'1.362'),rounded((R('19.086')-R('.154')*R('14.014'))/R('.846'),'20.009'),
         rounded(R('2.299')+R('.0112')*R('.79')*7925/65,'3.378'),rounded(R('14.003')*(1+delta/R('.00986')),'20.9'))
    exponent=s.sqrt(R('28.01')/R('39.9'))-1
    odds=a/(1-a)*(1-e)**(1/r-1)
    test('247 247.2 253.2 254 256 256.2 262 263 266 267 268 268.2 269 270 271',
         'Divide the fractional escape rates to eliminate the shared factor. Integrate with retained fraction f. Differentiate q/(1+q) at zero loss. The mass shift vanishes for absent impurity or equal weights.',
         (-k*y/n/s.sqrt(v)/y)/(-k*x/n/s.sqrt(u)/x)-s.sqrt(u/v),
         rounded(1/(exponent+1),'1.194'),s.diff(odds/(1+odds),e).subs(e,0)-a*(1-a)*(1-1/r),
         mix-mix.subs(a,b)-(a-b)*(y-x),mix.subs(y,x)-x,odds.subs(a,0))
    for keys,excess,ratio,rem in [('1005 1006 1007 1008 1009 1010','.0026','1.236','0.27'),('1011 1012','.0035','1.318','0.18')]:
        initial=R('.01156')
        final=initial+R(excess)/(R('2.299')*R('.4211'))
        growth=final/(1-final)*(1-initial)/initial
        test(keys,'Keep all digits in the new share before forming the odds ratio. The remaining fraction follows by raising the ratio to the reciprocal of the escape exponent.',
             rounded(growth,ratio),rounded(growth**(1/exponent),rem),rounded(exponent,'-0.162'),
             *([rounded(final-initial,'0.0027'),rounded(final,'0.0142'),rounded(-R('.212')/R('.162'),'-1.31')] if rem=='0.27' else []))
    test('319 320 321 322 324 324.2 324.3 324.4 517 519 519.2 519.3 521 522 537',
         'Holding particle count fixed gives density proportional to p/T. Refer to 760 mm and 273 K, then oxygen. For the mixture divide the globe excess by 0.1845.',
         (m/(n*r*t/p))*760/p*t/273-m/(n*r*273/760),
         rounded(R('1.42961'),'1.4296'),rounded(R('2.627')+R('.10450')/R('.1845'),'3.193'),
         rounded(16*(1+R('.10450')/R('.1845')/R('2.627')),'19.45'),
         rounded(16*R('.0652')/R('.162843')*760/R('757.6')*R('294.1')/273/R('1.4296'),'4.84'))
    wave=g*(x/y)**2*a/b*t/u
    test('339 339.2 341 343 347 387 534 534.2 534.3 534.4 534.5 535 536',
         'At equal frequency squared length scales with γT/d. Logarithmic sensitivities to the reference γ, two lengths, densities and temperatures are 1, 2, −2, 1, −1, 1, −1.',
         wave*u/a/(g*t/b)-(x/y)**2,*[wave.diff(k)*k/wave-v for k,v in zip([g,x,y,a,b,t,u],[1,2,-2,1,-1,1,-1])],
         rounded(R('1.408')*R(1808,1960)**2*R('19.86')/R('14.476'),'1.644'),
         rounded(R('1.408')*R(6933,3445)**2*R('4.84')/R('14.479')*288/R('286.6'),'1.916'))
    def relvar(data):
        return (11*sum(k*k for k in data)/s.Integer(sum(data))**2-1)/10
    test('389 389.2','Recompute both variances from eleven half wavelengths in hundredths of a millimetre. Add the independent relative mean variances and multiply the square root by twice γ.',
         rounded(2*R('1.659')*s.sqrt(relvar([3467,3406,3427,3439,3400,3400,3413,3420,3420,3433,3433])+
                                    relvar([3150,3150,3166,3155,3183,3177,3181,3183,3183,3150,3166])),'0.007'))
    test('398 1033','Dissociating a fraction x raises the particle count to n(1+x). At 12.61° the tabulated p and v give 2.66643, confirming the note about the historical 2.6728.',
         (n*(1-x)+2*n*x)/n-1-x,rounded(R('761.3')*R('1.00034')/R('285.61'),'2.666'))
    heat=R(3,2)+x
    gamma=1+1/heat
    test('3 359 366 367 371 372 373 373.3 374 377 443 466 467 484 539 539.2 544 546 552 553 554 1013 1014 1016 1021 1023 1025 1026 1032',
         'Each independent quadratic term contributes R/2. Weight heat capacities before using Cₚ−Cᵥ=R. Translation accounts for 3(γ−1)/2, equal to one at γ=5/3. The bent mixture gives γ=1.342.',
         1+r/(f*r/2)-(1+2/f),*[1+R(2,h)-g for h,g in [(3,R(5,3)),(5,R(7,5)),(6,R(4,3))]],
         (1-x)*R(3,2)+x*R(5,2)-heat,1/(gamma-1)-heat,R(3,2)*(R(5,3)-1)-1,
         (5-3*gamma)/(2*gamma-2)-x,(1-a)*b+a*c-R(3,2)-((1-a)*(b-R(3,2))+a*(c-R(3,2))),
         rounded(R('.157')*R('2.5')+R('.843')*3,'2.92'),rounded(1+1/R('2.9215'),'1.342'))
    test('31 418 420 423 423.2 428 429 430 430.2 433 438 441 444 445 446 450 451 452 455 468 469 471 472 487 488 558 559 775 868 922 929 1034',
         'At equal particle count divide mass densities to remove N/V. On the oxygen scale molecular mass is 2d. A fraction x of pairs gives 1+x atoms per molecule. Apply to d=19.9, nitrogen trimers and the hydrogen conversion.',
         (n*m/v)/(n*w/v)-m/w,32*m/w-2*(16*m/w),s.solve((1-x)*a+x*2*a-2*d,a)[0]-2*d/(1+x),
         2*R('19.900')-R('39.8'),s.solve((1-x)*37+82*x-40,x)[0]-R(3,45),
         rounded(gamma.subs(x,R('39.8')/R('39.1')-1),'1.659'),rounded(R('39.8')/38-1,'0.0474'),
         rounded(gamma.subs(x,R('39.8')/38-1),'1.646'),3*14-42,42-2*21,rounded(R('19.940')/R('1.008'),'19.8'))
    test('541 541.2 541.3 541.4 541.5 541.6 543 547 547.3 547.5 548 548.2 548.3 548.4 548.5 556 557',
         'The historical mass estimate gives 20 by either route. Solve each linear density mixture separately. Inverting γ gives the illustrative upper bound of 0.03453 for rotating pairs.',
         4+16-20,40-20-20,20-2*10,rounded(R(251,2082),'0.121'),rounded(gamma.subs(x,R('.121')),'1.617'),
         rounded(R(533,10),'53.3'),rounded(R(533,9),'59.2'),rounded(1/(R(2,3)-R('.015'))-R(3,2),'0.035'))
    discrepancy(32,'542.1',R('1.408')*R(3000,3433)**2*R('22.47')/R('14.479'),'1.666','Use the quoted 34.33 mm for air and 30 mm for the sample at equal temperatures.')
    B=(1+k/2)/(1+k)
    test('561 564 580 580.2 582 588 596.2 596.3 598 600','Subtract the two volume balances to cancel V₃. A constant pv gives B=1. The linearized inversion gives −0.00654, the exact fraction gives −0.00650.',
         p*(v+x+y)-b*q*(v/2+x+z)-(p*(x+w)-b*q*(x+t))-(p*(v+y-w)-b*q*(v/2+z-t)),
         B.subs(k,0)-1,B.diff(k).subs(k,0)+R(1,2),s.solve(B-b,k)[0]-2*(1-b)/(2*b-1),
         2*(1-R('1.00327'))+R('.00654'),rounded(-R('.00654')/R('1.00654'),'-0.00650'))
    pressure=r*t/v*(1+b/v+c/v**2)
    test('607 615 617 620 622 623 631 657 661 662 663',
         'Substitute Vₘ=M/ρ in the virial series. At zero density the mass limit is M. The derivative of the compressibility factor with respect to pressure tends to B₂/RT. Divide corrected masses at common pressure.',
         pressure.subs(v,m/d)-d*r*t/m*(1+b*d/m+c*d**2/m**2),
         s.limit(d*r*t/pressure.subs(v,m/d),d,0)-m,
         s.limit(s.diff(pressure*v/(r*t),v)/pressure.diff(v),v,s.oo)-b/(r*t),
         (x*r*t/p*(1+a*p))/(y*r*t/p*(1+b*p))-x/y*(1+a*p)/(1+b*p),
         rounded(R('28.005')*(1-R('.00056'))/(1-R('.00094')),'28.016'))
    factor=lambda t:R(9,128)/t*(1-6/t**2)
    given(32,'638 642 644 645','Taking the stated reduced-temperature law as input, cancel 9/128. Substitution of the two temperatures gives 1.23928, explaining the difference from 1.236.',
          factor(x)/factor(y)-(1/x-6/x**3)/(1/y-6/y**3),rounded(factor(R(273,155))/factor(R('284.2')/155),'1.23928'))
    test('673 679','The pressure displacement is a fraction Δp/760 of 27,000 ng. The first signed mass correction gives 739 ng. Convert ng per cubic millimetre to g per litre, then refer to oxygen.',
         721+31-29+24-8-739,rounded(R(32*739,1000)/R('.0728')/R('1.429'),'227'))
