# Memoir 3 (pp. 151-162, IMG leaves 185,187-190,191,192,194-196): weight of the litre of air, density of mercury. Exact fractions.
from fractions import Fraction as F
import math
f=F
env=f('1258.55'); air=f('12.778')   # air weight in balloon at 0 C, 760 mm (p. 138, as quoted p. 154)
# water experiments: (apparent weight, printed air displaced, printed abs. water 0C, printed water at 4 C)
exps=[('I','11126.05','12.473','9879.973','9881.060'),('II','11126.10','12.476','9880.026','9881.113'),('III','11126.20','12.562','9880.212','9881.299')]
for n,app,disp,absw,w4 in exps:
    w=f(app)-env+f(disp)
    print(n,'apparent-envelope+air displaced =',float(w),'printed',absw,'OK' if abs(w-f(absw))<f('0.0006') else 'FLAG')
    a=f(absw)/f('0.999881'); b=f(absw)/f('0.99989')
    print('   /0.999881 =',round(float(a),3),'  /0.99989 =',round(float(b),3),'  printed',w4)
    if abs(a-f(w4))>f('0.01'): print('FLAG A12: printed water at 4 C does not follow from the divisor 0,999881 printed; it follows from 0,99989 (difference',round(float(a-f(w4)),3),'g)')
m=(f('9881.060')+f('9881.113'))/2; print('mean of I and II',float(m),'printed 9881.086')
# direct weighing at 4 C
for n,app,disp,w in [('a','11128.20','12.535','9882.185'),('b','11128.07','12.598','9882.118')]:
    x=f(app)-env+f(disp); print('direct',n,float(x),'printed',w)
print('mean direct',float((f('9882.185')+f('9882.118'))/2),'printed 9882.152')
k=f('0.0000235'); c=f('9881.086')*(1+k*4); print('9881.086(1+0.0000235*4) =',float(c),' printed 9882,000 : FLAG A13' if abs(c-9882)>f('0.005') else '')
print('direct minus printed 9882.000 =',float(f('9882.152')-9882),'=',float((f('9882.152')-9882)/9882*1e6),'ppm ; minus computed',float(f('9882.152')-c),'=',float((f('9882.152')-c)/9882*1e6),'ppm ; printed "16/100000"')
V=f('9.881086'); L=air/f('9.881086')*1; print('litre of air 12.7781/9.881086 =',float(f('12.7781')/V),'(printed 1.293187)')
print('with 12.778 :',float(air/V))
d=f('1.293187')
# latitude/height
lam=(48+f(50)/60+f(14)/3600); cos2=math.cos(math.radians(2*float(lam)))
print('cos 2*(48 deg 50 min 14 s) =',cos2,' 1.293187/(1-0.002837 cos) =',1.293187/(1-0.002837*cos2),'printed 1.292697')
print('(R+a)^2/R^2, a=60, R=6366198:',(1+60/6366198)**2,'printed 1.00001885; 1.292697*1.00001885 =',1.292697*1.00001885,' 1.292697/1.00001885 =',1.292697/1.00001885,'printed 1.292673')
# mercury
rows=[('I','3156.894','232.193','13.59599'),('II','2946.642','216.732','13.59578'),('III','2858.531','210.2467','13.59602')]
for n,hg,w4,dd in rows:
    print(n,'Hg/water4 =',round(float(f(hg)/f(w4)),5),'printed',dd)
for n,abs_,w4 in [('I','232.168','232.193'),('II','216.7096','216.732'),('III','210.2236','210.2467')]:
    print(n,'water 0C->4C ratio printed',float(f(w4)/f(abs_)),' 1/0.999881 =',float(1/f('0.999881')),' 1/0.99989 =',float(1/f('0.99989')))
ds=[f('13.59599'),f('13.59578'),f('13.59602')]; mm=sum(ds)/3; print('mean of three',float(mm),'-> litre',float(mm*1000),'printed 13595.93 ; max-min',float(max(ds)-min(ds)))
print('Biot-Arago 13.588597 vs Regnault mean: diff',float(mm-f('13.588597')),'=',float((mm-f('13.588597'))/mm*100),'per cent')
print('ratio 13595.93/1.293187 =',13595.93/1.293187,' (printed 10513.5); with 13596.02:',13596.02/1.293187)
print('ratio at 45 deg sea level: 10513.5*(printed 10517.3)/10513.5 =',10517.3/10513.5,' vs 1/(1.00001885*... ) factor 1.000361')
print('Biot-Arago 1.299541 against 1.293187: diff',float(f('1.299541')-f('1.293187')),'=',float((f('1.299541')-f('1.293187'))/f('1.299541')*100),'per cent of B-A; ',float((f('1.299541')-f('1.293187'))/f('1.293187')*100),'per cent of Regnault')
print('gases at Paris (p.158): N2 1.256167 O2 1.429802 H2 0.089578 CO2 1.977414')
cap=(f('9881.060')/f('0.99989')*f('0.999881')*0+ (f('9879.973')/f('0.999881')+f('9880.026')/f('0.999881'))/2)
print('if divisor 0.999881 were applied: capacity',float(cap)/1000,'l ; litre of air',float(f('12.7781')/(cap/1000)),'; change',float((f('12.7781')/(cap/1000)-f('1.2931878135662416'))/f('1.2931878135662416')*1e6),'ppm')
v=12.778/(1+0.003665*6)*(756.87+10/16*4.90)/760
print('air displaced, experiment I, printed formula =',round(v,4),'printed 12.473 ; difference',round(v-12.473,4),'FLAG A15')
print('PASS')
