# Second main result: numbers + comparisons (memoir 8 table pp. 625-626 IMG; Dalton 30 in at 212 F from ch09 record; Dulong-Arago 23.934 atm at 224.15 from ch12 record).
import datetime
T={100:760.000,224:18746.07,225:19097.04,220:17390.36,221:17722.13}
print("Regnault table: 100 deg = %.3f mm ; 224 deg = %.2f mm = %.3f atm ; 225 deg = %.2f mm = %.3f atm"%(T[100],T[224],T[224]/760,T[225],T[225]/760))
inch=25.4; dalton=30*inch
print("Dalton: 30 inches at 212 F = %.1f mm (25.4 mm per inch) ; Regnault 760.000 ; difference %.1f mm = %.2f %% of 760"%(dalton,dalton-760,(dalton-760)/760*100))
interp=lambda t:T[224]+(t-224)*(T[225]-T[224])
da=23.934*760
r1=interp(224.15); print("Regnault at 224.15 (linear between 224 and 225): %.1f mm = %.3f atm ; Dulong-Arago 23.934 atm = %.1f mm ; difference %.1f mm = %.3f atm = %.2f %% of Regnault"%(r1,r1/760,da,r1-da,(r1-da)/760,(r1-da)/r1*100))
r2=T[220]+0.33*(T[221]-T[220]); print("Regnault at 220.33 (the air-thermometer value that the ch12 record gives for D-A's 224.2 on mercury): %.1f mm = %.3f atm ; difference %.1f mm = %.3f atm = %.2f %%"%(r2,r2/760,r2-da,(r2-da)/760,(r2-da)/r2*100))
tot=lambda t:606.5+0.305*t
print("total heat 0, 100, 195: %.2f %.2f %.3f (printed p.728: 606.5, 637.0; p.726: 666)"%(tot(0),tot(100),tot(195)))
Q=lambda t:t+2e-5*t**2+3e-7*t**3; c=lambda t:1+4e-5*t+9e-7*t**2
print("c(0),c(100),c(200) = %.4f %.4f %.4f ; Q(100)=%.3f ; latent(100) = %.1f"%(c(0),c(100),c(200),Q(100),tot(100)-Q(100)))
# weekdays of dates printed
for d,lab in [((1845,12,15),'reading of memoirs 8-10'),((1845,1,20),'Comptes rendus t.XX Regnault note on boiling points'),((1844,7,22),'Izarn, Pyrenees (first date of his table)'),((1844,8,16),'Izarn, last date'),((1829,11,30),'Dulong-Arago presented (p.466)'),((1854,8,14),'tome 2 memoir 2 read'),((1853,4,18),'tome 2 spec heat memoir read (OCR "48 avril")')]:
    print(d,lab,datetime.date(*d).strftime('%A'))

import math
def H(T):
    x=T+20; la=-0.005950708  # log10 alpha = 1bar.994049292 = -0.005950708
    lb_=-0.001656138  # log10 beta = 1bar.998343862
    return 10**(6.2640348-10**0.1397743*10**(la*x)-10**0.6924351*10**(lb_*x))
for t,pr in [(100,760.000),(120,1491.280),(150,3581.23),(180,7546.39),(200,11688.96),(220,17390.36),(224,18746.07),(225,19097.04),(230,20926.40)]:
    v=H(t); d=v-pr
    print("formula (H) at %d: %.2f mm ; printed %.2f ; diff %+.2f mm (%.4f %%)%s"%(t,v,pr,d,abs(d)/pr*100," FLAG" if abs(d)/pr>0.0002 else ""))
Q200=200+2e-5*200**2+3e-7*200**3; print("Q(200) = %.2f (printed 203.2)"%Q200)
print("air reservoir: pi*(0.21 m)^2*2 m = %.1f litres (printed 280)"%(math.pi*0.21**2*2*1000))
print("28 atm = %.0f mm ; table end 230 deg = %.2f atm"%(28*760,20926.40/760))
print("tome 2 p.890: 606.5+0.305*18.21 = %.2f (printed 612,00); experiment 623,18; diff %.2f = %.2f %% of 623.18"%(606.5+0.305*18.21,623.18-612.00,(623.18-612.00)/623.18*100))
for d,lab in [((1830,11,1),'American commission constituted (p.467?)')]: print(d,lab,datetime.date(*d).strftime('%A'))
print("PASS")
