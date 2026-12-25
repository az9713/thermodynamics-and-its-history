"""Chapter 12. Thermometric scales, radiation, work and sound."""
import sympy as s
from phase9_steps import R,rounded


def cooling(case,given):
    def test(keys,note,*args,**kw):
        case(12,keys,note,*args,**kw)
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    ln,exp,pi=s.log,s.exp,s.pi
    Hg=s.symbols('H:8')
    Air=s.symbols('A:8')
    test('45 46 46.2 54 55 63 64 66 67 68 69 69.3 69.5 1536',
         'Normalize air expansion to 100 at volume 1.375. Subtracting means equals averaging paired differences. The quoted 8⅓ at 300 gives 291⅔, whereas the separate quadratic fit gives 7.3 for the offset.',
         100*(R('1.375')-1)/R('.375')-100,sum(x-y for x,y in zip(Hg,Air))/8-(sum(Hg)-sum(Air))/8,
         R('.00007')*200**2+R('.0225')*200-R('7.3'),8+R(1,3)-R(25,3),300-R(25,3)-R(875,3))
    test('91 93 126 126.2 129 1525 1530 1531',
         'At equal hydrostatic head divide by g. Substitute mass per volume and take the ratio. Subtract both lengths from the same mark. Normalize t/N(t) by 100/5550. Linear interpolation gives 307.644.',
         s.solve(m/v*g*x-n/w*g*y,x)[0]-(n/w)/(m/v)*y,(r-x)-(r-y)-y+x,100*(t/n)/R(100,5550)-5550*t/n,
         rounded(300+60*R(730,5730),'307.644'))
    T=c*m**(a*t+b*t**2)
    test('153 154 161.2 162 163 171 174 175 1556 1557','Differentiate the quadratic exponent before taking α=1, β=0. The first two steps multiply by m. For m below one the positive decay constant is −ln m.',
         T.diff(t)-ln(m)*T*(a+2*b*t),T.subs({a:1,b:0,t:1})-c*m,T.subs({a:1,b:0,t:2})-c*m**2,
         -(c*m**t).diff(t)+ln(m)*c*m**t)
    F=m*a**x+c
    rate=F.subs(x,x+t)-F
    test('11 178 180 185 199 204 216 220 222 224 226 227 228 229 231 240 241 243 244 245 246 271 272 275 276 415 416 422 438 1257 1538 1561 1565 1567 1594 1861 1901',
         'The additive constant cancels. Factor out the enclosure term. After division by aˣ each Taylor coefficient is independent of x. Integration of n aˣ gives multiplier n/ln a for a≠1. A shift h multiplies the rate by aʰ.',
         rate-m*a**x*(a**t-1),rate.subs(x,x+h)-rate*a**h,rate.subs(x,x+20)-rate*a**20,
         F.diff(x).subs(m,n/ln(a))-n*a**x,F.diff(x,2).subs(m,n/ln(a))-n*ln(a)*a**x,
         *[rate.diff(t,i).subs(t,0)/a**x-m*ln(a)**i for i in (1,2,3)])
    test('261 286 288 289 291 292 295 296 298 302 303 304 305 307 308 309 310 311 312 314 315 319 319.2 320 321 323 325 326 327 328 329 330 1582 1583',
         'Differentiate the shift relation in the increment at zero. Normalizing the derivative gives y(0)=1 and the multiplicative law. Halving a zero would give zeros converging to zero, contradicting continuity. Logarithms then give additivity. Repeated addition fixes u(p/n), and rational density plus continuity fixes u(x).',
         s.diff(rate.subs(x,x+h)-a**h*rate,t).subs(t,0),F.diff(x).subs(x,0)-m*ln(a),
         s.limit(x/2**i,i,s.oo),s.expand_log(ln(x*y))-ln(x)-ln(y),ln(1),
         n*(l/n)-l,p*(l/n)-l*(p/n),exp(l*(x+h))-exp(l*x)*exp(l*h),exp(l*x/2)**2-exp(l*x))
    primitive=n*(exp(l*x)-1)/l
    test('277 278 332 332.2 333 334 335 339 341','Check the exponential primitive by differentiation, then take the zero-slope limit before dividing by ln a. This gives the linear cooling law.',
         primitive.diff(x)-n*exp(l*x),primitive.subs(x,0),s.limit(primitive,l,0)-n*x,
         primitive.subs(x,x+t)-primitive-n*exp(l*x)*(exp(l*t)-1)/l)
    wave=a**x*(1+e*s.sin(pi*x/10))
    test('354 356 358 359 361','The positive periodic modulation for 0<ε<1 satisfies the 20-degree identity. The proposed 10-degree identity fails at x=5, where its residual is −2εa¹⁵.',
         wave.subs(x,x+20)-wave*wave.subs(x,20),wave.subs(x,20)-a**20,
         wave.subs(x,15)-wave.subs(x,5)*wave.subs(x,10)+2*e*a**15)
    base=R('1.165')**R(1,20)
    slope=ln(R('1.165'))/20
    test('185.2 369 370 371 472 474 543 596 1300 1558 1787 1838','Use the positive twentieth root and its full logarithm. At small excess the rate slope is κ ln a. With κ=2.037 it is 0.01555 per minute.',
         base**20-R('1.165'),rounded(base,'1.0077'),rounded(slope,'0.007636'),rounded(R('2.037')*slope,'0.01555'),
         s.diff(k*(a**t-1),t).subs(t,0)-k*ln(a))
    printed=ln(1-a**(-t))/(k*ln(a))
    test('442 442.2 444 452 456 465 470','The logarithm differentiates to ln a/(aᵗ−1). Invert the negative cooling slope, giving the minus sign on the primitive. The reciprocal linear approximation integrates to a log.',
         -printed.diff(t)+1/(k*(a**t-1)),s.diff(-ln(t)/(k*ln(a)),t)+1/(k*ln(a)*t))
    test('445 453','The displayed historical primitive has the opposite sign from the separated differential. Its derivative times the cooling rate is −1 where it must be +1. The chapter gives the correction separately.',
         printed.diff(t)*(-k*(a**t-1))+1,kind='historical')
    test('485 490 500 501 503 504 509 511 513 517 539 556 574 603 1606 1790',
         'Convert integrated heat to the equivalent temperature by dividing by the lower-interval capacity. Take logs of the doubling rule. A factor periodic in log₂ p survives doubling. Test the fitted power at both ends.',
         rounded(300*R('.1218')/R('.1098'),'332.79'),300*R('.0355')/R('.0355')-300,
         rounded(ln(R('2.35'))/ln(2),'1.233'),s.expand_log(ln((x/y)**(ln(r)/ln(2))))-(ln(x)-ln(y))*ln(r)/ln(2),
         s.sin(2*pi*(x+1))-s.sin(2*pi*x),rounded(R('.00857')*260**R('1.233'),'8.140'),rounded(R('.00857')*80**R('1.233'),'1.903'))
    ratio=(a+b)/(a/p+b)
    test('530 535 536 537 537.3 551 558 563 565 566 568 571 598',
         'Subtract the two measured rates to isolate radiation. Solve for the common convective term. With ψ>1 the differences from the bounds have nonnegative numerators A(ψ−1) and Bψ(ψ−1).',
         a-(a-e+e/p)-e*(1-1/p),s.solve(a-b-e*(1-1/p),e)[0]-p*(a-b)/(p-1),
         a-p*(a-b)/(p-1)-(p*b-a)/(p-1),R('5.707')-1-R('4.707'),
         ratio-1-a*(p-1)/(a+p*b),p-ratio-b*p*(p-1)/(a+p*b),ratio.subs(b,0)-p)
    work=g*d*b*(h*a*ln(x/a)-j*(x-a))
    test('629 646 647 648 655 656 658 659 662 665 666 669 673 677 679',
         'Integrate mv dv from rest and the inverse-distance pressure force from x=a. A uniform opposing head subtracts its rectangular work. Two constant heads leave the difference times the swept mass.',
         s.integrate(g,(x,0,t))-g*t,s.integrate(m*u,(u,0,v))-m*v**2/2,
         work.diff(x)-g*d*b*(h*a/x-j),work.subs(x,a),work.subs(j,0)-g*h*(d*b*a*ln(x/a)),
         s.integrate(g*d*b*(h-j),(t,a,x))-g*(h-j)*(d*b*(x-a)))
    test('691 692 693 695 697 697.2 699 703 704 705 720 722 722.2 753 754 756 1633 1797 1799',
         'Multiply lifted mass by net head. Divide heat by the specific heat for one degree. Keep 0.0375 distinct from the theoretical 10/267.',
         R('1.7')*10-17,1925*R('.0375')-R('72.1875'),rounded(1925/R(267),'7.2097'),
         rounded(666/R('.267'),'2494'),s.solve(q-m*c,m)[0]-q/c)
    loss=m*u**2-m*x**2-m*(u-x)**2
    test('16 769 775 775.2 776 777 778 779 779.2 781 782 790 792 1646 1800 1801 1802 1846',
         'Expand, check both endpoints and use the negative second derivative for the unique maximum. In a separate collision conserve momentum, then complete the square for the reduced mass.',
         loss-2*m*x*(u-x),loss.diff(x)-2*m*u+4*m*x,loss.diff(x,2)+4*m,loss.subs(x,0),loss.subs(x,u),
         s.solve(loss.diff(x),x)[0]-u/2,loss.subs(x,u/2)-m*u**2/2,
         m*u**2+p*x**2-(m+p)*((m*u+p*x)/(m+p))**2-m*p/(m+p)*(u-x)**2)
    test('810 823 839 839.2 841 857 859 861 1386 1807',
         'Subtract oxygen from the water mass and normalize to 100 oxygen. For gases cancel volume in the 2:1 expression. The alternative OCR reading 10.892 gives 11.98127. Solve the air-contamination balance separately.',
         100*(2*v*h)/(v*x)-200*h/x,rounded(100*(R('12.197')/R('10.892')-1),'11.98127'),
         rounded((R('.07321')-R('.0687'))/(1-R('.0687')),'0.004843'),rounded(100*R('11.06')/R('88.94'),'12.43535'))
    test('17 23 874 886 893 895 896 897 926 927 928 929 932 952 961 965 973 981 1377 1680 1689 1817 1818 1820',
         'Multiply specific heat by relative mass. The four products use the printed decimal inputs. A common oxygen rescaling cancels from ratios. At fixed product K, the complementary factors are K/P. Compare platinum to the Essai scale divided by 100.',
         *[R(c)*R(m)-R(v) for c,m,v in [('.0314','11.16','.350424'),('.0557','6.75','.375975'),('.1880','2.011','.378068'),('.0514','7.35','.377790')]],
         (c*m*100*u)/(x*y*100*u)-c*m/(x*y),c*m/(1/u)-u*c*m,k/x*x-k/y*y,
         (z*m)/(w/100)-z*(100*m/w),rounded(R('11.16')/R('12.15226'),'0.918'))
    test('1003 1007 1017 1024 1032 1034 1036 1039 1058 1086 1498 1713 1825',
         'Square the sound-speed ratio and substitute the hydrostatic speed. For the same wavelength the frequency ratio equals the speed ratio. Divide the two speed laws using density ratio ρ. P denotes relative density in the quotation.',
         (v/s.sqrt(g*h*(1+b*t)/d))**2-v**2*d/(g*h*(1+b*t)),
         (y/l)**2/(v/l)**2-y**2/v**2,(y**2*r*d/(g*h*(1+b*u)))/(v**2*d/(g*h*(1+b*t)))-r*(y/v)**2*(1+b*t)/(1+b*u),
         R('1.421')-1-R('.421'),1/R('.00375')-R(800,3))
    test('1093 1095 1096 1098 1099 1101 1102 1108 1109 1110 1111 1130 1134 1372 1720 1726 1728 1830 1831 1875 1878 1878.2',
         'At constant pressure the one-degree heat adds ℓV₀/267. Set the heat to zero to recover the compression rise. With p=RT/V and cₚ−cᵥ=R divide the adiabatic balance by cᵥT.',
         (c+l*v/267)-c-l*v/267,s.solve(c*x-l*v/267,x)[0]-(c+l*v/267-c)/c,
         (r*t/v)/c*v/t-((c+r)/c-1),s.solve(q-c*x,x)[0]-q/c,1+b*t-b*(t+1/b),
         rounded(R('.421')/R('.337'),'1.249'),R('.421')/(R('1.337')-1)-R('.421')/R('.337'))
    test('1146 1150 1167 1167.2 1167.3 1167.4 1167.5 1224 1758 1885 1887 1890 1893 1896',
         'Balance E+H against f+W. Convert metres of mercury to centimetres, millimetres or atmospheres as indicated. Substitute the inverted expressions back into the four laws. In the second law the temperature origin is 100 degrees.',
         s.solve(e+h-f-w,f)[0]-e-h+w,rounded(R('18.1894')/R('.76'),'23.9334'),
         ((85*(100*f)**R(1,6)-75+75)/85)**6-100*f,
         (11*u/(R('.1644')-R('.03')*u))*(R('.1644')-R('.03')*u)-11*u,
         ((1+R('.01878')*((R('2.878')*a**(1/R('5.355'))-1)/R('.01878')))/R('2.878'))**R('5.355')-a,
         ((1+R('.7153')*((a**R(1,5)-1)/R('.7153')))**5-a),p*v-(p*v/x)*x)
    tau=(e**R(1,5)-1)/c
    t50=100+100*tau.subs(e,50)
    berlin=lambda x:10**(R('23.945371')*x/(800+3*x)-R('2.2960383'))
    test('1175 1176 1177 1183.2 1185 1186 1187 1188 1190 1191 1194 1198 1200 1202 1213 1216 1251 1749 1750 1751 1834',
         'Choose the positive fifth root. One atmosphere gives τ=0 and 100 degrees. Differentiate the inverse at 50 atmospheres. Independently evaluate the de Berlin expression at 100 and 214.37 degrees.',
         (1+c*tau)**5-e,tau.subs(e,1),s.solve(1+x*t-u,x)[0]-(u-1)/t,
         t50.diff(c)+(t50-100)/c,rounded(berlin(100),'0.760'),rounded(berlin(R('214.37')),'18.24'))
    ramp=-d+2*d*t/u
    net=c*u*(s.sinh(g*d)/(g*d)-1)
    test('1266 1267 1270 1271 1272 1273 1274 1274.2 1274.3 1277 1286 1287 1288 1289 1289.2 1768 1769 1772 1780',
         'The ramp is odd about the midpoint so linear exchange integrates to zero. Direct integration of the exponential instead gives cτ[sinh(γδ)/(γδ)−1], with positive quadratic and quartic terms.',
         ramp.subs(t,0)+d,ramp.subs(t,u)-d,ramp.subs(t,u/2+x)+ramp.subs(t,u/2-x),
         s.integrate(h*ramp,(t,0,u)),s.integrate(c*(exp(g*ramp)-1),(t,0,u))-net.rewrite(exp),
         s.series(net,d,0,6).removeO()-c*u*((g*d)**2/6+(g*d)**4/120))
