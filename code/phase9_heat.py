"""Chapter 7: mixing, thermometer calibration and ice calorimetry."""
from datetime import date
import sympy as s
from phase9_steps import R,rounded


def heat(case,given):
    a,b,c,d,f,g,h,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols('a b c d f g h k l m n p q r t u v w x y z',positive=True)
    case(7,'17 21 24 32 42 924','For the two-part model at fixed total heat, the combined part changes by minus the free part. The slope of free heat at constant capacity C is C. For cooling, the combined part increases.',
         s.diff(c*t,t)-c,s.solve(w+c*t,w,check=False)[0]+c*t,(-a*u)/(-b*v)-(a/b)*(u/v))
    case(7,'53 55 56','The bath loses b, so conservation leaves b minus the receiver’s free heat change for the combined part.',
         s.solve(x+y-b,x)[0]-b+y)
    mass=s.Function('M')(t)
    case(7,'101','The proportionality is assumed constant. Differentiate the product and divide the original expression by the fixed mass function where nonzero.',
         s.diff(a*mass,t)-a*mass.diff(t),a*mass/mass-a)
    case(7,'110 120 121 122 125','Divide the heat balance by the air mass, air temperature interval and water specific heat. An outside loss in water units adds to the water term. Sixteen ounces times a quarter degree gives four.',
         s.solve(c*m*a-d*n*b,c)[0]/d-n*b/(m*a),s.solve(x*m*a-n*b-y,x)[0]-(n*b+y)/(m*a),16*R(1,4)-4)
    K=(a-n)/n
    case(7,'12 133.2 137 172 173 175 178 812 1025 1074',
         'Solve m s(A−N)=m_w N. Equal masses make s the reciprocal of K_W. The stated averaging convention inverts the mean K_W. The derivative in N is −A/N².',
         s.solve(m*x*(a-n)-w*n,x)[0]-w/(m*K),n/(a-n)-1/K,1/((u+v)/2)-2/(u+v),
         K.diff(n)+a/n**2,rounded(-73/R('3.5')**2,'-5.959'))
    case(7,'157 158 160 218','The weighted mean of C and zero is mC/(M+m). Equal masses halve C. Invert the mean for the unknown hot mass. For snow, equate lost heat to 72 per unit melted.',
         (m*c/(w+m)).subs(w,m)-c/2,s.solve(n-m*c/(w+m),m)[0]-w*n/(c-n),s.solve(m*c-72*n,n)[0]-m*c/72)
    scale=32+180*(t-a)/(b-a)
    case(7,'224 231 233 236 237 239 240 241 1030 1032 1078',
         'The affine map sends the freezing and boiling readings to 32 and 212. At −40 with endpoints 32 and 215.3 it gives −38.704. Sensitivity to the lower endpoint is −1.368.',
         scale.subs(t,a)-32,scale.subs(t,b)-212,scale.diff(a)-180*(t-b)/(b-a)**2,
         rounded(scale.subs({a:32,b:R('215.3'),t:-40}),'-38.704'),rounded(scale.diff(a).subs({a:32,b:R('215.3'),t:-40}),'-1.368'))
    case(7,'258 258.2 258.3','Divide the volume changes at 500 and 510 by 66, then invert the fractions.',
         rounded(66/(500*R('.0057915')),'22.79'),rounded(66/(510*R('.0057915')),'22.35'))
    correction=s.solve(x-(a+x)*155/1700,x)[0]
    case(7,'263 265 267 1034 1080 1081 1082','Direct substitution gives 5.0147. Feedback divides the initial difference times 155 by 1700−155. Differences of 50 and 55 give 5.016 and 5.518.',
         rounded(R(55*155,1700),'5.0147'),correction-155*a/(1700-155),
         rounded(correction.subs(a,50),'5.016'),rounded(correction.subs(a,55),'5.518'))
    case(7,'272 280 281 282 282.2 285','In the stated water-capacity units the frozen fraction is δ/L_f. At the approximate value 150, one and two degrees require 1/150 and 1/75. The fraction is one at δ=L_f.',
         s.solve(x*l-d,x)[0]-d/l,R(2,150)-R(1,75),(d/l).subs(d,l)-1)
    case(7,'303 314','Equate heat lost and gained. At equal masses with water cooling from 34 to 33 and mercury warming from zero to 33, the capacity ratio is 1/33.',
         s.solve(m*q*(a-b)-n*r*(b-c),r)[0]-m*q*(a-b)/(n*(b-c)),s.solve(34-33-33*x,x)[0]-R(1,33))
    case(7,'16 326.3 378 387 409 421 421.2 454 464 501 723 724 726 726.2 785 1010 1036',
         'The ice balance JL_f=Mct gives c and the calibration for water. At constant L_f ice masses add and ratios cancel L_f. For t=78 and L_f=60 the conversion factor is 10/13.',
         s.solve(x*l-m*c*t,c)[0]-l*x/(m*t),s.solve(x*l-m*t,l)[0]-m*t/x,
         (l*x/(m*t))/(l*y/(n*u))-x*n*u/(y*m*t),(a+b)/l-a/l-b/l,(a/l)/(b/l)-a/b,R(60,78)-R(10,13))
    estimate=(v*(c*m+x+l*u)-u*(c*m+x+l*v))/(v-u)-m*c*(m-n)/(m-n)
    case(7,'352 360 361 362 364 365 366 367 368 369 370 371 372 373 374',
         'Eliminate the linear loss by extrapolating the two loaded readings to zero load. Remove the baseline m a/(m−n). For the three readings 4.5, 7.9 and 9.9 the result is 2.1.',
         estimate-x,R(50-5,10)-R('4.5'),5+R('2.1')+R(4,5)-R('7.9'),5+R('2.1')+R(14,5)-R('9.9'),
         (14*R('7.9')-4*R('9.9'))/10-50*R('4.5')/45-R('2.1'))
    given(7,'425 430 431 437 441 978 979 980 982','The heat and vis viva models are alternative premises. With heat Cᵢtᵢ, Cᵢ=Mᵢcᵢ and a common factor k, summing the two contributions commutes with scaling by k.',
          k*(m*c*t+n*d*u)-k*m*c*t-k*n*d*u,(m*v**2+n*w**2).subs(w,v)-(m+n)*v**2)
    integral=s.integrate(1+u/100,(u,0,t))
    case(7,'13 480 482 483 485 489 490 497 498 500 505 987 1037 1040 1041 1095 1097',
         'Integrating the linear heat capacity gives T+T²/200. At 60 and 30 the totals are 78 and 34.5. Divide by 60 for melted ice. At 400 and 80 the heat ratio is 75/7.',
         integral-t-t**2/200,integral.subs(t,60)/60-R('1.3'),integral.subs(t,30)/60-R('.575'),
         rounded(integral.subs(t,60)/3600,'0.02167'),integral.subs(t,400)/integral.subs(t,80)-R(75,7))
    case(7,'507 512 553 988 1008','For constant capacity the derivative is C and the zero is at −x.',s.diff(c*(t+x),t)-c,(c*(t+x)).subs(t,-x))
    denominator=m*(a-c)+n*(b-c)
    offset=60*(g-y)/denominator
    lime={m:R(9,25),n:R(16,25),a:1,b:R('.21689'),c:R('.439116'),g:R('1.52995'),y:0}
    case(7,'14 529 537 541 546 570 573 574 575 576 577 578 579 582 583 585 586 587 588 589 591 624 638 1006 1045 1046 1047 1048 1049 1050 1051 1052 1109',
         'Invert the linear heat balance for nonzero D. The elasticity in c is c(m+n)/D. The lime inputs at zero y give D=0.0596936, x=1537.80 and elasticity 7.356. To make x=600 at fixed g requires c≈0.345815.',
         s.solve(x*denominator-60*(g-y),x)[0]-offset,offset.diff(c)*c/offset-c*(m+n)/denominator,
         denominator.subs(lime)-R('.0596936'),rounded(offset.subs(lime),'1537.80'),
         rounded((c*(m+n)/denominator).subs(lime),'7.356'),rounded((m*a+n*b-g/10).subs(lime),'0.345815'))
    case(7,'596 597 598 599 600 601 645 810 1054 1055 1112',
         'With unit mass and heat input and n=y=0, x=60/(1−c). At c=0.90 it gives 600. Lowering c by one fortieth gives 489.8. At c=0.85 the result is 400.',
         offset.subs({a:1,m:1,n:0,g:1,y:0})-60/(1-c),60/(1-R('.9'))-600,
         rounded(60/(1-R('.9')*R(39,40)),'489.8'),60/(1-R('.85'))-400)
    case(7,'690','Convert 3⅔ gros to onces using eight gros per once.',(3+R(2,3))/8-R(11,24))
    delta=R('248.01')-R('200.56')
    case(7,'705 706 708 905','Subtract 1/57 of the initial-to-final volume difference. The fixed-air result is 38.86, as the chapter notes, and the altered-air volume is 46.62.',
         rounded(R('240.25')-R('200.56')-delta/57,'38.86'),rounded(delta*R(56,57),'46.62'))
    case(7,'744 744.2 744.3 758.2','Count elapsed days from both proposed June dates to 28 May 1784. The separate 17-year upper bound includes four leap days.',
         (date(1784,5,28)-date(1783,6,18)).days-345,(date(1784,5,28)-date(1783,6,28)).days-335,345-335-10,
         17*365+4+31+28+31+30+7-6336)
    case(7,'748','Keep the full first quotient in the final heat capacity calculation.',rounded(R('1.109795')*60/78/R('7.7070319'),'0.110767'))
    case(7,'1103 1104','The heat to melt j units integrates to 60j+3j².',s.integrate(60*(1+t/10),(t,0,1))-63,s.integrate(60*(1+t/10),(t,0,2))-132)
