# Late image checks: memoir 1 pp. 69, 84, 100, 109, 117 and memoir 5 p. 301 (IMG)
from fractions import Fraction as F
# p. 84: CO2, method V (free expansion), five experiments
co2=[F('1.37048'),F('1.37088'),F('1.37100'),F('1.37094'),F('1.37164')]
print('p.84 CO2 mean',float(sum(co2)/5),'printed 1,37099')
assert abs(float(sum(co2)/5)-1.37099)<6e-6
# p. 100: extremes of series V by pressures
print('p.100 extremes diff',float(F('1.36639')-F('1.36376')),'printed 0,00263')
# p. 109: table of experiments above atmospheric pressure, group means
g=[([1.36734,1.36786],1.36760),([1.36777,1.36803,1.36824,1.36795],1.36800),([1.36880,1.36907],1.36894),([1.37068,1.37116,1.37074,1.37104],1.37091)]
for v,m in g: print('p.109 group mean %.6f printed %.5f'%(sum(v)/len(v),m))
# p. 117: CO2 and SO2 by constant pressure
print('p.117 CO2 0,37099 at 760 mm and 0,38455 at 2520 mm: ratio %.4f ; +%.2f per cent'%(0.38455/0.37099,100*(0.38455/0.37099-1)))
print('p.117 SO2 0,3902 -> 0,3980 for 760 -> 980 mm: +%.2f per cent (printed 1+100a = 1,39804); p.91 table prints 0,3903: diff 0,0001'%(100*(0.3980/0.3902-1)))
# p. 69: effect of 1/5550 against 1/5509 (memoir 5) on (1 + kT), if k follows the mercury coefficient 1:1 (agent's estimate; p.69 says k is determined from the mercury coefficient)
dm=1/5508.73-1/5550
print('p.69 change of mercury mean coefficient %.3e per degree; x100 = %.3e on (1+kT); on 1,36623: %+.5f ; printed text: "insensible"'%(dm,dm*100,1.36623*dm*100))
# memoir 5 p. 301 (series 1, four groups): mean delta_T against b T + c T^2 (printed logs)
B=10**(0.2528690-4); C=10**(0.4019441-8)
rows=[(75.18,[0.013673,0.013700,0.013700,0.013674],0.013687),(90.22,[0.016270,0.016396,0.016396,0.016383],0.016361),(100.52,[0.018293,0.018259,0.018272,0.018244],0.018267),(132.15,[0.024159,0.024108,0.024210,0.024136,0.024119],0.024146),(68.31,[0.012496,0.012363,0.012316,0.012297],0.012368)]
print('p.301: Mean delta_T (printed) ; mean of its values ; formula ; printed minus formula')
for T,v,m in rows:
    f=B*T+C*T*T
    print('T=%.2f printed %.6f, mean of values %.6f, formula %.6f, diff %+.6f (%+.2f per cent)'%(T,m,sum(v)/len(v),f,m-f,100*(m/f-1)))
print('PASS')
