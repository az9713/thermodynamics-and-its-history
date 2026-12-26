"""Chapter 19. Engine cycles and measured heat."""
import sympy as s
from phase9_steps import R,rounded


def steam(case,given):
    def test(refs,note,*checks):
        case(19,refs,note,*checks)
    def printed(refs,note,*checks):
        case(19,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    B=R('.000000258')
    A=R('.00004227')
    cut=u/(u+c)+ln((l+c)/(u+c))
    prim=a*(u+c)*(n/q+p)*ln((x+c)/(u+c))-a*n*x/q
    # h denotes steam supply. Eliminate admission pressure using the steam balance.
    inlet=s.solve(h*l-v*a*(u+c)*(n+q*p),p)[0]
    stroke=a*p*u+prim.subs(x,l)-prim.subs(x,u)
    speed=s.solve(stroke.subs(p,inlet)-r*a*l,v)[0]
    test('14 18 19 21 22 23 24 25 29 33 34 35 36 40 55 57 59 62 64 67 68 69 77 78 79 82 83 250 251 252 253 254','Normalize the empirical denominator by 10000. Integrate the pressure with clearance, add the initial rectangle and substitute the steam balance. No expansion gives the full-stroke case.',
         10000/(R('.4227')+R('.00258')*p)-1/(A+B*p),
         rounded(1/B,'3875969'),rounded(A/B,'163.84'),
         prim.diff(x)-a*((u+c)*(n/q+p)/(x+c)-n/q),
         a*p*u+prim.subs(x,l)-prim.subs(x,u)-a*((u+c)*(n/q+p)*cut-l*n/q),
         stroke.subs(u,l)-a*p*l,speed-h*cut/(a*(n+q*r)),
         10000/(R('1.421')+R('.0023')*p)-1/(R('.0001421')+R('.00000023')*p))
    integral=p*v*f*(1-x**(1-1/f))/(1-f)
    ratio=R(7200,648)**R(6,7)
    vol=R('8.7825')
    test('88 90 90.2 94 95 96 104 107 116 123 124 127 137 140 141 143 144 145 145.2 146 147 148 150 159 168 170 173 175 177 178 179 272','Differentiate the polytropic work primitive in the expansion ratio. Deduct clearance, exhaust and friction work and substitute the six-sevenths exponent.',
         integral.diff(x)-p*v*x**(-1/f),integral.subs(x,1),
         p*(v-c*x*v)+integral-q*v*x*(1-c)
         -v*(p*(1/(1-f)-f*x**(1-1/f)/(1-f)-c*x)-q*(1-c)*x),
         (p*x**(-1/f)).subs({p:7200,x:ratio,f:R(6,7)})-648,
         rounded(ratio,'7.877'),7200*vol-63234,rounded(vol*20*ratio/21,'65.886'),
         rounded(72*R('65.886'),'4744'))
    rows=[(74,57247,4238480,'128.44',631670,4572250),(136,39465,5356860,'162.33',798350,5778700),(255,22865,5819300,'176.34',867260,6277560)]
    printed('183 184 187 188 189 190 191 192 193 198 200 202 204 205 207 210 212 215 218 221 222 223 224','Divide all three work totals by force, 33000, coal and water independently. The speeds are rounded to integers. Compare the coal and water discrepancies in work units to two decimals. Reconstruct the separate load from pressure and area.',
            *(rounded(R(work,load),str(speed)) for speed,load,work,*rest in rows),
            *(rounded(R(work,33000),hp) for _,_,work,hp,_,_ in rows),
            *(rounded(work/R('6.71')-coal,target) for (_,_,work,_,coal,_),target in zip(rows,['-3.83','-10.21','-2.18'])),
            *(rounded(work/R('.927')-water,target) for (_,_,work,_,_,water),target in zip(rows,['4.58','5.50','2.03'])),
            rounded(R('9.663')*144*R('19.507'),'27143'),90*27143-2442870)
    # x and y measure the hot and cold temperatures above kappa.
    # Determine the two cold endpoints independently from constant potential.
    phi=s.integrate(h/t,(t,y,x))
    VD=s.solve(q*(d-v)-phi,d)[0]
    VC=s.solve(q*(d-v)-phi-l/x,d)[0]
    sat=s.Function('P')(t)
    width=s.solve(sat.diff(t)*w-q*(VC-VD),w)[0]
    strip=s.integrate(s.cancel(width*sat.diff(t)),(t,y,x))
    test('297 300 305 305.2 310 313 320 321 324 327 329 330 331 332 334 340 341 349 359 382 382.2 383 384 386 390 390.2 403 404 405 416 426 430 435 436 438 455 461 462 478 479 481 483 513 523','Scale F by k. The two adiabats keep the same span. Multiplying width by pressure slope cancels the derivative, leaving a constant strip area per degree. Solve each liquid logarithm independently.',
         s.integrate(k*t,(d,0,l/(k*x)))-t*l/x,
         VD-v-h*ln(x/y)/q,VC-v-(h*ln(x/y)+l/x)/q,
         strip-l*(x-y)/x,strip-(l-y*q*(VC-VD)),
         R('414.6')-R('2.1')-R('412.5'),rounded(strip.subs({x:R('412.5'),y:R('312.5')})/l,'.24242'))
    T,U,G=map(R,['412.5','312.5','372.5'])
    L=R('707445.36')
    liquid=R('.017')
    slope=R('8.2075')
    printed('537 546 549 562 562.2 563 570 571 572 612 622 633 640 665 671','Distinguish the historical logarithm 0.288 from ln(412.5/312.5). Reconstruct the two volumes with the historical product before comparing the modern area.',
            1398*R('.288')-R('402.624'),rounded(ln(T/U),'.278'),
            rounded(liquid+R('402.624')/slope,'49.1'),
            rounded(liquid+(R('402.624')+L/T)/slope,'258.03'),
            rounded(L/T,'1715.0'),rounded(R('153.34')*R('49.055'),'7522'))
    test('688 690 696 697 698 699 699.2 704 713 714 715 730 732 736 741 743 744 745','Divide the linear latent heat law by absolute temperature. Its constant slope cancels between endpoints. The logarithmic remainder increases above unity. Invert the lever rule.',
         (a-b*y)/y-(a-b*x)/x-a*(1/y-1/x),
         (x-1-ln(x)).diff(x)-1+1/x,(w-(n*v+(1-n)*w))/(w-v)-n,
         rounded(796*R('1389.6'),'1106122'),R('.695')*R('1389.6')-R('965.772'))
    area=k*(x-y-y*ln(x/y))
    test('789 795 796 798 804 806 807 808 810 815 819 820 824 825 831 832 833 856','Integrate the liquid wedge by parts, check its zero-width endpoint and subtract Carnot work on sensible heat.',
         area.diff(y)+k*ln(x/y),area.subs(y,x),
         area-k*(x-y)**2/x+k*y*(ln(x/y)-(x-y)/x),
         (ln(x)-(x-1)/x).diff(x)-1/x+1/x**2,rounded(L*(T-U)/T,'171501.9'))
    VG=(L/T+1409*ln(T/G))/R('75.617')
    wedge=area.subs({k:1409,x:T,y:G})
    rect=(R('2116.4')-R('153.34'))*VG
    partial=wedge+L*(T-G)/T+rect
    printed('871 871.2 871.3 888 907 907.2 909 914 914.2 920 932 944 951 994 1001','Add the liquid wedge, constant-span strip and exhaust rectangle. Distinguish the rounded volume used in the historical work and efficiency. The printed quotient rounds to 0.1412 instead of 0.1413.',
            rounded(wedge,'2825.48'),rounded(L*(T-G)/T,'68601'),
            rounded(partial/(L+1398*(T-U)),'.14126'),2818+68601+48250-119669,
            rounded(VG,'24.58'),rounded(R(119669,847245),'.1412'),
            rounded(R('24.60')/R('8.004'),'3.07'),rounded((T-U)/T,'.2424'))
    import ast
    from pathlib import Path
    tree=ast.parse(Path(__file__).with_name('ch19').joinpath('ep194_hirn.py').read_text())
    runs=next(ast.literal_eval(node) for node in ast.walk(tree) if isinstance(node,ast.List) and len(node.elts)==7 and isinstance(node.elts[0],ast.Tuple))
    hot,cold=[],[]
    for label,*data in runs:
        mass,water,out,other,i0,inlet,extra,temp,qp,rp,diff,cap=[R(str(ti)) if ti else R(0) for ti in data]
        hot.append(mass*(R('606.5')+R('.305')*temp+extra*cap-(other if label=='2B' else out)))
        cold.append(water*(out-inlet))
        assert qp-rp-diff=={'1C':20,'3A':R('-.35')}.get(label,0)
    printed('1042 1045 1048 1065 1073 1074 1074.2 1074.3 1116 1119 1184 1187 1199 1200 1202 1204 1210 1213 1216 1217 1219 1222 1223 1224 1226 1241 1242 1242.2 1243 1244 1245 1245.2 1246 1247 1248 1251 1252 1253 1255 1265 1266 1267 1268 1269 1270 1271 1273 1287 1289 1295 1296 1298 1300 1397','Recompute all seven heat balances using each printed superheat coefficient. The two subtraction discrepancies are 20 and −0.35. Recheck the alternative injection mass independently.',
            *(rounded(hot[i],goal) for i,goal in enumerate(['228.161','268.612','285.889','158.801','213.071','126.822','150.955'])),
            *(rounded(cold[i],goal) for i,goal in enumerate(['187.934','228.348','228.298','128.299','182.748','106.736','129.641'])),
            rounded(R('5.84004')*R('32.18'),'187.932'),8700-116*75,6750-90*75)
    T1,T0=R('472.85'),R('372.85')
    mass=T0/R('536.5')*(R('464.3')/T1+R('1.026')*ln(T1/T0))
    printed('1489 1489.2 1490 1491 1495 1497 1500 1502 1502.2 1503 1504 1508 1510 1513 1516 1537 1537.2 1538 1541 1586 2999 2999.2 3000 3001 3002 3004 3006 3007 3007.2 3010 3011 3017 3023 4436 4532 4533 4535 4536 4537','The integrated adiabatic equation gives 0.85182 at the lower endpoint. The historical value 0.85165 has a different last pair of digits.',
            rounded(mass,'.85182'),rounded(1-mass,'.14818'),rounded(mass-R('.85165'),'.00017'))
    observed=[151,126,177,159,204,173,275,120,185]
    col70=[333,380,439,394,486,427,651,321,415]
    col75=[311,355,410,368,454,398,608,300,388]
    shares=[R(meas,corr) for meas,corr in zip(observed,col70)]
    test('1569 2913 2920 2921 2924 2928 2932 2933 2974 2976 3920 3931 3938 4055 4239 4243 4332 4333 4430 4507 4509 4528',
         'Subtract the reported heats in run 1A. Keep the sign convention of the printed difference distinct. Compare the nine observed equivalents with the corrected 70 percent column and reconstruct both printed means. Check the seven work-to-heat quotients.',
         R('228.16')-R('187.82')-R('40.34'),rounded(min(shares),'.33'),rounded(max(shares),'.45'),
         rounded(R(sum(col70),9),'427'),rounded(R(sum(col75),9),'399'),
         *(rounded(F/R(str(data[-2])),target) for F,data,target in zip(
             [11250,11250,11250,8700,8700,6750,6750],runs,
             ['278.9','279.4','295.4','285.2','270.8','314.0','298.9'])))
    fn=s.Function('U')(v,t)
    pr=s.Function('p')(v,t)
    X=fn.diff(v)+a*pr
    Y=fn.diff(t)
    test('1611 1612 1621 1625 1628 1629 1641 1642 1643 1644 1645 1646 1647 1648 1657 1658 1661 1662 1663 1670 1671 1672 1673 1675 1676 1677 1678 1681 1687 1688 4279 4280 4284','Solve the entropy balance for rejected heat and eliminate it. Set the mixed derivative difference of heat divided by temperature to zero and use the work term from the first law.',
         (q-t*(q/u+n))/a-q*(u-t)/(a*u)+t*n/a,
         t*t*((Y/t).diff(v)-(X/t).diff(t))-X+t*a*pr.diff(t),
         a*t*(r*t/v).diff(t)-a*r*t/v)
    mr=s.Function('M')(t)*s.Function('L')(t)
    product=s.Function('V')(t)
    test('1704 1705 1706 1707 1708 1710 1714 1718 1720 1721 1722 1723 1724 1725 1726 1727 1727.2 1728','Use the product rule on vapour mass times latent heat. Divide by absolute temperature for the adiabatic primitive, then integrate the pressure work by parts.',
         t*(mr/t+m*c*ln(t)).diff(t)-mr.diff(t)+mr/t-m*c,
         (product*pr).diff(t)-product*pr.diff(t)-pr*product.diff(t))
    out=r*y/x-m*c*y*ln(y/x)
    total=(r-out+m*c*(x-y))/a+u*(p-q)
    endpoint=s.solve(w/y-r/x+m*c*ln(y/x),w)[0]
    entropy_in=r/x+s.integrate(m*c/t,(t,y,x))
    test('1745 1750 1751 1765 1770 1772 1775 1777 1777.2 1778 1788 1806 1807 1808 1809 1810 1811 1812 1813 1813.2 1814 1815 1817 1818 1819 1822 1823 1825 1829 1830 1837 1838 1843 2268 2269 2278 2287 2287.2 2287.3 2292 2292.2 2293','Sum admission, expansion, exhaust and both pump terms. At equal endpoint temperatures the latent terms cancel. At condenser pressure the remaining expression equals the reversible heat bound.',
         endpoint-out,
         v*b+m*d*b+u*p-v*b+(r-endpoint+m*c*(x-y))/a-u*q-m*d*q+m*d*q-m*d*b-total,
         total.subs(q,p)-(r+m*c*(x-y)-y*entropy_in)/a,
         total.subs(y,x)-u*(p-q),total.subs(q,p)-(r*(x-y)/x+m*c*(x-y)*(1+y*ln(y/x)/(x-y)))/a)
    S=(1+(1-z)*ln(1-z)/z)/z
    test('1852 1854 1860 1862 1863 1864 1866 1871 1872 1876 1887 1888','Subtract adjacent logarithm coefficients to get 1/[n(n+1)]. Telescope at unity and take the analytic limit at zero.',
         1/n-1/(n+1)-1/(n*(n+1)),s.limit(S,z,0)-R(1,2),s.limit(S,z,1,dir='-')-1,
         *((z*S).series(z,0,7).removeO().coeff(z,i)-R(1,i*(i+1)) for i in range(1,7)))
    latent=lambda T:R(607)-R('.708')*T
    cap=R('1.013')
    J=R('423.55')
    import csv
    with Path(__file__).with_name('ch19').joinpath('step6-checks/clausius/gtable.csv').open() as stream:
        tab={int(row[0]):tuple(map(R,row[1:])) for row in list(csv.reader(stream))[1:]}
    # Saturation volume follows from Clapeyron. The mercury conversion
    # cancels between the pressure drop and the slope in the volume.
    work={}
    loss={}
    input_heat=latent(150)+cap*100
    supplied_entropy=latent(150)/423+cap*ln(R(423,323))
    for Tc in range(50,151,10):
        P,dP,_=tab[Tc]
        heat_per_degree=latent(150)/423+cap*ln(R(423,273+Tc))
        expansion=heat_per_degree*(P-tab[50][0])/dP
        work[Tc]=J*(latent(150)+cap*(150-Tc)-(273+Tc)*heat_per_degree+expansion)
        loss[Tc]=(input_heat-work[Tc]/J)/323-supplied_entropy
    test('1902 1909 1915 1925 1925.2 1930 1931 1932 1933 1935 1970 1971 1976 1995 2016 2062 2065 2065.2 2066 2067 2068 2068.2 2069 2070 2071 2082 2087 2089 2091 2094 2112 4439 4440 4441 4442 4443 4444 4541 4542 4554 4554.2','Separate latent and sensible heat and evaluate at 150 and 50 degrees. Use the pressure table to calculate expansion work independently at eleven cutoffs. Compare the work shortfall in heat units divided by sink temperature with the reported uncompensated transformation.',
         latent(150)-R('500.8'),cap*100-R('101.3'),(r+m*c*(x-y)-a*total.subs(q,p))/y-r/x-m*c*ln(x/y),
         ((q-a*w)/y-entropy_in).diff(w)+a/y,loss[50],
         *(rounded(work[Tc],goal) for Tc,goal in [(50,'55672'),(100,'40035'),(150,'18194')]),
         *(rounded(loss[Tc],goal) for Tc,goal in zip(range(60,151,10),
             ['.0083','.0280','.0539','.0832','.1143','.1462','.1784','.2106','.2425','.2739'])))
    law=m*b/v-d
    I=m*b*ln(v)-d*v
    test('2164 2166 2167 2168 2174 2177 2177.2 2213 2214 2216 2219 2221 2222 2223 2223.2 2227 2231 2233 2238 2244 2245 2246 2247 2261 2265 2266 4307 4311 4312','Integrate the inverse-volume pressure law from cutoff. Add the admission rectangle and subtract exhaust and pump work, then divide by steam mass.',
         I.diff(v)-law,law.subs(v,e*w)*(e-f)*w+I.subs(v,w)-I.subs(v,e*w)-w*(1-f)*q-l*m*x*(p-q)
         -(m*b*((e-f)/e+ln(1/e))-w*(1-f)*(q+d)-l*m*x*(p-q)),
         b/(e*(b/(e*(d+p))))-d-p)
    def pg(T):
        i=int(T)
        P,G,_=tab[i]
        Q,H,_=tab[i+1]
        D=T-i
        return P+G*D+(3*(Q-P)-2*G-H)*D**2+(G+H-2*(Q-P))*D**3,G+(H-G)*D
    kg=R('13.596')
    coef=J/kg
    hi=R('152.22')
    lo=R('60.46')
    eps=R('.05')
    ell=1/(1-eps)
    sig=R('.001')
    lowvol=coef*latent(100)/(373*tab[100][1])
    tg=(273+hi)*pg(hi)[1]
    adjust=(latent(100)-cap*(hi-100))*coef/lowvol+3040
    test('2301 2302 2303 2304 2305 2311 2329 2332 2334 2335 2336 2337 2350 2360 2374 2378 2383 2386 2400 2406 2411 2413 2445 2445.2 2445.4 2445.5 2445.6 2445.7 4317 4556 4558 4560','Read the pressure and local slope of the steam table. Convert the mechanical equivalent to mercury units. Subtract integrated sensible heat from the two total-heat laws separately.',
         rounded(tab[40][1]*313,'919'),rounded(coef,'31.1525'),latent(100)-R('536.2'),
         R('606.5')+R('.305')*100-100*cap-R('535.7'),rounded(ell,'1.053'))
    V=R('.6')
    C=(latent(hi)*coef+eps*V*adjust)/(V-ell*sig)
    slope1=cap*(ell+eps*V/lowvol)*coef/(V-ell*sig)
    slope2=(eps*V-ell*sig)/(V-ell*sig)
    P2=pg(R('134.33'))[0]
    Tcur=R('134.33')
    assert abs(P2-R('2308.30'))<3
    assert abs((273+Tcur)*pg(Tcur)[1]-C-slope1*(hi-Tcur)+slope2*(3800-P2))<10
    assert abs(kg*(V*(1-eps)*(P2-760)-ell*sig*3040)-11960)<15
    printed('2457 2458 2459 2460 2461 2462 2464 2466 2467 2468 2469 2476 2480 2481 2504 2515 2516 2518 2519 2523 2524 2525 2526 2530 2530.2 2530.3 2530.4 2534 2542 2544 2545 2548 2549 2550 2647 2648 4576','Interpolate pressure with a cubic matching both slopes and interpolate g linearly. Check the implicit temperature equation at 134.33 degrees, the pressure within 3 mm and work within 15 kg m. The printed last iterate 133.33 misses by one degree.',
            rounded(latent(hi)*coef/tg+sig,'.36368'),rounded((latent(hi)*coef+ell*sig*tg)/(tg-eps*adjust),'.3690'),
            rounded(slope2,'.0483'))
    cut=eps+(1-eps)/3
    def pamb(V,cutoff,B,bias,sink):
        return B*((cutoff-eps)/cutoff+ln(1/cutoff))-V*(1-eps)*(bias+sink*kg)-ell*sig*(3800-sink)*kg
    P3,G3=pg(R('101.76'))
    storage=latent(lo)*coef/((273+lo)*pg(lo)[1])
    T3=R('101.76')
    WC=J*(latent(hi)+ell*cap*(hi-T3))-(R('1.5')-ell*sig)*((273+T3)*G3-P3+152)*kg+eps*R('1.5')*(latent(lo)-cap*(T3-lo))*J/storage
    assert abs(WC-31080)<60 and abs(pamb(R('1.5'),cut,20000,1200,152)-32640)<40
    assert abs(pamb(V,R(1),21232,3020,760)-12520)<20
    printed('2487 2488 2489 2490 2491 2493 2495 2496 2503 2625 2626 2627 2630 2632 2673 2678 2679.3 2679.4 2679.5 2683 2685 2687 2688 2689 2690 2693 2694 2702 2703 2761 2769 2770 2771 2776 2781 2782 2783 2791 2794 2796 2804 2878 2880 2889 2897 4566 4569','Apply both empirical denominator pairs with the specified exhaust. Recompute condenser work from the printed endpoint using interpolated pressure and slope. Interpolate the no-condenser difference between 0.8 and 0.9.',
            rounded(760*kg,'10333'),rounded(cut,'.36667'),rounded(20000/((1200+3800*kg)*cut),'1.032'),
            R('.8')+R('.1')*100/250-R('.84'))
    useful=s.solve((1-e)*v*((1+d)*r+f)-w,r)[0]*(1-e)*v
    test('2842 2843 2844 2845 2846 2861 2861.2 2864 2865 2865.2','Evaluate the full expansion to the condenser and isolate useful work by removing friction and dividing by the loss factor.',
         rounded(J*(latent(hi)+ell*cap*(hi-lo)-(273+lo)*(latent(hi)/(273+hi)+ell*cap*ln((273+hi)/(273+lo)))),'50462'),
         useful-(w-(1-e)*v*f)/(1+d),useful.subs({d:0,f:0})-w)
    test('3059 3067 3070 3070.2 3070.3 3071 3072 3073 3074 3075 3076 3077 4448 4450 4451 4585','Apply the expansion fraction to the ice-point reading. Convert the historical 274 degrees by the two interval ratios and subtract the Fahrenheit offset.',
         rounded(180/R('.365'),'493.2'),274*R(4,5)-R('219.2'),274*R(9,5)-R('493.2'),
         R('493.2')-32-R('461.2'),R('493.2')+180-R('673.2'))
    fn=s.Function('F')(t)
    potential=k*ln(t)+fn
    # Use a nonlinear isotherm to retain the second-order strip remainder.
    trial=r*t/v+c*t*t/v**2
    strip=s.integrate(trial-trial.subs(t,t-d),(v,x,y))
    span=s.integrate(trial.diff(t),(v,x,y))
    rejected=s.solve(h-w-h*(t-u)/t,w)[0]
    test('3116 3121 3138 3138.2 3145 3146 3150 3154 3154.2 3154.3 3154.4 3166 3169 3172 3175 3176 3202 3203 3204 3205 3208 3209 3213 3218 3220 3222 3224 3240 3244 3245 3245.2 4360 4371 4375 4387',
         'The narrow strip work is Δτ times the integral of the pressure slope. Adjacent strips have equal heat divided by temperature. Additivity permits a common origin. Differentiate the potential for constant k.',
         t*potential.diff(t)-k-t*fn.diff(t),s.limit(strip/d,d,0)-span,
         span-s.integrate(trial.diff(t),(v,x,z))-s.integrate(trial.diff(t),(v,z,y)),
         (1-rejected/h).subs({t:n*d,u:(n-1)*d})-1/n,rejected/u-h/t)
    pressure=r*t/v+c*t*t/v**2
    entropy=k*ln(t)+r*ln(v)-2*c*t/v
    test('3246 3247 3249 3250 3251 3253 3255 3256 3258 4383 4384','Differentiate the nonideal potential with respect to temperature and volume separately. Check the isotherm from volume 1 to 2.5.',
         entropy.diff(v)-pressure.diff(t),t*entropy.diff(t)-k+2*c*t/v,
         (entropy.subs(v,R('2.5'))-entropy.subs(v,1)-r*ln(R('2.5'))-R(6,5)*c*t))
    rs=42141/R('493.2')
    kv=R('366.7')-rs
    adiabat=t*(x/v)**(r/k)
    ad_pressure=r*adiabat/v
    test('3274 3275 3280 3280.2 3281 3285 3289 3290 3293 3294 3295 3297 3301 3313 3322 3323 3324 3327 4369 4589 4590 4591','For the ideal pressure integrate the two separated logarithmic derivatives. Holding the potential fixed gives the adiabatic exponent. Use the stated 493.2 in the gas constant and carry guard digits through the subtraction.',
         k*ln(adiabat/t)+r*ln(v/x),
         -v*ad_pressure.diff(v)/ad_pressure-(k+r)/k,
         s.integrate(r*t/v,(v,x,y))-r*t*ln(y/x),
         rounded(rs,'85.44'),rounded(kv,'281.26'),rounded(R('366.7')/kv,'1.3038'))
    test('3341 3341.2 3341.3 3342 3342.2 3343 3345 3346 3367 3369 3372 3372.2 3372.3 3372.4 3375 3378 3385 3389 3390 3392 3392.2 3408 3411 3412 3416 3419 3420 3422 4020 4030 4045 4153 4463 4464 4472 4600','Closed potential increments sum to zero. Equal positive and negative total variation bounds incoming heat above by the hot temperature times that variation and outgoing heat below by its cold counterpart. Isothermal exchange attains equality.',
         (x*d-y*d)/(x*d)-1+y/x,(y*d+u)/(x*d-v)-y/x-(x*u+y*v)/(x*(x*d-v)),
         R(212)+R('461.2')-R('673.2'),R('414.6')-R('2.1')-T)
    H=lambda t:1109550-R('540.4')*t
    temp=R('673.2')
    lp=R('8.2591')-10**s.Float('3.43642',50)/t-10**s.Float('5.59873',50)/t**2
    pc=10**lp
    Lc=t*pc.diff(t)
    assert abs(pc.subs(t,temp).evalf()-R('2116.4'))<1
    assert abs(Lc.subs(t,temp).evalf()-28310)<10
    printed('3437 3438 3439 3440 3441 3442 3443 3443.2 3443.3 3443.4 3445 3449 3449.2 3451 3451.2 3452 3453 3453.2 3461 3461.2 4481','Differentiate the empirical common logarithm with the ln 10 conversion. Compare the pressure and slope product at 212 Fahrenheit against the table and reconstruct the density. The printed slope gives 0.03796 versus 0.03797 in the table.',
            rounded(ln(R('2116.4'))/ln(10),'3.3256'),rounded(ln(28310)/ln(10),'4.4519'),
            rounded(28310/H(temp),'.03796'))
    fraction=t/H(t)*(772*ln(temp/t)+H(temp)/temp)
    test('3465 3466 3466.2 3469 3470 3471 3473 3479 3483 3488 3489 3490 3491 3493 3494 3496 3500 3506 3518 3519 3523 3525 3943 3946 3947 3949 3950 3951 3956 3960 3963 3964 4418 4607','Equate the liquid and latent contributions to the potential at the two ends. Differentiate at unit dryness, integrate and convert Fahrenheit heat units.',
         fraction.subs(t,temp)-1,rounded(1-fraction.subs(t,600),'.0857'),
         rounded(R(1109550,772),'1437.2'),t*(H(t)/t+772*ln(t)).diff(t)-772+1109550/t,
         rounded(R(1109550,772)*ln(R('752.4')/temp)-R('79.2'),'80.66'))
    pressure_path=s.Function('P')(t)
    volume_path=H(t)/(t*pressure_path.diff(t))
    compression=s.integrate(volume_path*pressure_path.diff(t),(t,y,x))
    test('3542 3543 3544 3545 3546 3546.2 3550 3550.2 3551 3564 3565 3568 3569 3570 3573 3579 3592 3594 3595 3595.2 3595.3 3599 3600 3614 3615 3621 3636 3637 4381 4408 4421 4424 4425 4426','Eliminate specific volume against pressure slope. Check the primitive and the endpoint cancellation after adding the latent heat. Integration by parts reverses the pressure limits.',
         (a*ln(x/y)-b*(x-y)).diff(x)-(a-b*x)/x,
         H(y)+compression-H(x)-1109550*ln(x/y),
         (pressure_path*volume_path).diff(t)-pressure_path*volume_path.diff(t)-H(t)/t)
    pm=17/r-16*r**(-R(17,16))
    test('3616 3617 3640 3643 3644 3648 3649 4083 4096 4116 4120 4121 4122 4128 4412 4414 4417 4453 4454 4456',
         'Add the admission rectangle to the power-law integral. Differentiate the resulting reduced area and check the unit-ratio boundary. The earlier six-sevenths exponent belongs to a separate model.',
         (pm*r).diff(r)-r**(-R(17,16)),pm.subs(r,1)-1,
         pm-(1+16*(1-r**(-R(1,16))))/r,R(1)/R(6,7)-R(7,6))
    printed('3652 3654 3656 3728 3782 3786 3802 3804 3806 3858 3860 3886','Use the two recorded pressures as input data. Compare the mean-pressure factor at expansion five with the printed 0.505. Divide heat by volume and convert pressure to square inches.',
            rounded(pm.subs(r,5),'.5062'),34*R('.505')-R('17.17'),R('331.2')/144-R('2.30'),
            rounded(975301/(144*R('64.27')),'105.38'),rounded(R(191437,975301),'.1963'))
    test('4175 4180 4181 4182 4185 4195 4209 4215 4485 4486','Check the recap by differentiating the loss function. Substitute historical strip data with the rounded logarithm.',
         (ln(x)-(x-1)/x).diff(x)-(x-1)/x**2,rounded(liquid+1398*R('.288')/slope,'49.1'))
