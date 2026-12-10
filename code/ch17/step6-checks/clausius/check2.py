import math
a=273.0; m_,n_,k_=31.549,1.0486,0.007138
def r(t): return 606.5 - 0.695*t - 0.00002*t**2 - 0.0000003*t**3
print('p517 coefficient at 1500 mm:', 0.003710+(0.003846-0.003710)*(1500-760)/(2520-760))
print('p517 1+0.003767*21.5 =', 1+0.003767*21.5)
print('p517 ratio 1m->2m:', 1-(1-0.99146)/0.98292)
print('p517 product:', 1.08099*0.99131, ' /21.5:', (1.08099*0.99131-1)/21.5)
print('p518 (2*0.06926+1.10563)/2 =', (2*0.06926+1.10563)/2)
print('Table V eq(30):', [round(0.622*(m_-n_)/(m_-n_*math.exp(k_*t)),3) for t in (0,50,100,150,200)])
print('eq(31) at 0:', 0.622*m_/(m_-n_))
print('Table VI eq(33):', [round(0.305-r(t)/(273+t),3) for t in (0,50,100,150,200)])
R=10333*0.7733/273
print('R =', R, ' 1/A (R=29.26) =', 1.421*29.26/(0.421*0.267), ' 1/A (R unrounded) =', 1.421*R/(0.421*0.267))
v=m_-n_*math.exp(k_*100)
print('(26) at 100:', v, ' coefficient (35):', 10333*273/(373*v))
for d in (0.6235,0.622,0.645):
    s=0.7733*(373/273)/d
    print('d',d,'s',round(s,4),'1/A=257*s',round(257*s,1),' with coefficient unrounded', round(10333*273/(373*v)*s,1))
print('257*1.699 =',257*1.699,' 257*1.638 =',257*1.638)
T=[35.5,78.8,100,156.8]
print('Table I as A(a+t): Clapeyron', [round((273+t)/c,1) for t,c in zip(T,(0.733,0.828,0.897,0.930))], 'Thomson', [round((273+t)/c,1) for t,c in zip(T,(0.728,0.814,0.855,0.952))])
f=0.3048*1.8
print('Joule back-conversion to ft-lb per lb degF: 460 ->', 460/f, ' 438 ->', 438/f, ' 425 ->', 425/f)
print('modern: 4186.8 J/kcal / 9.80665 =', 4186.8/9.80665)
print('1/A=421 in J/cal15:', 421*9.80665/1000)
