"""Chapter 6: measurement corrections, balances and regressions."""
import sympy as s
from phase9_steps import rounded,R


def balances(case,given):
    a,b,c,d,g,h,k,m,n,p,q,r,t,u,v,w,x,y=s.symbols('a b c d g h k m n p q r t u v w x y',positive=True)
    case(6,'13 257 258 262 270 273 597 681','Subtract the volume lost from the starting sum, then divide through by the common-air volume. The identity follows for nonzero reference volume.',
         1+v/u-(v+u-w)/u-w/u)
    case(6,'34 40 42 43 45 46 699 704 779 782','Subtract two apparent weights M−ρV. At fixed mass and air density the apparent loss is ρ times the volume increase. The assumed two-grain loss requires 107.6 cm³.',
         (m-r*v)-(m-r*w)-r*(w-v),rounded(2*R('64.79891')/R('1.204'),'107.6'),
         rounded(200*R('64.79891')/R('1.204')/(3*R('28.875')*R('2.54')**3),'7.6'))
    observed=R('2.353')
    factor=R('.985')
    case(6,'55 57 66 67 600 602','Expand 1/κ about 1. The first correction is δₒ(1−κ). Subtracting it from the exact correction leaves δₒ(1−κ)²/κ.',
         d/k-d-d*(1-k)-d*(1-k)**2/k,rounded(observed*(2-factor),'2.388'),
         rounded(observed*(1-factor)/factor,'0.03583'),rounded(observed*(1-factor)**2/factor,'0.00054'))
    case(6,'73.2 73.3 73.4 77 79','Subtract the starting volume and factor the gain. At 1.02 measures the gain is 2% too high and the absolute error at d=1.08 is 0.0016.',
         d*c-c-c*(d-1),1+c*(d-1)-d-(c-1)*(d-1),R('.02')*R('.08')-R('.0016'),(R('1.02')-1)*100-2)
    calibration=s.solve(k*d/(d+p)-1,k)[0]
    case(6,'93 95 99 100 101 103 711','Normalize with common air. Its share D/(D+P) fixes k=(D+P)/D. The test mixture gives kδ/(δ+φ). The earlier symbol table multiplied by the reference share again, cancelling k.',
         calibration-(d+p)/d,calibration*d/(d+p)-1,calibration*(d/(d+p))/(1+x)-1/(1+x),
         (calibration*a/(a+b)).subs({d:1,p:0,b:x*a})-1/(1+x),1/R('4.8')-R(5,24),
         (calibration*a/(a+b)).subs({d:5,p:19,a:1,b:0})-R('4.8'))
    standards=[480,361,239,239,100,100,75,50,25,0]
    results=[502,372,255,245,111,108,81,57,32,7]
    X=s.Matrix([[1,R(i,100)] for i in standards])
    Y=s.Matrix(results)/100
    intercept,slope=(X.T*X).inv()*X.T*Y
    errors=Y-X*s.Matrix([intercept,slope])
    case(6,'105','Solve the two normal equations with all ten printed pairs. Intercept 0.058 and slope 1.0258. The largest absolute residual rounds to 0.060 at the test reading 2.45.',
         rounded(intercept,'0.058'),rounded(slope,'1.0258'),rounded(max(map(abs,errors)),'0.060'),abs(errors[3])-max(map(abs,errors)))
    case(6,'114 115 155 158 162 163 164 170 173 579 580 719','With two contributions totaling M_w, assign fraction p to the first. The second is (1−p)M_w. The derivative of the first share is one. Five gros set the 360-grain limiting value.',
         p*m+(1-p)*m-m,s.diff(p*m/m,p)-1,5*72-360,a+(m-a)-m)
    case(6,'125 818','Multiply by two before dividing by 9.6. The ratio is 5/24, or 120 grains per 576 grains.',2/R('9.6')-1/R('4.8'),576/R('4.8')-120)
    case(6,'133 137 138 139 785','Use the fractional weight increase (f−d)/d per 576 grains. The separate proportional scaling uses 120/352 grains per unit.',
         R('3.6715')-R('3.3167')-R('.3548'),rounded(576*R('.3548')/R('3.3167'),'61.617'),
         rounded(R(120*1395,352),'475.568'))
    oxygen=R('5.67804')
    hydrogen=R('22.924345')*R('.037449')
    case(6,'183 184 185 185.2 185.3 188 190 193 194 205 588 725 726 830',
         'Multiply volumes by densities and normalize the masses. The hydrogen fraction is 0.13133777, or 13.13%. In the ratio, the common denominator cancels.',
         12*R('.47317')-oxygen,rounded(hydrogen/(oxygen+hydrogen),'0.13133777'),
         rounded(100*hydrogen/(oxygen+hydrogen),'13.13'),a/(a+b)+b/(a+b)-1,(a/(a+b))/(b/(a+b))-a/b)
    case(6,'203 871','Use the printed proportions for this calculation. Eight livres require 1.2095582 livres of the other gas.',
         rounded(8*R('.13133727')/R('.86866273'),'1.2095582'),rounded(R('.86866273')/R('.13133727'),'6.614'))
    case(6,'208 220 220.2 228 231','The measured volumes have ratio 1.95. The pressure correction 323/329 applied to the printed masses gives 2187.92 grains. A closed balance with no other terms predicts zero difference.',
         rounded((145+R(91,144))/(74+R(9,16)),'1.95'),26*12+11-323,27*12+5-329,
         rounded(R(323,329)*(R('442.03')+R('1786.53')),'2187.92'),(c*(a+b)-w).subs(w,c*(a+b)))
    case(6,'233 235 238 244 746','Use 100/80 degrees Celsius per Réaumur degree. At fixed pressure the density ratio is the inverse temperature ratio. Solving for the second temperature gives a rise of 13.8 K.',
         R('273.15')+15*R(100,80)-R('291.9'),s.solve(t*w/x-(w-d),x)[0]-t*w/(w-d),
         rounded(R('291.9')*(R('2187.56')/R('2089.01')-1),'13.8'))
    case(6,'296 298 299 842 843','The reported contraction minus 0.423 is 0.189. The ratios use different reference volumes. The rounded 0.2083 denominator reproduces the first at two decimal places.',
         R('.612')-R('.423')-R('.189'),rounded(R('.423')/R('.2083'),'2.03'),rounded(R('.423')*R('4.8'),'2.030'),
         rounded(R('.423')/R('.189'),'2.238'))
    given(6,'322 332 334 347 609','The 135-grain report is an input. Apply the stated 2:5 volume ratio and one-fifth share to the 744,000 reading. The two contributing volumes are 297,600 and 148,800, each scaled by its own density.',
          744000*R(2,5)-297600,744000*R(1,5)-148800,(v/n+u*d/(5*a)).subs({v:297600,u:744000})-297600/n-148800*d/a)
    case(6,'388 393 394 400 400.3 401 403 404 406 406.2 406.3 406.4',
         'Use 576 grains per once and 72 per gros. The first two shortfalls are 1800 and 1080 grains. The third trial compares a 198-grain rod gain to 990 grains of water.',
         (3*576+72)*R(1,6)-300,(576+7*72)*R(1,6)-180,576+5*72+54-990,2*72+54-198,R(198,990)-R(1,5),2*576+5*72+47-1559)
    case(6,'411 412 413 414 415 416 420 421 447','The inputs give 303 plus 1368 grains. The recorded outputs give 6 plus 670. The remaining 995 grains are unassigned by subtraction alone.',
         4*72+15-303,2*576+3*72-1368,303+1368-1671,9*72+22-670,rounded(R(670,303),'2.21'),6+670-676,1671-676-995)
    case(6,'433 433.2 433.3 433.5 439 442 443','The metal balance follows only if other sinks vanish. At 990 grains, subtracting 123.2 gives 866.8, whereas a gas share of one sixth leaves 825.',
         s.solve(x-g-a,a)[0].subs(g,x/6)-5*x/6,990-R('123.2')-R('866.8'),R(5,6)*990-825)
    mass=t*(g-h)/(t-h)
    deficit=mass/(g+r*(g-mass))
    sample=deficit.subs({g:R(1,10),h:R(1,13)})
    case(6,'448 449 454 455 457 460 460.2 461 464 468 469 470 761',
         'Eliminate the volume fraction x using w=xs and (1−x)h=g−w. For r=6 and s=1 the missing fraction is 1/22. For r=6.614, setting the fraction to 1/12 gives s≈0.1765.',
         s.solve((1-w/t)*h-g+w,w)[0]-mass,g+r*(g-w)-(1+r)*(g-w)-w,
         sample.subs({r:6,t:1})-R(1,22),rounded(1/sample.subs({r:6,t:R(1,2)}),'19.7'),
         rounded(s.solve(sample.subs(r,R('6.614'))-R(1,12),t)[0],'0.1765'))
    case(6,'482','Count nitrogen, oxygen and hydrogen in the balanced equation.',2-2*1,2*R(5,2)+1-2*3,2-2*1)
    case(6,'488 489 490 495 776','The required weight is the nitre mass divided by its fraction.',R('1.4')/R('.1')-14)
    case(6,'500 501 514 515 766 767 772','Transfer φ between the two terms without changing the sum. The equal-product condition gives the inverse ratio of factors.',
         w-h+n+h-w-n,s.solve(7*a-3*b,b)[0]/a-R(7,3),3*R(4,5)-R('2.4'))
    case(6,'533 534 536.2','Divide each constituent mass by its density. The common water mass cancels.',
         (h*w/a)/(g*w/b)-(h/a)/(g/b),rounded((15/R('.03539'))/(85/R('.50694')),'2.53'))
    case(6,'541 543 543.2 621','Subtract input from output for each constituent and sum. A zero total requires equal overall masses but does not prove a zero balance for each constituent.',
         (a-b)+(c-d)-((a+c)-(b+d)),((a+c)-(b+d)).subs(d,a+c-b))
    case(6,'679','Subtract 0.067 from the two alternative readings.',R('.648')-R('.067')-R('.581'),R('.048')-R('.067')+R('.019'))
