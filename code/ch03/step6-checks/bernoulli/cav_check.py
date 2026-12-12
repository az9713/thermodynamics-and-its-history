# Recompute Cavendish, Experiments on Heat (Sci. Papers vol. 2, 1921, pp. 327-349)
from fractions import Fraction as F
def mix(mh,Th,mc,Tc): return (mh*Th+mc*Tc)/(mh+mc)
def f(x): return float(x)
def troy(oz,dwt,gr): return F(oz)+F(dwt,20)+F(gr,480)   # 20 dwt/oz, 24 gr/dwt
print('Exp1 hot weight 383.8-249.8 =', F('383.8')-F('249.8'))
print('Exp1 tin equiv: 31.25+2.3 =',F('31.25')+F('2.3'),' +9.6/2 ->',F('33.55')+F('9.6')/2)
print('Exp1 tin as water 38.35/8.5 =', f(F('38.35')/F('8.5')))
print('Exp1 mixture 134@194.6 + 254.3@49 =', f(mix(F(134),F('194.6'),F('254.3'),F(49))),' printed 99.2')
print('Exp1 no pan: 134@194.6+249.8@49 =', f(mix(F(134),F('194.6'),F('249.8'),F(49))),' (printed: 6/10 greater than 99.2 = 99.8)')
mh=F('387.2')-F('196.7'); print('Exp2 hot',mh,' mix with cold+4.5:', f(mix(mh,F('190.8'),F('196.7')+F('4.5'),F('48.3'))),' printed 117.6')
mh=F('392.9')-F('131.5'); print('Exp3 hot',mh,' mix:', f(mix(mh,F('201.8'),F('131.5')+F('4.5'),F('47.9'))),' printed 149.1')
mh=F('394.5')-195; print('Exp4 hot',mh,' mix pan4.5 on cold side:', f(mix(mh,F('198.5'),F(195)+F('4.5'),F('45.5'))),' printed 123.7; with 3 oz:',f(mix(mh,F('198.5'),F(195)+3,F('45.5'))),' printed 123.5')
# Exp5/6 troy
c5=troy(5,11,17); m5=troy(11,3,19); print('Exp5 cold 5.11.17=',f(c5),' mixture 11.3.19 =',f(m5),' hot =',f(m5-c5),' troy', 'printed 5.12.2 =',f(troy(5,12,2)))
c5b=troy(5,11,7); hw=troy(6,14,4)
print('Exp5 rule 5.11.7@51.5 + 6.14.4@151.5 ->',f(mix(hw,F('151.5'),c5b,F('51.5'))),' printed 106.8')
print('Exp5 bottle+pan = 6.14.4-5.12.2 =',f(hw-troy(5,12,2)),' printed 1.6.2=',f(troy(1,6,2)))
print('glass bottle 9.18.0/8.073 =',f(troy(9,18,0)/F('8.073')),' printed 1.4.12=',f(troy(1,4,12)))
print('Exp6: water-equiv of Hg: 6.18.5*45.7/54.3 =', f(troy(6,18,5)*F('45.7')/F('54.3')),' printed 5.15.21=',f(troy(5,15,21)))
print('  6.18.5 = hot 5.12.3 + 1.6.2 =', f(troy(5,12,3)+troy(1,6,2)), f(troy(6,18,5)))
print('  ratio 171.12.0 / 5.15.21 =', f(troy(171,12,0)/troy(5,15,21)),' printed 29.61')
print('  check Hg weight 177.4.3-5.12.3 =', f(troy(177,4,3)-troy(5,12,3)),' vs 171.12.0=',f(troy(171,12,0)))
print('Exp7 hot 12.715-3.971 =',F('12.715')-F('3.971'))
# Exp8: Hg 120.212 = 3.871 water ; ratio
print('Exp8 ratio 120.212/3.871 =',f(F('120.212')/F('3.871')),' printed 31.05')
w8=(F('8.719')+F('1.074'))*(F('152.3')-F('123.6'))/(F('123.6')-51); print('Exp8 water-equiv of Hg recomputed =',f(w8),' printed 3.871')
print('Exp10 ratio 125.18/4.115 =',f(F('125.18')/F('4.115')),' printed 30.42')
print('mean of 29.61,31.05,30.42 =',f((F('29.61')+F('31.05')+F('30.42'))/3),' printed 30.1')
print('Exp12 ratio 171.6/5.7 =',f(F('171.6')/F('5.7')),' printed 30.11')
print('Exp13 123.62/5.275 =',f(F('123.62')/F('5.275')),' printed 23.43')
print('Exp15 147.562/6.481 =',f(F('147.562')/F('6.481')),' printed 22.77')
print('mean spirits 23.43,21.65,22.82,22.77 =',f((F('23.43')+F('21.65')+F('22.82')+F('22.77'))/4),' printed 22.7')
print('30.1/22.7 =',f(F('30.1')/F('22.7')),' printed 1.326')
print('Exp16 7.631/5.948 =',f(F('7.631')/F('5.948')),' printed 1.283;  23.46 check 30.1/1.283=',f(F('30.1')/F('1.283')))
print('Exp17 122.81-115.35? : mix if no heat gen, water 9.175@117.46 spirits 7.587@112.71 cap 1/1.326:')
cs=F('7.587')/F('1.326'); print('   ',f(mix(F('9.175'),F('117.46'),cs,F('112.71'))), ' (printed text: "would be 112°.71"?) ; 122.81-7.46=',F('122.81')-F('7.46'))
# Tin bottle table effects: (mw+allow)*(Th-Tm) = ms*c*(Tm-Ts)
rows=[('Iron filings',14.965,42,153,128.5,53.75,8.12),('Iron again',15.023,40.581,152.25,130.5,52.75,9.15),('Lead shot',13.2,102.1,152,133.25,47.5,33.6),('Lead again',13.354,102.03,156,136.5,50,32.2),('Tin',13.929,57.471,154.5,135.5,48.5,18),('Silver sand',12.954,24.25,148,122.5,48.5,5.1),('White glass',11.904,28.892,148.25,126.75,50.75,8.07),('White marble',13.435,21.604,157,131.5,50.25,4.856),('Brimstone',12.756,17.502,150,131.25,50.75,5.59),('Newcastle coal',13.071,11.502,153.25,133,50,3.42),('Charcoal',13.583,3.987,156.25,148.5,49.5,3.57)]
for allow in (0,0.85):
  print('tin-bottle table, allowance',allow)
  for n,mw,ms,Th,Tm,Ts,pr in rows:
    c=(mw+allow)*(Th-Tm)/(ms*(Tm-Ts)); print(f'   {n:15s} 1/{1/c:.3f}  printed 1/{pr}')
# Tin bottle allowance table
for mh,mc,Th,Tm,Tc,pr in [(12.935,9.137,153.75,108.5,39.5,1),(15.892,6.112,149.75,120.5,40.5,.85),(17.171,4.035,155.25,134.5,41.5,.694)]:
  a=mc*(Tm-Tc)/(Th-Tm)-mh; print('tin bottle allowance',round(a,3),' printed',pr)
for n,mh,ml,Th,Tm,Tl,pr in [('sea-salt',125.46,5.506,145.46,105.37,57,1.21),('pearl-ashes',125.46,5.5,154.13,111.12,54.5,1.32),('oil of vitriol',125.46,5.5,156.63,115.58,57,1.43)]:
  # hot Hg + bottle (42.08 Hg-equiv? use 39.21) ; Hg effect 1/30.1 of water
  for b in (0,39.21,42.08):
    c=((mh+b)/30.1)*(Th-Tm)/(ml*(Tm-Tl)); print(f'   {n} bottle {b}: 1/{1/c:.3f} printed 1/{pr}')
# Air
print('air: 2250+323 =',2250+323,'; 216.5*63/(2573*0.96)=',216.5*63/(2573*0.96),' printed 5.51')
print('air passed fraction (1600-645)/1600 =',F(1600-645,1600),f(F(955,1600)),'; 955/1000 =',0.955)
# Steam, p.346 table
def s(h,m,sec): return h*3600+m*60+sec
t95=s(0,55,2); t195=s(1,16,41); t165=s(1,9,57); tb=s(1,20,22); toff=s(1,40,15)
print('boil duration',toff-tb,'s =',divmod(toff-tb,60),' printed 19m53s')
r1=F(t195-t95,F('196.1')-95); r2=F(t195-t165,F('196.1')-F('165.7'))
for r,pr in ((r1,982),(r2,960)):
  deg=F(toff-tb)/r; L=deg*F('15.696')/F('1.469'); print(' s/deg',f(r),' degrees',f(deg),' latent',f(L),' printed',pr)
# table differences
temps=[95,100,105,110,115,120,125,130,135,140,145,150,155,160,165,170,175,180,185,190,195,200,205,210]
times=[s(0,55,2),s(0,56,5),s(0,57,10),s(0,58,15),s(0,59,18),s(0,60,20),s(1,1,26),s(1,2,27),s(1,3,30),s(1,4,34),s(1,5,38),s(1,6,43),s(1,7,48),s(1,8,52),s(1,9,57),s(1,11,0),s(1,12,8),s(1,13,18),s(1,14,23),s(1,15,33),s(1,16,41),s(1,17,49),s(1,18,55),s(1,20,0)]
diffs=[b-a for a,b in zip(times,times[1:])]
print('table diffs',diffs)
print('printed  [63,65,65,63,62,66,61,63,64,64,65, 64,65,63,68,70,65,70,68,68,66,65] (between 150 and 155 none printed)')
print('--- added checks ---')
mh=F('394.5')-195
print('Exp4 pan (4.5) on HOT side:', f(((mh+F('4.5'))*F('198.5')+195*F('45.5'))/(mh+F('4.5')+195)),' printed 123.7')
print('Exp5 6.14.4 - 5.12.2 in troy =', f(troy(6,14,4)-troy(5,12,2)),'= 1 oz 2 dwt 2 gr; printed 1.6.2 =',f(troy(1,6,2)))
r=F(t195-t95,100); deg=F(toff-tb)/r; print('steam, 95-195 rate with 195 UNcorrected: s/deg',f(r),' latent',f(deg*F('15.696')/F('1.469')),' printed 982')
r=F(t195-t165,30); deg=F(toff-tb)/r; print('steam, 165-195 rate uncorrected: latent',f(deg*F('15.696')/F('1.469')))
print('--- hypothesis 6.18.4 (advisor item 5) ---')
for cold in (troy(5,11,17),troy(5,11,7)):
  for hot in (troy(6,14,4),troy(6,18,4)):
    print(' cold',f(cold),'hot',f(hot),'->',f(mix(hot,F('151.5'),cold,F('51.5'))))
print(' 6.18.4 - 5.12.2 =',f(troy(6,18,4)-troy(5,12,2)),' 1.6.2 =',f(troy(1,6,2)))
