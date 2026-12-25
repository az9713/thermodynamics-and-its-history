"""Additional tests of transcribed steps in the open inventory. Keys are chapter, span, pair."""
import sympy as s

x,y,z,a,b,c,d,f,g,h,k,l,m,n,p,q,r,t,u,v,w=s.symbols(
    'x y z a b c d f g h k l m n p q r t u v w', positive=True)
R=s.Rational
ln=s.log
pi=s.pi
exp=s.exp
inf=s.oo
checks={}


def test(ch,keys,text,*residuals, results=checks):
    if not residuals or any(s.simplify(value)!=0 for value in residuals):
        raise ArithmeticError((ch,keys,residuals))
    for ref in keys.split():
        i,_,j=ref.partition('.')
        key=(ch,int(i),int(j or 1))
        if key in results:
            raise ValueError(key)
        results[key]=text


def rounded(value,display):
    places=len(display.partition('.')[2])
    if abs(value-R(display))>R(1,2*10**places):
        raise ArithmeticError((value.evalf(),display))
    return s.Integer(0)


test(1,'35.2','Use p = p₀ − h and conservation of pV. Solve for the volume ratio with p₀ > h.',
     s.solve((p-h)*x-p,x)[0]-p/(p-h))
test(2,'14','Use natural logarithms. The result is 34.542129… .',rounded(96*ln(2)-32,'34.54'))
test(2,'49','Integrate pressure over circular rings of radius up to half the diameter.',
     s.integrate(2*pi*p*x,(x,0,d/2))-pi*p*d**2/4)
test(3,'192','Insert the proposed half-time in the exponential decay factor for positive decay rate.',
     exp(-k*ln(2)/k)-R(1,2))
test(4,'262 265','Integrate the constant pressure part and the inverse-volume part on either side of the cutoff, for 0 < c ≤ 1.',
     ln(1)-ln(c)-ln(1/c),c+s.integrate(c/x,(x,c,1))-c*(1+ln(1/c)))
test(5,'73','Take logs of the positive volume divided by the weight and expand.',
     s.expand_log(ln(v/w))-ln(v)+ln(w))
test(6,'120.3','Differentiate P divided by total mass, holding that mass fixed.',s.diff(p/m,p)-1/m)
kw=(a-n)/n
test(7,'172.2 186 187','Invert the ratio N/(A − N) with 0 < N < A and take both independent partial derivatives.',
     1/kw-n/(a-n),s.diff(kw,n)+a/n**2,s.diff(kw,a)-1/n)
temp=a*exp(-k*t)
test(8,'240 241 242 244','Check the differential equation, the initial value, logarithmic inverse and time for a tenfold fall.',
     s.diff(temp,t)+k*temp,temp.subs(t,0)-a,(ln(a)-ln(temp))/k-t,temp.subs(t,ln(10)/k)-a/10)
c1,c2=ln(R('94.75'))/ln(10),ln(R('90.25'))/ln(10)
test(8,'245 246 249.2','Use common logs of 94¾ and 90¼ before dividing the 900-second interval by their difference.',
     rounded(c1,'1.9765792'),rounded(c2,'1.9554472'),rounded(900/(c1-c2),'42589.4'))
test(9,'63.2 63.3','Substitute a temperature excess of 50 and a time constant of 175 s. The logarithm gives 7.508813… s.',
     50/(50-R('2.1'))-R(500,479),rounded(175*ln(R(500,479)),'7.51'))
test(10,'23 88','The corrected volume starts 199.899598… and rounds to 199.8996. In the density ratio the common particle count and volume cancel.',
     rounded(R('199.1')/(1-R('.004')),'199.8996'),(n*a/v)/(n*b/v)-a/b)
test(11,'111','A small-angle pendulum satisfies the linear oscillator equation. Check the proposed motion and a full phase advance of 2π.',
     s.diff(s.cos(t*s.sqrt(g/h)),t,2)+g/h*s.cos(t*s.sqrt(g/h)),2*pi*s.sqrt(h/g)*s.sqrt(g/h)-2*pi)
test(12,'161','Negate the derivative of the positive-base exponential cooling law.',
     -s.diff(a*m**t,t)+ln(m)*a*m**t)
test(13,'136','Differentiate the primitive for positive volume. An indefinite primitive allows an additive constant.',s.diff(ln(v),v)-1/v)
coefficients=s.solve([100**2*a+100**3*b-R('.5'),200**2*a+200**3*b-R('3.2')],(a,b))
A,B=coefficients[a],coefficients[b]
heat=t+A*t**2+B*t**3
capacity=s.diff(heat,t)
test(14,'975.2 977.2 979 981 983 987.2 988 989 990 991 992 993 994',
     'Solve the two coefficient equations at 100 and 200, then differentiate the cubic. Recompute five capacities and both average values.',
     A-R('.00002'),B-R('.0000003'),4*10**6*B-R('1.2'),10**4*A-R('.2'),
     capacity-1-R('.00004')*t-R('.0000009')*t**2,
     *(rounded(capacity.subs(t,temp),value) for temp,value in
       [(0,'1.0000'),(10,'1.0005'),(100,'1.0130'),(200,'1.0440'),(230,'1.0568')]),
     heat.subs(t,100)/100-R('1.005'),heat.subs(t,200)/200-R('1.016'))
test(15,'154 155','Integrate constant acceleration from rest and take the positive time root.',
     g*s.sqrt(2*d/g)**2/2-d,g*s.sqrt(2*d/g)-s.sqrt(2*g*d))
scale=w*t+a*w*s.sin(2*pi*t)
test(16,'80 82 83 84','Translate the sine argument by one period. The step remains w and the perturbation vanishes at both calibration points.',
     scale-scale.subs(t,t-1)-w,scale.subs(t,0),scale.subs(t,100)-100*w)
P=s.Function('P')(t)
volume=c*t/P
test(17,'249','Differentiate the ideal-gas specific volume along a differentiable path with nonzero pressure.',
     t*s.diff(volume,t)/volume-1+t*s.diff(P,t)/P)
test(18,'40','At fixed pressure solve the total pressure differential for dv/dt and insert it in the heat differential. Require a nonzero volume derivative.',
     n+m*s.solve(x-y*z,z)[0]-(n+m*x/y))
test(19,'162','Form the reciprocal from the original totals. Its denominator is 15.24498… .',
     rounded(6277560/(6277560-R('5865781.25')),'15.24'))
test(20,'2827.2 3035 3035.2 3709','For a positive collision rate, integrate the first and second moments of the exponential path distribution.',
     s.integrate(x*a*exp(-a*x),(x,0,inf))-1/a,s.integrate(x*x*a*exp(-a*x),(x,0,inf))-2/a**2,
     (2/a**2).subs(a,1/l)-2*l**2)
test(21,'298','Evaluate the logarithmic upper bound. Its value 0.0514327… is independent of the common log base.',
     rounded(ln(R(42,38))/ln(7),'0.0514'))
test(22,'171.2 304 859','Integrate the radial Gaussian and both exponential moments on the positive half-line.',
     s.integrate(2*pi*x*exp(-x**2/a**2),(x,0,inf))-pi*a*a,
     s.integrate(x*w*exp(-w*x),(x,0,inf))-1/w,s.integrate(x*x*exp(-x),(x,0,inf))-2)
test(23,'88 89','Place the first velocity along one axis and resolve the second using its angle. The speed is the nonnegative root.',
     (v-v*s.cos(t))**2+(v*s.sin(t))**2-v**2*(2-2*s.cos(t)))
test(24,'206 208 2717 2720','Normalize the two-dimensional radial density on c ≥ 0. Integrating the squared speed against it returns 1/h.',
     s.integrate(b*x*exp(-h*x*x),(x,0,inf))-b/(2*h),
     s.integrate(2*h*x**3*exp(-h*x*x),(x,0,inf))-1/h)
test(25,'473.3','For independent measurements of equal variance, add the variances of the n terms each divided by n. The square root is the standard error.',
     s.sqrt(n*x**2/n**2)-x/s.sqrt(n))
air=c*h*(1+a*t)/(760*v*(1+a*u))
ratio=air-d/760
test(26,'97 97.2 97.3 97.4 97.5 97.6','Differentiate the corrected ratio in all six variables with the reference temperature fixed. All six sensitivities agree.',
     *(s.diff(ratio,var)-target for var,target in zip((v,c,h,t,d,a),
       (-air/v,air/c,air/h,air*a/(1+a*t),-R(1,760),air*(t/(1+a*t)-u/(1+a*u))))))
test(27,'60.4','Substitute the two signed transfer differentials from the same display into the first law.',
     (x-y).subs({x:t*a,y:p*b})-(t*a-p*b))
test(28,'329','Evaluate the gamma integral for positive real shape. This domain ensures convergence at zero.',
     s.integrate(x**(a-1)*exp(-x),(x,0,inf))-s.gamma(a))
conc=c*exp(-k*t)
test(29,'62 70 70.2','Differentiate the concentration, check the initial value and invert the decay using a natural logarithm.',
     s.diff(conc,t)+k*conc,conc.subs(t,0)-c,ln(c/conc)-k*t)
test(30,'135','Use u = 2 to the power p and m = x to the power p. Taking logs gives the inverse for positive x and nonzero p.',
     s.expand_log(ln(x**p))*ln(2)/s.expand_log(ln(2**p))-ln(x))
test(31,'72.2','Integrate the one-mole ideal-gas pressure isothermally. The sign is positive for expansion from a to b with b > a.',
     s.integrate(r*t/x,(x,a,b))-r*t*ln(b/a))
test(32,'62 73.2','The common volume cancels from the two densities. Reducing the ammonia volume fraction gives 14/93.',
     (a/v)/(b/v)-a/b,R(2,3)/(R(2,3)+R(79,21))-R(14,93),rounded(R(14,93),'0.15054'))
test(33,'353','Logarithmically differentiate the fourth-power law at positive absolute temperature with a fixed coefficient.',
     s.diff(ln(c*t**4),t)-4/t)
test(34,'167','Repeated integration by parts gives twice the integral of the unit-rate exponential.',
     s.integrate(x*x*exp(-x),(x,0,inf))-2)
V=x+x**2
omega=s.diff(V,x)
den=s.integrate(omega*omega.subs(x,2-x),(x,0,2))
num=s.integrate(omega*V.subs(x,2-x),(x,0,2))
test(35,'1050 1052.2 1053.2 1054','Differentiate the polynomial phase volume. Integrating the two convolutions gives 46/3 and 10, hence a combined ratio of 15/23.',
     (V/omega).subs(x,1)-R(2,3),den-R(46,3),num-10,num/den-R(15,23))
test(36,'102.2','Integrate the classical density up to a finite cutoff. The positive cubic in the cutoff diverges for positive temperature.',
     s.integrate(8*pi*x*x*k*t/c**3,(x,0,w))-8*pi*k*t*w**3/(3*c**3))
test(37,'182 182.2','For a position factor proportional to volume to the nth power, differentiate the logarithm at fixed temperature.',
     -s.diff(-k*t*ln(c*v**n),v)-n*k*t/v)
free=u-a*t*ln(t)-b*t**2+c*t
test(38,'309','Recover the internal energy as free energy minus temperature times its derivative. The integration term cancels.',
     free-t*s.diff(free,t)-(u+a*t+b*t*t))
test(39,'85','Subtract half the energy quantum and clear the nonzero denominator for positive x.',
     (exp(x)+1)/(2*(exp(x)-1))-1/(exp(x)-1)-R(1,2))
