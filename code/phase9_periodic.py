"""Independent reconstruction of Chapter 25 from tables and mass balances."""
from datetime import date, timedelta
from itertools import combinations
from pathlib import Path
import sympy as s
from phase9_steps import R, rounded


def scores():
    text=(Path(__file__).resolve().parents[1]/'ch25/ep252.md').read_text()
    def table(header):
        for row in text.split(header,1)[1].split('\n\n',1)[0].splitlines()[2:]:
            yield [item.strip() for item in row.split('|')[1:-1]]
    places={name:int(index) for col in [1,5] for row in table(f'| Row | Col. {col} |')
            for cell in row[1:] for names,index in [cell.rsplit(' ',1)] for name in names.split(' & ')}
    older=dict(places,Zn=25,Y=24)
    wide=[row[1].split() for row in table('| Comparison set |')]
    meyer=[line.split() for line in ['C Si Sn Pb','N P As Sb Bi','O S Se Te','F Cl Br I',
                                      'Li Na K Rb Cs Tl','G Mg Ca Sr Ba']]
    sure=[set(line)-{'G','Tl'} for line in meyer]
    def hits(groups,numbers):
        pairs={tuple(sorted((a,b))) for group in groups
               for a,b in combinations({numbers[name] for name in group},2)}
        return sum(a%7==b%7 for a,b in pairs)
    return hits(meyer,older),hits(sure,places),hits(wide,places)


def periodic(case,given,discrepancy):
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    def check(keys,reason,*args):
        case(25,keys,reason,*args)
    check('6 210 214 215 216 217 275 601','One atom represents z equivalents. With 100 parts to eight of oxygen, the one- and two-equivalent weights are 100 and 200.',
          (z*e)/z-e,8*R(100,8)-100,2*100-200)
    given(25,'24 25 26','Use the quoted weights and specific heats as inputs. The constant product is 6.4998, giving 44.25 for the second metal.',
          207*R('.0314')-R('6.4998'),rounded(207*R('.0314')/R('.1469'),'44.25'))
    angle=2*s.pi*x/16
    check('41 41.2 41.3 47 53 62 70 80 82 89 90 91','A full turn advances by 16 and rises by h. Unrolling gives width 2πr, equal to h at unit slope. Factoring π/8 leaves the same minimizing integer. Equate the two rises after shifting by 16j.',
          angle.subs(x,x+16*n)-angle-2*s.pi*n,(h*x/16).subs(x,x+16)-h*x/16-h,
          (angle.subs(x,y)-angle-2*s.pi*n)-s.pi*(y-x-16*n)/8,
          ((2*s.pi*r)/16)/(r*angle.diff(x))-1, k*(x-16*j)-x-((k-1)*x-16*j*k),
          (-15-1)%16,(17-1)%16)
    check('108 109 110 111 112 113 114 115 875 878 882 887','Divide vertical separation by unwrapped horizontal separation. At k=16j the line is vertical. For 128−32 the signed divisors of six give eight slopes, including one.',
          *[rise-slope*(rise-16*turns) for rise,turns,slope in [(15,1,-15),(17,1,17),(24,2,-3),(24,1,3)]],
          128-32-16*6,len([b for b in range(-6,7) if b and 6%b==0])-8,96-16*6*1)
    check('122 123 125 128 130','Count distinct residues on a circle, then complement the probability of q independent misses. Three choices at distance one give 0.46.',
          *[len({j%16 for j in range(-i,i+1)})-min(16,2*i+1) for i in range(9)],
          rounded(1-R(13,16)**3,'0.46'))
    check('144 144.2 144.3 144.4 145 146','Number the seven places per column consecutively. Subtraction cancels i and leaves seven plus the change of displacement. Eight columns give seven intervals.',
          7*j+i+y-(7*(j-1)+i+x)-7-y+x,8-1-7)
    old,sure,wide=scores()
    check('164 168.3 173 176 183 195','Each first place admits seven of the remaining 55. Sum indicators for the expectation. Counting distinct pairs of places by residue gives 39 for Meyer in 1865, 35 without doubtful labels in 1866 and 58 for the wide list.',
          7*s.binomial(8,2)*n/s.binomial(56,2)-7*n/55,old-39,sure-35,wide-58)
    check('200 206 206.2 207.4','An insertion adds one only when the right endpoint alone moves. The halogen intervals telescope. The two distances from 73.05 are each 44.55.',
          *[int(b>=r)-int(a>=r)-int(a<r<=b) for a,b in combinations(range(1,57),2) for r in (a,a+1,b,b+1)],
          127-80-47,80-R('35.5')-R('44.5'),R('28.5')+R('44.55')-R('73.05'),R('117.6')-R('44.55')-R('73.05'))
    check('225 226 230 236 237','The eight-place match compares 2–9 with 9–16. Global period seven would also equate 16 and 23, contradicted by K and Fe on different lines.',
          len(range(2,10))-8,9+7-16,23-16-7,int(14==5))
    check('240 241 242 245 245.2 251 256 256.3 256.5 256.7 256.9 256.11 256.13',
          'The proposed interval 122 to 127 excludes 128. Subtract the listed weights in the indicated order for the seven inversions.',
          *[R(a)-b-R(c) for a,b,c in [(128,127,1),('197.4',197,'.4'),(198,197,1),(199,197,2),(200,197,3),(210,204,6),(210,207,3)]],127-122-5)
    dates=[date(1869,m,d)+timedelta(days=12) for m,d in [(2,17),(3,6),(4,5)]]
    check('246 246.2 246.3','The Julian leap days in 1700 and 1800 add two to the original ten-day difference. Gregorian weekdays are Monday, Thursday and Saturday.',
          *[int((dt.month,dt.day,dt.weekday())!=target) for dt,target in zip(dates,[(3,1,0),(3,18,3),(4,17,5)])])
    check('264 267 270.2 278 279 297 307 308 309','Normalize mass and density separately. At fixed weight, increasing density decreases volume. Evaluate zE/d for the three proposed weights of indium.',
          (m/r)/(h/w)-(m/h)/(r/w),a/(d+e)-a/d+a*e/(d*(d+e)),
          *[rounded(i*R('37.8')/R('7.42'),v) for i,v in enumerate(['5.09','10.19','15.28'],1)])
    check('300 319 327 327.2 335 336 337 338 339 340 341 342 343 345 351 354 354.2 354.3 354.4 354.5 354.6 358 360',
          'With oxygen of weight 16 and valence two, mz=2n. Multiples of 38 run from 38 to 266. The uranium alternatives all give 7.5 parts per oxygen mass. Divide 88 and 178 by three for the implied equivalents.',
          s.solve(m*z-2*n,z)[0]-2*n/m,*[38*j-v for j,v in enumerate([38,76,114,152,190,228,266],1)],
          3*46-138,R(120,16)-R('7.5'),R(360,48)-R('7.5'),R(240,32)-R('7.5'),rounded(R(88,3),'29.3'),rounded(R(178,3),'59.3'))
    check('366 372 373 385 394 403 404 406 407 408 412 708','Average the two centered second differences with factor ¼. Read the historical proportion as equal differences. Substituting Al, Zn and Mg gives 68.3. Solve the coupled means simultaneously.',
          (x+y+a+b)/4-r-((x-2*r+y)+(a-2*r+b))/4,(x+y)/2-r-(x-2*r+y)/2,
          s.solve(x-y-(r-a),r)[0]-a-x+y,R('27.3')+65-24-R('68.3'),
          *(s.Matrix([[2,-1],[-1,2]]).inv()*s.Matrix([65,75])-s.Matrix([205,215])/3))
    check('430 436 440 440.2 440.3 448 455 456 456.2 456.3',
          'Partition the total into solution and precipitate. Divide mass by the reference water mass. A void fraction φ leaves volume (1−φ)V. The signed error uses predicted density as denominator.',
          s.solve(x+y-t,y)[0]-t+x,(m/v)/w-m/(v*w),s.solve(m-d*v*w,v)[0]*w-m/d,
          p*(1+(f-p)/p)-f,((1-f)*v*r)/v-(1-f)*r,s.solve(m-(1-f)*v*r,f)[0]-1+m/v/r)
    def stats(values):
        samples=list(map(R,values.split()))
        size=len(samples)
        # Pairwise distances avoid cancellation and estimating the mean twice.
        variance=sum((a-b)**2 for a,b in combinations(samples,2))/(size*(size-1))
        return sum(samples)/size,s.sqrt(variance),s.sqrt(variance/size)
    dmean,ds,de=stats('5.90 5.97')
    tmean,ts,te=stats('30.14 30.16 30.14 30.15 30.16 30.16')
    check('469.2 473 475 476 478 479','Expanding around μ cancels the centered linear term. Independently sum squared pair differences and divide by n(n−1) for sample variance. Divide by n again for variance of the independent mean.',
          (q-2*x*n*y+n*x**2)-n*(y-x)**2-(q-n*y**2),
          rounded(ds,'0.049'),rounded(de,'0.035'),rounded(ts,'0.010'),rounded(te,'0.004'))
    alum=R('3.1044')
    ox=R('0.5885')
    check('489 492 494 496','Solve the alum and oxide mass balances separately. The first result is 70.03275 to five places, explaining the printed truncation. The historical mean uses 70.032.',
          rounded(s.solve(ox*(2*a+852)-alum*(2*a+48),a)[0],'70.03275'),
          s.solve(m*(2*a+48)-2*a*w,a)[0]-24*m/(w-m),(R('70.032')+R('69.698'))/2-R('69.865'))
    oxide=u*(a*x+16*b)
    salt=u*(a*x+b*(32+4*16))
    Q=80*oxide/(salt-oxide)
    check('509 510 515 515.2 515.3 522 523 523.2 523.3 525 528 534 534.2 542 578 583 583.2 583.3 593',
          'Replacing each oxide oxygen by sulfate adds 80. Cancel the amount u and solve for atomic weight and equivalent. Changing valence at fixed equivalent rescales formula mass by 3/2.',
          8/(48/(2*x))-x/3,salt-oxide-80*u*b,Q-(a*x+16*b)/b,s.solve(Q-q,x)[0]-b/a*(q-16),
          8*a*x/(16*b)-(Q-16)/2,2*45+48-138,2*45+3*96-378,2*3*e+48-R(3,2)*(4*e+32))
    nilson=80*R(3298,5791-3298)
    first=80*R(5293,14510-5293)
    second=80*R(4479,12255-4479)
    check('556 561 566 568 568.2 571 574 574.2 588 603 606',
          'Use the ratio of oxide mass to mass gain before rounding. Nilson gives 105.83 or 106 to units. Cleve gives 44.912 and 45.120 after conversion by 3(Q−16)/2.',
          rounded(nilson-16,'89.83'),rounded(nilson,'106'),rounded(first,'45.94'),
          rounded((first-16)*R(3,2),'44.912'),rounded((second-16)*R(3,2),'45.120'),
          rounded((first-16)/2,'15'),3*15-45)
    share=s.solve(f/R('45.94')+(1-f)/132-1/R('105.83'),f)[0]
    check('596.2 596.3 597 598 608 608.3 608.4 608.6','Add mass gains per unit oxide and solve for the scandia fraction. For prediction errors divide by the predicted value.',
          rounded(share,'0.1320'),rounded(R(100,44),'2.3'),R('3.8')-R('3.5')-R('.3'),rounded(30/R('3.5'),'8.6'))
    given(25,'615 615.2 616','The oxide heat capacity 0.2471 is measured. If g is its mass fraction and h the remaining impurity contribution, isolate the metal term in the heat sum.',
          s.solve(c-w*x-g*R('.2471')-h,x)[0]-(c-g*R('.2471')-h)/w)
    mean,sd,se=stats('2.853 2.926 2.753 2.793')
    air=R('28.87')
    check('620 620.2 628 629 637 638 640 641','Divide by air mass at equal volume. Scale the four hot runs and their standard error by 28.87. At 520° use the reported D, giving Mw=13.71. A positive integral atom count bounds A by Mw.',
          rounded(R('1.2932'),'1.293'),(m/v)/r-m/(v*r),rounded(air*mean,'81.7'),rounded(air*se,'1.1'),
          rounded(air*R('4.174')*R('0.11375'),'13.71'),s.solve((1+k)*a-m*w,a)[0]-m*w/(1+k),
          m*w-m*w/(1+k)-k*m*w/(1+k))
    check('649.3 655 660 664 667','One silver ion per chloride or thiocyanate leaves c times the volume difference. Divide the remaining metal mass by the chloride equivalents and replace chlorine fraction by P/100.',
          rounded((R('72.32')+R('31.92'))/R('4.703'),'22.16'),s.solve(c*x-n-c*y,n)[0]-c*(x-y),
          4*R('35.37')*(m-m*p/100)/(m*p/100)-R('141.48')*(100/p-1))
    check('679 686 689 694 695 696 697 698 699 700','Add one chlorine mass per equivalent. Four equivalents give 72.32 and the same molecular mass as two atoms of 36.16 in Ge₂Cl₄. Multiply each measured specific heat separately.',
          R('18.08')+R('35.37')-R('53.45'),rounded(4*R('53.45')/R('28.9'),'7.40'),
          4*R('18.08')-2*R('36.16'),*[rounded(R('72.32')*R(k,10000),v) for k,v in
          [(737,'5.33'),(772,'5.58'),(768,'5.55'),(757,'5.47')]])
    discrepancy(25,'924.1',s.Integer(2*7+3*39),'133','The historical sum for cesium falls short by two as the note explains.')
