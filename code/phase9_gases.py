"""Chapter 9: response times, Dalton's gas and pressure models, atomic weights."""
import sympy as s
from phase9_steps import R,rounded


def gases(case,given):
    a,b,c,d,f,g,h,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols('a b c d f g h k l m n p q r t u v w x y z',positive=True)
    case(9,'35 39 41 41.2','Capacity scales as diameter cubed and conductance as diameter squared. The response ratio at short times approaches the ratio of diameters.',
         (d**3/d**2)-d,s.limit((1-s.exp(-t/a))/(1-s.exp(-t/b)),t,0)-b/a,
         R('.65')/R('.35')-R(13,7))
    response=50*(1-s.exp(-t/175))
    case(9,'53 54 57 61 62 63','The initial slope fixes τ=175 seconds. At zero time the reading vanishes. Solving the step response for 2.1 gives 175 ln(500/479) seconds.',
         response.subs(t,0),response.diff(t).subs(t,0)-R(2,7),
         response.subs(t,175*s.log(R(500,479)))-R('2.1'),rounded(175*s.log(R(500,479)),'7.51'))
    case(9,'88 89','A tenth divided over 50 degrees gives 1/500 per degree or 0.36 over 180 degrees at constant slope.',R(1,10)/50-R(1,500),R(180,500)-R('.36'))
    case(9,'109 110 111','Allocating unit volume to N equal cells fixes the cube of the spacing. Use the positive cube root.',n*(n**(-R(1,3)))**3-1)
    pa=p*m/v
    pb=p*n/v
    case(9,'5 122 122.2 123 125 126 127 137 138 142 142.2 143 145 149 807 808 809 810',
         'Conserve the pressure-volume product separately for each gas. At V=m+n the sum recovers P. At m=1, n=4 and P=30 the shares are 6 and 24.',
         pa*v-p*m,pb*v-p*n,pa+pb-p*(m+n)/v,(pa+pb).subs(v,m+n)-p,
         pa.subs({p:30,m:1,v:5})-6,pb.subs({p:30,n:4,v:5})-24)
    given(9,'193 200 201 202','Read the stated vapour pressures as table inputs. The boiling-to-freezing ratio is 150. The two higher readings exceed 15 and 60 by 0.86 and 0.05 respectively.',
          30/R('.200')-150,R('15.86')-15-R('.86'),R('60.05')-60-R('.05'),30/R('.524')-R(7500,131))
    case(9,'212 214 215 217','Offsets −40 and +45 from ether’s 102 °F correspond to 172 and 257 °F on the water scale. The ether minus water differences are +0.02 and −0.07 inches. The equal-offset rule is approximate.',
         62-102+40,147-102-45,212-40-172,212+45-257,R('29.75')-17-R('12.73')-R('.02'),35+R('29.75')-R('64.82')+R('.07'))
    case(9,'167 243 244 245 246 247 248 249 250 252 253 254 263 266 266.2',
         'The initial gas occupies one volume. Equating its products gives V=p/(p−f) for p>f. The three pressure pairs (30,15), (30,25), (60,30) give volumes 2, 6 and 2.',
         s.solve((p-f)*v-p,v)[0]-p/(p-f),p/(p-f)-1-f/(p-f),R(30,15)-2,R(30,5)-6,R(60,30)-2)
    case(9,'274','Convert the three observations with the common multiplier 24/7.',35*R(24,7)-120,rounded(45*R(24,7),'154.29'),rounded(55*R(24,7),'188.57'))
    given(9,'279 281 291','At 39 °F the tabulated value 0.254 exceeds half of 0.507 by 0.0005. At 61 °F the comparison 29.5/54 exceeds 0.542 by about 0.0043.',
          R('.254')-R('.507')/2-R('.0005'),rounded(R('29.5')/54-R('.542'),'0.0043'))
    case(9,'285 286 293 293.2','Use the four tabulated forces at 40, 50, 60 and 72 °F. Subtract the endpoints or divide by the indicated rates.',
         R('.524')-R('.263')-R('.261'),R('.770')-R('.524')-R('.246'),R('.263')/R('.1')-R('2.63'),R('.375')/R('.2')-R('1.875'))
    ratio=R(53,40)**R(1,3)
    def zero(volume):
        return 157/((R(volume)/1000)**R(1,3)-1)-23
    case(9,'300 308 319 320 321 322 325 330 335 336 623 815 816 846 848',
         'The corrected hot volume is 1325. The absolute scales are Z+23 and Z+180. Their ratio gives Z=157/(r−1)−23. Rounding r first gives 1547, while the full cube root gives 1573.4.',
         R(1321+4-1000,1000)-R('.325'),s.solve(z+180-r*(z+23),z)[0]-157/(r-1)+23,
         ratio**3-R(1325,1000),157/R('.1')-23-1547,rounded(zero(1325),'1573.4'),
         rounded(zero(1317),'1610'),rounded(zero(1333),'1538'))
    case(9,'339 350 350.2 351 352 354 360 363 365 366',
         'Divide the force by area L² to obtain pressure. The volume exponents are 3/(q+2) at fixed pressure and 3/q at fixed force, excluding zero divisors. For q=1 these are 1 and 3. At fixed pressure a cubic needs q=−1.',
         k*h*l**(-q)/l**2-k*h/l**(q+2),s.powdenest(((k*h/p)**(1/(q+2)))**(q+2))-k*h/p,
         ((k*h/f)**(1/q))**q-k*h/f,(3/(q+2)).subs(q,1)-1,(3/q).subs(q,1)-3,(3/(q+2)).subs(q,-1)-3)
    case(9,'367 369','For the linear volume law solve the two-temperature equality directly.',
         s.solve(1325*(23+z)-1000*(180+z),z)[0]-R(5981,13),rounded(R(5981,13),'460.08'))
    case(9,'373 381','Use fractional increase 3/8 over 180 Fahrenheit degrees. The 23-degree offset gives 1+23/480.',
         R('37.50')/100-R(3,8),R(3,8)/180-R(1,480),1+R(23,480)-R(503,480))
    count=21*R(12,7)*((1-x)+2*x)
    share=21/(21+count)
    case(9,'392 392.2 395 395.2 395.3 395.4 395.5 398 399 400 401 402 403 822',
         'Weight the two alternatives by 1−x and x. This gives N=36(1+x), so the endpoint shares are 7/19 and 7/31. At x=½ the count is 54.',
         count-36*(1+x),count.subs(x,0)-36,count.subs(x,1)-72,count.subs(x,R(1,2))-54,
         share.subs(x,0)-R(7,19),share.subs(x,1)-R(7,31))
    case(9,'410 412','Use vapour pressure 0.443 for both reference pressures.',rounded(30/R('.443'),'67.72'),rounded(R('29.5')/R('.443'),'66.59'))
    pressures=list(map(R,'23.36 6.18 .44 .02'.split()))
    masses=[a1*R(a2) for a1,a2 in zip(pressures,['.966','1.127','.7','1.5'])]
    case(9,'417','Multiply each pressure by its specific gravity, sum to 29.86862, then normalize. The percentages are 75.55, 23.32, 1.03 and 0.10.',
         sum(pressures)-30,sum(masses)-R('29.86862'),*[rounded(100*part/sum(masses),label)
            for part,label in zip(masses,['75.55','23.32','1.03','0.10'])])
    case(9,'420 428 428.2 747','Divide the two exponential profiles. At the reference height zero the oxygen fraction is 21%. At h=K and unit specific gravity a profile has fallen by a factor e.',
         (21*s.exp(-a*h/k))/(79*s.exp(-b*h/k))-R(21,79)*s.exp(-(a-b)*h/k),
         100*R(21,79)/(1+R(21,79))-21,s.exp(-a*h/k).subs({a:1,h:k})-1/s.E)
    case(9,'437 437.2 438 439 440 441 442 448 450 450.3 450.4 479 827',
         'The reciprocal cubes for n=1 through 5 are 1, 1/8, 1/27, 1/64 and 1/125. The spacing ratio n³/n becomes 9 and 16 at n=3 and 4.',
         *[i**3-den for i,den in enumerate([1,8,27,64,125],1)],n**3/n-n**2,3**2-9,4**2-16)
    fraction=100*21*(y-R(1,27))/(79*(y-R(1,64))+21*(y-R(1,27)))
    case(9,'452 455 455.2 456','Weight each contribution by its starting share. The dissolved percentage is 38.65. At y=1/15 the residual formula gives 13.37. Solving for 17 gives a reciprocal denominator near 9.18.',
         rounded(100*R(21,27)/(R(79,64)+R(21,27)),'38.65'),rounded(fraction.subs(y,R(1,15)),'13.37'),
         rounded(1/s.solve(fraction-17,y)[0],'9.18'))
    case(9,'476 477 490','Subtract the remaining volume and normalize per 100 volumes of water. The change per ten degrees is the fractional fall divided by the number of ten-degree intervals.',
         100*(v-u)/w-100*v/w+100*u/w,(a-b)/a*10/(d-c)-(1-b/a)/((d-c)/10))
    case(9,'496 499 500 501 502 503 504 829 830','Compare each reported q_H with 100/n³. For n=3 the deviations are +35.0, −0.1 and −62.2 percent. For n=4 they are −2.1, +3.0 and +28.6 percent.',
         *[rounded(R(value)*i**3-100,printed) for i,value,printed in [(3,'5','35.0'),(3,'3.7','-0.1'),(3,'1.40','-62.2'),
            (4,'1.53','-2.1'),(4,'1.61','3.0'),(4,'2.01','28.6')]])
    case(9,'510 517 517.2 551 551.3 555 574 575','The compound residual subtracts the reported total. Positive counts add their half-unit uncertainties, including the total’s own uncertainty. Nitrous gas gives 0.4 against a bound of 0.15. Hydrogen sets the scale.',
         R('4.2')+R('5.5')-R('9.3')-R('.4'),3*R('.05')-R('.15'),
         (a*(p+x)+b*(q+y)-(c-z))-(a*p+b*q-c)-(a*x+b*y+z),100*a*p/(a*p+b*q)+100*b*q/(a*p+b*q)-100)
    case(9,'567 608','Take opposite half-unit endpoints for the smallest and largest oxygen ratios.',7/R('5.5')-R(14,11),
         rounded(R('6.5')/R('5.55'),'1.171'),rounded(R('7.5')/R('5.45'),'1.376'))
    case(9,'576 577 578 583 583.3 602 602.3 602.4','At azote 5 and oxygen 6.5 the two atom counts give 16.5 and 18. The compound sum 16+19 gives 35.',
         2*5+R('6.5')-R('16.5'),5+2*R('6.5')-18,16+19-35)
