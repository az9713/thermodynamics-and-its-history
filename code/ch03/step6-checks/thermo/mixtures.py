# Mixture table: prediction by mass and by volume for each mixture experiment in the sources (Fahrenheit degrees as printed).
from fractions import Fraction as F
SG=F(13575,1000)   # Fahrenheit 1724, Phil. Trans. 33, mercury/rain water, at 48 deg (jstor-103751)
def mean(pairs): return sum(w*t for w,t in pairs)/sum(w for w,_ in pairs)
print('Boerhaave 1732 p.269 (Leiden): 1 lb water at 212 + 1 lb at 32; printed "90" (half difference)')
print('  mass mean = volume mean =', mean([(1,212),(1,32)]), '; half difference =', F(212-32,2))
print('Boerhaave p.269-270: equal volumes mercury (Th) + water (Tw); no temperatures printed.')
print('  fraction of the way from Tw to Th: by mass', SG/(SG+1), float(SG/(SG+1)), '; by volume', F(1,2),
      '; Boerhaave equivalence (3 vol Hg = 2 vol water):', F(2,3)/(F(2,3)+1))
print('  with Boerhaave "20 ad 1": by mass', F(20,21), float(F(20,21)))
print('Krafft 1739/1746 p.229-230: equal portions 44+120 -> obs 76; mean', mean([(1,44),(1,120)]), '; Krafft formula', F(11*44+8*120,19))
print('Krafft: equal portions 64+111 1/2 -> obs 84; mean', mean([(1,64),(1,F(223,2))]), '; Krafft', F(11*64+8*F(223,2),19))
for ex,a,m,b,n,obs in [('Richmann III',24,64,12,178,100),('Richmann IV',1,88,1,172,126),('Richmann V',1,77,2,156,126),('Richmann VI',2,70,1,148,94)]:
    r=mean([(a,m),(b,n)]); print(ex,'obs',obs,'mass/volume mean',r,float(r),'obs-mean',float(obs-r))
# Krafft Tab I first and last step (each step: n-1 measures at the previous reading + 1 measure at 212)
print('Krafft Tab I step 1: 4 at 42 + 1 at 212 -> obs 68; mean', mean([(4,42),(1,212)]))
print('Krafft Tab II step 1: 20 at 38 + 2 at 212 -> obs 52; mean', mean([(20,38),(2,212)]))
print('Martine p.261: 48 oz Hg / 3 1/2 oz water =', F(48)/F(7,2), float(F(48)/F(7,2)), '(printed 13 1/2 to 1); Fahrenheit SG', float(SG))
