"""Independent calculations for whole displays, including historical number formats."""
import csv
from datetime import date
from pathlib import Path

import sympy as s
from phase9_steps import rounded, R, pi, exp, ln
from phase9_pressure import pressure
from phase9_weights import weights
from phase9_balances import balances
from phase9_gases import gases
from phase9_heat import heat as check_heat
from phase9_periodic import periodic
from phase9_thomson import thomson
from phase9_argon import argon
from phase9_fixed_air import fixed_air
from phase9_paths import paths
from phase9_cooling import cooling
from phase9_work import equivalent_work
from phase9_engines import engines
from phase9_pistons import pistons
from phase9_reversal import reversal
from phase9_sound import sound as check_sound
from phase9_radiation import radiation
from phase9_ions import ions
from phase9_carnot import carnot
from phase9_thermometry import thermometry
from phase9_planck import planck
from phase9_kinetic import kinetic as check_kinetic
from phase9_quanta import quanta
from phase9_nernst import nernst
from phase9_cavity import cavity
from phase9_gibbs import gibbs
from phase9_regnault import regnault
from phase9_brownian import brownian
from phase9_dissipation import dissipation
from phase9_steam import steam
from phase9_ch22 import ch22
from phase9_ch24 import ch24
from phase9_ch28 import ch28
from phase9_ch29 import ch29
from phase9_ch17 import ch17
from phase9_ch26 import ch26
from phase9_ch27 import ch27

cases={}
x,y,z,a,b,c,d,f,g,h,k,l,m,n,p,q,r,t,u,v,w=s.symbols(
    'x y z a b c d f g h k l m n p q r t u v w',positive=True)


def case(ch,keys,reason,*residuals,kind='calculation'):
    if not residuals or any(s.simplify(v)!=0 for v in residuals):
        raise ArithmeticError((ch,keys,residuals))
    for ref in keys.split():
        span,_,pair=ref.partition('.')
        key=ch,int(span),int(pair or 1)
        if key in cases:
            raise ValueError(key)
        cases[key]=(kind,reason)


def given(ch,keys,reason,*checks):
    case(ch,keys,reason,*checks,kind='given')


# Chapter 10. Read the two cuts in the sum as one statement, with a bound index.
residues=[1008,1014,1005,1010,1010,1017,1020,1015,1020,1020,1010,1015]
mean=R(sum(residues),10*len(residues))
case(10,'18 18.2 24','The inner equals sign starts the summation at 1. The twelve readings in (10.1) sum to 1,216.4. The mean is 101.3666… and 300 minus that mean is 198.6333… .',
     len(residues)-12,mean*12-R('1216.4'),rounded(300-mean,'198.633'))
H,N,O=map(R,['0.07321','0.96913','1.10359'])
case(10,'29','Conserve mass across three volumes of hydrogen and one of azote giving two of ammonia. Divide by the final volume. The density is 0.59438.',
     s.solve(2*v*x-3*v*h-v*n,x)[0]-(3*h+n)/2,(3*H+N)/2-R('0.59438'))
case(10,'33','Volume is mass divided by density. Normalize to 100 volumes of azote. The masses and densities in problem 10.1 give 111.53944 volumes of oxygen.',
     rounded(100*(R('55.95')/O)/(R('44.05')/N),'111.53944'))
case(10,'34','Subtract the oxygen mass from 2.265 before taking the mass ratio. The result is 95.02156861… .',
     rounded(100*O/(R('2.265')-O),'95.0216'))
given(10,'38 234 235','Dalton’s hydrogen unit and oxygen weight are premises in the comparison at (10.374). Their ratio is 7. The same mass of hydrogen divided by itself is 1.',
      h/h-1,(7*h)/h-7)
case(10,'46','For equal volumes divide each gas mass by its particle weight. Normalize to 1,000 hydrogen particles. The volume cancels.',
     1000*(v*x/a)/(v*h/b)-1000*(x/a)/(h/b))
case(10,'54','Scale 75 parts of oxygen per 120 to a basis of 100.',100*R(75,120)-R('62.5'))
case(10,'74 74.2 193 220 221','Read the implication as a whole. Under the ideal gas assumption at common positive pressure and temperature, both counts equal pV/(kT) for equal V. This is conditional on the model.',
     s.solve(p*v-n*k*t,n)[0]-s.solve(p*u-n*k*t,n)[0].subs(u,v))
case(10,'91','Use equal particle counts and volumes. Divide the two mass densities and take hydrogen as the mass unit.',(n*x/v)/(n*h/v)-x/h)
case(10,'95','In the isotropic kinetic model one Cartesian component contributes one third of the mean squared speed. Normal wall momentum flux gives pV = nm⟨v²⟩/3. Substitute half m⟨v²⟩ per particle.',
     n*m*(x/3)-R(2,3)*n*(m*x/2))
case(10,'134 135','Two volumes of steam contain 2n particles. The counterfactual whole-oxygen constraint permits only n. For positive n the shortfall is n. The contradiction is intentional.',
     2*v*(n/v)-2*n,2*n-n-n)
case(10,'136 136.2','Divide the total mass of one oxygen and two hydrogens by two. Using the essay’s 15.074 gives 8.537.',
     (x+2)/2-x/2-1,(R('15.074')+2)/2-R('8.537'))
case(10,'138 138.2','Divide the mass of one azote and three hydrogens by two. The printed 13.238 gives 8.119. Using five instead would give 9.119.',
     (R('13.238')+3)/2-R('8.119'),(R('13.238')+5)/2-R('9.119'))
case(10,'144 144.2','Recover the relative mass from 15.074 plus three times 14.156. Multiplication by the hydrogen density gives 4.21264982.',
     (R('15.074')+3*R('14.156'))*H-R('4.21264982'))
case(10,'149 149.2','Divide the combined mass of equal initial volumes by twice one volume. Densities 2.470 and 0.07321 give 1.271605.',
     (x*v+y*v)/(2*v)-(x+y)/2,(R('2.470')+H)/2-R('1.271605'))
oh,nh=R('15.999')/R('1.0080'),R('14.007')/R('1.0080')
case(10,'159 165 166','For diatomic gases the factors of two cancel. The given atomic weights yield 15.8720238… and 13.8958333… .',
     2*x/(2*h)-x/h,rounded(oh,'15.872'),rounded(nh,'13.896'))
case(10,'160 390 391','Use the printed masses 15.074 and 13.238 in the signed relative difference. The unrounded modern denominators give −5.027864% and −4.734033%.',
     100*(x-y)/y-100*(x/y-1),rounded(100*(R('15.074')/oh-1),'-5.03'),rounded(100*(R('13.238')/nh-1),'-4.73'))
given(10,'355 356 357 358 361 362 365','These are the stated inputs to the problems. The mass fractions sum to 100. The three densities reproduce both mass ratios. This checks their use only.',
      R('44.05')+R('55.95')-100,rounded(O/H,'15.0743'),rounded(N/H,'13.2377'))
given(10,'371 372 373','Problem 10.5 supplies the atomic weights. Independently using these values gives 15.872 and 13.896 for the two ratios. The exercise does not derive the weights.',
      rounded(oh,'15.872'),rounded(nh,'13.896'))
given(10,'377','The comma belongs to an ordered pair. The three supplied pairs (2,2), (8,3) and (0,7) give 20, 50 and 42 vertices under 4a + 6b.',
      4*2+6*2-20,4*8+6*3-50,6*7-42)
given(10,'381','The stated 1821 normalization sets oxygen to one. Inverting 0.0624 gives 16.025641… on the hydrogen scale.',rounded(1/R('0.0624'),'16.026'))
case(10,'388 389','At equal counts use the gas densities divided by 0.07321. Recalculated values are 15.0743068… and 13.2376724… .',
     rounded(O/H,'15.0743'),rounded(N/H,'13.2377'))

# Chapter 8. Distinguish measured inputs, model choices and calculated outputs.
mc=R('113.13')*R('0.1100')*70
heat=R('26.58')*180
case(8,'9 289 313','At one horsepower the work rate is 33,000 foot-pounds per minute. Integrating the constant rate for 150 minutes gives 4,950,000 foot-pounds. This assumes a full horsepower.',
     s.integrate(33000,(t,0,150))-4950000)
case(8,'10 45 45.2 45.3 87 111 432 519 538','For the cylinder alone the temperature rise is 130 − 60. Multiply 113.13 by 0.1100 and the rise to get 871.101 pound-degrees.',mc-R('871.101'))
case(8,'12 18 19 46 46.2 65 355','Divide the sum of the heat contributions by 180. For a rise of 150 the multiplier is 5/6. The cylinder alone gives 4.83945.',
     R(150,180)-R(5,6),mc/180-R('4.83945'),(x+y)/180-x/180-y/180)
cs=4590*R('3.5')/(R('1016.125')*147)
case(8,'23 23.2 29 536','Set the heat lost by the metal equal to the heat gained by the water. Divide by metal mass and its temperature drop of 147. The result is 0.107551447… .',
     s.solve(m*c*(t-x)-w*(x-y),c)[0]-w*(x-y)/(m*(t-x)),rounded(cs,'0.107551'))
given(8,'24 25 26 27 28','Substitution of the five experimental inputs in the heat balance gives a rise of 3½ and a drop of 147. The two heats agree at the unrounded capacity.',
      4590*(63-R('59.5'))-cs*R('1016.125')*(210-63))
case(8,'36','On setting both final readings equal, the two heat-balance ratios cancel wherever the denominator is defined.',
     ((x-w)*(t-y)/((y-w)*(t-x))).subs(y,x)-1)
volume=pi*((R('7.75')/2)**2*R('9.8')-(R('3.7')/2)**2*R('7.2'))
case(8,'41 41.2 41.3 537','Subtract the bore cylinder from the outer cylinder using radii of 3.875 and 1.85 inches. The resulting volume is 384.880050… cubic inches.',
     pi*((d/2)**2*l-(b/2)**2*x)-pi*(d*d*l-b*b*x)/4,rounded(volume,'384.88'))
case(8,'53','The first four minutes give a mean loss rate of one degree per minute at a mean excess of 68. This is a finite-difference estimate.',
     R(130-126,4)/(R(130+126,2)-60)-R(1,68))
case(8,'74','Read the left side in the prose. At 480 grains per Troy ounce, 2,303.8 grains gives 4.79958… oz.',rounded(R('2303.8')/480,'4.8'))
work=2*pi*10000*R('0.875')*960/12
case(8,'90 94 99','Multiply circumference by turns and frictional force, then convert inches to feet. The work per unit friction coefficient is 1,400,000π. A ratio of 778 requires a coefficient of 0.15409… .',
     work-1400000*pi,rounded(work,'4398229.7'),rounded(778*mc/work,'0.154'))
given(8,'91 92 93 97','Use 10,000 pounds, 960 turns and an assumed radius of 0.875 inch. Doubling the radius doubles the work. Neither radius is established by this calculation.',
     2*pi*10000*R('1.75')*960/12-2*work)
case(8,'107 110 110.2 110.4 124 137 287 523 541','Convert 26.58 water equivalents at 180 degrees to 4,784.4 pound-degrees. Divide by 150 minutes for 31.896 per minute.',
     heat-R('4784.4'),heat/150-R('31.896'))
case(8,'121 124.2 130 542 543','With nonnegative withdrawals and no renewal the total withdrawn is a lower bound on the initial stock. Any added positive surplus preserves feasibility. Two full runs require 9,568.8 and three cylinder runs 2,613.303.',
     (x+y+z)-x-y-z,2*heat-R('9568.8'),rounded(3*mc,'2613.3'))
weight=2150+R(31,32)
gain=R(3,16)+R(4,1600)-R(1,8)-R(5,1600)
case(8,'146 147 147.4 147.5 474','There are 1,600 divisions per grain. Subtraction gives 99 divisions. Divide 2,150.96875 grains by 0.061875 to obtain a reciprocal denominator of 34,763.13… .',
     weight-R('2150.96875'),gain*1600-99,rounded(weight/gain,'34763'))
case(8,'158','The linear pendulum equation has angular frequency √(g/L). A fractional decrease ε in gravity gives a period ratio (1−ε) raised to −½. Its slope at zero is +½, so the increase is 1.543 seconds per day at ε = 1/28,000.',
     2*pi/s.sqrt(g/l)-2*pi*s.sqrt(l/g),s.diff(1/s.sqrt(1-x),x).subs(x,0)-R(1,2),rounded(R(86400,56000),'1.543'))
case(8,'162','Use the printed reciprocal denominator and weight. The quotient is 0.134002618… grain.',rounded(R('4811.23')/35904,'0.134003'))
given(8,'480','The historical denominator is given as 35,904. Dividing the mass by the rounded gain 0.134 instead gives 35,904.7.',rounded(R('4811.23')/R('.134'),'35904.7'))
given(8,'168 169','The two detection thresholds are assumed fractions. At 4,012.46 grains their limits differ by a factor of 10/7.',
      (R('4012.46')/700000)/(R('4012.46')/1000000)-R(10,7))
case(8,'167 182 551','Solve δ/m = f and divide the millionth-part threshold by the assumed 140 pound-degrees per pound.',
     s.solve(x/m-f,x)[0]-f*m,rounded(R(1000,140),'7.143'))
ice=16*R('.917')*R('62.4')/1728
case(8,'195 195.3 195.4 210 212 212.2 213 213.2','Two slabs of 6 × 2 × ⅔ cubic inches give 16. Water density times relative density gives 0.529822… lb of ice. At 140 and 772 the work is 57,263.19 foot-pounds to two decimals, or 57,260 to tens.',
     2*6*2*R(2,3)-16,rounded(ice,'0.5298'),rounded(140*ice,'74.175'),rounded(140*ice*772/10,'5726'))
given(8,'211 214','The latent heat 140 and metal capacity 0.11 are premises. With the given masses they produce 74.175 and 0.055 pound-degrees respectively.',
     rounded(140*ice,'74.175'),R('0.11')/2-R('0.055'))
case(8,'215 215.3 218','Half a pound at 0.11 gives 0.055 pound-degrees, or 42.46 foot-pounds. Separately, 100 guineas at 21 shillings give 105 pounds at 20 shillings per pound.',
     rounded(R('0.055')*772,'42.5'),100*R(21,20)-105)
case(8,'222 223 224 225 231 231.2 231.3 231.4 231.5 499','Subtract times in minutes. The intervals 12:25 minus 11:30 and 11:39 minus 11:02½ give 55 and 36½. Their ratio is 110/73.',
     60+25-30-55,39-R(5,2)-R(73,2),55/R(73,2)-R(110,73))
slow=900*ln(10)/ln(R(379,361))
given(8,'232 233 234 235 511','The readings 94¾, 90¼ and 94 use an interval of 15 minutes. The log-drop ratio predicts 146.992 seconds.',
     15*60-900,rounded(900*ln(R(379,376))/ln(R(379,361)),'146.992'))
case(8,'247 441 556 557','Use common logarithms. The full slope is 42,589.42… seconds per decade, or 42,590 to tens. Using 0.0211320 also gives 42,589.4 at one decimal.',
     rounded(slow,'42589.4'),rounded(slow/10,'4259'),rounded(900/R('.0211320'),'42589.4'),
     rounded(slow*ln(R(379,376))/ln(10),'147.0'))
case(8,'250','For 86¼ and 82½ separated by 900 seconds the ratio is 23/22. The predicted time to 84 is 535.2 seconds.',
     rounded(900*ln(10)/ln(R(23,22)),'46619.7'),rounded(900*ln(R(345,336))/ln(R(23,22)),'535.2'))
given(8,'254 505','With the normalization 10,000 heat parts the complementary losses 2,985 and 7,015 exhaust the total.',2985+7015-10000)
case(8,'267 267.2 271 271.2 280','Subtract loss at 2,985 parts per 55½ minutes and divide the remainder by the bare-side rate 7,015/55½. The second comparison uses the ratio of rates.',
     (10000-2985*t/R('55.5')).subs(t,R('55.5'))-7015,
     s.solve(x*7015/R('55.5')-p,x)[0]-p*R('55.5')/7015,rounded(R(1995,2370),'0.84177'),
     rounded((8825/R('33.25'))/(8404/R('39.5')),'1.2475'))
given(8,'286 288 314','Use 150 minutes and 26.58 water equivalents. The implied one-horsepower comparison is 1,034.612… foot-pounds per pound-degree.',
      rounded(33000*150/heat,'1034.612'))
case(8,'293 293.2 318 319 320 321 324 331 332 334 338','For positive work and heat, put the difference of ratios over a common denominator. Its numerator is W₁(Qg−Qc) + Qc(W₁−W). Under the stated bounds both terms are nonnegative. Equality requires both gaps to vanish.',
     x/y-u/v-(x*(v-y)+y*(x-u))/(y*v),x*(v-y)+y*(x-u)-x*v+y*u,rounded(4950000/heat,'1034.612'))

# Reassemble sums and endpoint evaluations before checking individual fragments.
case(1,'1079 1079.2','With ρg = p/H₀ and the isothermal exponential profile, integrate from z to infinity. The upper boundary term vanishes for H₀ positive.',
     s.integrate(p/h*exp(-x/h),(x,z,s.oo))-p*exp(-z/h))
case(1,'1110 1110.2 1115 1116 1122 1122.2 1125','Put k = N−j in the layer sum for j from 1 to n. Reversing the order gives N−n through N−1 and exactly n terms. Multiply the sum of reciprocals by H₀.',
     (m-1)-(m-n)+1-n,(h/k).subs(k,m-x)-h/(m-x))
case(1,'1123 1123.2 1127 1127.2','For N > n the logarithms telescope. Write each as ln(k+1) − ln k. The endpoints leave ln N − ln(N−n). Subtract this sum termwise from the height sum.',
     s.expand_log(ln((k+1)/k))-ln(k+1)+ln(k),
     h/k-h*ln(1+1/k)-h*(1/k-ln(1+1/k)))
case(1,'1130 1130.2 1130.3 1133','The consecutive reciprocals cancel. Let a = N−n > 0. The surviving difference is n/[a(a+n)]. Its value at n = N/2 is 1/N before multiplying by H₀.',
     1/a-1/(n+a)-n/(a*(n+a)),(1/(m-n)-1/m).subs(n,m/2)-1/m)
case(1,'44 46 47 48','Assume the original ratios agree and set s₁ = a s₂ and s₃ = a s₄. Subtracting one, reciprocating for a ≠ 1 and cross-dividing all preserve the proportion.',
     (a*x-x)/x-(a*y-y)/y,x/(a*x-x)-y/(a*y-y),a*x/(a*y)-x/y)
case(1,'171 172 175 177','Divide the finite balance by nonzero α. For every admissible increment the difference quotient is −1. The corresponding linear profile has the required endpoint difference.',
     s.solve(a*x-a*y-a*z,y)[0]-x+z,s.diff(c-z,z)+1,(c-x)-(c-y)-(y-x))
case(1,'1497.2','Expand the value at the midpoint. The residual is −η²/4, strictly negative for positive η.',
     x*x/4+(60-x)*x/2-30*x+x*x/4)
case(2,'592','Multiply the four triangular areas with half-length factor.',4*x*(x/2)-2*x*x)
case(17,'3703 3705 3706 3706.2','For a constant coefficient use 1,390/373 over ten degrees. The exponent is 10/373. The complement of exponential survival rounds to 0.026453.',
     s.integrate(R(1390,373),(x,90,100))/1390-R(10,373),rounded(1-exp(-R(10,373)),'0.026453'))
case(17,'3708 3708.2 3709','Integrate 1/(273+t). Its unrounded integral is ln(373/363), so the exponential is exactly 363/373. Using the rounded exponent instead makes this approximate.',
     s.integrate(1/(273+t),(t,90,100))-ln(R(373,363)),rounded(ln(R(373,363)),'0.027176'),exp(-ln(R(373,363)))-R(363,373))
case(15,'848','The antiderivative −k/r tends to zero at infinity. The lower endpoint is positive.',s.integrate(k/r**2,(r,a,s.oo))-k/a)
case(18,'2591','Use the half-line Gaussian integral.',s.integrate(exp(-x*x),(x,0,s.oo))-s.sqrt(pi)/2)
case(20,'2830','Integrate by parts for positive α. The boundary contribution is zero and the remaining integral equals 1/α.',
     s.limit(x*exp(-a*x),x,s.oo),s.integrate(a*x*exp(-a*x),(x,0,s.oo))-1/a)
case(20,'1807.3 1881.2 2573.2','Evaluate the trigonometric primitives at the stated endpoints. The results are 1, 1/3 and 0 respectively.',
     s.integrate(s.sin(x),(x,0,pi/2))-1,s.integrate(s.sin(x)*s.cos(x)**2,(x,0,pi/2))-R(1,3),
     s.integrate(s.sin(x)*s.cos(x)/2,(x,0,pi)))
case(20,'2888','Use the sine addition formula for two half angles.',s.expand_trig(s.sin(2*x))-2*s.sin(x)*s.cos(x))
case(22,'90 2158.2','Expand the double angle. The tangent identity requires nonzero cosine.',
     s.expand_trig(s.sin(2*x))-2*s.sin(x)*s.cos(x),s.trigsimp(2*s.cos(2*x)/(1+s.cos(2*x))-1+s.tan(x)**2))
case(22,'188 190 192 194 197','Put u = c²/α². The radial moments of order j are α^(j+1) Γ((j+1)/2)/2. Dividing by the second moment gives the speed averages and the ratio 3π/8.',
     *(s.integrate(x**j*exp(-(x/a)**2),(x,0,s.oo))-a**(j+1)*s.gamma(R(j+1,2))/2 for j in [2,3,4]),
     (3*a*a/2)/(2*a/s.sqrt(pi))**2-3*pi/8)
case(22,'860','Integrate x² exp(−x) on the positive half-line.',s.integrate(x*x*exp(-x),(x,0,s.oo))-2)
case(24,'733','Apply the sine addition formula.',s.expand_trig(s.sin(2*x))-2*s.sin(x)*s.cos(x))
case(38,'2560','The gamma recurrence gives 4! and the even zeta value gives π⁴/90.',s.gamma(5)*s.zeta(4)-24*pi**4/90)
case(39,'1924','Use u = sin θ and integrate u from 0 to 1.',s.integrate(s.sin(x)*s.cos(x),(x,0,pi/2))-R(1,2))

# Evaluate the full arguments before rounding, including historical common logs.
def log10(value):
    return ln(value)/ln(10)


def number(ch,keys,expression,printed,method):
    value=s.sympify(expression)
    case(ch,keys,method+' Computed value '+str(value.evalf(13))+'.',rounded(value,printed))


number(1,'1911',R('28.4')*(1-exp(-R(1,35))),'0.7999','Integrate the exponential pressure drop over 1,000 ft at scale height 35,000 ft.')
number(1,'1949',30/(60-6+R('3.1496')),'0.52494','Substitute ζ from span 1948.')
number(2,'894.2',pi*21**2*R('14.735')/4,'5103.6','Multiply circular area by pressure.')
number(2,'1793',R(5,6)*(10828+R(1,8)),'9023.44','Apply the fraction to the full mixed number.')
number(2,'298.2',R(5,6)+ln(R(1,6))/6,'0.5347','Take the natural logarithm of one sixth.')
number(3,'204 204.2',1+ln(6)/ln(2),'3.585','Change base two to natural logs.')
number(3,'1335.3',2*ln(2),'1.386','Double the natural log for the hourly rate.')
number(3,'2122.2',ln(R(3,2)),'0.405465','Use the natural logarithm.')
number(4,'92',R(82,30)**R(20,119),'1.184','Retain the exact exponent 20/119.')
case(4,'611 617 1195 1196','Add one to the Julian day number before taking the remainder modulo seven.',
     *[(day+1)%7-index for day,index in [(2451545,6),(2376113,6),(2372331,4),(2365948,5)]])
number(5,'1075.2',pi*R('4.8')**2*R('2.5')/48,'3.770','Convert 2½ inches to feet before multiplying by area.')
number(5,'1116',R('3.182')*R('.357'),'1.14','Multiply the critical value and standard error for the interval half-width.')
case(7,'1059 1060 1061','Subtract the initial signed temperature from the final one for each arrow.',2-(-2)-4,3-2-1,4-3-1)
number(9,'203',R('15.86')-15,'0.86','Use e(182) from the preceding span.')
number(9,'292',30/R('.507'),'59.17','Use the printed 59 degree vapour pressure.')
number(9,'292.2',30/R('.253'),'118.58','Subtract 0.254 from 0.507 first.')
number(9,'452.2',100*R(21,27)/(R(79,64)+R(21,27)),'38.65','Convert each share before normalizing the first to percent.')
number(11,'1540',(R('1005.8')/R('740.5'))**(1/R('1.3748')),'1.2495','Keep the reciprocal exponent at full precision.')
sound=R('279.331')*s.sqrt(1+R('15.9')*R('.00375'))
number(11,'1312',sound,'287.538','Use β = 0.00375 with the quoted reference speed.')
number(11,'1314',sound*s.sqrt(R('1.3748')),'337.1437','Include the capacity correction before rounding.')
number(13,'2094',log10(760),'2.8808','Use common logarithms.')
number(14,'371',R('756.87')+R(10,16)*R('4.90'),'759.9325','Multiply the fractional column correction before adding.')
number(14,'1850',log10(R('10.5537')),'1.0234047','Use a decimal comma and common logarithm.')
number(14,'1852',log10(R('192.83')),'2.2851746','Use a decimal comma and common logarithm.')
number(15,'644.2',R('1779.3')*R('2.302585')*log10(R('10.498')),'4183.46','Use the printed base conversion factor.')
number(17,'2809',1-exp(-R('439.9')/1390),'0.27129','Interpret ε as the exponential base here.')
number(17,'3718.2',1-2**(-R('.05')),'0.03406','Use exponent −1/20.')
number(18,'1712.2',ln(R(3737,2737)),'0.31142','Divide both absolute temperatures before taking the natural logarithm.')
number(18,'2794.2',3*ln(2)/2+ln(3),'2.138','Use natural logarithms.')
number(19,'3448',log10(144),'2.1584','Use the common logarithm.')
number(20,'220',s.sqrt(R(37315,27315)),'1.1688','Read the two ratios separated by the word against independently.')
number(20,'220.2',s.sqrt(R(11,8)),'1.1726','Take the positive root for the historical hot-to-cold ratio.')
number(20,'2114.3',485/s.sqrt(R('1.1056')),'461.26','Use the temperature label only as a label.')
number(22,'53',R(14,3600)/R(11,4000000),'1414.1','Divide the two complete fractions.')
number(24,'751 764.5',(s.asin(R(1,2))-s.asin(R(1,5)))/pi,'0.1026','Use radians before dividing by π.')
number(24,'2726',s.asin(R(1,5)),'0.201358','Use radians.')
number(24,'2735',ln(R(9,10)),'-0.105361','Combine the natural logs to form ln(0.3²/(0.5 × 0.2)).')
number(24,'2743.2',sum(i*ln(i) for i in [R('.7'),R('.05'),R('.25')]),'-0.74603','Sum the three weighted natural logs.')
number(24,'2746',-3*(ln(4*pi/3)+1)/2,'-3.64862','Evaluate at unit volume and temperature.')
number(25,'675',100*R(14148,21380),'66.17','Use the sum 213.80 as denominator.')
number(26,'1783',1-s.sqrt(R(8,27)),'0.456','Take the positive square root before subtracting.')
number(26,'3442.2',ln(R(604653,81021))/2,'1.0050','Use half the natural log of the full ratio.')
number(27,'2490',ln(2),'0.6931','Use natural logarithms.')
number(28,'189',ln(2)/5,'0.1386','Use one fifth of the natural logarithm.')
number(28,'1164',3*ln(2*pi*s.E)/2,'4.256816','Take the natural logarithm of the entire product.')
number(28,'1381',3*ln(R(3,2))/4+ln(R(1,2))/4,'0.13081','Check the coefficient multiplying N.')
number(28,'1468.4',1+2*ln(2)/3,'1.46210','Collect the terms in Nμ.')
number(28,'1468.6 1468.8',5*ln(2)/3,'1.15525','Collect the two multiples of N ln 2.')
number(28,'1754.2',10**(-R('.00264')),'0.993940','Subtract the barred characteristic before exponentiating.')
number(28,'2573.2',10**(-R('.00298')),'0.993162','Take the common antilogarithm.')
case(29,'2651.2','Use ln √3 = (ln 3)/2.',ln(3)/ln(s.sqrt(3))-2)
number(30,'1358',ln(10)/ln(5),'1.43','The common logarithm base cancels.')
number(31,'2416.3',exp(R('2.4')),'11.02','Use the natural exponential.')
number(31,'2601',100000*log10(R(1,365000)),'-556229','Use base ten with the comma marking thousands.')
number(31,'2602',36500000*log10(1-R(1,365000)),'-43.4','Retain full precision in the complement.')
number(32,'1025.2',R('.157')*R('2.5')+R('.843')*3,'2.92','Compute the weighted coefficient of R.')
number(33,'2620',exp(R(13510,14880)),'2.48','Keep the exact exponential argument.')
number(33,'2621',exp(R(16510,14880)),'3.03','Keep the exact exponential argument.')
number(34,'964.2',1/ln(R('1.1')),'10.5','Check the coefficient of ε.')
number(34,'1471',exp(4)/5,'10.92','Here e is the exponential base.')
number(34,'2203',exp(R('.2671')),'1.306','Use the natural exponential.')
number(35,'240',exp(-R(1,2)),'0.607','Use the natural exponential.')
number(35,'481',1-ln(2),'0.307','Use the natural logarithm.')
number(35,'1184 1207 2825.3',ln(4),'1.386','Double the natural log of two.')
number(35,'1205',3*ln(2)/2,'1.040','Use one and a half times the natural log of two.')
number(35,'2827',-ln(4),'-1.386','Take the negative natural logarithm.')
number(35,'2828.2',ln(2),'0.693','Use the natural logarithm.')
number(35,'2831.2',20*ln(2),'13.863','Use twenty times the natural log of two.')
number(35,'2832.2',ln(s.binomial(20,10)),'12.127','Evaluate the binomial coefficient before the natural log.')
number(35,'2833',ln(10*pi)/2,'1.724','Use the lower endpoint of the bound.')
number(35,'2834',ln(R('10.5')*pi)/2,'1.748','Use the upper endpoint of the bound.')
number(36,'524 2323',10**8*pi**2*exp(-20),'2.03','Check the mantissa after scaling by 10⁸.')
number(36,'544',10**328*exp(-754),'3.5','Scale by 10³²⁸ before conversion to avoid binary underflow.')
number(39,'247',2*ln(2),'1.386','Evaluate the coefficient of k.')
number(39,'2776',exp(2)-1,'6.389','Here e denotes the natural base.')

def papin(value):
    return 1-value+value*ln(value)


case(2,'287 288 290','The work fraction decreases on (0,1) because its derivative is ln r. Values at 0.18668230 and 0.18668231 bracket ½. At 0.1867 the fraction is 0.499970309, an approximation.',
     s.diff(papin(r),r)-ln(r),rounded(papin(R('.1867')),'0.5000'))
if not papin(R('.18668230'))>R(1,2)>papin(R('.18668231')):
    raise ArithmeticError('Half-work root')
for ref,ratio,answer in [('290.2',R('.15'),'0.5654'),('290.3',R('.25'),'0.4034'),
                         ('1748',R(1,6),'0.53471'),('1749',R(1,5),'0.47811')]:
    number(2,ref,papin(ratio),answer,'Use the work fraction 1−r+r ln r.')
case(6,'3 4 12 16 17 21 22 23','Under the two mass balances the measured gain u is the second weight minus the first. The remaining contribution is Δm−u. At zero uptake the weights coincide.',
     s.solve(y-x-u,y)[0].subs(u,0)-x,s.solve(m-u-a,a)[0].subs(u,y-x)-(m-y+x))
reading=m-r*v
case(6,'30 31 32 33','Subtract the two apparent weights M−ρV at the same air density. At fixed mass the volume derivative is −ρ. At fixed volume the density derivative is −V. Each is negative for positive inputs.',
     (y-r*b)-(x-r*a)-(y-x-r*(b-a)),s.diff(reading,v)+r,s.diff(reading,r)+v)
case(6,'343','If water weighs dₐ times as much per unit volume as air and the test gas weighs dᵥ times as much as air, its water-relative density is dᵥ/dₐ. Multiply by the gas volume in water-grain measures.',
     (n*v/a)*b-n*v*(b/a))
case(21,'16 50','At equal numbers per volume, dividing densities gives the mass ratio. Normalizing molecular hydrogen to 2 doubles the relative density.',
     (n*x/v)/(n*h/v)-x/h,(x/h).subs(h,2)*2-x)
given(21,'308','The printed product 161.19 is an input. With the allowed range 38 to 42, four is the only possible integer divisor.',
      s.ceiling(R('161.19')/42)-4,s.floor(R('161.19')/38)-4)
case(23,'135 135.2 136','Normalize the isotropic three-dimensional Gaussian. Weight its radial density by speed. The cubic moment integral is 2σ⁴, giving mean speed σ√(8/π).',
     s.integrate(x**3*exp(-x**2/(2*a**2)),(x,0,s.oo))-2*a**4,
     4*pi*(2*pi*a**2)**(-R(3,2))*2*a**4-a*s.sqrt(8/pi))
case(37,'188 189 190 191','For a displacement with zero boundary contribution use δn = −(nδx)′. Integrating by parts gives the energy term with K = −U′ and the entropy term from −kn ln n. The coefficient of an arbitrary displacement in δE−TδS must vanish.',
     s.diff(-k*n*ln(n),n,2)*n+k,(-x*n-t*(-k*y)).subs(y,x*n/(k*t)))
ammonia=R(325,1000)/R('0.00012')
temperature=R(7,4)*log10(t)+R('1.3')-2625/t
res=temperature-log10(ammonia)
case(38,'2475 2475.2 2476 2478 2479 2480 2481 2482','The concentration ratio reduces to 8125/3. The common log is 3.432702115… . The residual increases for T > 0. Evaluations at 850, 900, 871 and 872 K give −0.0945, +0.1206, −0.0014 and +0.0029. The root lies between 871.25 and 871.35 K.',
     ammonia-R(8125,3),rounded(log10(ammonia),'3.4327'),
     s.diff(res,t)-R(7,4)/(t*ln(10))-2625/t**2,
     *(rounded(res.subs(t,temp),display) for temp,display in [(850,'-0.0945'),(900,'0.1206'),(871,'-0.0014'),(872,'0.0029')]))
if not res.subs(t,R('871.25')).evalf()<0<res.subs(t,R('871.35')).evalf():
    raise ArithmeticError('Ammonia root bracket')
at893=temperature.subs(t,893)
case(38,'2483 2484','At 893 K the equation gives 3.52446… . Divide 0.325 by the corresponding power of ten to obtain 0.97 × 10⁻⁴ to the stated precision.',
     rounded(at893,'3.5245'),rounded(3250*10**(-at893),'0.97'))
case(1,'1111 1112 1113','For the stated example, sum reciprocals from 500 to 999 exactly, then multiply by 35,000. The height is 24,277.66007… ft.',
     rounded(35000*sum(R(1,j) for j in range(500,1000)),'24277.7'))


def discrepancy(ch,key,expr,source,reason):
    if abs(expr-R(source))<=R(1,2*10**len(source.partition('.')[2])):
        raise ArithmeticError(key)
    cases[ch,*map(int,key.split('.'))]=('historical',reason+f' Computed {expr.evalf(13)}. Printed {source}.')


discrepancy(11,'1081.2',s.sqrt(R('9.80875')*R('.76')*R('10466.82')),'279.331','Direct multiplication and positive square root using the printed constants.')
discrepancy(14,'1851.1',log10(R('152.568')),'2.1834636','The common logarithm agrees with the chapter’s correction at the seventh decimal.')
discrepancy(15,'635.2',R('3648.7')*R('2.302585')*log10(R('21.654')),'11220.2','Use the common log and the quoted conversion factor.')
discrepancy(19,'562.3',1398*ln(R(4125,3125)),'402.624','The hyperbolic logarithm means the natural log. The chapter independently identifies the factor 0.288 used in the print.')
discrepancy(20,'904.2',s.sqrt(14831712/R('395.938'))*(32+R(1,6)),'6225','The printed whole number truncates the reconstructed speed.')
case(12,'94 95 95.2 95.3 97 98 101 102 103 104','At constant cross section eliminate V₂ using H₁/V₁ = H₂/V₂. Divide the relative increase by 100 degrees. Since Hᵢ = r−sᵢ, the reciprocal is 100(r−s₁)/(s₁−s₂). Assume distinct levels.',
     s.solve(a/v-b/x,x)[0]-v*b/a,(v*b/a-v)/(v*t)-(b-a)/(a*t),
     (100*a/(b-a)).subs({a:r-x,b:r-y})-100*(r-x)/(x-y))
case(12,'1033 1040 1040.2 1044','At fixed wavelength divide the two squared speeds. The common factors g and h cancel. Use D′ = ρD and isolate k′.',
     (x/l)/(v/l)-x/v,(b*g*h*(1+c*u)/(r*d))/(k*g*h*(1+c*t)/d)-b*(1+c*u)/(r*k*(1+c*t)),
     s.solve(y-b*(1+c*u)/(r*k*(1+c*t)),b)[0]-k*r*y*(1+c*t)/(1+c*u))
case(12,'1102.2','Divide both terms by the volume heat capacity, using k = cₚ/cᵥ.',(x-y)/y-(x/y-1))
F=s.Function('F')
case(16,'41 43 45 46 47 48','Read each two-argument function as a whole. Taking the zero reference in the additive relation gives the potential difference. Setting the endpoints equal gives zero.',
     (F(x)-F(y))+(F(y)-F(z))-(F(x)-F(z)),(F(x)-F(y)).subs(y,x))
case(16,'60 60.2 61 62 115 115.2 115.3 121','Normalize at 100 degrees. The 100th sum 435.695 divided by 100 gives 4.35695. Dividing a reading by this scale gives 100 times its fraction of the reference.',
     R('435.695')/100-R('4.35695'),rounded(R('4.35695'),'4.357'),x/R('4.35695')-100*x/R('435.695'))
case(16,'522 524','Subtract the two state equations. The cross term has positive sign. For the first-order formula scale both increments by the same small parameter and keep the linear coefficient.',
     p*v-(p-w)*(v+f)-(v*w-p*f+w*f),s.diff(p*v-(p-x*w)*(v+x*f),x).subs(x,0)-v*w+p*f)
if {i for i,_,_ in cases}!=set(range(1,40)):
    raise ArithmeticError('Missing chapter checks')

# Reduce mixed units to their smallest common unit before comparing.
case(1,'993.3','Twelve inches per foot.',420000-12*35000)
given(1,'1211 1211.2 1211.3','The stated apothecaries’ weights imply eight drachms per ounce and three scruples per drachm.',480-8*60,60-3*20)
case(1,'1223','Combine the grain terms separately.',18-3+9-24)
case(2,'551.2 598 598.2','In pence, 504 is 42 shillings. The scaled amount is 382½ pence, then 442½ after adding five shillings.',
     504-42*12,R('25.5')*15-(31*12+R('10.5')),R('25.5')*15+60-(36*12+R('10.5')))
for keys,scale,first,second,den in [('1051 1051.2 1051.3',16,'10.1875','14.8125','14.81'),
                                   ('1051.4 1051.5 1051.6',256,'10.0117','14.0508','14.05')]:
    case(2,keys,f'Use {scale} subdivisions per pound. The reciprocal uses the second mass rounded to hundredths.',
         rounded(10+R(3,scale),first),rounded(14+R(13,scale),second),rounded(14+R(13,scale),den))
number(2,'1396.2',R(6450,60),'107.5','Divide by seconds per minute.')
number(2,'1396.4',R('61.26')/16,'3.83','Divide by ounces per pound.')
number(2,'1396.8',R('264.7')*15,'3970.5','The quoted integer is a half-unit below the product.')
number(2,'1396.10',9+R(6,16),'9.375','Convert six ounces to pounds.')
number(2,'1396.13',R('9.375')*135,'1265.6','The same product rounds to 1266 at unit precision.')
case(2,'1446 1446.2 1446.3','Divide the work per minute by 32,000 and multiply the unrounded 10.752 by five.',
     32*112*6*16-344064,R(344064,32000)-R('10.752'),5*R('10.752')-R('53.76'))
case(3,'278 278.2','The slope is 172/23 lines per degree. Carry twelve lines into one inch.',
     258/R('34.5')-7-R(11,23),51*12+6+2*R(172,23)-52*12-8-R(22,23))
number(3,'650',4480*ln(2),'3105','Use a natural logarithm.')
given(5,'410 410.2 410.4','Combining the stated factors gives 576 grains per once and 9,216 per livre.',72*8-576,576*16-9216)
case(6,'230 230.3 230.4','Subtract the masses, convert at 72 grains per gros and divide by the initial mass for the percentage.',
     R('2187.56')-R('2089.01')-72-R('26.55'),rounded(9855/R('2187.56'),'4.51'))
number(6,'426.2',R('290.6')/72,'4.04','Use 72 grains per gros.')
case(7,'756 756.2','Both arithmetic endpoints use a 1,096-day base. This checks the endpoints only.',3*365+1-90-1006,3*365+1+305-1401)
number(9,'66 837',50*(1-exp(-R(1,50))),'0.990','Evaluate the exponential before rounding.')
number(11,'1038',R('174.901')*R('1.949036'),'340.888','Use metres per toise from span 1066.')
number(11,'1066',R('173.01')*R('1.949036'),'337.203','Convert toises to metres.')
case(15,'349','Double eighteen ounces, then convert to pounds.',2*R(18,16)-R('2.25'))
number(17,'235.4',R('381.64')/R('0.3048'),'1252','Convert metres to feet.')
number(17,'235.5',1252*R(5,9),'695.6','Scale the printed whole feet by the interval ratio.')
number(20,'591',2244*R('0.3048'),'683.97','Convert feet to metres.')
case(23,'396','Multiply speed by elapsed time in seconds.',50000*2*R(10)**-10-R(10)**-5)
number(23,'1018',R('0.001')/R('18.015')*R('6.02214076')*10**4,'3.34','Compute the count in units of 10¹⁹ molecules.')
case(23,'1295','Invert the cubed length to obtain the density factor.',64000000*4000**3-R('4.096')*10**18)

def days(start,end):
    return (date(*end)-date(*start)).days

case(5,'371','Add seven calendar years and three months to reach February 13, then one day.',days((1766,11,13),(1774,2,14))-2650)
case(13,'991 992 993 994','June has 30 days. Count elapsed days across June and July.',14-12-2,30-14+26-42,30-12+26-44,28-26-2)
case(14,'179 179.2 179.3','All dates follow February so leap years do not affect the differences.',days((2000,4,12),(2000,11,25))-227,days((2000,11,25),(2000,12,13))-18,227+18-245)
case(18,'2396','Include the leap day of 1852.',days((1851,4,17),(1854,5,1))-1110,3*365+1+14-1110)
case(19,'276','Count elapsed days in June.',9-2-7)
case(24,'108 108.2','Subtract Gregorian calendar dates, excluding the starting day.',days((1873,9,25),(1874,4,9))-196,days((1867,12,11),(1874,4,9))-2311)

# Differentials are independent increments, never a common factor d.
ds,dt,dp,dv,du,extra=s.symbols('ds dt dp dv du extra')
def differential(expr):
    return sum(s.diff(expr,name)*increment for name,increment in
               [(x,ds),(t,dt),(p,dp),(v,dv),(u,du)])

base=t*ds-p*dv
def transform(expr,work=0):
    return differential(expr).subs(du,base+work)

for ch,keys in [(27,'81 86 208 869'),(31,'1014')]:
    case(ch,keys,'For reversible heat T dS and work p dV done by a simple closed system, the first law gives the displayed differential.',
         (t*ds-p*dv)-base,transform(u+p*v)-t*ds-v*dp)
case(27,'208.2 208.3 208.4','Differentiate U+pV, U−TS and U−TS+pV with independent increments and substitute the first law.',
     transform(u+p*v)-t*ds-v*dp,transform(u-t*x)+x*dt+p*dv,transform(u-t*x+p*v)+x*dt-v*dp)
case(27,'1550','Use the product rule with independent pressure and volume increments.',differential(p*v)-p*dv-v*dp)
case(27,'1552 1552.2 1552.3 1552.4 1552.5 1552.6','The extra work term B enters through dU with coefficient one. The product rules cancel T dS in dF and dG and cancel p dV in dH and dG.',
     transform(u-t*x,extra)+x*dt+p*dv-extra,transform(u+p*v,extra)-t*ds-v*dp-extra,
     transform(u-t*x+p*v,extra)+x*dt-v*dp-extra)
case(27,'875','At coexistence both phases have equal specific Gibbs energy at the same T and p. Subtract their values of u−Ts+pv and solve for the energy jump.',
     s.solve(du-t*ds+p*dv,du)[0]-t*ds+p*dv)
case(27,'1895 1910','Apply the product rule to F=U−TS for either a differential or a first variation.',
     differential(u-t*x)-du+t*ds+x*dt)
case(27,'1912','Substitute dU=T dS+U_X dX into the product rule for dF.',
     differential(u-t*x).subs(du,t*ds+a*b)+x*dt-a*b)
case(31,'1014.2','Substitute the first law in the differential of U−TS.',transform(u-t*x)+x*dt+p*dv)
case(2,'824','Defining x as V/V₀ and holding V₀ fixed gives the Jacobian V₀.',s.solve(x-v/a,v)[0]-a*x,s.diff(a*x,x)-a)
case(19,'316 323','The proportionality implies the stated differential for constant k. Recovering it by integration also requires a common zero.',s.diff(k*x,x)-k,(k*x).subs(x,0))
case(20,'2252','Differentiate the preceding heat expression at fixed q, c and A.',s.diff(q*c*t/a,t)-q*c/a)
case(26,'2748','Invert the reduced volume definition and check the Jacobian at fixed critical volume.',s.solve(x-v/a,v)[0]-a*x,s.diff(a*x,x)-a)
case(28,'1581 1583','For isotropic motion, a third of the summed squared speed enters the normal momentum flux. Kinetic energy has the factor ½. Differentiate at fixed P.',
     m*w**2/3-R(2,3)*(m*w**2/2),s.diff(R(3,2)*p*v,v)*R(2,3)-p)
case(33,'693 696','At fixed temperatures, solve the invariant for wavelength and differentiate with respect to the reference wavelength.',s.solve(t*x-a*y,x)[0]-a*y/t,s.diff(a*y/t,y)-a/t)
given(33,'1907 1911','The ten-resonator example scales both energy and its small increment by ten, leaving the relative increment unchanged.',10*R('-0.001')-R('-0.01'))
case(36,'309','Interval widths are positive. The signed derivative of a/λ is −a/λ². Multiply its magnitude by 2le/a.',2*l*h/a*abs(s.diff(a/x,x))-2*l*h/x**2)
case(36,'1589 1591','Invert the wave relation. The wavelength density is the frequency density times the absolute derivative of c/λ, evaluated at λ=c/ν.',s.solve(x*f-c,x)[0]-c/f,abs(s.diff(c/x,x)).subs(x,c/f)-f**2/c)
case(37,'434 435','Integrate the constant mean-square growth rate 2D_F with zero initial displacement.',s.integrate(2*a,(x,0,t))-2*a*t,(2*a*t).subs(t,0))

case(4,'60 60.2','Use radius d/2. Divide the lateral area and two circular ends by the cylinder volume.',
     (2*pi*(d/2)*l+2*pi*(d/2)**2)/(pi*(d/2)**2*l)-4/d-2/l)
case(13,'1182 1182.2','For a nonzero temperature change, equating the two expressions for the increment gives the denominator CR. This tests the rearrangement.',
     s.solve(r*dt/z-dt/c,z)[0]-c*r)
case(13,'1497 1499 1499.2 1499.3 1500','Write T_p=a and T_v=b. On the isotherm dp=−b dv/a. Use C=a Q_v−b Q_p, then invert the fixed-pressure derivative locally for b≠0.',
     (x*dv+y*dp).subs(dp,-b*dv/a)-dv*(x-y*b/a),
     dv*(x-y*b/a)-dv*(a*x-b*y)/a,
     (dv*c/a+dp*c/b).subs(dp,-b*dv/a),
     s.solve(dt-b*dv,dv)[0].diff(dt)-1/b)
case(13,'1668','Apply the product rule to pv=Rt with constant R.',differential(p*v-r*t)-p*dv-v*dp+r*dt)
case(16,'565 566.2','For an isothermal ideal gas the internal energy change vanishes. Equate J dq to work and substitute the isothermal pressure law.',
     s.solve(a*x-p*dv,x)[0]-p*dv/a,(p*v/a).subs(p,b*c*(1+h*t)/v)-b*c*(1+h*t)/a)
case(16,'748','At fixed temperature extract the coefficient of dv from dq=(E p₀ v₀/μ) dv/v and multiply by v.',v*s.diff(a*b*c*dv/(m*v),dv)-a*b*c/m)
case(17,'1296','Substitute l_v=RC/v in the denominator and cancel the nonzero volume step.',r*dv*dt/v/(r*c*dv/v)-dt/c)
case(17,'2204 2220','The differential equations are equivalent for nonzero J and q. Differentiate the constant-μ solution as a check.',
     s.solve(a*x-q*m*dt,x)[0]/q-m*dt/a,s.diff(q*exp(m*t/a),t)-q*exp(m*t/a)*m/a)
case(19,'3282 3286','Solve pv=Rτ for pressure. Substitute it in dH=k dτ+p dv and divide through by τ.',
     s.solve(p*v-r*t,p)[0]-r*t/v,((k*dt+p*dv)/t).subs(p,r*t/v)-k*dt/t-r*dv/v)
case(27,'1906 1908 1909','At fixed T and X stationarity of U−TS in S gives U_S=T. Positive curvature of U in S is unchanged.',
     s.diff(s.Function('U')(x,y)-t*x,x)-s.diff(s.Function('U')(x,y),x)+t,
     s.diff(-t*x,x,2))
case(34,'1616 1617 1618','With three equal component contributions RT/m, the mass cancels from the weighted mean kinetic energy.',
     sum([r*t/m]*3)-3*r*t/m,w*m*(3*r*t/m)/2-R(3,2)*w*r*t)

# Rejoin text labels, interval endpoints and amounts split by units.
number(1,'526.4',R(1,7),'0.1429','Evaluate the shortfall in inches.')
case(1,'560.3 1578.5','At AA=12 subtract the mixed numbers in sixteenths.',117*16+9-116*16-8-17)
case(1,'861 861.3','Compute both readings in sixteenths, retaining the text and table alternatives.',29*16+5*16+2-34*16-2,29*16+5*16+3-34*16-3)
case(1,'993.2 1061.4','Use the stated density ratio of 14,000 and twelve inches per foot.',14000*30-420000,420000-35000*12)
number(1,'1236',100*R(3,640),'0.469','Convert the lower endpoint to percent.')
number(1,'1236.3',100*R(3,1285),'0.233','Convert the lower endpoint to percent.')
case(2,'65.2','Multiply by the stated load per unit area.',14*72*55-24*2310)
case(2,'161.2','Four fifths of 300 exceeds 200 by 40.',300*R(4,5)-240,240-200-40)
case(2,'544.2','A pound contains 240 pence. Six shillings and eight pence give the remaining third.',R(100,3)*240-33*240-6*12-8)
case(2,'586','Use the preceding 38/8 as the left factor.',R(38,8)*14-66-R(1,2))
case(2,'635','Convert a right angle to radians.',s.sin(pi/2)-1)
case(2,'693 693.2 693.3','Subtract cylinder volumes, then apply the historical approximation 22/7 to π.',(6**2-4**2)*12*pi-240*pi,240*R(22,7)-754-R(2,7))
case(2,'856.2','Convert the mixed number to halves. The quotient exceeds 4/3 by 11/48.',R(125,2)/40-R(25,16),R(25,16)-R(4,3)-R(11,48))
case(2,'1032','Division by the larger positive denominator gives the lower endpoint. Both endpoints round to tenths.',
     rounded(509856/(R('5.5')*R('38.2')),'2426.7'),rounded(509856/(R('4.5')*R('38.2')),'2966.0'))
case(2,'1352 1352.2','Divide each bound by six hours, then recover the upper daily saving.',R(2,6)-R(1,3),R(3,6)-R(1,2),R(1,2)*6-3)
number(2,'1429.2',R('73.45')*R('17.52'),'1286.8','The product rounds to 1287 at unit precision.')
number(2,'1435',R(76800,3861),'19.89','The historical phrase uses only the integer part.')
case(2,'1435.3','Read the decimal comma and remove the trailing zero.',R('4.460')-R('4.46'))
case(2,'1441 1441.3','Multiply load by vertical speed, then scale to five men.',640*10-6400,6400*5-32000)
number(3,'75.2',R(3,64)*(10000*R(15,13)-10000),'72.115','Use the unrounded volume in (3.4).')
number(3,'75.4',R(3,64)*(11538-10000),'72.094','Use the integer volume in (3.4).')
case(3,'655','Expand logarithms of powers of two.',ln(4)-2*ln(2),ln(8)-3*ln(2))
case(3,'838','Compare the three positive square roots.',rounded(s.sqrt(6),'2.4495'),s.sqrt(4)-2,rounded(s.sqrt(3),'1.7321'))
case(3,'1335.2','Divide the logarithm by half an hour.',ln(2)/R('0.5')-2*ln(2))
case(3,'1822 1822.2','Count completed birthdays on 26 November. A 27 November birthday is still a day away.',1799-1728-1-70,1799-1728-71)
case(3,'1823','From 26 April 1710 to 26 January 1790 is 957 months. The remaining ten days do not make another month.',(1790-1710)*12+1-4-79*12-9,days((1790,1,26),(1790,2,5))-10)
case(4,'198.2','Double both terms of the ratio.',R('16.5')/R('9.5')-R(33,19))
case(4,'610','Convert the Gregorian ordinal of 1 January 2000 to the noon Julian day number.',date(2000,1,1).toordinal()+1721425-2451545)
case(5,'357.2','Divide grains by cubic pouces.',R(5,2)/R(15,4)-R(2,3))
number(5,'737.3',R(9,13),'0.6923','Divide the mass by volume.')
case(5,'777.3','The ratio of masses in the same units is dimensionless.',R(50,1)-50)
case(6,'477.5 477.6','Sum fifths and scale both terms by 5/4.',R(28,5)+R(12,5)-8,R(28,5)*R(5,4)-7,R(12,5)*R(5,4)-3,7+3-10)
number(7,'263.3',R('5.0147'),'5','Check the nearest whole unit.')
case(7,'746.3','Subtract calendar years.',1784-1781-3)
case(7,'758','Sum sixteen years with four leap days and a further 128 days.',16*365+4+31+28+31+30+8-5972)
case(7,'1062','Subtract the starting reading.',R('4.5')-4-R(1,2))
number(9,'222',100*(R('137.67')-R('137.28'))/R('137.28'),'0.3','Percent relative to the smaller value.')
number(9,'222.2',100*(R('58.5')-R('57.31'))/R('57.31'),'2.1','Percent relative to the smaller value.')
case(9,'373.4 373.6','The reciprocal denominators have repeating thirds.',R(640,3)-213-R(1,3),R(800,3)-266-R(2,3))
case(9,'434 434.2','Subtract Gregorian dates across the year boundary and within 1803.',days((1802,11,12),(1803,1,28))-77,days((1803,1,28),(1803,10,21))-266)
number(11,'244',R('337.18')-R('282.42'),'54.76','Subtract speeds in metres per second.')
number(11,'1037.5',R('9549.6')/R('54.6'),'174.901','Divide distance by the time.')
number(11,'1301.2',R('16.3644')/(R('16.3644')-R('4.4409')),'1.37245','Use the full difference before division.')
number(13,'68.2',56*10**6*R('0.3048')/88,'193963.6','Convert feet to metres and divide by fuel mass.')
number(13,'69',30*10**6*R('0.3048')/88,'103909.1','Convert feet to metres and divide by fuel mass.')
number(13,'74.3',pi/4*R('1.143')**2*R('2.1336'),'2.189','Use the volume of a circular cylinder.')
number(13,'117',R(591*10**6,4250),'139058.8','Divide work by fuel mass.')
case(13,'462.2','Divide each summand by 1/116.',1+R(116,267)-R(383,267))
case(13,'2140','Adding a decimal zero leaves the value unchanged.',R('2.7')-R('2.70'))
number(13,'2189.2',R('29.993')*383/116/R('0.267'),'370.89','Cancel the common divisor 267.')
case(14,'166.3','Compare the reciprocal with 273.15 on a percentage basis.',rounded(1/R('0.00375'),'266.67'),rounded(100*(1/R('0.00375')/R('273.15')-1),'-2.37'))
cosine=s.cos(2*pi*(48+R(50,60)+R(14,3600))/180)
number(14,'421',R('1.293187')/(1-R('0.002837')*cosine),'1.292697','Keep the full cosine from span 422.')
number(14,'422',cosine,'-0.13354','Convert degrees, minutes and seconds to radians before doubling.')
number(14,'507.3',R('1.0976')/R('0.003665'),'299.482','Use the rounded volume as specified.')
pressure_limit=10**R('6.2640348')
case(14,'1346 1346.2','The antilogarithm is 1,836,685.51099… mm. Round up to 1,836,686 mm. Dividing the unrounded value by 760 gives 2416.7 atmospheres.',
     rounded(pressure_limit,'1836686'),rounded(pressure_limit/760,'2416.7'))
case(14,'1555','Only the characteristic is negative in the barred logarithm.',-3+R('0.0435120')+R('2.956488'))
number(14,'1821.2',10**R('2.8222695'),'664.16','Take the common antilogarithm.')
number(14,'1862',10**R('-0.6229640'),'0.23825','Use the negative common logarithm.')
case(15,'335','Convert twelve ounces to three quarters of a pound before doubling.',2*(3+R(12,16))-R('7.5'))

number(11,'440',R('337.18')/R('282.42')-1,'0.1939','Restore the quotient immediately before the inline TeX.')
with (Path(__file__).parent/'ch16/step6-checks/account/table1.csv').open() as stream:
    increments={int(row['n']):R(row['mu']) for row in csv.DictReader(stream)}

def account(first,last):
    return sum(increments[i] for i in range(first+1,last+1))

for keys,first,last,printed in [('232 393 688',0,100,'435.695'),('242',40,120,'322.547'),
                                ('395 797',40,120,'322.55'),('686',0,140,'582.981'),
                                ('687',0,30,'143.058'),('721',30,121,'371.39'),('722',30,131,'407.76')]:
    number(16,keys,account(first,last),printed,f'Sum Table I rows {first+1} through {last} directly.')
case(16,'647','Sum rows 31 through 140 of Table I and compare with the difference of the cumulative readings.',
     account(30,140)-R('582.981')+R('143.058'))
number(16,'881.2',R('.00000355')*2120,'0.0075','Read the leading dots as decimal marks.')
case(16,'1087','Multiply by the interval ratio before rounding to whole units.',772*R('1.8')-R('1389.6'),rounded(R('1389.6'),'1390'))
number(17,'231.5',7990/R('274.6')/R('0.4'),'72.74','Divide by both printed factors.')
number(17,'1430',log10(R('1.0486')),'0.02061','Use the common logarithm.')
case(17,'2311.2','Multiply the full mixed number by 9/5.',(772+R(2,9))*R(9,5)-1390)
for key,factor,printed in [('2325','772.123','1389.82'),('3391','772.692','1390.85'),('3399','772.12','1389.82')]:
    number(17,key,R(factor)*R(9,5),printed,'Carry the preceding factor '+factor+' into the interval conversion.')
case(17,'3748.2','Read the commas as decimal marks. The result is negative.',R('83.265')-R('606.5')+R('523.235'))
case(18,'2269.2','Reduce to twelfths. The residual heat ratio is positive.',R(100,300)-R(100,400)-R(1,12))
case(19,'523.3','The repeating block 24 gives 24/99.',100/R('412.5')-R(24,99))
for key in ('1142.2','1225.2'):
    discrepancy(19,key,R('286.38')-R('228.3'),'38.08','The historical subtraction is low by 20 calories, as the chapter explains.')
for key in ('1144.1','1272.2'):
    discrepancy(19,key,R('127.96')-R('106.81'),'21.5','The printed difference is high by 0.35 calories. Retain the quotation.')
for keys,start,end,printed in [('1142 1225','286.38','228.3','58.08'),('1272','127.96','106.81','21.15'),
        ('1201 1201.2','228.16','187.82','40.34'),('1218 1218.2','268.61','228.35','40.26'),
        ('1254 1254.2','214.88','182.75','32.13'),('1297 1297.2','152.23','129.65','22.58')]:
    number(19,keys,R(start)-R(end),printed,'Subtract with the decimal comma restored across the calorie label.')
condensed=R('372.85')/R('536.5')*(R('464.3')/R('472.85')+R('1.026')*ln(R(47285,37285)))
number(19,'1501',condensed,'0.85182','Use the natural logarithm and compare with the book’s recalculation.')
discrepancy(19,'1501.2',condensed,'0.85165','The printed mass is lower by approximately 0.00017 kg.')
case(19,'1514','Subtract the historical printed value, retaining the unit before the decimal comma.',1-R('0.85165')-R('0.14835'))
case(19,'2674.2','The recurring decimal is 11/30.',R('1.1')/3-R(11,30))
number(19,'3743',1980000/R('0.123')/100000,'161','Round in units of one hundred thousand.')
number(19,'3745',16100000/R('2.97')/10000,'542','Round in units of ten thousand.')
case(20,'633.3','The sum exceeds 520 by one.',60+461-521,521-520-1)
number(20,'648',R('14.722')*144,'2120','Use the preceding pressure per square inch.')
number(20,'720',R(2244**2,156593),'32.157','Divide squared speed by the stated height.')
number(20,'720.5',R(156593,480),'326.2','The reconstructed quotient differs from the quoted 328.')
number(20,'890.2',R('12.309')*(32+R(1,6)),'395.9395','Use the whole mixed factor before comparing with the print.')
number(20,'1066',R('781.45')/519,'1.5057','The chapter distinguishes the recalculation from the quoted 1.5157.')
number(20,'2998 2999 3000.4',exp(-10),'0.000045','Evaluate the exponential at six decimal places.')
number(20,'3012 3704',exp(-10),'0.0000454','Evaluate the exponential at seven decimal places.')
number(21,'284.2',R('24.9434')/R('4.184'),'5.9616','Convert joules to calories.')
given(21,'413 413.2 413.5 413.6','The two oxygen conventions use 8 and 16 for the same carbon reference 12. Doubling the first gives the second.',2*8-16,12+2*8-28)
case(21,'366 366.2 413.3 413.4 413.7 413.8','Use oxygen weight 8 in the raised-index convention and 16 with modern subscripts.',12+2*8-28,12+4*8-44,12+16-28,12+2*16-44)
case(21,'420 420.2','Compute elapsed days directly from the Gregorian dates, including leap day in 1860.',
     days((1858,3,12),(1860,9,3))-906,days((1858,3,12),(1860,9,5))-908,298+608-906,298+610-908)
number(22,'26',18060*R('0.0254'),'458.7','Use 18,060 inches from the preceding span.')
case(22,'1268','For positive sine value x use the base change formula and the logarithm of a product.',ln(10)*(log10(2)+log10(x))-s.expand_log(ln(2*x)))
case(23,'68','There are one million cubic centimetres to a cubic metre.',R('2.68678')*10**25/100**3-R('2.68678')*10**19)
case(23,'337','Cube the claimed positive length in millimetres.',(R(10)**-5)**3-R(10)**-15)
number(23,'408',25*10**6/(R(4,3)*pi*R(10)**-15)/10**21,'5.97','Divide by sphere volume in units giving a result in 10²¹.')
case(24,'764.4','For uniform phase the two ascending and descending arcs contribute equally. Integrate the normalized density between the two heights.',
     s.integrate(1/(pi*s.sqrt(1-x**2)),(x,R(1,5),R(1,2)))-(s.asin(R(1,2))-s.asin(R(1,5)))/pi)
number(24,'2722',exp(-R('1.05')),'0.349938','Evaluate the negative exponential.')
number(24,'2723',exp(R('1.05')),'2.857651','Evaluate the positive exponential.')
case(24,'2725','Use the principal branch.',s.asin(R(1,2))-pi/6)
case(25,'168','Count unordered pairs within seven groups and among all 56 items.',7*s.binomial(8,2)-196,s.binomial(56,2)-1540)
case(25,'221 221.2 221.3 221.5','Join the two lines of the sum. Remove four entries and add one symbol.',2+7+12+19+15+11-66,66-4-62,62+1-63)
case(25,'261','Cancel the three repeated pairs.',s.factorial(7)/s.factorial(2)**3-630)
case(25,'302','Multiply first and then round to tenths.',R('.062')*408-R('25.296'),rounded(R('25.296'),'25.3'))
case(25,'412.2 412.4','Use the repeating thirds after integer division.',R(205,3)-68-R(1,3),R(215,3)-71-R(2,3))
for chapter,keys,total,take,result in [(28,'523',90,5,43949268),(28,'696.2',13,6,1716),(28,'1077',31,12,141120525),
        (28,'2467',9,3,84),(34,'786 2226',6,4,15),(35,'2832',20,10,184756),(36,'2335.2',6,4,15)]:
    case(chapter,keys,f'Choose {take} of {total}. The factorial quotient is {result}.',
         s.factorial(total)/s.factorial(take)/s.factorial(total-take)-result)
case(28,'562','Replace the repeating decimal by 25/3.',R(3,4)*10/R('0.9')-R(25,3))
case(28,'698','Cancel factorials for repeated groups of sizes 3, 2, 1 and 1.',s.factorial(7)/s.factorial(3)/2-420)
case(28,'876 2510','Interpret the endpoint by continuity from positive x.',s.limit(x*ln(x),x,0,dir='+'))
case(28,'1076','Divide permutations by within-group permutations.',s.factorial(13)/s.factorial(5)/s.factorial(3)/s.factorial(2)-4324320)
case(28,'1586.4','The exact quotient is 250/51. Its first five decimal places are 90196.',2/(R('1.408')-1)-R(250,51),s.floor(R(250,51)*10**5)-490196)
case(29,'142','Balance arsenic and hydrogen atoms separately.',4-1*4,4*3-6*2)
case(29,'190','Three copies of CNOH give three atoms of each element.',*(3*v-3 for v in [1,1,1,1]))
number(29,'788.2',R('16.86')*123,'2073.8','Use the stated difference of 123 degrees.')
number(29,'924',10**R('3.76125'),'5771','Take the common antilogarithm.')
number(29,'2633',ln(2)/40,'0.01733','Divide the natural logarithm by the half life.')
number(29,'2695',(R(1,300)-R(1,350))*10**4,'4.7619','Compare the reciprocal-temperature difference in units of 10⁻⁴.')
number(29,'2720.2',1/(R('1.581')*R('63.253')),'0.0100','Invert the product before rounding.')
case(31,'1306','Check the positive quadratic root and its first three decimal places.',s.floor(1000*(s.sqrt(5)-1)/2)-618,((s.sqrt(5)-1)/2)**2+(s.sqrt(5)-1)/2-1)
number(31,'2543 2543.2 2543.3',10*R(9,10)/45,'0.2','Read the interior equalities as state labels and normalize the stated weight by 45.')
number(33,'386 2578',R('1.0077')**675,'177','Raise the exact decimal to the stated power.')
case(35,'2825.2 2828','Collect the coefficients of each logarithm. The common base does not matter.',R(1,4)*4-1,2*R(1,4)*2-1)
case(38,'2444','Evaluate the fourth zeta value.',s.zeta(4)-pi**4/90)
case(39,'665','Evaluate the fourth zeta value.',s.zeta(4)-pi**4/90)

pressure(case,given)
weights(case,given)
balances(case,given)
gases(case,given)
check_heat(case,given)
periodic(case,given,discrepancy)
thomson(case,given)
argon(case,given,discrepancy)
fixed_air(case,given)
paths(case,given,discrepancy)
cooling(case,given)
equivalent_work(case,given,discrepancy)
engines(case,given)
pistons(case,given)
reversal(case,given)
check_sound(case,given)
radiation(case,given)
ions(case,given)
carnot(case,given)
thermometry(case,given)
planck(case,given)
check_kinetic(case,given)
quanta(case,given)
nernst(case,given)
cavity(case,given)
gibbs(case,given)
regnault(case,given)
brownian(case,given)
dissipation(case,given)
steam(case,given)
ch22(case,given)
ch24(case,given)
ch28(case,given)
ch29(case,given)
ch17(case,given)
ch26(case,given)
ch27(case,given)
