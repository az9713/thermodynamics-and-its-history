"""Chapter 21: two density scales, historical formula counts and heat capacity."""
from math import gcd
import sympy as s
from phase9_steps import R,rounded


def weights(case,given):
    a,b,c,d,h,k,m,n,p,q,r,t,w=s.symbols('a b c d h k m n p q r t w',positive=True)
    case(21,'17 19 19.2 62 187 440 527','On a hydrogen molecular standard of 2, relative density is m/2. Air has density 14.438 on that scale, so multiply air-relative density by 28.876.',
         s.solve(m/2-d,m)[0]-2*d,2*R('14.438')-R('28.876'))
    case(21,'30','A millionth of a milligram is one billionth of a gram.',R(1,10**6)*R(1,1000)-R(1,10**9))
    case(21,'38 39 40 40.2 42 43 44 45 67 111 188',
         'Mass fractions sum to one, so the contributions sum to m. With mass 18 and contributions 16 and 2, the two fractions are 8/9 and 1/9. Scaling both sides by h/2 preserves equality.',
         w*m+(1-w)*m-m,R(16,18)-R(8,9),R(2,18)-R(1,9),(h/2)*(m*w)-w*(h*m/2))
    case(21,'76 83 88 92 93 95 97 97.2 98 102 125 140 487 499',
         'Clear the common denominator D. A common integer divisor d gives the measure d/D. Bézout coefficients express d as a sum of the integer numerators. Dividing by D gives g, and substituting xᵢ=mᵢh gives g=Mh. The seven carbon amounts have greatest common measure 12.',
         (a*p+b*q)/d-a*(p/d)-b*(q/d),a*(p*h)+b*(q*h)-(a*p+b*q)*h,s.solve(m*h-w,h)[0]-w/m,
         gcd(12,12,12,12,24,36,48)-12,12*n/m-n*(12/m))
    case(21,'119 128 130 132 132.2 134 158 159 160 161 558',
         'On the 12 scale, division of 12, 12, 12, 12, 24, 36 and 48 gives 1, 1, 1, 1, 2, 3 and 4. For two elements in two compounds, the ratio of ratios cancels both atomic weights. This is conditional on integral counts.',
         *[x-12*y for x,y in zip([12,12,12,12,24,36,48],[1,1,1,1,2,3,4])],
         ((n*a)/(m*b))/((p*a)/(q*b))-n*q/(m*p))
    case(21,'147 531 532','Subtract one or two halogen masses from each molecular mass. On the quoted scale all six remainders are 200, giving a ratio of one.',
         *[R(weight)-R(halogen)*count-200 for weight,halogen,count in
           [('235.5','35.5',1),('280','80',1),('327','127',1),('271','35.5',2),('360','80',2),('454','127',2)]])
    given(21,'190 190.2 190.3 190.4 190.5 190.6 190.7 190.8 190.9 195 196',
          'The replacement counts are historical premises. One chlorine per metal gives one equivalent and two give two. With ZnO and ZnCl², both substitutions displace two H. With Zn²O the count per zinc would fall to one.',
          (R('235.5')-200)/R('35.5')-1,(271-200)/R('35.5')-2,2*1-2,R(2,2)-1)
    case(21,'201 202 202.2 218 225 225.2 227 251 257 261 273 276.2 277 278 336 452',
         'The product pc is the heat per molecular amount. Under the equal atomic heat assumption the total is (nₓ+nᵧ)Q. Divide by the count, two for XY and three for XY₂. Scaling both p and n by k leaves pc/n unchanged. The algebra does not establish equal heats experimentally.',
         (m*q+n*q)/(m+n)-q,(k*p)*c/(k*n)-p*c/n,1+1-2,1+2-3)
    gas=R('8.314462618')
    case(21,'283 284 535','Using the specified gas constant and 4.184 joules per calorie, the three-degree factor gives 24.9434 J/(mol K) and 5.9616 cal/(mol K).',
         rounded(3*gas,'24.9434'),rounded(3*gas/R('4.184'),'5.9616'))
    case(21,'286 289 290 291 292 299 506','Multiplying c=A p⁻ᵃ by p changes the exponent to 1−a. At a=1 the product is constant. At a=0 it grows by a factor of seven across the stated mass range.',
         p*c*p**(-a)-c*p**(1-a),R(1400,200)-7,(p*c*p**(-a)).subs(a,1)-c,(p*c*p**(-a)).subs(a,0)-p*c)
    first=list(map(R,'156.97 161.19 154.80 156.83 163.42'.split()))
    second=list(map(R,'116.44 118.70 114.72 118.54 115.35 117.68 115.21 119.59'.split()))
    assert all(38<=x/4<=42 and x/3>42 for x in first)
    assert all(38<=x/3<=42 for x in second)
    case(21,'310 311 312 313 314 315 316 317',
         'Divide the thirteen printed products by the proposed counts. Four atoms place all five in series A inside [38,42], whereas three place all five above 42. Three atoms place all eight in series B inside the band.',
         rounded(min(first)/3,'51.60'),rounded(max(first)/3,'54.47'),rounded(min(first)/4,'38.70'),rounded(max(first)/4,'40.86'),
         rounded(min(second)/3,'38.24'),rounded(max(second)/3,'39.86'),rounded(first[0]/40,'3.92'),rounded(first[4]/40,'4.09'))
    case(21,'325 326 327 328 330 331 332','Convert from oxygen 100 to oxygen 16, then divide the first weight by two. The weights 74.6 and 74.5 differ by about 0.13 percent. The per-atom heats round to 6.448 and 6.442.',
         R('932.5')*R('.16')/2-R('74.6'),rounded(10/R('74.5'),'0.13'),
         rounded(first[1]*R('.16')/4,'6.448'),rounded(R('74.5')*R('.17295')/2,'6.442'))
    case(21,'342 342.2 342.3 342.4 343 343.2 344 345','With monovalent H and Cl, divalent O and S and trivalent N, sum the attached units for CH₄, CCl₄, CH₃Cl, CHCl₃, COCl₂, CO₂, CS₂ and CNH. Each gives four.',
         *[total-4 for total in [4*1,4*1,3+1,1+3,2+2*1,2*2,2*2,3+1]])
    case(21,'353.2 362 364 393 398 409 411 418 541',
         'A tree starts with one vertex and gains one edge per additional vertex. Each link absorbs two units. For valence four this leaves 2n+2, hence 12 at n=5. The alternative valence one gives zero at n=2.',
         4*n-2*(n-1)-(2*n+2),n*(4-2)+2-(2*n+2),n-2*(n-1)-(2-n),2*5+2-12,2-2)
    case(21,'373 373.2 374 376 383 384 385 386 388 389 391 392 406 547 548 551 552',
         'Each added or removed M₂ changes the count by two. At (n,m)=(3,1) the counts are 10 and 14. At (k,k−1) the first is 2k+2. At (0,k) the second is 2k.',
         4*3-2-10,4*3+2-14,4*k-2*(k-1)-(2*k+2),4*0+2*k-2*k,
         *[v for i,low,high in [(2,4,6),(3,6,8),(4,8,10)] for v in (2*i-low,2*i+2-high)])
    case(21,'544','A labelled tree on seven vertices has a Prüfer sequence of length five over seven labels, giving 16,807 possibilities.',
         7**(7-2)-16807)
