"""Cavendish's densities, double weighings and volume readings in Chapter 5."""
from datetime import date
import sympy as s
from phase9_steps import R,rounded


def fixed_air(case,given):
    def test(keys,note,*checks):
        case(5,keys,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    test('3 4 5 18 19 366 375 376 377 386 388 389 390 390.2 391 391.2 614 999 1000',
         'Subtract sealed weights to isolate the external change u. The internal contribution a is the remaining metal gain. The two pure hypotheses set a or u to zero. In a closed system the total change is zero.',
         s.solve(m-(y-x)-a,a)[0]-m+y-x,(u+a).subs(a,0)-u,(u+a).subs(u,0)-a,a+(-a))
    density=v/(v/d-b)
    test('12 27.2 41 45 46 52 52.2 163 168 185 218 347 802 808 808.2 812 895 1049',
         'The bladder and suspension cancel in empty minus full. Subtract the difference from the displaced air weight, then divide volume by gas weight. Normalization by air density gives the weight ratio.',
         (x-y)-(x+g-y-v/d)-(v/d-g),s.solve(v/d-g-b,g)[0]-v/d+b,density/d-(v/d)/(v/d-b))
    for keys,diff,weight,N,Nc in [('55 57 79 88 94 97 161 953 960 1036 1037 1038 1039','41','7','5485.71','6.857'),
         ('956 1030 1031 1032 1033 1034 1035','40.5','7.5','5120.0','6.400'),('1040 1041 1042 1043','41.5','6.5','5907.69','7.385')]:
        mass=R(38400,800)-R(diff)
        test(keys,'For 38,400 grain measures the displaced air weighs 48 grains. At a difference of '+diff+' grains the gas weighs '+weight+'. Divide volume and displaced weight separately by this mass.',
             mass-R(weight),rounded(38400/mass,N),rounded(48/mass,Nc))
    wt=R(38400,850)-41
    test('56 64 66 67 68 95 96','At 850 the gas weighs 4.176470588 grains. Separately, the mean difference at 800 leaves 7.0625 grains.',
         rounded(wt,'4.1765'),rounded(38400/wt,'9194.37'),rounded(38400/wt/850,'10.817'),
         48-R('40.9375')-R('7.0625'),rounded(38400/R('7.0625'),'5437.17'))
    air=800*R('29.75')/R('29.5')*(1+R(62-50,500))
    sugar=48960/air
    test('106 107 108 109 289 291 292 294 295 313','Normalize at 50 degrees and 29¾ inches. Keep 826.14237288 at 62 degrees and 29½ inches. The displaced air weighs 59.263392857 grains, giving 1.491450094 before rounding.',
         rounded(air,'826.14'),rounded(sugar,'59.263'),rounded(48960/(sugar+R('29.125')),'553.92'),
         rounded(1+R('29.125')/sugar,'1.4915'),rounded(48960/(sugar+R('29.125')),'554'))
    corrected=l+v*(1/n-1/d)
    test('17 121 121.2 122 123 134 189 245 246.2 256 314 817 976',
         'The apparent loss includes replacement air. Subtract it, add the gas mass of the same volume and divide by starting mass. Invert the gas yield per unit mass for N.',
         s.solve(l-v/d-(g-v/n),g)[0]-corrected,l-corrected-v*(1/d-1/n),
         corrected/m-(l+v*(d-n)/(n*d))/m,s.solve(n*g-m*y,n)[0]-m*y/g)
    zinc=R(254*356,1)
    N=zinc/R('10.75')
    test('142 144 146 165 165.2 173 176 183 961 1051 1052','Use each trial’s own metal weight, yield and corrected loss. Equate the zinc and bladder estimates and invert for dₐ. Evaluate both ends of the one-eighth-grain interval.',
         rounded(244*356/R('9.75'),'8909.13'),rounded(R('250.5')*412/R('11.375'),'9073.05'),
         rounded(607*202/R('13.75'),'8917.38'),rounded(N,'8411.53'),rounded(zinc/R('10.875'),'8314.9'),rounded(zinc/R('10.625'),'8510.5'),
         rounded(248*(R(1,800)-R(1,7840)),'0.2784'),s.solve(density-n,d)[0]-n*v/(v+b*n),
         rounded(38400/N,'4.565'),rounded(38400/(41+38400/N),'842.75'))
    test('49 204 205 206 218.2 221 222 229 231 238 239 244 244.2 258 259 962 965 966 973 974 1053 1056 1057 1058 1059',
         'Sum component masses and take the complement of the air fraction for the residue. A negative difference adds 34 grains. Recompute at 800 and 850, retaining the exact displaced weight.',
         (a+b+c)/m-(a/m+b/m+c/m),(m-a)/m-(1-a/m),48000-800*60,60-94+34,rounded(R(48000,94),'511'),
         rounded(R(94,60),'1.5667'),rounded(R(48000,850),'56.471'),rounded(R(48000,850)+34,'90.471'),rounded(48000/(R(48000,850)+34),'530.56'))
    change=R(1,511)-R(1,800)
    test('250 251 252 253 257 260 269 270 278 1074','Use 2700 grain measures in the correction and solve separately for the volume needed to explain 1¾ grains. Compare salt and marble at their own mass fractions.',
         rounded((R('125.5')+2700*change)/R('311.5'),'0.40902'),rounded(R('1.75')/change,'2475'),
         rounded(1160*change,'0.82'),rounded(1661*R('.533'),'885.3'),
         (x*y)/(1000*m)-x/1000*y/m,rounded((90+R('8.5')*R('.4075'))/R('328.25'),'0.2847'))
    test('301 302 302.2 302.3 302.4 303 304 305 306 307 309 312 316 317',
         'Subtract L and the top loss from total loss. Only vanishing nuisance terms identify A directly. Apply both density corrections to the 412-grain loss.',
         s.solve(l-a-b-c-d-x,a)[0]+d+x-(l-b-c),(l-b-c-d-x).subs({b:0,c:0,d:0,x:0})-l,
         rounded(412+1920*(R(1,554)-R(1,800)),'413.07'),rounded(412+1920*(R(1,554)-1/air),'413.14'))
    test('352 353 354 357 1075','Use radius 2.4 and height 2.5/12 for the cylindrical volume. The historical 3¾ gives the separate two-thirds ratio.',
         rounded(s.pi*R('2.4')**2*R('2.5')/12,'3.770'),R('2.5')/R('3.75')-R(2,3))
    W1,W2,O1,O2=map(R,['7628.87','7628.60','7634.50','7637.63'])
    gain=R('3.12')
    test('392 423.2 431 439 446 446.2 456 456.2 457 457.2 458 461 476 617 619 914 992 1092 1092.2 1093 1094 1096 1097 1097.2 1098 1098.2',
         'Difference the sealed and opened readings separately. External change is −0.27, inferred uptake 3.39, and opening gains 5.63 and 9.03. The opened difference exceeds 3.12 by 0.01.',
         W2-W1+R('.27'),gain-(W2-W1)-R('3.39'),O2-O1-R('3.13'),O2-O1-gain-R('.01'),O2-W2-R('9.03'),
         O1-W1-R('5.63'),O1-W1+gain-R('8.75'),(x+u+a)-(y+u)-(x-y+a),rounded(gain/R(46,3),'0.2035'))
    test('506 516 517 518 519 520','Both alternative partitions yield a total gain of ten.',11-1-10,R('1.62')+R('8.38')-10)
    var=(2*R('.25')**2+R('.62')**2)/6
    test('537 537.2 538 541 542 543 543.2 544 1011 1013 1015 1111 1112',
         'Pool three squared pair differences, dividing by six. One single and one averaged weighing give variance factor 1.5, two singles give 2. Integrate the t density with three degrees of freedom to check the critical value.',
         rounded(var,'0.0849'),rounded(s.sqrt(var),'0.2914'),rounded(s.sqrt(3*var/2),'0.357'),rounded(s.sqrt(2*var),'0.412'),
         rounded((W2-W1)/s.sqrt(3*var/2),'-0.76'),
         rounded(s.Rational(1,2)+(s.atan(R('3.182')/s.sqrt(3))+s.sqrt(3)*R('3.182')/(3+R('3.182')**2))/s.pi,'0.9750'))
    test('568 570 571 572 576 577 578 579 580 920 921 922','Equate torques on reversal and multiply to eliminate the arm ratio. Substitute m±d/2. The Taylor coefficients at d=0 are 1/(8m) and 1/(128m³).',
         (m*x/y)*(m*y/x)-m**2,(m+d/2)*(m-d/2)-m**2+d**2/4,
         s.series(m-s.sqrt(m**2-d**2/4),d,0,6).removeO()-d**2/(8*m)-d**4/(128*m**3),
         R('12003.75')+R('8.5')/2-12008)
    phi=(x-y)/x
    test('641 647 651 652 662 662.5 663 666 928 1016 1017 1018 1125 1125.2 1126 1126.2',
         'Differentiate in the initial and final readings. Their signs put the extreme fractions at opposite corners of the quarter-unit box.',
         phi.diff(x)-y/x**2,phi.diff(y)+1/x,phi.subs({x:R(9,2),y:R(7,2)})-R(2,9),
         phi.subs({x:R(17,4),y:R(15,4)})-R(2,17),phi.subs({x:R(19,4),y:R(13,4)})-R(6,19),
         rounded(-R(2,9),'-0.222'),rounded(R(14,81),'0.1728'))
    test('668 671 678.2 678.4 678.5 678.6 678.7 682 692 716 934',
         'Divide rates to cancel the common coefficient and solve for concentration. At a reference half unit the rates 2 and 5/2 give ratios 4 and 5.',
         s.solve(k*(c-x)-r*k*(c-y),x)[0]-(c-r*(c-y)),y-(c-r*(c-y))-(r-1)*(c-y),2/R(1,2)-4,R(5,2)/R(1,2)-5)
    test('704 705 706 721 725 726 727 728 732 733 736 742 746 747 748 749 752 758 764 942 945',
         'Subtract the two weights and divide by the volume. At 72 grains the loss is 54, while 70 gives exactly two thirds per volume. Differentiate at fixed loss or volume and for a subtracted volume correction.',
         R(480,800)-R(33,55),rounded(R(480,850),'0.5647'),8*g-(7*g+18)-g+18,72-18-54,R(70-18,78)-R(2,3),
         (l-x).subs(x,0)-l,(l/v).diff(l)-1/v,(l/v).diff(v)+l/v**2,(l/(v-c)).diff(c)-l/(v-c)**2,
         rounded(R(800*54,24768),'1.744'),rounded(R(800,528),'1.515'))
    test('771 772 777 777.2 950','Calendar subtraction includes the leap day of 1776. Divide fifty water-ounce measures by one ounce of saltpeter.',
         (date(1777,7,13)-date(1774,9,30)).days-1017,(v/m).subs({v:50,m:1})-50)
