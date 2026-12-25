"""Reconstruct the early pressure and volume experiments independently."""
import sympy as S
from phase9_steps import R, rounded


def pressure(case,given):
    v,u,p,q,h,g,f,z,a,b,t=S.symbols('v u p q h g f z a b t',positive=True)
    C=R(233,8)
    # Power's five rows: initial length, expanded length, head and two standards.
    runs=[tuple(map(R,row.split())) for row in [
        '50.15 84.75 11.26 27.4 27.4','50.15 83.8 11.78 28.4 28.4',
        '9 17.8 13.86 27.4 27.4','9 17.35 14.31 27.4 28.4','9 17.58 14.02 28.4 28.4']]

    def residual(start,end,head,initial,final):
        return final-head-initial*start/end

    def percent(start,end,head,initial,final):
        return 100*((final-head)*end/(initial*start)-1)

    rates=[percent(*row) for row in runs]
    ratios=[end/start for start,end,*_ in runs]
    given(1,'25 60 60.2 62 62.2 63 63.2 64 65 66 66.2 67 68',
          'The two site pressures differ by one inch. Only the fourth of the five adopted runs changes site with trapped air.',
          *[row[-1]-row[-2]-change for row,change in zip(runs,[0,0,0,1,0])])
    given(1,'27 27.2 27.3 27.4 27.5 27.6 28 28.2 28.3 28.4 28.5 28.6',
          'Identify BC, BD and CD with the standard, head and remaining pressure. AE plus ED is AD. These names give the pressure difference and volume sum used in (1.13).',
          p-h-(p-h),u+(v-u)-v,(p-h)*(p*u/(p-h))-p*u)
    case(1,'20 21 22','A column with zero top pressure balances the reference pressure. In pressure-head units the slope is one.',
         S.solve(h+0-p,h)[0]-p,S.diff(p,p)-1)
    case(1,'3 29 30 35 37 52 69 70 85 87 87.2 323 324 1886',
         'Use AD=V, AE=V₀ and CD=pᵣ−h. Equating the pressure-volume products gives V=pₛV₀/(pᵣ−h). With one common standard and V>V₀, inversion gives p₀=Vh/(V−V₀).',
         S.solve(v*(p-h)-q*u,v)[0]-q*u/(p-h),
         S.solve(v*(p-h)-p*u,p)[0]-v*h/(v-u),
         S.solve(v*(p-h)-p*u,h)[0]-p*(1-u/v))
    pred=q*u/v
    diff=residual(u,v,h,q,p)
    case(1,'71 72 76 76.2 94 129 1895','Subtract the predicted pressure. Division by it gives the relative volume error. The derivative with respect to the final barometer reading is one.',
         diff/pred-(v-u*q/(p-h))/(u*q/(p-h)),diff/pred-((p-h)/pred-1),diff.diff(p)-1)
    case(1,'78 89 1578 1578.2','From the five reported lengths and heads, the pressure residuals in percent are −0.45, −2.21, −2.27, −0.87 and −1.10. Volume ratios range from 1.671 to 1.978.',
         *[rounded(rate,value) for rate,value in zip(rates,['-0.45','-2.21','-2.27','-0.87','-1.10'])],
         rounded(min(ratios),'1.671'),rounded(max(ratios),'1.978'))
    case(1,'88','The text gives 14.2 instead of the table’s 14.02. Using that head gives −2.33 percent.',
         rounded(percent(9,R('17.58'),R('14.2'),R('28.4'),R('28.4')),'-2.33'))
    start,end,head,initial,final=runs[1]
    case(1,'92 93','For the second run only the initial site pressure changes in the alternative interpretation.',
         rounded(residual(*runs[1]),'-0.376'),rounded(residual(start,end,head,R('27.4'),final),'0.223'))
    def extreme(sign):
        step=R(sign,2)
        return residual(start-step,end+step,head-step/100,initial+step/10,final+step/10)
    case(1,'126 130 130.2 131 132','Monotonicity gives the extreme residuals for run 10B with a common pressure reading. Even the upper bound is negative, excluding zero.',
         rounded(extreme(-1),'-0.673'),rounded(extreme(1),'-0.081'))
    given(1,'137 142 159 180 181 184 185 188 189','Take a pull as negative push. In mercury-head units lower pressure minus upper pressure is h in either orientation.',
          S.solve(q-f-h,q)[0]-f-h,S.solve(q-(-f)-h,h)[0]-q-f)
    case(1,'146 154 156 191 195.3 199 212 213 214 221 232 233 337 338',
         'In the cord model h=q+φ. At zero outer pressure the pull must equal the full head.',S.solve(q-(-f)-h,h)[0].subs(q,0)-f)
    case(1,'153 205 206 215 217 222','In the reversed orientation p−q=h. Thus p≥h for q≥0 with equality at zero q.',
         S.solve(p-q-h,p)[0]-h-q,(q+h).subs(q,0)-h)
    case(1,'242 242.2 255 257 280','With reference head g, expand both pressure-volume products and solve for the outer pressure when V<V₀.',
         S.solve((q+h)*v-(q+g)*u,q)[0]-(h*v-g*u)/(u-v),
         S.expand((q+h)*v-(q+g)*u)-(h*v-g*u-q*(u-v)))
    case(1,'239 240 250 283 284 284.2 285 286','In the zero-pressure alternative take the reference head as zero. A positive volume then forces h=0, in conflict with the nonzero readings.',
         ((q+h)*v-(q+g)*u).subs({q:0,g:0})/v-h)
    interp=h+(g-h)*(v-a)/(b-a)
    case(1,'289 300 306 307 309 310 314 315 315.2','Solve for the upper push as q minus the head. The linear interpolant takes the two measured endpoint values.',
         S.solve(q-p-h,p)[0]-q+h,interp.subs(v,a)-h,interp.subs(v,b)-g,q-(q-interp.subs(v,a))-h)
    case(1,'349 351 352 353','Halving volume at fixed pressure-volume product doubles pressure, so the added head equals the original pressure.',
         S.solve((p+h)*u/2-p*u,h)[0]-p)

    # Boyle: columns B and D separately in sixteenths of an inch.
    labels=list(range(48,23,-2))+list(range(23,11,-1))
    B=[0,23,45,70,99,126,162,200,241,287,339,403,475,515,559,607,665,720,780,859,930,1023,1141,1259,1415]
    D=[466,489,511,536,565,592,628,666,707,753,805,869,941,981,1025,1073,1131,1186,1246,1324,1406,1489,1607,1725,1881]
    volumes=[R(i,4) for i in labels]
    predicted=[C*12/value for value in volumes]
    errors=[R(d,16)-expected for d,expected in zip(D,predicted)]
    relative=[err/expected for err,expected in zip(errors,predicted)]
    assert len(B)==len(D)==len(labels)==25
    case(1,'209 235 243 244 356 359 363 363.2 363.3 363.4 366 366.2 366.3 372 373 364 365 636 643 645 646 650 650.3 650.5 1578.3',
         'Rebuild 25 rows with four spaces per inch and initial pressure 233/8. The last volume is 3, predicted pressure 116½ and observed pressure 117 9/16. Only AA 14, 13 and 12 exceed 100 inches.',
         C-29-R(2,16),B[0],volumes[0]-12,volumes[-1]-3,predicted[-1]-R(233,2),R(D[-1],16)-117-R(9,16),
         sum(d>1600 for d in D)-3,*[a-C*48/i for a,i in zip(predicted,labels)])
    case(1,'271 271.2 272 272.2','At AA 46, adding an eighth to the measured length leaves it below 11⅞. Subtracting an eighth from the head leaves 1 5/16.',
         volumes[1]+R(1,8)-R(93,8),volumes[0]-R(1,8)-R(95,8),R(B[1],16)-R(1,8)-R(21,16))
    case(1,'279','With the proposed reading at AA 16 and zero reference head the estimated q is 29⅜.',(58+R(12,16))*4/8-29-R(3,8))
    design=S.Matrix([[1,-vv] for vv in volumes])
    observed=S.Matrix([vv*bb/16 for vv,bb in zip(volumes,B)])
    intercept,slope=(design.T*design).inv()*design.T*observed
    case(1,'281 282','Fit hV=K−qV by the two normal equations over all 25 printed B readings, retaining the disputed AA 16 value.',
         rounded(slope,'29.060'),rounded(intercept,'351.468'))
    case(1,'526 526.3 526.5 526.6 526.8 526.9 526.10 526.12','At AA 42 the printed prediction is low by 1/7. At AA 17 and 16 the printed D minus B+C is −1/16 and +10/16 respectively.',
         C*48/42-33-R(2,7),D[19]-B[19]-16*C+1,D[20]-B[20]-16*C-10)
    case(1,'560 560.2 560.6 560.7 560.8 560.9 560.10 561 562 563 564 564.2 1578.4 1578.6',
         'Scan observed minus predicted pressures. The largest absolute error occurs at AA 12, largest relative error at 34 and sole negative error at 15. The reference row has zero error.',
         max(map(abs,errors))-R(17,16),errors[-1]-R(17,16),labels[relative.index(max(relative))]-34,
         rounded(max(relative)*100,'1.234'),sum(1 for e in errors if e<0)-1,errors[labels.index(15)]+R('.1375'),errors[0])
    mean=sum(relative)/25
    case(1,'577 581','Multiplying the reference volume by 1+τ divides all pressure ratios by that factor. The original mean relative error makes the new mean zero.',
         rounded(mean,'0.00715'),sum((1+e)/(1+mean)-1 for e in relative))

    given(1,'7 7.2 7.3','The start is reported in digits with no conversion to inches. Keep it separate. The two possible total falls in inches are 2½ and 2¾.',
          R(11,8)+R(9,8)-R(5,2),R(13,8)+R(9,8)-R(11,4))
    expression=p+h-p*u/v
    case(1,'108 598 603 605 606 607 607.2 608 608.2 621 1595 1596 1601 1601.2 1604 1605 1676 1677',
         'Differentiate r=p₀±h−p₀V₀/V. The sum of absolute partial derivatives times input widths is the first-order bound. It need not bound higher-order changes.',
         expression.diff(h)-1,(expression-2*h).diff(h)+1,expression.diff(p)-1+u/v,
         expression.diff(v)-p*u/v**2,expression.diff(u)+p/v,
         S.diff(expression.subs({v:v+t*a,u:u+t*b}),t).subs(t,0)-a*p*u/v**2+b*p/v,
         expression/(p*u/v)-(p+h)*v/(p*u)+1)

    def bound(P,U,V,dh,dP,dU,dV):
        return dh+abs(1-U/V)*dP+P*U/V*(dU/U+dV/V)
    eighth=R(1,8)
    small=R(1,16)
    def cb(V):
        return bound(C,S.Integer(12),V,eighth,R(1,32),eighth,eighth)
    assert all(abs(e)<=cb(vv) for e,vv in zip(errors,volumes))
    case(1,'586 586.3 588 647 647.2 647.3 648 1789 1793 1802 1847 1849 1852 1852.2 1852.3 1853 1855',
         'Use ⅛ for the lengths and head, 1/32 for the standard. All 25 residuals lie inside the first-order bound. At V=6 the pressure estimate is 58.25 and |r|/b rounds to 0.2846.',
         predicted[12]-R('58.25'),rounded(100*relative[12],'0.966'),rounded(abs(errors[12])/cb(S.Integer(6)),'0.2846'))

    # Rarefaction table D in eighths. Empty cells remain missing.
    series=[1,R(3,2),2,3,4,5,6,7,8,9,10,12,14,16,18,20,24,28,32]
    readings=[238,None,115,76,57,45,39,34,30,27,24,21,None,16,15,14,12,11,10]
    P=R(119,4)
    err={S.Integer(i):R(value,8)-P/i for i,value in zip(series,readings) if value is not None}
    frac={i:e*i/P for i,e in err.items()}
    outside=[i for i,e in err.items() if abs(e)>bound(P,S.S.One,i,small,eighth,small,small)]
    assert outside==[28,32] and min(frac,key=frac.get)==5 and max(frac,key=frac.get)==32
    case(1,'653 653.2 653.3 653.4 653.5 653.6 653.7 655 655.2 655.3 663 765 765.2 765.3 765.4 765.5 767 772 772.2 774 776 783 785 786 1577 1578.7 1578.8 1578.9',
         'Read the 17 nonblank D entries with p₀=29¾ and V₀=1. Relative errors range from −5.46% at 5 to +34.45% at 32. With 1/16 for lengths and ⅛ for pressure only 28 and 32 exceed the bound.',
         len(series)-19,len(err)-17,err[1],min(err.values())+R(1,2),err[2]+R(1,2),
         max(err.values())-R(41,128),rounded(min(frac.values())*100,'-5.46'),rounded(max(frac.values())*100,'34.45'))
    case(1,'791 791.4 791.5','At V=4 subtract the predicted pressure from 29¾. The observed head exceeds that result by 5/16.',
         P-P/4-22-R(5,16),R(181,8)-(P-P/4)-R(5,16))
    prediction=P*(1+t)/32
    error=R(5,4)-prediction
    limit=small+(1-(1+t)/32)*eighth+prediction*(small/32+small/(1+t))
    case(1,'789 1806 1807 1813 1866 1867 1868 1869 1869.2 1869.3 1870 1872 1875 1877 1879 1880 1881 1882 1883',
         'At V=32 use V₀=1+ν. Subtract the first-order bound from the residual. The linear difference crosses zero at 5033/60791. The 1/16 adjustment falls short.',
         error-limit-(5033-60791*t)/65536,rounded(limit.subs(t,0),'0.2435'),
         rounded(error.subs(t,small),'0.2622'),rounded(limit.subs(t,small),'0.2434'),
         rounded(S.solve(error-limit,t)[0],'0.08279'),
         rounded(100*(R(11,8)*28/(P*(1+small))-1),'21.80'),rounded(100*error.subs(t,small)/prediction.subs(t,small),'26.54'))
    case(1,'1712 1815 1816 1891','Use the same-site Barlow run for the residual and the mountain-to-valley run for the prediction.',
         rounded(residual(*runs[1]),'-0.376'),rounded(runs[3][0]*runs[3][3]/runs[3][1],'14.2133'))

    # Hooke's tables. Keep the denominator of each printed fraction for the uncertainty.
    heads=list(range(0,25,2))+[25,26,R(105,4),R(53,2),R(107,4),27]
    lengths=[R(i) for i in '1 17/16 8/7 11/9 4/3 3/2 5/3 11/6 56/27 22/9 3 34/9 97/18 20/3 17/2 19/2 43/4 13 31/2'.split()]
    products=[(30-hh)*vv for hh,vv in zip(heads,lengths)]
    exact_out=[]
    for hh,vv in zip(heads,lengths):
        err=abs(30-hh-30/vv)
        fixed=bound(30,S.S.One,vv,1/(2*S.denom(hh)),R(1,2),0,1/(2*S.denom(vv)))
        assert err<=fixed+15/vv
        if err>fixed:
            exact_out.append(hh)
    assert exact_out==[R(107,4),27]
    case(1,'799 802 803 807 808 811 812 813 819 845 845.2 850 851 854 855 856 970 970.2 972 974 975 976 1578.10 1583 1584 1714 1715',
         'Use p=30−h and V₀=1 for 19 rows. The first 12 products range from 29.04 to 30.22. All rows pass with half-unit reference uncertainty. Fixing V₀ leaves two exceptions at heads 26¾ and 27.',
         len(products)-19,rounded(min(products[:12]),'29.04'),rounded(max(products[:12]),'30.22'),
         rounded(min(products[12:]),'32.33'),max(products)-R('46.50'),rounded(3-30/lengths[-1],'1.065'),
         R(30,3)-10,30-R(107,4)-R(13,4))
    case(1,'857 857.2 857.6','Halve 55/8 and double 29. The product is 199⅜ on both sides.',
         58*R(55,16)-29*R(55,8),58*R(55,16)-199-R(3,8))
    case(1,'860 861.2 861.4 862','Compare the text and table pressures with 34.8 at V=20.',
         R(29*24,20)-R('34.8'),34+R(1,8)-R('34.8')+R(27,40),34+R(3,16)-R('34.8')+R(49,80))
    lengths2=[12,13,14,16,18,20,24,48,96,192,384,576,768,960,1152]
    signed_heads=[464,395,323,224,146,83,0,-234,-354,-410,-436,-446,-450,-454,-455]
    fifth=[R(i) for i in '58 696/13 348/7 87/2 116/3 174/5 29 29/2 29/4 29/8 23/16 29/24 29/32 29/40 5/8'.split()]
    ratios=[]
    for vv,hh in zip(lengths2,signed_heads):
        measured=29+R(hh,16)
        estimate=R(696,vv)
        ratios.append(measured/estimate)
        limit=bound(29,24,S.Integer(vv),1/(2*S.denom(R(hh,16))),R(1,2),0,R(1,2))
        assert abs(measured-estimate)<=limit
    case(1,'866 868 871 873 878 935 935.2 935.3 935.4 953 954 956 957 970.3 979 981 986 1578.11 1578.12 1669',
         'Rebuild Hooke’s second series with p=29±h and prediction 696/V. Thirteen fifth-column entries match. The smallest ratio occurs at V=960 and the largest at V=13. All fifteen pass even with reference length fixed.',
         sum(1 for vv,e in zip(lengths2,fifth) if e==R(696,vv))-13,
         rounded(min(ratios),'0.862'),rounded(max(ratios),'1.003'),lengths2[ratios.index(min(ratios))]-960,
         lengths2[ratios.index(max(ratios))]-13,696/R(5,8)-R('1113.6'),abs(R(55,8)-R(696,96))-R(3,8))

    # Slice model and the continuous hydrostatic column.
    H=35000
    given(1,'990 992 993 995 996 1019 1038 1061.2 1061.3 1073 1073.2 1074 1141 1142 1143 1173 1174 1822 1823 1829',
          'These are scale inputs. Cancel g from the mercury and air weights. A 30-inch column and ratio 14,000 give 35,000 feet and 35 feet per initial slice.',
          30*14000-H*12,1000*35-H,14000*a*g*30/(a*g)-12*H)
    profile=p*S.exp(-z/h)
    density=a*profile/p
    case(1,'6 1026 1029 1041 1049 1060 1061 1063 1063.2 1064 1065 1065.2 1068 1069 1070 1157.3 1179 1906 1907',
         'At fixed temperature set ρ=ρ₀p/p₀. Multiply the hydrostatic equation by exp(z/H₀), with H₀=p₀/(ρ₀g). Its product derivative vanishes. The base value determines the positive solution. Taking a pressure ratio cancels p₀.',
         profile.diff(z)+density*p/(a*h),profile.subs(z,0)-p,(profile*S.exp(z/h)).diff(z),
         profile-profile.subs(z,z+t)-S.integrate(density*p/(a*h),(z,z,z+t)),
         profile/profile.subs(z,z+t)-S.exp(t/h),h*S.log(S.exp(t/h))-t)
    case(1,'997 1000 1008 1008.2 1008.3 1010 1015 1016 1016.2 1020 1020.3 1020.4 1086 1088 1201 1897 1901 1902',
         'There are 1000−n slice weights above slice n. Conservation of pressure times length gives ℓₙ=35000/(1000−n). The first and last finite lengths have ratio 1/999.',
         35+35*t/(1000-t)-H/(1000-t),R(H,999)/H-R(1,999),R(H,7)-5000,rounded(R(H,6),'5833.3'))
    case(1,'1023 1144 1145 1146 1159 1161 1191 1199 1209',
         'For n=N the remaining load is zero. The finite formula is singular there. Approach zero pressure from above to see the divergence.',
         (1000-t).subs(t,1000),int(S.limit(H/t,t,0,dir='+')!=S.oo))
    lo=S.log(1+t)-t/(1+t)
    hi=t-S.log(1+t)
    case(1,'1094 1095 1096 1097 1098 1099 1166 1197 1198 1202 1203 1204 1207',
         'Set t=1/k. Both log differences vanish at zero. Their derivatives are t/(1+t)² and t/(1+t), positive for t>0. Hence 1/(k+1)<ln(1+1/k)<1/k. Summation telescopes.',
         lo.subs(t,0),hi.subs(t,0),lo.diff(t)-t/(1+t)**2,hi.diff(t)-t/(1+t),
         S.expand_log(S.log(a/p)-S.log(a/(p+1))-S.log((p+1)/p)),rounded(H*S.log(1000),'241771'),
         rounded(H*S.log(R(1000,999)),'35.0175'),rounded(R(H,999),'35.0350'))
    sums=[S.S.Zero]
    for i in range(1,1001):
        sums.append(sums[-1]+R(1,i))
    case(1,'1084 1114 1148 1149 1153 1154 1155 1157 1157.2 1162 1163 1163.3 1180 1181 1208 1208.3 1208.4 1208.5 1903 1903.3 1904',
         'Accumulate exact reciprocal sums. At slices 500 and 900 subtract the first 499 and 99 terms from H₉₉₉. The final finite height is 261956 ft, or 261991 ft with the alternative indexing. The harmonic sum exceeds ln N by the integral comparison.',
         rounded(H*sums[999],'261956'),rounded(sums[999],'7.484'),rounded(H*sums[1000],'261991'),
         rounded(H*(sums[999]-sums[499]),'24277.7'),rounded(H*S.log(2),'24260.2'),
         rounded(H*(sums[999]-sums[99]),'80748.3'),rounded(H*S.log(10),'80590.5'))
    case(1,'1172','At one million slices use the digamma identity Hₙ₋₁=ψ(n)+γ. The resulting height rounds to 503745 feet.',
         rounded(H*(S.polygamma(0,10**6,evaluate=False).evalf(25)+S.EulerGamma.evalf(25)),'503745'))

    case(1,'1216 1216.2 1236.2 1236.4 1236.6','The relative change is the final-to-initial mass ratio minus one. Multiply by 100 to recover the percentages.',
         (a-b)/b-(a/b-1),100*R(1,80)-R('1.25'),rounded(-R(100,96),'-1.042'),rounded(R(700,240),'2.917'))
    case(1,'1250 1250.2 1250.3 1253 1256 1257 1258','By conservation the increment is u+a. A measured vessel difference u separates the contributions. The alternatives a=0 and u=0 give different vessel readings.',
         S.solve(a+u-g,u)[0].subs(a,0)-g,S.solve(a+u-g,a)[0].subs(u,0)-g,
         (g-(a-b)).subs(a,b+u)-g+u)

    # Mariotte: expansion, compression, and inverse geometry.
    case(1,'1268 1269 1270 1273 1273.2 1279 1282.3 1297 1303 1303.2 1303.3 1305 1306 1308 1309 1310 1311 1312 1313 1318 1319 1320 1322 1324 1326 1327 1571 1572 1578.13 1578.14 1720',
         'With 28 pouces as reference, subtract the head on expansion and add it on compression. At heads 14 and 7 the ratios are 2 and 4/3. Each measured product equals its initial product.',
         (28-14)*25-28*R(25,2),(28-7)*32-28*24,28*R(25,2)/25-14,28*R(24,32)-21,
         ((u+z)-u)-z,(28+h)*(28*u/(28+h))-28*u)
    fit=(39-h)*(p-h)-R(25,2)*p
    case(1,'1291 1292 1293 1294 1337 1338 1338.2','At 28 the polynomial factors as (h−14)(h−53). The second root exceeds the available length. Implicit differentiation gives 12½/39 at the first.',
         fit.subs(p,28)-(h-14)*(h-53),-fit.diff(p)/fit.diff(h)-(39-h-R(25,2))/(p+39-2*h),
         (-fit.diff(p)/fit.diff(h)).subs({p:28,h:14})-R(25,78))
    case(1,'1349 1352 1356 1358','At each compression check (28+h)V=336 and calculate depth as 12−V+h.',
         *[e for hh,vv,depth in [(14,8,18),(28,6,34),(56,4,64),(84,3,93)]
           for e in [(28+hh)*vv-336,12-vv+hh-depth]])
    case(1,'1368 1372 1373 1374 1381 1382 1383 1384','Use V=L−d−h and initial length V(28−h)/28. The two cases need 27 3/7 and 12 pouces.',
         (37-1-4)*R(24,28)-27-R(3,7),24-1-7-16,16*R(21,28)-12)
    case(1,'1389 1391 1391.2 1417','Cross multiplication after subtraction gives the negative of the original cross difference, for nonzero denominators.',
         a*(v-u)-v*(a-b)+(a*u-b*v))
    case(1,'1403 1404 1406 1407 1408 1409 1436.3 1439 1439.2 1439.3 1439.4 1439.5',
         'Cross multiplication gives (x+11)²=256. Only x=5 is positive. The length becomes 14 and the head 10.',
         24-(9+t)-(15-t),(9+t)*(15-t)-28*t+(t+11)**2-256,16-11-5,15-5-10,R(28,18)-R(14,9))
    polynomial=v*(28-a+v)-28*u
    case(1,'1441 1442 1452 1453 1458 1459','Write a=L−d and u=V₀. The quadratic has opposite-sign roots since the product is −28u. For 0<u≤a the endpoint values bracket the positive root. Thus 0≤a−V<28.',
         polynomial.subs(v,u)-u*(u-a),polynomial.subs(v,a)-28*(a-u),
         polynomial.subs(v,0)+28*u,polynomial/v-(28-28*u/v-(a-v)))
    depth=t+28*t/(a-t)
    critical=a+14-S.sqrt(28*a+196)
    case(1,'1467 1470 1471 1478.3 1831 1834 1839 1931 1932 1932.2 1936 1937 1938 1939 1939.2 1941 1942',
         'At rise w the length is L−w. Pressure conservation gives h=28w/(L−w). The depth derivative is 1+28L/(L−w)². Solving d=L gives the smaller root L+14−√(28L+196), or 6.5045 at L=20.',
         (28+28*t/(a-t))*(a-t)-28*a,depth-t*(a+28-t)/(a-t),
         depth.diff(t)-1-28*a/(a-t)**2,(a-depth)*(a-t)-(t**2-(2*a+28)*t+a**2),
         depth.subs(t,critical)-a,rounded(critical.subs(a,20),'6.5045'),depth.subs({a:20,t:2})-R(46,9))
    poly=v**2+(60-a)*v-30*a
    root=S.sqrt(909)-27
    case(1,'1484 1486 1487 1487.2 1487.3 1490 1492 1494 1495 1496 1496.2 1497 1498 1840 1943 1946 1947 1948',
         'At standard 30 an added head of 30 halves the length for fixed initial reference. With moving head 30−(η−V), the quadratic changes sign from −η²/4 to 30η. At η=6 the positive root is √909−27.',
         R(30,60)-R(1,2),v*(30+30-(a-v))-30*a-poly,poly.subs(v,a/2)+a**2/4,
         poly.subs(v,a)-30*a,poly.subs({v:root,a:6}),rounded(root/6,'0.52494'),rounded(30-6+root,'27.1496'))

    volume=R(335,3)
    model=1005*t+q-336*volume/(volume+t)
    case(1,'1507 1516 1519 1522 1525.2 1526 1530 1535 1539 1541 1544 1544.2',
         'With initial volume 335/3 and outer factor 1005 the zero-pressure equation reduces to 9y²+1005y−336=0. At y=⅓ the pressure residual is q and the column height is 335 lines. Its residual derivative is positive.',
         28*12-336,(1005*t*(volume+t)-336*volume)/volume-(9*t**2+1005*t-336),
         model.subs(t,R(1,3))-q,1005*R(1,3)-27*12-11,
         model.diff(t)-1005-336*volume/(volume+t)**2)
    case(1,'1548 1550 1551 1552 1553 1554 1554.2 1554.3 1554.4 1554.5',
         'Convert 27 pouces plus 6 or 8 lines to 330 and 332. For each use y=c/1005 and q=336a/(a+y)−c.',
         27*12+6-330,27*12+8-332,rounded(R(332,1005),'0.33035'),
         rounded(336*volume/(volume+R(330,1005))-330,'5.015'),
         rounded(336*volume/(volume+R(332,1005))-332,'3.009'))
    def rise(mult):
        return (S.sqrt(volume**2+4*336*volume/mult)-volume)/2
    case(1,'1557 1558 1559 1561 1562 1563 1566 1566.2 1566.3 1566.4 1567 1568 1774',
         'The correction c−y=1005y gives κ=1006. For zero added pressure solve κy(a+y)=336a using the positive root. Multiplying by κ gives the three heights.',
         1006*t-t-1005*t,rounded(rise(1006),'0.333003'),rounded(1006*rise(1006),'335.0010'),
         rounded(1004*rise(1004),'334.9990'),rounded(1003*rise(1003),'334.9980'))
    case(1,'1573 1574 1575 1575.2 1575.3 1575.5 1575.6',
         'At unchanged volume and temperature, the model makes pressure proportional to amount. Divide the two reported amount factors by Boyle’s final ratio 1881/466. This does not supply a pressure observation.',
         R(1881,16)/C-R(1881,466),rounded(64*R(466,1881),'15.86'),rounded(50*R(466,1881),'12.39'))
    quarter=R(1,4)
    case(1,'1579','The compression series starts at unit volume ratio. In Mariotte’s two tests take 28 as fixed and ¼ pouce for each measured length. The bounds are 0.67 and 0.6328 pouce.',
         volumes[0]/12-1,bound(28,R(25,2),R(25),quarter,0,quarter,quarter)-R('.67'),
         rounded(bound(28,R(24),R(32),quarter,0,quarter,quarter),'0.6328'))
