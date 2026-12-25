"""Chapter 15. Mechanical equivalence, central forces, calorimetry and weighting."""
import sympy as s
from phase9_steps import R,rounded


def equivalent_work(case,given,discrepancy):
    def test(keys,note,*checks):
        case(15,keys,note,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    J=R('4186.8')/R('9.80665')
    test('18 18.2 25 26 235 236 402 605 1192 1205 1212 1565 1566 1568',
         'Normalize work to unit heat and invert for heat per unit work. Divide joules by standard gravity for kilogram-force metres. A lifted mass contributes mgd.',
         1/(w/q)-q/w,s.integrate(m*g,(x,0,d))-m*g*d,rounded(J,'426.935'))
    given(15,'43 46 47 47.2 47.3 56 61 68 74 78 82 82.2 213 214 221 222 228 234',
          'The equality of cause and effect is a historical premise. Transitivity gives c=f and an extra positive effect violates the balance. Reversal of m+v=n releases n−m. The isolated equals signs describe the symbol itself.',
          (c-e)+(e-f)-(c-f),int((e+d>e)!=s.true),s.solve(m+v-n,v)[0]-n+m)
    speed=g*t
    height=g*t**2/2
    gravity=R('9.80665')
    test('83 83.2 88 89 91 103 104 106 124 125 136 138 141 149 150 153 164 180 181 182 183.2 281 281.2 282 1556',
         'From rest at constant acceleration c²=2gd. The simultaneous unit choices force g=½. In SI the work for a one-kilogram one-metre lift is half mc².',
         s.integrate(g,(x,0,t))-speed,height.diff(t)-speed,speed**2-2*g*height,s.solve(2*g-1,g)[0]-R(1,2),
         rounded(s.sqrt(2*gravity),'4.429'),rounded(2*gravity,'19.613'),rounded(gravity,'9.807'))
    integral=s.integrate(g*m*n/x**2,(x,r,r+d))
    test('85 137 140 193 196 197 198 205 1283',
         'Integrate the inverse-square pull. Divide by the constant surface-gravity estimate before taking the infinite-radius limit. The ratio tends to one.',
         integral-g*n/r**2*m*d*r/(r+d),s.limit(integral/(g*n/r**2*m*d),r,s.oo)-1)
    cp=R('.267')
    K=R('1.421')
    density=R('.0013')
    alpha=R(1,274)
    diff=cp*(1-1/K)
    heat=density*diff
    E=1033*alpha/heat/100
    test('3 8 21 244 245 246 247 248 249 250 251 252 253 260 261 263 270 271 275 278 417 421 423 424 425 425.2 430 442 442.2 442.3 443 456 457 462 462.2 463 469 473 476 481 488 493 1044 1045 1046 1047 1213 1218 1219 1221 1222 1223 1333 1545 1546 1547 1548 1549 1550 1551 1559 1560 1561 1562 1564',
         'Use cᵥ=cₚ/k. Divide pressure work by excess heat, converting cm to m. The inputs give 366.612 against Mayer’s 365. Holding other inputs fixed, solve separately for the capacity and ratio required by 365. The logarithmic k sensitivity is −1/(k−1).',
         c-c/k-c*(1-1/k),k*s.diff(s.log(k/(k-1)),k)+1/(k-1),rounded(heat,'0.000102835'),rounded(heat,'0.000103'),
         rounded(E,'366.612'),rounded(1033*alpha,'3.7701'),rounded(E*cp/R('.2375'),'412.149'),
         rounded(E*cp/365,'0.2682'),rounded(1/(1-1033*alpha/(density*cp*36500)),'1.4236'),
         rounded(1033*alpha/(100*density*cp*(1-1/R('1.415'))),'370.3'))
    given(15,'5 6 10 11 22','Take Regnault’s quoted comparison and specific heats as inputs. The 0.2375 alternative in Mayer’s expression gives 412.149, below the separate 436.08.',
          rounded(E*cp/R('.2375'),'412.149'),int(bool(E*cp/R('.2375')>=R('436.08'))),R('.2377')-R('.2375')-R('.0002'),K-R('1.415')-R('.006'))
    test('287 300 302 305 314 315 316 317 376 376.2 379 380 381 388',
         'Use electrical work equal to charge times voltage. Normalize tangent deflection at 33.5 degrees. With IR=ε+e the excess power is eI. Reconstruct the first quotient and the weighted thirteen-entry mean.',
         (i*r)*i*t-i**2*r*t,s.tan(R('33.5')*s.pi/180)/s.tan(R('33.5')*s.pi/180)-1,
         (i**2*r-e*i-i*f).subs(r,(f+e)/i),2**2-2*R('1.5')-2*R('.5'),
         rounded(R('4.75')*517/R('2.74'),'896'),rounded(R(sum([896,1001,1040,910,1026,587]+5*[742]+2*[860]),13),'837.69'))
    test('501 502 503 504 513','Evaluate S(K−1)/K separately for air, carbon dioxide and olefiant gas. Agreement is approximate.',
         *[rounded(R(x)*(1-1/R(k)),v) for x,k,v in [('1','1.421','0.29627'),('1.175','1.338','0.29682'),('1.531','1.240','0.29632')]])
    Q=a+b*t-k*(1+x*t)*s.log(p/q)/z
    H=7955*R('.003668')
    test('521 522 522.2 523 524 525.2 527 528 530 533 539 540 540.2 540.3 545 546 547 549 549.2 553 555 567 568 569 570 577 579 581 582 583 584 586 587 1261 1340 1345 1552',
         'At constant volume dp/dt=pα/(1+αt), adding −kα/a to the fixed-pressure derivative. Solve for a using c−c₁. Compare rounded and unrounded heat differences, and substitute both limiting pairs separately.',
         Q.subs(p,q)-a-b*t,Q.diff(t)-b+k*x*s.log(p/q)/z,Q.diff(p)*p*x/(1+x*t)+k*x/z,
         c-c/k-c*(k-1)/k,rounded(R(10333,1)/R('1.299'),'7955'),rounded(cp/R('1.415'),'0.189'),
         rounded(cp*(1-1/R('1.415')),'0.078307'),rounded(H/R('.078'),'374.1'),
         H/R('.078307')*R('.078307')/R('.078')-H/R('.078'),
         rounded(H/(R('.290')*(1-1/R('1.415'))),'343.1'),rounded(H/(R('.250')*(1-1/R('1.372'))),'430.5'))
    test('621 623 624 628 628.2 628.3 628.4 636 644 649 630 1368 1374',
         'Use force pA and x=V/A. Integrate p₁V₁/x for isothermal compression. The area cancels in the logarithm. Joule’s second example gives 4183.46.',
         p*a*(v/a)-p*v,s.integrate(p*v/x,(x,y,z))-p*v*s.expand_log(s.log(z/y)),
         rounded(R('1779.3')*s.log(R('10.498')),'4183.46'))
    discrepancy(15,'635.1',R('3648.7')*R('2.302585')*s.log(R('21.654'),10),'11220.2','Use the printed common-log conversion. The chapter explains the difference from Joule’s total.')
    coords=[s.Function(name)(t) for name in ('X','Y','Z')]
    squared=sum(v**2 for v in coords)
    radius=s.sqrt(squared)
    pot=s.Function('U')
    test('710 713 719 728 731 740 743 751 753 756 757 758 761 768 772 772.2 775 776 777 778 778.2 779 784 785 786 787 790 791 792 794 800 802 803 804 809 814 815 816 817 817.2 818 819 842 862 895 1421 1431 1440 1446',
         'Differentiate kinetic energy component by component. Symmetric central forces combine into minus force times the derivative of separation. Integrate each unordered pair once with final and initial limits in the indicated order. In one dimension the same cancellation requires λ=1 for nonzero force.',
         s.diff(m*sum(x.diff(t)**2 for x in coords)/2,t)-sum(m*x.diff(t)*x.diff(t,2) for x in coords),
         radius*radius.diff(t)-sum(v*v.diff(t) for v in coords),f*x-l*f*y+f*(y-x)-f*y*(1-l),
         s.diff(pot(radius),t)-pot(r).diff(r).subs(r,radius)*radius.diff(t),
         s.integrate(pot(x).diff(x),(x,a,b))+s.integrate(pot(x).diff(x),(x,b,a)))
    one=x+c*t**2/2
    two=x+r+v*t-l*c*t**2/2
    end=2*v/((1+l)*c)
    ratio=(4+(1-l)**2)/(1+l)**2
    test('822 822.2 826 829 830 831 833 834 835 836 837 838 839 840 841',
         'Integrate the two constant accelerations from the stated initial velocities. At the second crossing of the initial separation the kinetic-energy ratios are 1, 5/9 and 17/9 for λ=1, 2 and ½.',
         two-one-r-v*t+(1+l)*c*t**2/2,(two-one-r).subs(t,end),one.diff(t).subs(t,end)-2*v/(1+l),
         two.diff(t).subs(t,end)-v*(1-l)/(1+l),((one.diff(t)**2+two.diff(t)**2)/v**2).subs(t,end)-ratio,
         ratio.subs(l,1)-1,ratio.subs(l,2)-R(5,9),ratio.subs(l,R(1,2))-R(17,9))
    test('706 707 708 709 843 845 846 847 847.2 854','Use a positive lower cutoff. The inverse-square integral diverges at zero but converges to k/R from R to infinity. At R/1000 the inner integral is 999k/R.',
         int(s.limit(k/x-k/r,x,0,dir='+')!=s.oo),s.integrate(k/x**2,(x,r,s.oo))-k/r,
         s.integrate(k/x**2,(x,r/1000,r))-999*k/r)
    test('880 884 1457','Normalize at zero and divide by 1+t/273. At 100 degrees this gives 1.1301.',rounded(R('1.544')/(1+R(100,273)),'1.1301'))
    test('905 906 925','Use heat capacity times rise for each component, divide total work by total heat and check the two linear air corrections.',
         rounded(R('.04654')*R('.017875'),'0.000832'),rounded(R('.04654')*R('.002184'),'0.000102'),
         (p*h+x)/((a*m+b*n)*t)-(p*h+x)/(a*m*t+b*n*t))
    U=s.Function('U')(t)
    test('958 960 962 965 969 973 974 975 976 977 979 980 981 986 991 993 993.2 993.3 993.4 993.5 994 994.2 995 996 999 1000 1001 1002 1010 1011 1012 1014 1015 1016 1022 1026 1027 1028 1034 1034.2 1042 1043 1054 1055 1491 1494',
         'In insulated free expansion both transfers vanish. If U depends only on T, its volume derivative and the mixed derivative vanish. At constant pressure p dV/dT=nR. For isothermal compression integrate −p dV and use the first law to obtain the heat rejected.',
         (q+w).subs({q:0,w:0}),U.diff(v),U.diff(t,v),p*s.diff(n*r*t/p,t)-n*r,
         s.integrate(-n*r*t/v,(v,x,y))-n*r*t*s.expand_log(s.log(x/y)),
         s.solve(-q+w,q)[0]-w)
    U=a*t-b/v
    test('1005 1008 1008.2 1009 1017 1021 1029 1031 1031.2 1032.2 1032.3 1499',
         'For the counterexample U=aT−b/V the heat capacity has zero volume derivative, yet Uᵥ=b/V². At fixed temperature Q_out−W_on equals minus the change in U.',
         U.diff(t,v),U.diff(v)-b/v**2,U.subs(v,y)-U.subs(v,x)+b/y-b/x,
         s.solve(w-q-(U.subs(v,y)-U.subs(v,x)),q)[0]-w-b/y+b/x)
    test('1060 1063 1065 1068 1092 1156 1166 1523',
         'Recompute the distance per turn and evaluate the first row of each series before the turn corrections. Replacing R by R+r−r̄ gives the corrected numerator. The logarithmic temperature sensitivity is −1.',
         rounded((R('33.2549')+s.pi/100)/12,'2.77386'),
         rounded(R('3336.66')*R('7730.56')*R('2.77386')/(R('83963.7')*R('14.325')*R('.077214')),'770.42'),
         rounded(5653*R('21729.56')*R('2.77386')/(R('83924.2')*R('67.597')*R('.077214')),'777.86'),
         t*s.diff(r*w*p/(c*t*v),t)/(r*w*p/(c*t*v))+1)
    test('1124 1125 1129 1132 1132.2 1137 1137.2 1139 1140 1148 1149 1153 1154 1174 1535',
         'Unbiasedness requires unit weight sum. Differentiating the constrained quadratic gives inverse-variance weights. Expand the two-term Cauchy remainder as a square. For equal absolute reading errors use nT².',
         (x*m+y*m).subs(y,1-x)-m,s.solve(s.diff(a*x**2-l*x,x),x)[0]-l/(2*a),
         (x**2*a+y**2*b)*(1/a+1/b)-(x+y)**2-(x*s.sqrt(a/b)-y*s.sqrt(b/a))**2,
         (1/a+1/b)/(1/a+1/b)-1,*[rounded(n*R(t)**2,w) for n,t,w in [(21,'44.777','42104.6'),(6,'14.355','1236.4'),(7,'67.62','32007.3')]])
