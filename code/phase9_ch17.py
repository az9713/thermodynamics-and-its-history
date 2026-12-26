"""Chapter 17. Rankine and Clausius on heat and work."""
import sympy as s
from phase9_steps import R,rounded


def ch17(case,given):
    def test(refs,note,*checks):
        case(17,refs,note,*checks)
    def printed(refs,note,*checks):
        case(17,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    import ast
    from pathlib import Path
    from mpmath import mp

    def inputs(file, name):
        tree=ast.parse((Path(__file__).parent/'ch17'/file).read_text())
        return next(ast.literal_eval(node.value) for node in tree.body
                    if isinstance(node,ast.Assign) and getattr(node.targets[0],'id','')==name)

    given(17,'12 39 553','Dulong’s ratio and Holtzmann’s equivalent are imported from earlier chapters. The corresponding excess is 0.421 and 374 lies between 343 and 429.',
          R('1.421')-1-R('.421'),374-343-31,429-374-55)
    test('8 8.2 30 32 68 394 496 497','Take reciprocals of the two expansion coefficients separately. Rankine obtains 274.6 and Clausius rounds to 273.',
         rounded(1/R('.00364166'),'274.6'),rounded(1/R('.003665'),'273'))
    given(17,'34 35','Regnault’s two empirical inputs give total heat 637 and liquid specific heat 1.013 at 100 degrees.',
          R('606.5')+100*R('.305')-637,1+R('.00004')*100+R('.0000009')*100**2-R('1.013'))
    kap=a*n*m*b
    speed=s.solve(kap*(w/(3*g*b)+1)-t,w)[0]
    energy=k*speed/(2*g)
    gas=1/(a*n*f)
    cr=energy.diff(t)
    ratio=2*m/(3*k*f)
    test('91 93 95 97 100 100.2 100.3 101 101.2 102 103 103.2 105 108 109 109.2 112 112.2 112.3 112.4 113 128 129 152 152.2','Solve Rankine’s hypothesis for the squared vortex speed. Scale by k/(2g) and differentiate. Multiplying by N gives the pressure coefficient with D reciprocal to v. Zero T requires negative squared speed.',
         speed.subs(t,0)+3*g*b,speed-3*g*(t-kap)/(a*n*m),energy-cr*(t-kap),
         cr-3*k/(2*a*n*m),cr*ratio-gas,t/a*(1/v)/(n*f)*v-t*gas)
    density=3*f/(4*pi*r**3)
    du=-(x*c+y*d)/(u**2*h)
    test('127 132 133 136 141 142 142.2 144 145 146 147 147.2 148 161 162','At fixed mass the density varies as radius to power −3. Differentiate radius times u, then hold the enclosed mass integral fixed. Its upper derivative is u²ψ. Uniform ψ gives U equal to one.',
         density.diff(r)*r+3*density,4*pi*r**3*m/f*density/3-m,
         -8*pi*r**2*m/(k*f)*q*density*u*h*(u*x+r*y)-2*q*m/k*h*u**2*(-3*x/r-3*y/u),
         -3*u*du*h-3*(x*c+y*d)/u,9*s.integrate(s.integrate(z**2,(z,0,u))/u,(u,0,1))-1)
    U=s.Function('U')(t,v)
    D=c-(t-k)*r*U.diff(t)
    E=(t-k)*r*(1/v-U.diff(v))
    test('85 153 154 154.2 158 164 165 166 167 169 169.2 185 185.2 187 193 193.2 198 202 339 459 460 491','Substitute dD/D = −dv/v into radial work. The heat coefficients have curl R(1/v − Uᵥ), since the mixed derivatives cancel. Integrating the constant heat capacity over a loop gives zero, so equating work to J times heat gives pₜ.',
         D*x+E*y-c*x+(t-k)*r*(-y/v+U.diff(t)*x+U.diff(v)*y),
         E.diff(t)-D.diff(v)-r*(1/v-U.diff(v)),E-(t-k)*(E.diff(t)-D.diff(v)),j*(p/j)-p,c*(x-y)+c*(y-x))
    cv=D.subs(U,k/t).doit()
    cp=cv+E.subs(U,k/t).doit()*v/t
    test('159 160 200 205 206 209 210 213 213.2 213.3 213.4 213.5 213.6 214 216 218','Use U = κ/T and the slope v/T at constant pressure. At κ zero the capacities reduce to cᵣ and cᵣ + R, giving 1 + N for their ratio.',
         (k/t).diff(v),(r*t/p).diff(t)-r/p,cv-c-r*(k/t-k**2/t**2),
         cp-c-r*(1-k**2/t**2),cp.subs(k,0)/cv.subs(k,0)-1-r/c)
    test('14 219 219.2 219.3 219.4 224 225 226 227 228 229 230','Divide sound speed squared by g times the barometric head in air, correcting for thermal expansion. The excess over unity rounds to 0.4.',
         rounded(R('340.89')**2/(R('9.80896')*10513*R('.76')*(1+R('.003665')*R('15.9'))),'1.401'))
    A=R('274.6')
    test('231 231.2 231.3 231.4 232 233 235 235.2 235.3 290 458','Divide each air head by 274.6 and N. Use the displayed rounded capacities in the division by 0.1906, then convert per Celsius to per Fahrenheit.',
         rounded(7990/A/R('.4'),'72.74'),rounded(26214/A/R('.4'),'238.66'),
         rounded(R('.2669')/R('1.4'),'.1906'),rounded(R('72.74')/R('.1906'),'381.64'),
         rounded(R('238.66')/R('.1906'),'1252'),rounded(1252/R('1.8'),'695.6'))
    logp=a-b/t-g/t**2
    theta=t*logp.diff(t)
    steam=r*t*exp(-logp)
    ks=c+exp(logp)*steam.diff(t)
    test('63 66 67 238 239 240 241 243 243.2 243.3 243.4 244 244.2 244.3 244.4 246 247 248 293 310 314 315 316 317 319 320 396 397 416 417 418 418.2 420','Multiply the pressure fit by ln 10 before differentiating. For steam s = RT/p gives d ln s/d ln T = 1 − Θ, and p ds/dT contributes R(1 − Θ) to J h.',
         theta-b/t-2*g/t**2,t*steam.diff(t)/steam-1+theta,
         ks-c-r*(1-theta),t*steam.diff(t)/steam/theta+1-1/theta,
         steam*exp(logp).diff(t)-r*theta)
    test('258 266 267 267.2 268 269 271 272','Integrate by parts at both phase boundaries. The vapour product changes by R ΔT, the liquid leaves −∫σ dp. Suppressing the latter yields the constant-pressure approximation.',
         (steam*exp(logp)).diff(t)-r,(p*x+y*q)-p*x-q*y,
         c+exp(logp)*steam.diff(t)+steam*exp(logp).diff(t)-c-r)
    test('274 275 275.2 276 276.2 277 282 288 289 294','Round 0.305 J and the steam coefficient to whole feet before subtracting. Convert the metric coefficient separately.',
         rounded(R('.305')*1252,'382'),rounded(1696*R('.016')*2117/R('374.6'),'153.355'),
         rounded(1696*R('10.333')/R('374.6'),'46.783'),rounded(R('46.78')/R('.3048'),'153.48'),
         382-153-229,rounded(R(153,229),'.668'))
    printed('278','Rankine approximates 153/229 by two thirds. Cross multiplication leaves a difference of one.',3*153-2*229-1)
    printed('451 453 456','The printed 127.4 gives way to 127.22 on division. The two pressure conversions give 6.117663 and 6.117751 against the quoted 6.117662.',
            rounded(229/R('1.8'),'127.22'),rounded(R('8.276025')-ln(144)/ln(10),'6.117663'),
            rounded(R('7.831247')-ln(760/R('14.7'))/ln(10),'6.117751'))
    with mp.workdps(40):
        dec=mp.mpf
        B=mp.log(10)*10**dec('3.1851091')
        G=mp.log(10)*10**dec('5.0827176')
        def slope(T):
            return (B+2*G/T)/T
        def pres(T):
            return mp.exp(mp.log(10)*dec('7.831247')-B/T-G/T**2)*10333/760
        def frac(start,end):
            return R(str(1-mp.exp(mp.quad(lambda z: (153*slope(z+dec('274.6'))-382)/
                                         (1252*(dec('606.5')-dec('.695')*z)),[dec(start),dec(end)]))))
        root=(B+mp.sqrt(B**2+8*G*382/153))/(2*382/153)
        test('69 70 71 298','Convert the two common logs and solve the positive quadratic root at Θ = 382/153. This is an extrapolation.',
             rounded(R(str(root))-A,'1281.2'),rounded(R(str(pres(dec('474.6')))),'158738'))
        dx=-ks/(j*l)
        ds=(1-theta)/t
        test('300 302 302.2 302.3 302.4 309 309.2 309.3 309.4 313 318 321 326 330 331 332','Balance latent heat against x h dT. Divide d ln x by d ln s and use the product rule for xs. Adaptive quadrature of d ln x gives losses 0.1388 and 0.1477.',
             dx/ds+c*t/(j*l)*(r/c-1/(theta-1)),(dx+ds)*t/theta+(1+dx/ds)*(1-1/theta),
             R('.305')-1+R('.695'),rounded(frac('144.1','81.7'),'.1388'),rounded(frac('170.9','100'),'.1477'))
        lo,hi=map(dec,['274.6','474.6'])
        assert slope(hi)>dec('9.9036') and pres(hi)*slope(hi)/hi<3313
        assert (46.78*9.9036-3.313)>451.6 and 451.6/460>.305
        test('426 427 428 429 429.2 430 431 432 433 435','Θ decreases and stays above 9.9036. T² p″/p exceeds Θ(Θ − 3), so p′ increases to less than 3313. These outward bounds give a coefficient greater than 451.6 throughout.',
             theta.diff(t)+b/t**2+4*g/t**3,t**2*exp(logp).diff(t,2)/exp(logp)-theta*(theta-3)-b/t,
             rounded(R(str(slope(hi))),'9.904'),rounded(R(str(slope(lo))),'20.230'),
             rounded(R(str(pres(hi)*slope(lo)/lo)),'11695'),rounded(R('.305')-R('451.6')/460,'-.677'),
             rounded(R('.305')-R('451.6')/R('423.55'),'-.761'))
    reg={z:R(str(val))*10333/760 for z,val in inputs('ep171_numbers.py','REG').items()}
    crit={z:(R('46.78')*(A+z)/reg[z]-R('.001'))*(reg[z+10]-reg[z-10])/20/R('.305')
          for z in range(-20,221,10)}
    assert min(crit.values())>460
    test('389 389.2 389.3 389.4 390 393 395 400 403 404 443 444 444.2 446','For the pressure fit the continuous bound exceeds 451.6/0.305. Take centred differences over 20 degrees on Regnault’s grid. The least J giving h zero on 0 to 200 is about 1512, at 200.',
         rounded(min(crit[z] for z in range(0,201,10)),'1512'),rounded(crit[220],'1426.4'),
         rounded(772*R('1.8')*R('.3048'),'423.55'),R('1.0333')*10000-10333)

    # Clausius's two infinitesimal cycles
    test('531 533 539 539.2 540 544 554 556 557 567','Close the four projections in v. On the two isotherms the pressure gap is R dt/(v + dv), so multiplication by dv gives work R dv dt/v to second order. The heat coefficients are directional derivatives along the chosen path.',
         v+x+(y+z-x)-(v+y+z),r*y/(v+x)-r*y/v+r*y*x/(v*(v+x)),
         (r*y*x/(v+x)).diff(x).subs(x,0)-r*y/v,(l*x+c*y).diff(x)-l,(l*x+c*y).diff(y)-c)
    shift=(c+b*x)/(l+d*x)*y
    width=x+shift-c*y/l
    spent=l*x-(l+d*c*y/l-f*y)*width
    test('587 588 592 592.2 593 601 614 615 617 617.2 618 618.2 623 624 624.2 625 626 1282 1287','Expand the second adiabatic displacement at v + dv. The change in horizontal width contributes −cᵥ,ᵥ + cᵥ lᵥ,ᵥ/lᵥ and cancels the volume derivative of lᵥ. The mixed coefficient of consumed heat is lᵥ,ₜ − cᵥ,ᵥ.',
         (1/(l+d*x)).diff(x).subs(x,0)+d/l**2,shift*(l+d*x)-(c+b*x)*y,
         width.diff(x).subs(x,0)-1-(b/l-c*d/l**2)*y,
         spent.diff(x,y).subs({x:0,y:0})-f+b,spent.subs({x:0,y:0}))
    pressure=r*(a+t)/v
    Lv=U.diff(v)+j*pressure
    Cv=U.diff(t)
    test('627 628 630 631 632 634 635 645 654.2 656 657 661 661.2 663 669 670 671 674 677 677.2 677.3 682 694 695 695.2','Divide the oriented heat by work as both increments shrink. Subtract A p dv. On a rectangle integrate g along v and c along the base at v₀. Differentiation in t then adds c(v,t) − c(v₀,t) to c(v₀,t), giving a potential unique up to a constant.',
         Lv.diff(t)-Cv.diff(v)-j*r/v,(Lv-j*pressure).diff(t)-Cv.diff(v),
         s.integrate(Cv.diff(v),(v,x,v))+Cv.subs(v,x)-Cv,
         (U+c).diff(t)-U.diff(t),s.limit((j*r/v*x*y*z**2+z**3)/(r/v*x*y*z**2),z,0)-j)
    slope_ad=s.Function('B')(t)
    flow=exp(s.Integral(slope_ad,(t,a,t)))
    test('707 708 719 721 722 729 730 738 739 740 740.2 743 743.2 743.3 744 755 756 757 758 761 765 766 768 770 776 776.2 781 781.2 783 784','Differentiate the adiabatic ODE with respect to the starting volume. Its multiplier starts at one and varies by O(dt) for bounded slope derivative. Integrating width over dt gives O(ν³) area error. Lipschitz variation of the integrand gives the same order. Clockwise orientation reverses Green’s sign.',
         l*(-c/l)+c,flow.diff(t)-slope_ad*flow,flow.subs(t,a).doit()-1,
         s.integrate(x*z*(1+b*u),(u,0,y*z))-x*y*z**2-b*x*y**2*z**3/2,
         -(Cv.diff(v)-Lv.diff(t))-j*r/v,pressure.diff(t)-r/v)
    P,S,L,H=[s.Function(name)(t) for name in ['P','S','L','H']]
    volume=L+x*(S-L)
    heat=(1-x)*c+x*h
    test('819 820 824 829 834 839 843 844 845 847 848','A mass increment changes the adiabatic offset by (h − c) dm dt/r. Substitution in the returning latent heat leaves (r′ + c − h) dm dt plus a cubic term.',
         ((m+x)*h+(n-x)*c)-(m*h+n*c)-(h-c)*x,
         r*x-(r-b*y)*(x+(h-c)*x*y/r)-(b+c-h)*x*y-b*(h-c)*x*y**2/r,
         volume.diff(x)*P.diff(t)-(S-L)*P.diff(t))
    test('350 355 364 365 368 369 373 377 380 385 386 864 865 866 877 877.2 878 878.2 878.3 879 879.2 880 881 885 886 888','Differentiate the two-phase volume and apply the clockwise curl to p dV and to heat. Equivalently differentiate p(s − σ) and cancel the sensible work of the two legs in opposite directions. The surviving work is (s − σ) p′.',
         (P*volume.diff(x)).diff(t)-(P*volume.diff(t)).diff(x)-(S-L)*P.diff(t),
         (P*(S-L)).diff(t)-P*(S.diff(t)-L.diff(t))-(S-L)*P.diff(t),
         (H+c*t).diff(t)-H.diff(t)-c,H.diff(t)-heat.diff(x)-H.diff(t)-c+h)
    test('889 890 891 892 893 895 897','Suppressing work gives h = r′ + c. A constant total heat gives zero under that assumption, whereas Regnault gives 0.305. Positive work subtracts a positive amount.',
         R('-.695')+1-R('.305'),R('.305')-(R('.305')-j*x*y)-j*x*y)
    test('5 53 54 495 909 911 912 913 917 919 920 923 925 926 927 927.2 928 928.2','Internal energy depending only on t leaves cᵥ at fixed volume. From pv = R(a + t) at fixed p the expansion slope is R/p, adding AR to the heat capacity.',
         pressure*v-r*(a+t),j*pressure*v/(a+t)-j*r,(r*(a+t)/p).diff(t)-r/p,
         (H.diff(t)+j*pressure*r/p).subs(v,r*(a+t)/p)-H.diff(t)-j*r)
    test('933 935 937 938 939.2 943 943.2 943.3 947','Divide the constant-capacity adiabat by cᵥ T. The log primitive fixes T v^(k−1). Substitution in the gas law fixes p v^k. Eliminating v yields the temperature-pressure powers.',
         (ln(a+t)+j*r/c*ln(v)).diff(t)-1/(a+t),
         (ln(a+t)+j*r/c*ln(v)).diff(v)-j*r/(v*c),(c+j*r)/c-1-j*r/c,
         x**(k-1)*x-x**k,(x**(k-1))**k-(x**k)**(k-1))
    test('950 951 953 954 954.2 954.3','Integrate the isothermal heat coefficient and substitute the initial product p₀v₀.',
         s.integrate(j*pressure,(v,x,v))-j*r*(a+t)*ln(v/x),pressure.subs(v,x)*x-r*(a+t))
    test('959 960 963 1112','Cycle energy conservation gives Q₁ − Q₂ = AW. Equal heats would force zero work for positive A.',s.solve(q-y-j*w,w)[0].subs(y,q))
    test('1035 1039 1044','After equalising positive work outputs, the excess transfer is positive when ω₁ exceeds ω₂.',w/b-w/a-w*(a-b)/(a*b))
    rho=m*y/(n*w)
    surplus=m*y-n*w
    test('1105 1106 1124 1125 1126 1135 1137 1138 1139 1140 1145 1145.2 1150 1152 1153 1154 1155 1155.2 1155.3 1156 1157 1158 1159 1159.2 1163 1172 1173 1179','Pick m/n between W/W′ and (W/W′) ζ′/ζ by rational density. In the example 3√2/4 lies strictly between 1 and 1.1. Return surplus work as heat. Both transfer balances coincide and are positive, a contradiction. Exchange reversible engines to get equality.',
         surplus-(rho-1)*n*w,n*(w/a-j*w)-m*(y/b-j*y)-(n*w/a-m*y/b+j*surplus),
         n*w/a-m*y/b-n*w*(1/a-rho/b),surplus.subs(y,n*w/m),
         (3*sqrt(2)/4)**2-R(9,8),R('1.1')**2-R(9,8)-R('.085'))
    test('1058 1071 1077 1085 1206 1211 1221 1223 1229 1230 1231 1232 1232.2','One reservoir and positive work would allow heating a hotter body by friction. Reverse the cycle for negative work. Thus F(t,t) vanishes and the first variation in the colder argument has a minus sign.',
         j*w+(-j*w),s.limit(((t-(t-x))/c+b*x**2)/x,x,0)-1/c)
    test('1240 1240.2 1240.3 1240.4 1241 1243 1245 1249 1250 1293','Changing the heat denominator from Q₁ to Q₂ leaves a correction Aζ²/(1 − Aζ), bounded by 2Aζ² near zero. Likewise the correction in the gas denominator is second order.',
         x/(1-j*x)-x-j*x**2/(1-j*x),s.limit((x/c)/(1-j*x/c)/x,x,0)-1/c,
         s.limit(r*x*y/v/(l*x-b*x*y)/y,y,0)-r/(v*l))
    C=s.Function('C')(t)
    potential=r*(C-j*(a+t))*ln(v)+H
    test('1302 1303 1305 1306 1311 1317 1320 1320.2 1321 1322 1327','Integrate lᵥ − Ap at fixed t and add an arbitrary function of t. Differentiation recovers the two heat coefficients and curl AR/v.',
         potential.diff(v)+j*pressure-r*C/v,potential.diff(t)-H.diff(t)-r*(C.diff(t)-j)*ln(v),
         (r*C/v).diff(t)-potential.diff(t,v)-j*r/v)
    test('18 1342 1342.2 1345 1346 1347 1349 1350 1359 1360 1362','Equate work per unit heat for gas and two-phase cycles. For the ideal gas lᵥ = Ap fixes C = AT. Multiply the vapour work slope by this C to get latent heat.',
         r/v/(j*pressure)-1/(j*(a+t)),(j*(a+t)).diff(t)-j,
         (S-L)*P.diff(t)/(j*(a+t)*(S-L)*P.diff(t))-1/(j*(a+t)))
    test('1378 1379 1380 1382 1386 1387 1393','Set liquid volume to zero, use ideal vapour volume and integrate the resulting logarithmic pressure derivative for fixed latent heat from 100 degrees.',
         l/(j*(a+t)*r*(a+t)/p)/p-l/(j*r*(a+t)**2),
         s.integrate(1/(a+u)**2,(u,100,t))-(t-100)/((a+100)*(a+t)),
         a*l/((a+t)**2*(l/(j*(a+t)*(x-y)*p)))-j*p*(x-y)*a/(a+t))

    # Regnault data and Clausius's exponential interpolation
    liquid=1+R('.00004')*t+R('.0000009')*t**2
    latent=R('606.5')+R('.305')*t-s.integrate(liquid,(t,0,t))
    water=R('.305')-latent/(273+t)
    test('1395 1396 1397 1398 1399 1400 1457 1459 1461 1464 1465 1465.2 1467 1469 1470 1470.2 1480 1784 1787 1788 1789 1790 1792 1793 1794','Integrate the liquid polynomial first. Its sum with the latent-heat derivative is 0.305. On −20 to 230 the latent heat is positive and decreasing, so h increases to a still negative endpoint.',
         latent-R('606.5')+R('.695')*t+R('.00002')*t**2+R('.0000003')*t**3,
         latent.diff(t)+liquid-R('.305'),rounded(water.subs(t,230),'-.5736'),
         latent.diff(t,2)+R('.00004')+R('.0000018')*t)
    test('1403 1404 1405 1405.2 1410 1412','Divide common log differences by log₁₀ e. This is a centred estimate over ten degrees. Check the top pressure against the tabulated atmosphere conversion.',
         P.diff(t)/P-ln(P).diff(t),rounded(1/ln(10),'.43429'),
         s.expand_log(ln(reg[30]/reg[20]),force=True)-ln(reg[30])+ln(reg[20]),
         reg[220]*760/10333-17390)
    M,N,K=map(R,['31.549','1.0486','.007138'])
    Y=M-N*exp(K*t)
    Y0=Y.subs(t,0)
    Y100=Y.subs(t,100)
    kk=ln(R(200,121))/80
    nn=R('1.21')/((exp(80*kk)-1)*exp(45*kk))
    printed('1416 1416.2 1416.3 1416.4 1422 1422.2 1423 1425 1426 1427 1428','The smoothed ordinates are unavailable. Equal 80-degree steps make consecutive differences a geometric progression. From the published unsmoothed ordinates the fitted constants differ from the historical inputs.',
            Y.subs(t,45)-Y.subs(t,125)-N*exp(45*K)*(exp(80*K)-1),
            Y.subs(t,125)-Y.subs(t,205)-exp(80*K)*(Y.subs(t,45)-Y.subs(t,125)),
            rounded(kk,'.006282'),rounded(nn,'1.3970'),rounded(R('30.10')+nn*exp(45*kk),'31.953'))
    test('1429 1431 1433 1434 1435','Take common logs of the exponential term and apply the product rule to the normalized product. Setting n to zero gives 1/a for the ideal slope.',
         rounded(ln(N)/ln(10),'.02061'),rounded(K/ln(10),'.0031000'),
         ((a+t)*Y/(a*Y0)).diff(t)-(M-N*(1+K*(a+t))*exp(K*t))/(a*Y0))
    air=10333*R('.7733')
    d0=R('.622')
    test('1447 1449 1450 1451 1452 1453 1660 1662 1663 1665 1665.2 1670 1671 1673','Divide the air product by the steam product and normalize at zero. The fit cancels at 100 degrees when density is inferred from that fit. Changing d₀ therefore scales J inversely.',
         rounded((2*R('.06926')+R('1.10563'))/2,'.622'),rounded(d0*Y0/Y100,'.645'),
         rounded(d0*M/Y0,'.643'),rounded(air/(Y0*d0),'421.19'),rounded(air/(Y0*R('.643')),'407.4'),
         r*(a+t)/((a+t)*Y/(j*a))-j*r*a/Y)
    test('1490 1491 1492','Eliminate cᵥ using the ratio and solve cₚ − cₚ/k = AR.',s.solve(c-c/k-j*r,j)[0]-(k-1)*c/(r*k))
    printed('1496 1497 1498 1499 1501 1502','Clausius truncates R to 29.26. With the truncated value J is 369.89, against 370.01 without truncation.',
            rounded(air/273,'29.269'),rounded(1421*R('29.26')/(421*R('.267')),'369.89'),
            rounded(1421*air/(273*421*R('.267')),'370.01'))
    V0=R('.7733')*373/273
    test('1505 1506 1507 1507.2 1508 1509 1511 1513 1514 1515 1516 1517 1520 1524 1525 1525.2 1525.3 1525.4 1525.5 1525.6 1534 1535 1536 1537 1538 1543','Solve the fit for J, obtaining the multiplier 257 at 100 degrees. Neglect σ as in the comparison. Divide the air volume by each trial density before applying the rounded multiplier.',
         rounded(10333*273/(373*Y100),'257'),rounded(Y100,'29.408'),
         rounded(V0/d0,'1.699'),rounded(257*R('1.699'),'437'),rounded(V0/R('.6235'),'1.6946'),
         rounded(257*V0/R('.6235'),'435.5'),rounded(V0/R('.645'),'1.6381'),rounded(257*R('1.638'),'421'))
    left,right=[s.Function(name)(t) for name in ['left','right']]
    boundary=U.subs(v,right)-U.subs(v,left)
    flux=U.diff(v).subs(v,right)*right.diff(t)-U.diff(v).subs(v,left)*left.diff(t)
    test('1555 1565 1566 1579 1580 1585 1585.2 1600 1606 1606.2 1606.3 1608 1609 1610 1613 1616 1617 1619 1621 1625 1630 1631 1631.2 1632 2111 2112 2126 2127 2136 2148 2148.2 2163 2165 2174','Represent the pressure integral by endpoint values of a v primitive. Differentiating cancels the two adiabatic edge terms. Continuity gives the thin-strip limit. The integral of lᵥ − C pₜ then vanishes on every subinterval, forcing its continuous integrand to vanish.',
         boundary.diff(t)-flux-(boundary.subs(t,u).xreplace({left.subs(t,u):left,right.subs(t,u):right}).diff(u).subs(u,t)),
         s.limit((x*y+b*y**2)/y,y,0)-x,pressure.diff(t)/(C*pressure.diff(t))-1/C)
    test('1647 1647.2 1647.3 1647.4 1647.5 1648 1651 1652 1654 1656 1658','For gas differentiate at fixed v. For a mixture vary x at fixed t so that r dx divided by dV gives r/(s − σ).',
         pressure.diff(t)-r/v,l/volume.diff(x)-l/(S-L),P.diff(t)/(l/volume.diff(x))-(S-L)*P.diff(t)/l)
    test('1682 1683 1685 1688 1690 1693 1693.2 1693.3 1700 1701 1705 1705.2 1705.3 1705.4 1706 1707 1710 1721 1721.2 1722 1723 1725 1726 1728 1731 1732 1733 1733.2 1735 1736 1737 1739 1739.2 1799 1800 1801 1803 1803.2 1805 1806 1806.2 1808 1812 1813 1814 1815 1822','Express both saturation heat capacities in one system. Differentiating ps = RT makes λ′ = cₚ − Aσp′. Subtracting r/T restores the ideal-vapour expression, with the liquid term cancelling.',
         steam.diff(t)*exp(logp)-r*(1-theta),ks/j-c/j-r/j*(1-theta),cr*ratio-gas,
         c+j*exp(logp)*steam.diff(t)+j*(steam-L)*exp(logp).diff(t)-(c+j*r-j*L*exp(logp).diff(t)),
         c+j*r-j*L*exp(logp).diff(t)-j*(steam-L)*exp(logp).diff(t)-c-j*r*(1-theta))
    KW=R('1389.6')
    rf=R('153.48')
    test('1742 1743 1746 1746.4 1749 1753 1754 1760','Convert feet per Fahrenheit to feet per Celsius. Multiply the air value by 1.4 and form the steam ratio with the corrected capacities.',
         rounded(rf*R('.3048'),'46.78'),772*R('1.8')-KW,rounded(KW*R('.3048'),'423.55'),
         rounded(R('.1717')*R('1.4'),'.2404'),rounded(R('423.83')/R('270.35'),'1.568'))
    printed('1755 1756','Both printed capacities are one foot low. The product rounds to 423.83, leaving 270.35 after subtracting 153.48.',
            rounded(KW*R('.305'),'423.83'),rounded(KW*R('.305')-rf,'270.35'))
    with mp.workdps(35):
        def supplement(start,end):
            def rate(z):
                return (dec('153.48')*slope(z+dec('274.6'))-dec('423.83'))/(dec('1389.6')*(dec('606.5')-dec('.695')*z))
            return R(str(1-mp.exp(mp.quad(rate,[dec(start),dec(end)]))))
        test('1762 1763 1767 1768 1769 1770 1771 1773 1774 1775 1776 1776.2','Integrate d ln m along each cooling path with the revised heat capacity and J. Compare with the first calculation at the same endpoints.',
             rounded(frac('144.1','81.7'),'.1388'),rounded(supplement('144.1','81.7'),'.123'),
             rounded(supplement('170.9','100'),'.131'))
        th=R(str(slope(dec('374.6'))))
    given(17,'1780','The index is a work-law input. The two quoted indices differ by 1/42.',R(6,7)-R(5,6)-R(1,42))
    Tv=A+100
    dp=10333*th/Tv
    required=rf*Tv*th/latent.subs(t,100)
    test('1830 1831 1832 1833 1834 1835 1836 1841 1841.2 1843 1845 1846 1848 1850 1853 1855 1858 1861 1862 1874 1880','Keep the unrounded logarithmic slope in p′. Equating RΘ/J with r/T gives J* at each temperature. The 100-degree comparison gives 437.2 metres with Rankine’s origin and 435.3 with Clausius’s.',
         rounded(th,'13.38'),rounded(dp,'369.2'),rounded(dp/1000/R('423.55'),'.00087'),
         rounded(required*R('.3048'),'437.2'),rounded(required*373/Tv*R('.3048'),'435.30'),
         rounded(rf*th/KW,'1.478'),rounded((382-153*th)/1252,'-1.330'))

    # Thomson's engine comparison and finite temperature differences
    test('1923 1941 1953 1956 1959 1966 1969 2017 2032','Scale the reversible machine by Q₁′/Q₁. Hot exchanges cancel. Any excess work removes precisely the excess divided by J from the cold body. The auxiliary transfer of Q₁ leaves the same balance.',
         j*(q-(q-w/j))-w,(y-y*w/q/j)-(y-x/j)-(x-y*w/q)/j,(q-w/j)-q+w/j)
    test('2069 2082 2082.2 2083 2084 2093 2094 2095 2096 2099 2103 2103.2 2105 2107 2108 2109 2109.2','Write heat as dU + p dv/J. Then the putative work remainder is −J dU. Conversely zero circulation defines a path independent primitive. Differentiating either way gives the rectangular curl condition.',
         (pressure-j*(U.diff(v)+pressure/j)).diff(t)-(-j*U.diff(t)).diff(v),
         (U.diff(v)+pressure/j).diff(t)-U.diff(t,v)-pressure.diff(t)/j)
    test('2182 2183 2184 2185 2188','On the negative side use t = −η. Pressure differs by J times the change in the heat coefficient. Vertical sides produce a remainder of order η^(5/2), whose ratio to η³ diverges.',
         j*(x+x*sqrt(x))*x-j*x**2-j*x**R(5,2),
         s.limit(x**3/x**R(5,2),x,0))
    transfer=q*exp(-s.Integral(C,(t,t,a))/j)
    test('2195 2206 2208 2209 2210 2211 2212 2215 2215.2 2230 2230.2 2234 2241 2250 2261 2262 2263 2264 2264.2 2265 2267 2268 2268.2 2270 2276 2280 2281 2282','Each work balance multiplies the returned heat by 1 − F/J. Take logs and sum. The quadratic error tends to zero with mesh and uniform little-o errors vanish after summation. Differentiate the resulting exponential and check its hot-end normalization.',
         j*(q-q*(1-f/j))-f*q,s.limit((ln(1-x)+x)/x**2,x,0)+R(1,2),
         s.limit(n*((a-b)/n)**2,n,s.oo),transfer.diff(t)-C*transfer/j,transfer.subs(t,a).doit()-q)
    test('2287 2288 2289 2290 2293 2294 2295 2295.2 2297 2297.2 2298 2302','Subtract the returned exponential heat from the input. The Taylor coefficient of every positive order n has sign (−1)^(n+1). Factoring out θ gives a removable limit of one.',
         j*(q-q*exp(-x))-j*q*(1-exp(-x)),s.limit((1-exp(-x))/x,x,0)-1,
         *[(1-exp(-x)).diff(x,o).subs(x,0)-(-1)**(o+1) for o in range(1,9)])
    test('2311 2311.3 2319 2322','Convert degrees and feet separately. Compare the two heat intervals by integrating Regnault’s specific heat and dividing by the interval lengths.',
         (772+R(2,9))*9/5-1390,rounded(1390*R('.3048'),'423.67'),R('.3048')*9/5-R('.54864'),
         rounded(s.integrate(liquid,(t,R(115,9),R(140,9)))/5/s.integrate(liquid,(t,0,R(5,9))),'1.000737'))
    printed('2321','Rankine’s 423.54 differs from the result with the modern foot, 423.55.',rounded(KW*R('.3048'),'423.55'))
    def output(value):
        return 1390*(1-exp(-R(value)/1390))
    printed('2331 2332 2333 2333.2 2334 2335 2340','Use the unrounded exponential. The one-degree row yields 4.951 in place of 4.948 from rounded efficiency. At 220 degrees the lost fraction is 0.4576.',
            rounded(output('4.960'),'4.951'),rounded(1390*R('.00356'),'4.948'),rounded(output('850.34')/1390,'.4576'))
    test('2346 2347 2348 2349 2350','Recompute the listed examples with each integrated μ, including the two supplementary intervals.',
         rounded(output('435.69'),'374.02'),rounded(output('881.87'),'652.98'),rounded(output('143.06')/1390,'.098'),
         rounded(output('439.9'),'377.09'),rounded(output('446.2'),'381.67'))
    quality=(v-L)/(S-L)
    rate=H/(S-L)
    cap=c*(1-quality)+h*quality+H*quality.diff(t)
    test('2364 2370 2371 2377 2379 2380 2381 2382 2385 2386 2387 2388 2389 2393 2396 2397 2402 2403 2404 2406 2407 2408 2409','Solve the lever rule before taking either partial derivative. In the curl the derivatives of the two volumes cancel. The pressure derivative divided by the volume heat coefficient gives μ. Substitute J/T for the ideal scale.',
         volume.subs(x,quality)-v,quality.diff(v)*(S-L)-1,
         (S-L)*quality.diff(t)+(1-quality)*L.diff(t)+quality*S.diff(t),
         rate.diff(t)-cap.diff(v)-(H.diff(t)+c-h)/(S-L),P.diff(t)/rate-(S-L)*P.diff(t)/H,
         l*(j/(a+t))/j-l/(a+t))
    test('62 2418 2420 2421 2422 2430 2434 2438 2438.2 2439 2439.2 2448 2448.2 2448.3 2449 2450 2453 2456 2456.2 2457 2457.2 2457.3 2458 2459 2459.2 2461 2467 2467.2 2518 2519 2520 2521 2522 2523 2524','At fixed temperature pₜ/p = E/(1+Et), so integrating lᵥ gives isothermal work times this factor divided by μ. W = JQ fixes the coefficient. Integration over temperature then gives the log temperature ratio.',
         (p*(1+e*t)/v).diff(t)/(p*(1+e*t)/v)-e/(1+e*t),j*e/(1+e*t)-j/(1/e+t),
         ln(1+e*t).diff(t)-e/(1+e*t),1-(a+y)/(a+x)-(x-y)/(a+x))
    diff=1-(1-z)**u-z**u
    printed('59 2412 2413 2471 2471.2 2472 2475 2476 2477 2478 2479 2479.2 2480 2483 2484 2484.2 2486 2490 2491 2492 2493 2494 2495 2496 2498 2499 2505 2506 2506.2 2507 2508 2509 2511 2512 2514','Integrating the general μ puts the power on the returned fraction. The historical footnote powers the work fraction. At z = 1/2 equality requires 2^(1−α) = 1 and hence α = 1, which also suffices.',
            (k*ln(a+t)/j).diff(t)-k/(j*(a+t)),diff.subs(u,1),
            diff.subs(z,R(1,2))-1+2**(1-u),rounded(R(110,1)/(140+1/R('.00366')),'.2662'),
            rounded(diff.subs({z:R('.2662'),u:R('.9')}),'-.0607'),rounded(diff.subs({z:R('.2662'),u:R('1.1')}),'.0554'))

    # Rankine's finite reference volume
    phi=s.Function('phi')(v,t)
    shape=k/t+ln(v/x)-phi/r
    Gt=c/(t-k)+r*k/t**2
    test('2532 2533 2552 2559 2560 2561 2562 2564 2566 2567 2586 2586.2 2587 2587.2 2592 2596 2597 2599 2600','In mechanical units integrate Uᵥ = 1/v − pₜ/R from a fixed reference with φᵥ = pₜ. Set the reference value to κ/T and differentiate. Converting emitted heat to received heat reverses the sign.',
         shape.diff(v)-1/v+phi.diff(v)/r,shape.diff(t)+k/t**2+phi.diff(t)/r,shape.diff(v,t)+phi.diff(v,t)/r,
         c-(t-k)*r*shape.diff(t)-(t-k)*(Gt+phi.diff(t)),(t-k)*r*(1/v-shape.diff(v))-(t-k)*phi.diff(v))
    test('2574 2575 2602','For an ideal gas the primitive grows logarithmically. Its infinite-reference value diverges but fixed-temperature differences cancel the reference.',
         pressure.diff(t,2),pressure.diff(t)-r/v,s.limit(1/ln(x),x,s.oo),ln(v/x)-ln(y/x)-ln(v/y))
    test('2609 2610 2610.2 2610.3 2613 2616 2617 2618 2620 2621 2623 2625 2625.2 2626 2627 2635 2635.2 2635.3 2642 2642.2 2644 2645 2673 2684 2736 2739 2744 2745','Divide by T − κ. The result is dφ + g(T)dT, so on either adiabat dφ/dT = −g(T). Integration gives the same change on both sides. The isotherms therefore have equal φ widths.',
         (c*ln(t-k)-r*k/t).diff(t)-Gt,(Gt+phi.diff(t)).diff(v)-phi.diff(v,t),
         (x-z)-(y-z)-(x-y),phi.diff(v)*(-Gt-phi.diff(t))/phi.diff(v)+phi.diff(t)+Gt)
    test('60 2648 2648.2 2648.3 2648.4 2649 2649.2 2650 2650.2 2652 2653 2653.2 2656 2657 2658 2661 2749 2751 2752 2753 2754 2762','The integral of the exact differential vanishes. The two isothermal heats have common width and factors T₁ − κ and T₂ − κ. Subtract and divide by hot heat, then set κ to zero.',
         ((x-k)*w-(y-k)*w)/((x-k)*w)-(x-y)/(x-k),
         (x-k)*w/(x-k)-(y-k)*w/(y-k),((a+x)-(a+y))/(a+x)-(x-y)/(a+x))
    test('2766 2770 2770.2 2774 2776 2778 2779 2780 2781 2782 2783 2784 2785 2786 2787 2788 2790 2791 2792 2793 2794 2795 2815','Read μ from the isothermal coefficient and differentiate the log of T − κ. Dropping κ leaves J/T and C = T/J. The origins come from distinct expansion coefficients.',
         j/(t-k)*(t-k)*p/j-p,ln(t-k).diff(t)-1/(t-k),
         r/v/(j/(a+t))-pressure/j,rounded(1/R('.00366'),'273.22'),rounded(1/R('.00364166'),'274.6'))
    test('2796 2797 2798 2800 2801 2802 2803 2804 2806 2808 2810','For 140 to 30 degrees use 110/414.6 in Rankine and the integrated steam value 439.9 in Thomson.',
         A+30-R('304.6'),rounded(110/(A+140),'.2653'),rounded(output('439.9')/1390,'.2713'),KW-772*R('1.8'))
    printed('2826 2829 2830 2831 2832','The two temperatures imply 0.08537. Multiplication by the printed 0.08542 instead gives the quoted work 48.22.',
            rounded(1-R('349.26')/R('381.86'),'.08537'),rounded(R('564.5')*R('.08542'),'48.22'))
    test('2853 2855 2855.2 2856 2856.2 2860 2863 2867 2870 2871 2872 2873 2873.2 2874 2875 2876 2876.2 2876.3 2877 2879 2879.2 2880 2883 2884','Eliminate ΔU between the path heat and steady-flow balance. At constant temperature the endpoint products cancel for a perfect gas. Integrate 1/v and solve the residual heat equation for μ.',
         q+j*w-(q+j*(y-x))-j*(w+x-y),s.integrate(pressure,(v,x,v))-r*(a+t)*ln(v/x),
         s.integrate(pressure.diff(t),(v,x,v))-r*ln(v/x),
         s.solve(h-w*(1/j-1/(m*(a+t))),m)[0]-j/(a+t)/(1-j*h/w))

    # Expansion, throttling and exercises
    hot=(R('152.2'),R('180.3'))
    first=[s.integrate(water,(t,T,100)) for T in hot]
    pvterms=[Y.subs(t,T)*(273+T)/273 for T in hot]
    third=[-R('.305')*(T-100) for T in hot]
    second=[third[i]+pvterms[i]*(1-R(1,num)) for i,num in enumerate((5,10))]
    printed('2889 2890 2900 2901 2902 2902.2','Integrate the rational function h analytically from each hot endpoint down to 100. The results are 51.969 and 74.700, against 52.1 and 74.9 in print.',
            rounded(first[0],'51.969'),rounded(first[1],'74.700'))
    test('2912 2913 2918 2918.2 2920 2922 2924 2928 2929 2930 2931 2934 2934.2','Integrate p ds by parts and use h = λ′ − A(s − σ)p′. The second path keeps a pressure-ratio term. The third leaves only the liquid-volume correction to Δλ.',
         (P*(S-L)).diff(t)-P*(S-L).diff(t)-P.diff(t)*(S-L),
         x*y-z*w-(x*(y-l)-z*(w-l))-l*(x-z),
         rounded(pvterms[0],'44.298'),rounded(pvterms[1],'46.079'),
         rounded(second[0],'19.52'),rounded(second[1],'16.98'),rounded(third[0],'-15.9'),rounded(third[1],'-24.5'))
    columns=[inputs('ep178_numbers.py',name) for name in ('col2','col3')]
    assert all(col[deg]>0 for col in columns for deg in range(0,201,50))
    test('2938 2939 2942 2952','Check the sign at all five temperatures in both printed columns and the latent heat relation. At 100 degrees the difference is 0.041.',
         latent.diff(t)+liquid-R('.305'),rounded(-water.subs(t,100),'1.133'),
         R(str(columns[0][100]))-R(str(columns[1][100]))-R('.041'))
    content=U+j*P*v
    test('2969 2971 2972 2998 2999 3000 3000.2 3001 3004 3005 3006 3087 3088','Group the flow work with U. At fixed pressure the differential is heat. For steady insulated flow a gain of kinetic energy subtracts the same amount from heat content.',
         content.diff(t)-U.diff(t)-j*v*P.diff(t),content.diff(v)-U.diff(v)-j*P,
         s.solve(y+j*w**2/(2*g)-x,y)[0]-x+j*w**2/(2*g))
    mix=s.integrate(liquid,(t,0,t))+x*latent+j*P*L
    test('3011 3013 3014 3015 3028 3029 3031 3032 3033 3037','Add the flow term to the mixture internal energy. The x-dependent volume work cancels. For saturated vapour the heat content becomes λ + Aσp up to the reference constant.',
         mix.subs(x,1)-j*P*L-R('606.5')-R('.305')*t,
         j*P*volume-j*P*x*(S-L)-j*P*L,mix.diff(x)-latent)
    extras=[-third[i]+R(10333,1000)*(num-1)/421 for i,num in enumerate((5,10))]
    test('3045 3049 3049.2 3051 3053 3054 3056 3056.2 3060 3065 3069 3070 3071 3072 3645 3646 3648 3649 3653 3720 3721 3722 3731 3734 3735','Subtract the saturated outlet heat content with kinetic terms suppressed. Divide by inlet latent heat to get the largest initial liquid fraction. Retain all digits through the final division.',
         rounded(extras[0],'16.019'),rounded(extras[0],'16.02'),rounded(-third[0]+R(10333,1000)*4/424,'16.018'),
         rounded(extras[1],'24.712'),rounded(latent.subs(t,hot[0]),'499.20'),rounded(latent.subs(t,hot[1]),'478.78'),
         rounded(extras[0]/latent.subs(t,hot[0]),'.03209'),rounded(extras[1]/latent.subs(t,hot[1]),'.05162'))
    entropy=s.integrate(liquid/(273+t),t)+x*latent/(273+t)
    exit_x=[(entropy.subs({t:T,x:1})-entropy.subs({t:100,x:0}))*373/latent.subs(t,100) for T in hot]
    kinetic=[extras[i]+(1-X)*latent.subs(t,100) for i,X in enumerate(exit_x)]
    test('3094 3094.2 3095 3098 3099 3099.2 3099.3 3099.4 3100','Integrate the adiabatic equation with integrating factor 1/T for the heat form. Equate liquid entropy plus xr/T at both ends. Insert the resulting qualities in the kinetic energy balance.',
         (273+t)*entropy.diff(t)-(1-x)*liquid-x*water,(273+t)*entropy.diff(x)-latent,
         rounded(exit_x[0],'.909'),rounded(exit_x[1],'.873'),rounded(kinetic[0],'64.8'),rounded(kinetic[1],'92.8'))
    test('3080 3081 3082 3113 3114 3118 3118.2 3120 3126 3128 3131 3134 3135 3136 3137 3143 3145 3146 3150 3151','For ideal pv, enthalpy has volume derivative Uᵥ. Equality for all volumes at fixed t forces Uᵥ = 0. Conversely positive heat capacity ensures strict monotonicity in t. The example U = −ART makes the derivative vanish, losing uniqueness.',
         (U+j*pressure*v).diff(v)-U.diff(v),(H+j*pressure*v).diff(t)-H.diff(t)-j*r,
         (-j*r*(a+t)+j*pressure*v).diff(t),1/((a+t)/j)-j/(a+t))
    test('3155 3158 3159 3162 3162.2 3164 3165 3169 3177 3206 3263 3307 3310 3315 3492 3777','Check the notation concordance by reversing the temperature shift, using the vortex scale and ideal ratio, and taking the logarithmic derivative of the pressure fit. A constant-capacity differential integrates to zero on return.',
         (a+t)-a-t,energy.subs(t,kap),cp.subs(k,0)/cv.subs(k,0)-1-r/c,
         exp(logp).diff(t)/exp(logp)-b/t**2-2*g/t**3,c*(x-y)+c*(y-x))
    given(17,'3596','Rankine omits the molecular integration for U = κ/T. It is an input here. Its derivative is −κ/T².',(k/t).diff(t)+k/t**2)
    test('3371 3372 3375 3376 3381 3389 3758 3770 3771 3776','Convert the separate temperature offsets and steam units. Thomson’s unit heat convention scales W by J for full conversion.',
         rounded(1/R('.003665'),'273'),A*R('1.8')-R('494.28'),rounded(1/R('.00366'),'273.22'),
         rounded(R('46.78')/R('.3048'),'153.48'),(772+R(2,9))*9/5-1390)
    test('3403 3409 3412 3413 3414 3415 3416 3417 3418 3632 3707 3710','At 100 degrees evaluate C and μ in their separate units. Compare holding μ at the hot end with integrating J/T. Use 10/373 before rounding the exponential.',
         (S-L)*P.diff(t)/(C*(S-L)*P.diff(t))-1/C,rounded(R(373,421),'.886'),rounded(R(1390,373),'3.7265'),
         rounded(1-exp(-R(10,373)),'.026453'),rounded(ln(R(373,363)),'.027176'),
         rounded((1-exp(-R(10,373)))*373/10,'.98671'))
    test('3439 3440','Scaling each leg by ν makes the leading rectangular area quadratic.',(x*z)*(y*z)-x*y*z**2)
    equivalent=k*r/(c*(k-1))
    test('3392 3393 3394 3395 3599 3600 3601 3603 3604 3605 3606 3608 3658 3659 3660 3661 3662 3665 3666 3673 3673.2 3674 3675','Use the truncated gas coefficient in the exercise and vary the ratio at fixed specific heat. Compare the two capacities and differentiate with respect to k.',
         rounded(air/273,'29.269'),rounded(equivalent.subs({k:R('1.410'),r:R('29.26'),c:R('.2669')}),'377.02'),
         equivalent.diff(k)+r/(c*(k-1)**2),
         rounded(equivalent.diff(k).subs({k:R('1.421'),r:R('29.26'),c:R('.267')}),'-618.30'),
         rounded(R('1.410')-1,'.4'))
    test('3610 3611 3612 3614 3615 3617 3618 3619 3681 3682 3684 3685 3687 3688 3691 3693 3696 3701 3702','Compute work and rejected fractions separately. For the cascade weight the second efficiency by the first rejected fraction. The intermediate absolute temperature cancels identically.',
         rounded(R(110,423),'.26005'),rounded(110/(A+150),'.25907'),rounded(R(313,423),'.73995'),
         rounded(R('423.55')*110/423,'110.14'),rounded(R(50,423),'.11820'),rounded(R(373,423),'.88180'),
         rounded(R(60,373),'.16086'),(x-z)/(a+x)+(a+z)/(a+x)*(z-y)/(a+z)-(x-y)/(a+x))
    zz=R(100,373)
    test('3638 3639 3640 3641 3643 3644 3712 3712.2 3713 3714 3715 3717 3718','Evaluate the two powers with α = 21/20. At the midpoint the difference simplifies to 1 − 2^(−1/20).',
         rounded(zz,'.26810'),rounded(1-(1-zz)**R(21,20),'.27943'),rounded(zz**R(21,20),'.25102'),
         rounded(diff.subs({z:R(1,2),u:R(21,20)}),'.03406'))
    f7=s.cancel(water*(273+t))
    assert f7.subs(t,R('484.435'))<0<f7.subs(t,R('484.436'))
    test('3657 3736 3737 3738 3742 3743 3743.2 3744 3748 3753','Multiply by the positive absolute temperature. The cubic derivative equals liquid specific heat, at least one for t ≥ 0. Its unique positive zero lies between 484.435 and 484.436 degrees, outside the data range.',
         f7.diff(t)-liquid,f7.subs(t,0)+R('523.235'),rounded(water.subs(t,0),'-1.91661'),
         rounded(water.subs(t,100),'-1.13334'),rounded(water.subs(t,200),'-.67661'))
