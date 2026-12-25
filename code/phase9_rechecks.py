"""Targeted independent calculations for the third pass, with local assumptions."""
import sympy as s
from functools import partial
from phase9_steps import test as verify, rounded, R, ln, exp, pi, inf
from phase9 import inventory

rechecks={}
test=partial(verify,results=rechecks)
x,y,z,a,b,c,d,f,g,h,k,l,m,n,p,q,r,t,u,v,w=s.symbols(
    'x y z a b c d f g h k l m n p q r t u v w', positive=True)
D=s.diff
F=s.Function('F')
residual=r-h-p*u/v
test(1,'101 102 103 104','Differentiate the residual pᵣ − h − pₛV₀/V, holding the other readings fixed.',
     D(residual,u)+p/v,D(residual,v)-p*u/v**2,D(residual,r)-1,D(residual,p)+u/v)
test(2,'374 379','At fixed head and density the load is proportional to circular area. Divide the two areas.',
     (pi*b**2/4)/(pi*a**2/4)-(b/a)**2)
loss=(y-k*t)**2
test(3,'868 869 870','Differentiate each squared residual. Summing gives slope 2(kΣτ² − Στy). Its unique zero minimizes the sum if Στ² > 0.',
     D(loss,k)+2*t*(y-k*t),D(loss,k,2)-2*t*t,s.solve(k*a-b,k)[0]-b/a)
latent=m*(t-c+a)/w+t-u
test(4,'418 419 420 421','Include the mixture temperature in both the corrected rise and the additive term in span 413.',
     D(latent,a)-m/w,D(latent,m)-(t-c+a)/w,D(latent,t)-m/w-1,D(latent,c)+m/w)
weight=v/d-b
density=v/weight
test(5,'75 82 83 84 84.2','Differentiate the log of volume divided by gas weight V/dₐ − Δᵦ. Multiply by dₐ for the elasticity. Gas weight must be positive.',
     D(ln(density),b)-1/weight,D(weight,d)+v/d**2,D(ln(density),d)-v/(d**2*weight),
     d*D(ln(density),d)-density/d)
sol=s.solve([y-x-u,m-u-a],(u,a))
test(6,'5 6','Solve the two balances in spans 3 and 4 for uptake and the remaining mass.',
     sol[u]-(y-x),sol[a]-(m-(y-x)))
if dict((i,tex) for i,_,tex,_ in inventory(7))[917]!=r'\partial K_W/\partial t_B = -t_A/t_B^2':
    raise ValueError('Recheck the signed derivative in the Wilcke summary')
slope=D((a-b)/b,b)
test(7,'917','At fixed t_A the derivative is negative. Its magnitude times ⅛ at (73, 3½) and (53, 2½) gives 0.745 and 1.06 after rounding.',
     slope+a/b**2,rounded(-slope.subs({a:73,b:R(7,2)})/8,'0.745'),
     rounded(-slope.subs({a:53,b:R(5,2)})/8,'1.06'))
rate=ln(R(379,361))/900
test(8,'236 249 249.3 249.4','For exponential cooling, divide both log drops by the same decay rate. The base cancels. Temperatures 94¾, 90¼ and 94 give 147 seconds to the nearest second.',
     ln(10)/rate-900/(s.log(R(379,361),10)),rounded(ln(R(379,376))/rate,'147'))
response=a*(1-exp(-t/b))
test(9,'52 56','Insert the response in span 56 into the relaxation equation and check the zero initial condition.',
     D(response,t)-(a-response)/b,response.subs(t,0))
test(10,'193.2 193.3 220.2','Divide total mass by the same volume on each side. Equal positive particle counts cancel.',
     (n*x/v)/(m*y/v)-n*x/(m*y),(n*x/v)/(n*y/v)-x/y)
speed=s.sqrt(p/(r/(1+b*t)))
test(11,'1114 1114.2','At fixed pressure take the speed ratio using span 1112. Differentiate its natural log at zero.',
     speed/speed.subs(t,0)-s.sqrt(1+b*t),D(ln(speed),t).subs(t,0)-b/2)
test(12,'248 1113','Differentiate the primitive for a positive base other than one. Separately differentiate T proportional to V raised to 1 − k at fixed k.',
     D(a**t/ln(a),t)-a**t,D(c*v**(1-k),v)+(k-1)*c*v**(1-k)/v)
test(13,'27 29','Along an isotherm use p = R(267+t)/v in span 26 with natural log. Multiply Qᵥ by the isobaric volume slope for the capacity difference.',
     D(r*(b-c*ln(r*(267+t)/v)),v)-r*c/v,(r*c/v*D(r*(267+t)/p,t)).subs(v,r*(267+t)/p)-r*c/(267+t))
test(14,'821','Subtract the heat function from the linear latent-heat fit before differentiating. The heat derivative is c(t).',
     D(a+b*t-F(t),t)-b+D(F(t),t))
E=p*a/(r*c*(1-1/k))
test(15,'262 475 475.2 478','Use spans 473–474 with k > 1. Log sensitivities are the ordinary derivatives of log E times the corresponding variable.',
     D(ln(E),k)-1/k+1/(k-1),k*D(ln(E),k)+1/(k-1),c*D(ln(E),c)+1,k*(1/k-1/(k-1))-1+k/(k-1))
test(16,'349 362','If M and N are the first partials of a twice continuously differentiable potential, the two mixed partials agree.',
     D(F(v,t),v,t)-D(F(v,t),t,v))
test(17,'17','Take the isothermal form Q = R(B − C ln p) with pv constant, as in Chapter 13. Differentiate at fixed R, B and C.',
     D(r*(b-c*ln(a/v)),v)-r*c/v)
energy=k*(m*x+n*y)-p*x
test(18,'74 74.2','Collect the independent volume and temperature increments in span 73.',
     s.expand(energy).coeff(x)-k*m+p,
     s.expand(energy).coeff(y)-k*n)
test(19,'297.2 297.3','Given dF = dH/Q with finite nonzero Q, recover dH by multiplication. On a no-transfer path dH vanishes. Integrals use matching reference states.',
     q*(x/q)-x,(x/q).subs(x,0))
test(20,'512.2 514 516','Factor out the collision constants. For an even velocity density, the two half-line contributions to its second moment coincide.',
     2*m*u*d**3*f*u-2*m*d**3*u**2*f,u**2*f-((-u)**2*f+u**2*f)/2,2*m*d**3*(v/2)-m*d**3*v)
test(21,'358','A tree has n − 1 edges. Each consumes two of the four available bonds per vertex.',
     4*n-2*(n-1)-(2*n+2))
gaussian=s.integrate(exp(-x**2/a**2),(x,-inf,inf))
test(22,'165 167 171 172 173','Evaluate the one-dimensional integral directly. Its square agrees with the radial integral with Jacobian r. Normalize for positive width.',
     gaussian-a*s.sqrt(pi),gaussian**2-2*pi*s.integrate(r*exp(-r**2/a**2),(r,0,inf)),gaussian/(a*s.sqrt(pi))-1)
test(23,'733 733.2','Assume the diffusion equation, differentiation under the integral and vanishing boundary terms. Two integrations by parts move both derivatives to the weight x².',
     D(x**2*F(x,t),t).subs(D(F(x,t),t),d*D(F(x,t),x,2))-x**2*d*D(F(x,t),x,2),
     D(x**2*D(F(x),x)-2*x*F(x),x)-x**2*D(F(x),x,2)+2*F(x))
test(24,'294','Integrate the radial density with the coefficient in span 291 over positive speeds for h > 0.',
     s.integrate(s.sqrt(2*h**3/pi)*x**2*exp(-h*x*x/2),(x,0,inf))-1)
test(25,'293 910 52','Clear the two nonzero denominators for the increment. Apply the quotient rule at β ≠ 1. Convert 45 degrees to radians.',
     (x+a)/(d+y)-x/d-(d*a-x*y)/(d*(d+y)),D((426*b-24)/(1-b),b)-(426*(1-b)+(426*b-24))/(1-b)**2,s.tan(pi/4)-1)
test(26,'284 284.2','Read both lines together and differentiate the square of a twice differentiable trajectory twice.',
     D(F(t)**2,t,2)-2*D(F(t)*D(F(t),t),t),D(F(t)**2,t,2)-2*D(F(t),t)**2-2*F(t)*D(F(t),t,2))
test(27,'86.2 86.3','Set one increment at a time to zero in dU = T dS − p dV. Divide by the other increment.',
     (t*x-p*y).subs(y,0)/x-t,-(t*x-p*y).subs(x,0)/y-p)
test(28,'62 255.2','For diffusion use the product rule and zero boundary flux of u². Separately cube the one-dimensional Gaussian integral for −AM > 0.',
     D(F(x)*D(F(x),x),x)-D(F(x),x)**2-F(x)*D(F(x),x,2),
     s.integrate(exp(-a*x*x),(x,-inf,inf))**3-(pi/a)**R(3,2))
test(29,'67 67.2','Differentiate the integrating factor product, then apply first-order decay.',
     D(F(t)*exp(k*t),t)-exp(k*t)*(D(F(t),t)+k*F(t)),D(F(t)*exp(k*t),t).subs(D(F(t),t),-k*F(t)))
test(30,'644.2 645','At fixed pressure and temperature the mole derivative of G is μ. Multiply the stationarity sum by −T to recover the chemical-potential sum.',
     D(-F(n)/t,n)+D(F(n),n)/t,-t*(a*(-x/t)+b*(-y/t))-a*x-b*y)
test(31,'138','At fixed volume invert dU = T dS for positive absolute temperature. The reciprocal is positive.',
     s.solve(t*x-y,x)[0]/y-1/t)
ratio=s.sqrt(x/y)
test(32,'253 255 259','Cancel the common escape factor in span 247. Integrate the logarithmic slope from f = 1, then divide the relative abundance by f.',
     (1/s.sqrt(x))/(1/s.sqrt(y))-1/ratio,D(ln(f**(1/r)),f)-1/(r*f),
     (f**(1/r)).subs(f,1)-1,f**(1/r)/f-f**(1/r-1))
test(33,'170 175','Subtract the balances at the same Q and R using linearity for convergent integrals. Insert the reflection factor from span 171.',
     (q-r)-(q-r),x*r**2-y*r**2-(x-y)*r**2,(r*s.sin(p/l)**2)**2-r**2*s.sin(p/l)**4)
test(34,'437 438','Differentiate the logarithmic primitive and use α = −κ with U and β positive.',
     (1/u-1/(b+u))/b-1/(u*(b+u)),D(k/b*ln((b+u)/u)+c,u)+k/(u*(b+u)))
test(35,'43.2','Exponentiate the natural logarithm in span 42 for a positive density of states.',exp(ln(w))-w)
test(36,'216','Multiply the causal response by the present force and average termwise. This requires an integrable interchange and stationary covariance. Check the factor on each weighted lag.',
     f*(g*x/m)-g*(f*x)/m)
test(37,'156.3','At fixed temperature and volume-independent J, differentiate −(RT/N_A) ln(J V*ⁿ) and reverse the sign.',
     -D(-r*t/a*ln(c*v**n),v)-r*t*n/(a*v))
test(38,'156','Integrate about the midpoint from −d/2 to d/2.',s.integrate(x*x/2,(x,-d/2,d/2))-d**3/24)
test(39,'296.2 298 298.2','Differentiate the geometric series 1/(1−q) for q = 1−η in [0,1). Multiply by ηq for the mean index, then add half a quantum.',
     (h*q*D(1/(1-q),q)).subs(q,1-h)-(1-h)/h,((1-h)/h+R(1,2))*x-(1/h-R(1,2))*x,1/(1+(1-h)/h)-h)

if {key[0] for key in rechecks}!=set(range(1,40)):
    raise ValueError('Missing chapter')
