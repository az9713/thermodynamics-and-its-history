"""Independent reconstructions from transcribed premises. No chapter modules."""
import csv
import hashlib
import sympy as s
from phase9 import inventory, TAG, ROOT

x,y,z,a,b,c,d,e,f,g,h,k,m,n,p,q,r,t,u,v,w = s.symbols(
    'x y z a b c d e f g h k m n p q r t u v w', positive=True)
R=s.Rational
log=s.log
pi=s.pi
rows=[]


def record(tag, reasoning, *residuals):
    chapter=len(rows)+1
    [(idx,line,tex)] = [(i,l,tex) for i,l,tex,_ in inventory(chapter) if tag in TAG.findall(tex)]
    for value in residuals:
        if s.simplify(value)!=0:
            raise ArithmeticError((tag,value))
    rows.append((chapter,tag,idx,line,len(residuals),reasoning,hashlib.sha256(tex.encode()).hexdigest()))


def printed(value, expected):
    target=R(expected)
    places=len(expected.partition('.')[2])
    if abs(value-target)>R(1,2*10**places):
        raise ArithmeticError((value.evalf(),expected))
    return s.Integer(0)


P=x**2+(60-y)*x-30*y
record('1.134','At half the positive parameter the polynomial is negative. At the full parameter it is positive. Its negative constant term forces roots of opposite sign, so exactly one lies between the bounds.',
       P.subs(x,y/2)+y**2/4,P.subs(x,y)-30*y)
record('2.187','Integrate rings of radius x to half the diameter, then apply the 36 to 282 ratio. The coefficient reduces to 3π/94.',
       s.integrate(2*pi*x,(x,0,d/2))*36/282-3*pi*d**2/94)
T=(m*x+(n+g)*y)/(m+n+g)
record('3.210','Insert the weighted temperature into the hot and cold balances. Heat lost equals heat gained when the vessel joins the cold side.',
       m*(x-T)-(n+g)*(T-y),s.diff(T,x)+s.diff(T,y)-1)
M=R(57,2)
total=M*(x-y)/w+x
var=sum((((M+i)/i)**2+(M/i)**2)/64 for i in (R('.878'),R('.826')))
record('4.290','Solve the heat balance and propagate independent thermometer errors through both endpoints. Using 28½ pounds and condensates 0.878 and 0.826 gives 8.50° before rounding the components.',
       w*(total-x)-M*(x-y),printed(s.sqrt(var),'8.50'),printed(4*s.sqrt(var),'34.00'))
record('5.113','Swap the pans to obtain reciprocal lever ratios. Their arithmetic mean exceeds the mass by the square term and their geometric mean returns it exactly.',
       (m*r+m/r)/2-m-m*(r-1)**2/(2*r),m*r*m/r-m**2)
record('6.252','Divide each mass share by its own density. Cross multiplication gives the volume ratio 2.53 to two places.',
       printed(15*R('.50694')/(85*R('.03539')),'2.53'))
sol=60*(g-y)/(m*(a-c)+n*(b-c))
record('7.180','Substitute the proposed value into the expanded balance in 7.180a. The residual vanishes wherever the weighted temperature difference is nonzero.',
       ((m*a+n*b)-(m+n)*c)*sol-60*(g-y))
record('8.361','Convert the work and heat separately, divide as integers and extract the mixed number. The result rounds to 1034.6125.',
       33000*150/(180*R('26.58'))-1034-R(814,1329),printed(R(1375000,1329),'1034.6125'))
record('9.242','Add each excess head to the reference 29.5 before dividing. Doubling the excess doubles only the increment above one.',
       printed(R(115,59),'1.949'),printed(R(171,59),'2.898'))
record('10.196','Average the two densities for equal gas volumes. The unrounded result is 1.271605.',
       printed((R('2.470')+R('.07321'))/2,'1.2716'))
record('11.370b','Divide the frequency relation by the nonzero reference frequency. The relative increment is the added count divided by the original count.',
       c*(w+n)/(c*n)-1-w/n)
temp=100+100*(50**R(1,5)-1)/c
record('12.379','At fixed pressure ratio 50, invert the fifth power on the positive branch and differentiate in the coefficient. The sensitivity has the opposite sign to the temperature excess.',
       (1+c*(temp-100)/100)**5-50,s.diff(temp,c)+(temp-100)/c)
record('13.365','Replace constant-volume heat capacity by the constant-pressure value divided by their ratio. The two expressions coincide away from ratio one.',
       n/(c-c/k)-n*k/((k-1)*c))
record('14.498','Sum the four signed legs of 14.497a–d after removing their common factor. Both pressure and volume increments factor out.',
       d*v*(q-p)+c*q*(w-v)-d*w*(q-p)-c*p*(w-v)-(c-d)*(q-p)*(w-v))
ratio=(4+(1-x)**2)/(1+x)**2
record('15.255','Subtract unity and factor the numerator. Only equal positive masses give unity. The ratios at 2 and ½ are 5/9 and 17/9.',
       ratio-1-4*(1-x)/(1+x)**2,ratio.subs(x,2)-R(5,9),ratio.subs(x,R(1,2))-R(17,9))
temp=100*log(t/273)/log(R(373,273))
record('16.308','Normalize the integral of inverse absolute temperature. Both endpoints and the derivative agree for positive temperatures.',
       temp.subs(t,273),temp.subs(t,373)-100,s.diff(temp,t)-100/(t*log(R(373,273))))
record('17.134','At a temperature ratio of one half the two formulas require twice one half to the unknown power to equal one. Taking logs forces exponent one, which works at every ratio.',
       log(R(1,2))/log(R(1,2))-1,1-x-(1-x))
entropy=c*log(t/a)+b*r*log(v/d)
record('18.548','Differentiate in temperature and volume separately with constant coefficients. Both partial derivatives and the zero increment at the reference state agree.',
       s.diff(entropy,t)-c/t,s.diff(entropy,v)-b*r/v,entropy.subs({t:a,v:d}))
record('19.507','Apply the historical offset 461.2 to both temperatures and take heat proportional to absolute temperature for a common entropy transfer. The offset cancels in the numerator.',
       1-(y+R('461.2'))*q/((x+R('461.2'))*q)-(x-y)/(x+R('461.2')))
record('20.492','Integrate the relative speed over isotropic directions. The mean is four thirds of the single speed and its inverse correction is three quarters.',
       s.integrate(2*u*s.sin(x/2)*s.sin(x)/2,(x,0,pi))-4*u/3,u/(4*u/3)-R(3,4))
record('21.261','Differentiate the scaled quotient in the common multiplier. Its derivative vanishes and the value at one fixes the constant.',
       s.diff(k*p*c/(k*n),k),k*p*c/(k*n)-p*c/n)
record('22.432','Collect the temperature exponent over a common denominator, excluding n = 1. At n = 5 the power is unity.',
       1-(n-5)/(2*(n-1))-(n+3)/(2*(n-1)),((n+3)/(2*(n-1))).subs(n,5)-1)
record('23.126a','Eliminate diameter using 23.126 and the spherical occupied fraction. The density scales as inverse length cubed and inverse fraction squared.',
       6*e/(pi*(8*e*h)**3)-3/(256*pi*e**2*h**3),
       (1/(8*e))**2/(4*pi*h**3/3)-3/(256*pi*e**2*h**3))
record('24.375','For positive rates, the log difference equals the rate difference times an integral of a positive reciprocal along the segment. Each term with a nonnegative coefficient therefore dissipates or vanishes.',
       s.diff(log(x+t*(y-x)),t)-(y-x)/(x+t*(y-x)))
record('25.424','Use the chlorine percentage as 100 times the chlorine mass divided by total mass. Multiplying the equivalent by four produces the printed coefficient.',
       4*R('35.37')*(m-c)/c-R('141.48')*(100/(100*c/m)-1))
pr=8*t/(3*v-1)-3/v**2
record('26.423','Differentiate the proposed area primitive on the branch above one third. It returns the reduced pressure in 26.422. Both first and second volume derivatives vanish at the critical point.',
       s.diff(8*t*log(3*v-1)/3+3/v,v)-pr,*[s.diff(pr,v,i).subs({t:1,v:1}) for i in (1,2)])
F=s.Function('F')(t,x)
record('27.423a','Write internal energy as free energy minus temperature times its temperature derivative. Differentiating at fixed coordinate cancels both first derivatives.',
       s.diff(F-t*s.diff(F,t),t)+t*s.diff(F,t,2))
cv=f*n*k/2
record('28.425','Add the ideal gas heat-capacity difference to the constant-volume capacity, then divide. The ratio is 5/3 for three degrees of freedom and 7/5 for five.',
       (cv+n*k)/cv-1-2/f,*[((cv+n*k)/cv).subs(f,i)-v0 for i,v0 in [(3,R(5,3)),(5,R(7,5))]])
record('29.426','At fixed amount the volume is inversely proportional to concentration. Multiply its derivative by the ideal osmotic pressure to recover the negative logarithmic increment.',
       k*r*t*c*s.diff(n/c,c)+n*k*r*t/c)
K=s.Function('K')(t)
B=s.Function('B')(t)
record('30.428','Log-differentiate the rate in 30.427 and substitute the equilibrium logarithmic derivative. The equilibrium contribution is divided by one plus the equilibrium constant.',
       (r*t**2*s.diff(log(B*K/(1+K)),t)).subs(s.diff(K,t),K*h/(r*t**2))-h/(1+K)-r*t**2*s.diff(log(B),t))
mean=n*(1+(1-2/n)**t)/2
record('31.423','Condition on which side loses a particle next. Check the deterministic initial count and the one-step expectation recurrence, which uniquely gives the forward mean.',
       mean.subs(t,0)-n,mean.subs(t,t+1)-mean-(1-2*mean/n))
record('32.7','Read the historical raised dots in the pressure and gravity data as decimal points. Multiply the three correction factors before rounding.',
       printed(760/R('762.511')*R('1.002700')*R('980.939')/R('981.193'),'0.99914'))
curvature=s.diff(-a*u*log(b*u),u,2)
record('33.491','Take two derivatives of the proposed entropy. The curvature is inversely proportional to energy and satisfies the scaling in 33.490 for positive arguments.',
       curvature+a/u,curvature.subs(u,n*u)-curvature/n)
record('34.427','Differentiate the logarithm of the product of the radiation state count and the remaining energy raised to the gas exponent. The gas term enters with a minus sign for 0 < x < e.',
       s.diff(log(s.exp(f*x)*(e-x)**(3*n/2)),x)-f+3*n/(2*(e-x)))
mean=c*v*t**4
record('35.495','Equate the variance from 35.493 to the squared mean in 35.494. Removing the positive mean gives volume 8κ divided by c times the cube of temperature.',
       (2*k*t**2*s.diff(mean,t)-mean**2).subs(v,8*k/(c*t**3)))
Z=s.Function('Z')(x)
record('36.427','Use inverse temperature as the variable. Differentiate the canonical mean and apply the chain rule. The result is the second logarithmic derivative of the partition function.',
       k*t**2*s.diff((-s.diff(log(Z),x)).subs(x,1/(k*t)),t)-s.diff(log(Z),x,2).subs(x,1/(k*t)))
radius=s.sqrt(9*h*v/(2*g*d))
record('37.543','Balance buoyant weight against viscous drag. Substitute the radius into 37.541 with effective density difference d. Both the force balance and charge coefficient agree.',
       6*pi*h*radius*v-4*pi*radius**3*d*g/3,
       4*pi*radius**3*d*g*(v+w)/(3*v*f)-4*pi*(9*h/2)**R(3,2)*s.sqrt(v)*(v+w)/(3*s.sqrt(g*d)*f))
record('38.505','For 0 < q < 1 differentiate the geometric series to obtain the mean level. Substitute it into the negative expected log probability of the geometric distribution.',
       (1-q)*q*s.diff(1/(1-q),q)-q/(1-q),
       -k*(log(1-q)+q*log(q)/(1-q))+k*log(1-q)+k*q*log(q)/(1-q))
speed=s.sqrt(3*83100000*273/R('28.97'))
flux=67*10**22*speed/(4*22400)
impulse=4*R('28.97')*speed/(3*67*10**22)
record('39.485','Use the unrounded speed to compute collision flux and impulse separately in cgs units. Multiplying before rounding gives 1,012,781.25 dyn/cm². The particle count cancels.',
       printed(flux/10**23,'3.62'),printed(impulse*10**18,'2.79'),flux*impulse-R('1012781.25'),
       printed(flux*impulse/1000000,'1.013'))
if len(rows)!=39:
    raise ValueError('Missing chapter')
with (ROOT/'phase9-derivations.csv').open('w',newline='') as out:
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow(['chapter','tag','span','line','tests','reasoning','source_sha256'])
    writer.writerows(rows)
print(len(rows),'reconstructions,',sum(r[4] for r in rows),'residual or rounding checks')
