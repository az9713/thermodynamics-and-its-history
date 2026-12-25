"""Sound and heat capacity in Chapter 11, retaining each author's conventions."""
import sympy as s
from phase9_steps import R,rounded


def sound(case,given):
    def test(refs,note,*checks):
        case(11,refs,note,*checks)
    def print_check(refs,note,*checks):
        case(11,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,sqrt=s.pi,s.log,s.sqrt
    alpha=R('.00375')
    given(11,'27 38 39 40 41 42 46 47 48 49 50 51 52 53 54 55 56 61 62 63 65 66 67 69 71 77 78 79 80 81 82 83 88 89 90 91',
          'Reported barometer settings in metres. Group paired observations at each pressure. The two successive halvings put the last air reading at a quarter of the initial pressure.',
          R('.76')/2-R('.38'),R('.38')/2-R('.19'),R('.61')-R('.58')-R('.03'))
    test('57','Subtract the rising reading from the falling reading at 0.76 metre for air, hydrogen, carbonic acid and oxygen.',
         *(a-b-c for a,b,c in [(61,58,3),(92,77,15),(56,50,6),(58,56,2)]))
    test('10 11 16 18 114 118 118.2 122 124 208 236 238 249 252 252.2 1620 1641 2023',
         'Divide the circumference by the small-oscillation period. The same speed follows from falling half the head. Substitute pressure as weight per area. The linear expansion factor uses 1/β as temperature offset.',
         2*pi*h/(2*pi*sqrt(h/g))-sqrt(g*h),2*g*h/2-g*h,sqrt(2*h*(g/2))-sqrt(g*h),
         2*pi*h/(2*sqrt(h/R('39.2')))-pi*sqrt(R('39.2')*h),
         (356700/R('39.2'))*R('39.2')-356700,(1+alpha*t)/alpha-t-R(800,3))
    F=s.Function('F')
    U=F(x,t)
    W=s.Function('W')(x,t)
    density=d+e*U
    speed=e*W
    cont=density.diff(t)+(density*speed).diff(x)
    mom=density*(speed.diff(t)+speed*speed.diff(x))+a*density.diff(x)
    def linear(E):
        return E.diff(e).subs(e,0)
    test('134 138 139 140 155 158 159 159.2 160 161 162 164 169 170 172 174 175 176 177 180 180.2 183 185 187 187.2 188 188.2 191 194 293 293.2 293.3 296 320 325 327 342 344 347 353 354 355 360 361 362 362.2 1728 1789 1793 1794',
         'With body forces absent expand momentum and mass conservation to first order. Subtract the spatial derivative of the momentum equation from the time derivative of continuity. For either traveling profile the wave coefficient is the equilibrium pressure derivative. With an irrotational velocity the same operator acts on its potential, after absorbing an arbitrary time function.',
         linear(cont)-U.diff(t)-d*W.diff(x),linear(mom)-d*W.diff(t)-a*U.diff(x),
         linear(cont).diff(t)-linear(mom).diff(x)-U.diff(t,2)+a*U.diff(x,2),
         *(Y.diff(t,2)-v**2*Y.diff(x,2) for Y in (F(x-v*t),F(x+v*t))),
         (k*x).diff(x)-k*x/x,(d*(1+x)/d-1)-x)
    law=p*x/d*(1+k*(x/d-1))
    test('305 306 306.2 307 311 313 314 314.2 316 337 337.2 337.3 348 351 352 352.2 352.3 356 356.3 358 366 367 370 371 372 373 375 376 378 380 381 408 410 411 412 419 574 575 576 596 597 601 605 701 707 708 711 712 712.2 765 768 771 772 772.2 772.3 772.5 773 775 1123 1601 1606 1608 1665 1799 1865 1991',
         'Multiply the density and elasticity factors before discarding quadratic condensation. Differentiate at equilibrium. A power law has the same slope for exponent 1+κ. The older k denotes the increment where the later k denotes the full ratio. A Réaumur coefficient has divisor 240.',
         ((1+x)*(1+k*x)).diff(x).subs(x,0)-1-k,law.subs(x,d)-p,
         law.diff(x).subs(x,d)-p*(1+k)/d,(c*x**n).diff(x)-n*(c*x**n)/x,
         (k*x**n)*x**(-n)-k,sqrt(g*h/d)*sqrt(1+k)-sqrt(g*h*(1+k)/d),
         rounded(R(1038,915)**2-1,'0.2869'),R(240)*R('.2869')-R('68.856'))
    print_check('385 386 392 393 396 424 426',
         'The print gives 0,3922 and 94,3. The squared ratio 1080/915 less unity gives 0.39317 and the corresponding rise is 94.36. The other division gives 228.57 before truncation. The printed 279,395 differs from the root using the printed gravity and density.',
         rounded(R(1080,915)**2-1,'0.39317'),rounded((R(1080,915)**2-1)*240,'94.36'),
         rounded(80/R('.35'),'228.57'),rounded(sqrt(R('9.7979')*R('.76')*R('10475.68')),'279.296'))
    obs=R('337.18')/R('282.42')
    test('428 436 437 461 465 466 467 468 472 472.2 476 478 494 495 520 539 545 546 547 548 550 553 554 554.2 557 559 561 588 589.2 734 735 746 748 1482 1484 1485 1487 1489 1981',
         'Square the speed ratio, subtract unity, then invert the temperature correction. Convert Biot’s increment to centigrade with 5/4. A unit temperature rise requires reciprocal compression coefficient. Divide the excess capacity by the larger capacity.',
         rounded(obs**2,'1.425387'),rounded(obs**2-1,'0.4254'),
         R('.4254')*(1+6*alpha)/alpha-R('115.9924'),
         rounded(R('.4254')*(1+6*alpha)/alpha,'115.99'),R('68.856')*5/4-R('86.07'),
         (k*c-c)/(k*c)-1+1/k,alpha*(k*(1+alpha*t)/alpha)/(1+alpha*t)-k,
         1+116*alpha-R('1.435'),rounded(1+116*alpha/(1+alpha*R('12.5')),'1.4155'))
    print_check('503 504 510','The quoted one sixteenth is a rough estimate. The linear increment is 0.05625 and the square root gives a smaller increment.',
                30*alpha/2-R('.05625'),rounded(sqrt(1+30*alpha)-1,'0.05475'))
    test('614 616 618 636 1813 1823',
         'Equate the two heat transfers. Divide the rise by the fall. The comparison of calorimeter signals cancels the common denominator in E=mcF/h.',
         c*(a-t)-c*(a-t)/(t-b)*(t-b),rounded(R(45,43),'1.0465'),
         (m*c*f/h)/(n*d*g/h)*n*g/(m*f)-c/d)
    print_check('682 683 684 693 1843',
         'Solve the linear balance with the printed decimal inputs. The value 318.47 differs from the quoted 318°.4 by 0.07 degree. The two alternative mass ratios give markedly different results after subtracting twelve.',
         (a-b)*(R('30.5')*b/(a-b))-R('30.5')*b,
         *(rounded(R('30.5')*R(B)/(1-R(B))-sub,V) for B,sub,V in [
             ('.9126',0,'318.47'),('.8928',12,'242'),('.9324',12,'409')]))
    test('716 720 721 725 726 727 829 830 831 835 836 838 1880 1881 1997',
         'For each pair compare the finite fractional-change ratio with the log ratio inferred from a constant exponent. The rounded finite ratio 1.4953 reproduces 345.35. The quoted 3/2 instead gives 345.892.',
         *(rounded(expr,target) for A,B,J,K in [('1.36','1.24','1.5000','1.4294'),
             ('1.358271','1.2396','1.4953','1.4256')]
           for expr,target in [((R(A)-1)/(R(B)-1),J),(ln(R(A))/ln(R(B)),K)]),
         rounded(R('282.42')*sqrt(R(3,2)),'345.892'),
         rounded(R('282.42')*sqrt(R('1.4953')),'345.35'))
    heat=F(p)*m*r*t/p
    iso=F(m*r*t/v)*v
    rho=m*F(p)/u
    test('785 790 791 793 794 794.2 795 795.2 796 796.2 796.3 796.4 798 799 799.2 801 802 802.2 803 805 812 814 820 820.2 821 823 824 825 826 827 828 839 842 1852 1858 1867 1868 1869',
         'In the caloric model hold U fixed for the acoustic derivative and differentiate U separately at fixed pressure and at fixed volume. Their ratio is the reciprocal logarithmic derivative of f. The common cooling interval cancels in the heat ratio, whose differential limit yields the same expression.',
         rho.diff(p)-rho*F(p).diff(p)/F(p),1/rho.diff(p)-p/rho*F(p)/(p*F(p).diff(p)),
         heat.diff(t)-m*r*F(p)/p,iso.diff(t).subs(t,p*v/(m*r))-m*r*F(p).diff(p),
         (F(a)*v*(1-u/t))/(F(b)*v*(1-u/t))-F(a)/F(b),
         p**a/(p*(p**a).diff(p))-1/a,s.exp(a*p)/(p*s.exp(a*p).diff(p))-1/(a*p))
    P=R('766.5')
    A=R('13.81')
    B=R('3.611')
    temp=1/alpha+R('12.5')
    delta=temp*B/(P-B)
    K=A/(A-B)
    test('852 853 855 857 869 871 878 879 880 881 882 882.2 885 976 976.2 977 978 981 982 1016 1016.2 1017 1017.2 1018 1019 1024 1025 1285 1287 1287.2 1287.3 1288 1289 1291 1292 1617 1618 2002 2003',
         'Convert both pressure deficits to volumes at a common reference pressure. The relative temperature excess divided by relative volume gain cancels the final pressure. Retain all digits in the inferred heat of space before rounding the ratio.',
         v*(p-b)/p-v*(p-a)/p-v*(a-b)/p,1+b/(p-b)/((a-b)/(p-b))-a/(a-b),
         rounded((R('266.66')+R('12.5'))*B/(P-B),'1.32135'),
         rounded(K,'1.35405'),rounded(delta*P/(A-B),'99.31'),rounded((P-B)/(temp*P),'0.0035652'),
         1+delta*P/(A-B)*(P-B)/(temp*P)-K,rounded(116*(P-B)/(P*temp)+1,'1.4136'))
    print_check('887 896 909 910 911 912 913 916 918 921 922 924 925',
         'The volume multiplier gives 99 to whole degrees. The half increment gives 116.25 against 116,23. Solve the mixture equation as a weighted sum. Taking N=1000 gives a negative answer and reading the blurred sign as multiplication gives only 1.2623.',
         rounded(R('1.3212')*75,'99'),R('77.5')*3/2-R('116.25'),
         rounded((679*R('1001.164')-1000000)/R('1.164'),'-275094'),
         rounded((679*R('2.164')-1000)/R('1.164'),'403'),
         rounded(679*R('2.164')/(1000*R('1.164')),'1.2623'))
    given(11,'927 928','Printed capacity estimates for two pressures. Their mean is 408.5. The authors adopt 410 to the nearest ten.',R(400+417,2)-R('408.5'))
    test('939 940 944 945 946 949 953 954 966 967 1904 2027 2028',
         'Solve each proportion by multiplication and division. Subtract the temperature of the experiment only after solving for the absolute temperature.',
         rounded(102*80/R('30.24'),'269.8'),R(112000,400)-280,280-R('12.5')-R('267.5'),
         rounded(R(112000,410)-R('12.5'),'260.7'))
    tf=t*k*p/(p+(k-1)*q)
    gas1=q*v/(r*t)
    gas2=p*v/(r*tf)
    test('997 998 999 1001 1003 1009 1010 1011 1011.2 1012 1013 1013.2 1013.3 1890 1891',
         'For reversible expansion take logs of the pressure ratio. For a rigid vessel filling adiabatically use inflow enthalpy and final internal energy. Substitute the two ideal-gas mole counts, then cool at constant volume.',
         p*(q/p)**((k-1)/k)/q-(p/q)**(1/k),ln(p/q)/ln((p/q)**(1/k))-k,
         gas1*c*t+(gas2-gas1)*k*c*t-gas2*c*tf,
         p-p*t/tf-(k-1)*(p-q)/k,(c+r)/c-1-r/c)
    mean=(d/(c+w)+d/(c-w))/2
    test('1035 1037 1037.2 1037.3 1048 1048.2 1048.3 1052 1054 1063 1067 1112 1115',
         'Average the two transit times before inversion. Odd wind powers cancel, leaving a quadratic speed bias. Differentiate the square-root temperature factor separately.',
         rounded(R('9549.6')/R('54.6'),'174.901'),mean-d*c/(c**2-w**2),
         mean.series(w,0,3).removeO()-d/c*(1+w**2/c**2),d/mean-c*(1-w**2/c**2),
         rounded(25/R('340.9'),'0.0733'),sqrt(1+b*t).diff(t)-sqrt(1+b*t)*b/(2*(1+b*t)))
    print_check('1079 1080 1081 1081.3 1081.4 1089 1089.2',
         'Using the full printed constants gives 279.3322 against the printed 279.331. With the separately rounded 287.59 the corrected speed is 337.2046.',
         rounded(sqrt(R('9.80875')*R('.76')*R('10466.82')),'279.3322'),
         rounded(R('279.331')*sqrt(1+16*alpha),'287.59'),rounded(R('287.59')*sqrt(R('1.3748')),'337.2046'))
    moisture=(1-(R('337.202')/R('337.776'))**2)*8/3
    test('1107 1108','Invert the density factor for a component with relative density 10/16. Multiply the inferred partial-pressure fraction by the pressure in millimetres.',
         rounded(moisture,'0.00906'),rounded(moisture*757,'6.86'))
    test('1163 1169 1176 1179 1184 1188 1190 1190.2 1192 1193 1198 1199 1200 1206 1208 1208.2 1212 1218 1237 1242 1244 1244.2 1262 1497 1498 1499 1559 1563 1564 1565 1565.2 1940 1960 1966 1967',
         'In the radial expansion the odd constant term integrates to zero and the first moment supplies −K. Differentiate ρ=ρₑ/(1+z′) to first order. Combine the two minus signs in force and density gradient. Use P=2πHK(ρc)² and 2ε=g. Both traveling profiles solve the resulting wave equation.',
         s.integrate(x,(x,-1,1)),(d/(1+x)).diff(x).subs(x,0)+d,
         -4*pi*h*k*c*(1-t)*c*(-d)-2*(2*pi*h*k*d**2*c**2)*(1-t)/d,
         4*h*(g/2)*(1-R(1,2))-h*g,
         *(Y.diff(t,2)-a**2*Y.diff(x,2) for Y in [F(x-a*t),F(x+a*t)]))
    test('1240 1245 1245.2 1249 1256 1256.2 1256.3 1256.4 1257 1269 1276 1500 1505 1506 1520 1521 1524 1525 1528 1541 1544 1545 1546 1546.2 1549 1560 1630 1942 1952 1958 1959 1974',
         'On a constant caloric surface the two logarithmic partial derivatives have ratio −k. Differentiate both forms of the invariant. Substitute the gas equation, then compare log differentials of the squared pressure law to get d log c and the factor 1−θ.',
         *[r*Y.diff(r)+k*p*Y.diff(p) for Y in [F(p*r**(-k)),F(p**(1/k)/r),f+h*p**(1/k)/r]],
         (f+h*p**(1/k)/r).subs(r,p/(q*v))-(f+h*q*v*p**(1/k-1)),
         2*(1+(k/2-1))-k,rounded(sqrt((1+R('12.5')*alpha)/(1+R('7.5')*alpha)),'1.00908'))
    print_check('1555 1557 1558 1716',
         'A constant c+i implies dc=−di. Dividing by c requires the same divisor on both sides. With no latent contribution the speed is √2 times 283.4, against 400,4 in the print.',
         (c+(a-c)).diff(c),rounded(sqrt(2)*R('283.4'),'400.788'))
    def finite(a,b,p):
        return 1+b*(p-a)/((a-b)*(p-b))
    X,Y=R('16.3644'),R('4.4409')
    test('987 988 989 990 1093 1094 1095 1299 1301 1303 1304 1371 1372 1378 1381 1381.2 1382 1427 1428 1429 1430 1430.2',
         'Poisson’s finite ratio retains the initial-to-final pressure factor. The ratio of small changes omits it. Use negative deficits for the compression example, where both readings exceed 757.',
         finite(a,b,p)-1-(p/(p-b)-1)/((a-b)/(p-a)),
         rounded(finite(A,B,P),'1.34932'),rounded(X/(X-Y),'1.37245'),rounded(finite(-X,-Y,757),'1.37828'))
    alpha1=R('3.61')
    coeff=finite(A,alpha1,P)
    gamma=(A-alpha1)/(P-A)
    base=R('8327.66')*R('9.8087')
    test('1343 1351 1388 1389 1390 1392 1393 1394 1396 1397 1397.2 1398 1402 1406 1409 1409.2 1410',
         'Distinguish the 3.61 and 3.611 pressure deficits. The inferred temperature rise is (1/α+θ) times the excess pressure ratio. For the displayed speed use the stated rounded k of 1.3492.',
         rounded(coeff,'1.34919'),rounded(gamma,'0.013551'),rounded((coeff-1)*temp*gamma,'1.3210'),
         rounded(delta,'1.3214'),rounded(sqrt(base*R('1.3492')),'331.975'),
         rounded(temp*(coeff-1),'97.5'))
    print_check('1415 1416 1417','Subtract the 2.69 adjustment before squaring the measured speed. Infer the rise with γ=0.01355. This reproduces the stated mismatch with 1°,513.',
                rounded(((R('340.89')-R('2.69'))**2/base-1)*temp*R('.01355'),'1.5141'))
    test('1326 1444 1444.2 1444.3 1447 1447.2 1448 1449 1452 1453 1454 1459 1460 1461 1461.2 1461.3 1467 1468 1474 1475 1476 1491 1510 1511 1512 1513 1513.2 1513.3 1513.4 1513.5 1514 1517 1571 1572 1969',
         'Divide the two heat inputs for the same reference temperature rise. Eliminate the fractional compression, then integrate d log(1+αθ)=(k−1)d log ρ for constant k. Substitution in the gas law gives the pressure power and its acoustic derivative.',
         c*(w+n)/(c*n)-1-w/n,1/alpha-R(800,3),alpha*n/(1+alpha*t)*(t+1/alpha)-n,
         ln((r/d)**(k-1)).diff(r)-(k-1)/r,p*r/d*(r/d)**(k-1)-p*(r/d)**k,
         (p*(r/d)**k).diff(r)-k*p*(r/d)**k/r,
         rounded(((R('340.889')-R('.571'))/R('287.538'))**2,'1.4008'))
