# Sources 3, 4, 5: Magnus, Rudberg, the 1841 note, earlier values, the three reuse numbers (exact fractions where inputs are decimals)
from fractions import Fraction as F
import datetime as d
R=F('0.003665')
print('1/0,003665 =',float(1/R),' (S6a: 272,851)')
# dates
a,b,c=d.date(1841,4,12),d.date(1841,11,25),d.date(1841,12,13)
print('12 Apr 1841 ->25 Nov 1841:',(b-a).days,'days; 25 Nov -> 13 Dec:',(c-b).days,'; 12 Apr -> 13 Dec:',(c-a).days)
print([x.strftime('%a %d %b %Y') for x in (a,b,c)])
# Magnus 1842 (Pogg. 55): printed means
mg={'air':F('0.366508'),'H2':F('0.365659'),'CO2':F('0.369087'),'SO2':F('0.385618')}
for k,v in mg.items(): print('Magnus %-4s %s  vs air %+.3f per cent ; vs 0,3665 %+.4f per cent'%(k,float(v),100*float(v/mg['air']-1),100*float(v/F('0.3665')-1)))
print('Magnus air with boiling point correction 100,075: 0.3665*1.00075 =',0.3665*1.00075,'(printed 0.366782); with 0.366508:',0.366508*1.00075)
print('Magnus minimum air value 0.3650 vs Rudberg 0.36463: ',0.3650-0.36463)
# Magnus's first method (Gay-Lussac's): 32 values mean 0.36930
m32=[.37386,.38269,.36912,.37654,.36607,.36731,.36431,.35985,.36972,.37140,.37062,.36903,.36926,.36663,.36709,.36569,.36229,.36673,.35500,.36774,.37254,.36351,.38769,.36034,.37885,.36712,.37302,.37211,.36815,.37514]
print('Magnus first method, readable values (%d of 32; OCR drops two):'%len(m32),sum(m32)/len(m32),'printed mean 0.36930')
# Rudberg 1838, Pogg. 44 p.119-123, as printed in the Annalen (OCR)
rb=[3640,3648,3641,3648,3640,3656,3643,3648,3653,3640,3664,3645]
print('Rudberg 1838 twelve values mean',sum(rb)/12/1e4,'printed 0.36457; diff',sum(rb)/12/1e4-0.36457)
# Regnault 1841 note, CO2 (OCR of Comptes rendus t. 13 p. 1079)
co2a=[.36844,.36981,.36913,.36848]; co2b=[.36831,.36857,.36846,.36866]
print('CO2 apparatus 2 mean',sum(co2a)/4,'(Annalen OCR: 0.36896)  apparatus 4 mean',sum(co2b)/4,'(Annalen OCR: 0.36855)')
print('Regnault 1841 CO2 means vs Magnus 0.369087: %+.3f and %+.3f per cent'%(100*(sum(co2a)/4/.369087-1),100*(sum(co2b)/4/.369087-1)))
# Table of earlier values against 0,3665
tab=[('Gay-Lussac 1802',.375),('Dulong and Petit 1815/1818 (use of 0,375)',.375),('Dalton, as Regnault computes (p.23)',.392),('Dalton, as Rudberg computes',.3912),('Gilbert 1803 (Rudberg: 0,393)',.393),('Rudberg 1837 (mean)',.3646),('Rudberg 1838 (printed mean)',.36457),('Magnus 1842 air',.366508),('Regnault 1841 note, four series',.3665),('Regnault 1847 series 5 free expansion',.36706)]
for n,v in tab: print('%-46s %.5f  vs 0,3665: %+.2f per cent'%(n,v,100*(v/0.3665-1)))
# Source 5: reuse block
print('Clausius a = 273: 273/272.851 -1 = %+.3f per cent'%(100*(273/float(1/R)-1)))
print('Clapeyron 267: 1/267 = %.6f ; 267/272.851-1 = %+.2f per cent ; (1/267)/0.003665-1 = %+.2f per cent'%(1/267,100*(267/float(1/R)-1),100*((1/267)/0.003665-1)))
print('Rankine 1/0,00364166 = %.2f ; 0,00364166/0,003665-1 = %+.2f per cent ; 274.6/272.851-1 = %+.2f per cent'%(1/0.00364166,100*(0.00364166/0.003665-1),100*(274.6/float(1/R)-1)))
print('1/0.00375 =',1/0.00375,' ; 273/266.67 etc.')
print('PASS')
# --- 1841 note (Comptes rendus t. 13 p. 1078, OCR) series values against the means of the 1847 memoir (1+100a: 1,36623; 1,36633; 1,36679; 1,3665)
s1=[.36556,.36624,.36659,.36579,.36660,.36549,.36673,.36634,.36689,.36610,.36671,.36591,.36641,.36673]
s2=[.36645,.36629,.36593,.36610,.36584,.36500,.36615,.36591,.36708,.36696,.36633,.36708,.36650,.36615]
s3=[.36688,.36688,.36612,.36643,.36626,.36651,.36649,.36672,.36714,.36714,.36730,.36747]
s4=[.36592,.36682,.36710,.36674,.36662,.36580]
for n,s,p in (('s1',s1,.36623),('s2',s2,.36633),('s3',s3,.36679),('s4',s4,.3665)):
    print('1841 note %s: %d values (OCR), mean %.5f ; 1847 printed mean %.5f ; diff %+.5f'%(n,len(s),sum(s)/len(s),p,sum(s)/len(s)-p))
print('1841 mean of the four series means:',sum(sum(s)/len(s) for s in (s1,s2,s3,s4))/4)
print('PASS')
