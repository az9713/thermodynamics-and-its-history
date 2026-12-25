"""Thomson's scales, steam, gas and ice cycles in Chapter 16."""
import csv
from pathlib import Path
import sympy as s
from phase9_steps import R, rounded


def thomson(case,given):
    def test(keys,reason,*checks):
        case(16,keys,reason,*checks)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    phi=s.Function('Phi')
    F=lambda a,b: phi(a)-phi(b)
    terms=[F(i,i-1) for i in range(1,101)]
    test('18 213 215.2 217 218.2 219.2 220 220.2 221 1236 1253',
         'Represent the effect by a difference of potentials relative to zero. The intervening value cancels. Sum the 100 consecutive differences and check the first term and induction step separately.',
         F(a,b)+F(b,c)-F(a,c),terms[0]-F(1,0),F(m+1,m)+F(m,0)-F(m+1,0),sum(terms)-F(100,0))
    theta=100*F(t,0)/F(100,0)
    test('56 57 58 59 63 63.2 72 94 99 99.2 99.3 1238',
         'Reference the potential to zero. Normalize by its change per degree over 100 degrees. Differentiation recovers μ and integration from zero fixes the constant.',
         theta.subs(t,0),theta.subs(t,100)-100,theta.diff(t)*F(100,0)/100-phi(t).diff(t),
         s.integrate(phi(t).diff(t),(t,0,x))-F(x,0))
    H=w*(t+s.sin(2*s.pi*t)/10)
    test('75 77 79 86 88 92','The sine term is one-periodic. The smallest derivative is attained at a half integer and remains positive. Divide by w for the displacement of scales.',
         H-H.subs(t,t-1)-w,rounded(H.diff(t).subs(t,R(1,2))/w,'0.3717'),H/w-t-s.sin(2*s.pi*t)/10)
    scale=100*s.log(t/273)/s.log(R(373,273))
    test('122 129 130 132 133 169 170 174 175 182 1129 1131 1132 1138 1373 1374 1376 1377',
         'Integrate reciprocal absolute temperature and normalize at 273 and 373. The antiderivative of c/(1+αt) has a logarithmic singularity at −1/α. The two requested readings are 53.886 and 176.101.',
         s.log(t).diff(t)-1/t,scale.subs(t,273),scale.subs(t,373)-100,
         scale.diff(t)-100/(t*s.log(R(373,273))),s.diff(c*s.log(1+a*t)/a,t)-c/(1+a*t),
         rounded(scale.subs(t,323),'53.886'),rounded(scale.subs(t,473),'176.101'))
    ratio=R(373,273)**R(1,100)
    test('145 146 154 156 157 159 159.2 161 162 163 164 164.2 167 167.2 1243 1245',
         'Equal reversible entropy transfers imply Q₂=Q₁T₂/T₁. Fixed efficiency therefore fixes the ratio. Iterate 100 times and take logarithms. For a drop dT put T₂=T₁−dT.',
         s.solve(q/t-x/u,x)[0]-q*u/t,(q-q*u/t)/q-1+u/t,
         s.solve(1-1/r-c,r)[0]-1/(1-c),273*ratio**100-373,
         s.expand_log(s.log(ratio),force=True)-s.expand_log(s.log(R(373,273)),force=True)/100,
         q-q*(t-d)/t-q*d/t)
    with (Path(__file__).resolve().parents[1]/'code/ch16/step6-checks/account/table1.csv').open() as source:
        rows=list(csv.DictReader(source))
    mu=[R(row['mu']) for row in rows]
    test('69 191 611 617 618 619 620 622 625 645 646 1096 1134 1162',
         'Sum the midpoint rows directly. The first hundred total 435.695. Rows 31–140 yield 439.923. There are 24 sampled indices from 1 to 231 by tens.',
         len(rows)-231,len(range(1,232,10))-24,*[R(row['t_mid'])-n+R(1,2) for n,row in enumerate(rows,1)],
         sum(mu[:100])-R('435.695'),rounded(sum(mu[:100])/100,'4.357'),sum(mu[30:140])-R('439.923'))
    given(16,'212 229 245','The quoted X and 79 heat units imply 10,720.3 metre-kilogrammes under proportional scaling.',79*R('135.7')-R('10720.3'))
    test('252 275 304 327 463 1112 1113 1114 1119',
         'Match transfers by choosing cycle counts in the reciprocal rational ratio. For reversible engines the two opposing work inequalities force equality. With finite J the modern balance gives zero work if the heats are equal.',
         m*(n*q/m)-n*q,int(s.Intersection(s.Interval(0,s.oo),s.Interval(-s.oo,0))!=s.FiniteSet(0)),
         s.solve(q-y-w/j,w)[0]-j*(q-y),(j*(q-y)).subs(y,q))
    potential=s.Function('U')(v,t)
    test('361 366 367 373 374 380 384 385 386 389 1279',
         'For a positive rectangle, opposite edges integrate Nᵥ−Mₜ. Mixed derivatives cancel for a potential. M=t gives curl −1, while ideal gas heat gives Mₜ−Nᵥ=R/v. Subtracting mechanical work removes that term.',
         potential.diff(t,v)-potential.diff(v,t),s.diff(0,v)-s.diff(t,t)+1,
         (r*t/v).diff(t)-s.diff(c,v)-r/v,(r*t/v-r*t/v).diff(t)-s.diff(c,v),
         s.integrate(-1,(v,0,x),(t,0,y))+x*y)
    steam=(1-a/b)*p/(l*a)
    test('400 436 437 438 440 446 458 464 467 468 477 480 480.2 481 553 554 555 556 563 1153',
         'For vapor and water densities a,b, (1−a/b)/(λa) is the specific volume jump divided by λ. Substitute the saturation slope, keeping the work conversion J when needed. A constant coefficient integrates to the endpoint difference.',
         steam-p*(1/a-1/b)/l,steam.subs(p,l/(t*(1/a-1/b)))-1/t,
         steam.subs(p,j*l/(t*(1/a-1/b)))-j/t,s.integrate(h*steam,(t,x,y))-h*steam*(y-x),
         h*(j/t)*d/(j*h)-d/t,s.diff(s.Function('P')(t+d),d).subs(d,0)-s.diff(s.Function('P')(t),t))
    pv=a*(1+e*t)
    test('520 521 536 543 543.2 546 546.2 567 724 725 730 732 739',
         'At fixed volume the pressure increment is Ep₀v₀τ/v. Multiply the narrow rectangle by H/dq. At equal performance the two engine coefficients coincide. For ideal isothermal heat dq/dv=p/J, the coefficient is J/(t+1/E).',
         pv.subs(t,t+d)/v-pv/v-a*e*d/v,(a*e*d/v)*x*h/(g*x)-a*e*d*h/(v*g),
         e*a/(v*(pv/v/j))-j/(t+1/e),1/R(1,273)-273,len(range(0,231,10))-24)
    latent=lambda t: R('606.5')-R('.695')*t-R('.00002')*t**2-R('0.0000003')*t**3
    dens=[R('.036869')*R(p)/760*R('1.366')/(1+R('.00366')*i) for i,p in enumerate(['4.600','4.940'])]
    ks=[d*latent(i) for i,d in enumerate(dens)]
    sigma=sum(dens)/R('124.8')
    dp=(R('4.940')-R('4.600'))*R('2.7896')
    test('573 574 577 581 585 586 590 597 598 599 600 601 604 605 609 794',
         'Use the restored cubic term 3×10⁻⁷ in the reconstruction. The endpoint products average to 0.1912359163. Multiply the pressure increment by 1−σ before division. Both full and displayed precision give 4.9596.',
         1+100*R('.00366')-R('1.366'),dp-R('.948464'),latent(0)-R('606.5'),rounded(latent(1),'605.805'),
         rounded(ks[0],'0.18488'),rounded(ks[1],'0.19759'),rounded(sum(ks)/2,'0.19123592'),rounded(sigma*10**6,'5.06'),
         rounded(2*dp*(1-sigma)/sum(ks),'4.9596'),rounded(R('.948464')*(1-R('0.00000506'))/R('.19123592'),'4.9596'),
         rounded(1/ks[0],'5.409'))
    given(16,'672 673 970 1198 1380 1381 1382 1386','Use the stated conversion of feet to metres. Dividing 3.2808 by 4.510 and 3.449 gives 0.72745 and 0.95123. The first differs from the historical 0.728 by less than 0.0006.',
          rounded(R('3.2808')/R('4.510'),'0.72745'),rounded(R('3.2808')/R('3.449'),'0.95123'))
    J=R('1400.7')
    hot,cold=R('413.15'),R('303.15')
    integral=J*s.log(hot/cold)
    test('684 692 693 694 695 720','Evaluate the latent heat polynomial before adding sensible heat. Compare J times Carnot efficiency with the integral of J/T over the same Kelvin interval. The integral is 433.632895 and 440 exceeds it by 1.47 percent.',
         rounded(latent(140)+110+R('.00002')*(140**2-30**2),'618.36'),rounded(latent(121)+91,'612.58'),
         rounded(R('778.17')*R('1.8'),'1400.7'),rounded(J*(1-cold/hot),'372.9'),rounded(integral,'433.6'),
         rounded(100*(440/integral-1),'1.47'))
    work=pv*s.log(x/y)
    heat=e*a*s.log(x/y)/m
    test('755 756 756.2 757 757.2 760 761 762 769','At fixed t integrate p=p₀v₀(1+Et)/v. Integrate the corresponding heat derivative separately. Divide to cancel the log. The excess capacity is the heat derivative times the isobaric volume slope per unit volume.',
         work.diff(x)-pv/x,work.subs(x,y),heat.diff(x)-e*a/(m*x),heat-e*pv*s.log(x/y)/(m*(1+e*t)),
         work/heat-m*(1+e*t)/e,((e*a/(m*v))*s.diff(pv/p,t)/v).subs(v,pv/p)-e**2*p/(m*(1+e*t)**2))
    given(16,'775 775.2 776 784 788','The pressure labels and x′ coefficient are quoted from Table III. The coefficient of H at zero follows independently from the density calculation.',rounded((1-dens[0]/R('62.4'))/ks[0],'5.409'))
    test('823 826 827 830 834 835','Subtract the two isotherms before integrating. The primitive vanishes at equal volumes and the entire cycle cancels at equal temperatures.',
         s.integrate(n*r*(t-u)/v,(v,y,x))-n*r*(t-u)*s.expand_log(s.log(x/y)),(n*r*(t-u)*s.log(x/y)).subs(u,t))
    test('906 914 916 937 943 944 944.2 949 950 951 951.2 955 958 965 968 969 1083',
         'Write Δv′=Δv+b dT and dP=a dT. Closure supplies the return displacement. Pressure deviations times first-order displacements contribute only at second order. Compare the linear coefficient with μr and invert.',
         s.solve(v+x-(v+b*d)+y,y)[0]+x-b*d,
         p*v-(p-a*d)*(v+b*d)+p*b*d-a*d*v-a*b*d**2,
         (a*d*x*d+a*d*y*d).diff(d).subs(d,0),s.solve(m*r-v*a,a)[0]**-1-v/(m*r),
         s.solve(m*r-(x-y)*a,r)[0]-(x-y)*a/m)
    slope=R('.087')/(4925*R('4.97'))
    test('877.3 878 881 889 894 961 962 963 964 987 987.2 1000 1001 1003 1004 1017 1020 1022 1080 1127',
         'Use a negative volume change for melting and a positive temperature depression. Per atmosphere multiply by 2120. For the work fraction convert the heat by J first.',
         rounded(slope*10**6,'3.5543'),rounded(slope*10**6,'3.55'),rounded(slope*2120,'0.007535'),
         rounded(R('0.00000355')*2120,'0.0075'),R('.087')*2120-R('184.44'),
         rounded(R('184.44')*10**5/(4925*J),'2.67'),rounded(R('184.44')*10**5/(4925*J),'2.7'))
    test('1011 1014 1015 1016','Replace μ by J/T and use consistent SI units. Convert the latent heat to joules and take the liquid specific volume minus the ice specific volume. The lowering is 0.00753 K per atmosphere.',
         rounded(R('.087')*2120/(4925*R('5.128')),'0.007303'),
         rounded(R('273.15')*101325*(1/R('999.84')-1/R('916.7'))/(1000*R('333.55')),'-0.00753'))
    test('1025 1027 1033 1033.2 1070','Temperature differences scale by 9/5. A reading of k divisions at 71 divisions per degree gives k/71. At fixed cross-section, Boyle’s law uses absolute pressure 1+n.',
         R('.0075')*9/5-R('.0135'),s.solve(71*t-k,t)[0]-k/71,
         rounded(12/R('9.1'),'1.319'),rounded(12/R('17.8'),'0.674'))
