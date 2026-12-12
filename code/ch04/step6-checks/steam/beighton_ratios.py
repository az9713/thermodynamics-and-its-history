# Beighton's steam volume (Desaguliers 1744 vol. 2, pp. 533-534, read on the image) against Watt (1822 reprint, p. 67 and p. 115).
# Run: python -X utf8 -I beighton_ratios.py
from fractions import Fraction as F
ok=True
def chk(n,c,d=''):
    global ok; print(('PASS ' if c else 'FAIL ')+n+(' | '+d if d else '')); ok=ok and c
# printed data of Beighton (p. 533): 113 gallons per stroke, 16 strokes, 1808 gallons; ale pint 38.2 cu in; ale gallon 282 cu in
g=113*16; chk('113 x 16 = 1808',g==1808)
chk('1808 / 38.2 = 47.33 gallons (printed "47 Gallons three Tenths")',abs(1808/38.2-47.3)<0.04,str(1808/38.2))
printed=47.3*282; chk('47.3 gallons x 282 = 13338.6 (printed 13 thousand 338)',int(printed)==13338,str(printed))
five_pints=5*38.2; r=1808*282/five_pints
chk('data as printed (5 pints = 191 cu in in 1 minute): 1808*282/191 = 2669.4',round(r,1)==2669.4,str(r))
chk('printed 13338 / recomputed 2669 = 4.997 (factor 5: the proportion divides by one pint, not by five)',abs(13338/r-5)<0.01,str(13338/r))
# the number that Desaguliers repeats: p. 469 "making its Bulk 14000 lesse than it had when Steam"
W=1800  # Watt p. 115 "about 1800"
print('ratios Beighton/Watt:')
for name,b in (('printed 13338 (p. 534)',13338),('14000 (p. 469 and Watt p. 67)',14000),('recomputed 2669',2669)):
    print(' ',name,'/ 1800 =',round(b/W,2),' (exact fraction %s)'%F(b,W))
print('Watt p. 67 gives 1800 to 2000; 14000/2000 = 7.0 and 14000/1800 = %.2f'%(14000/1800))
modern=1601.6  # NIST v_g/v_f at 212 F, see steam_modern_checks.py
print('against the modern 1601.6: 14000 is %.2f times, 13338 is %.2f times, 2669 is %.2f times, Watt 1800 is %.3f times'%(14000/modern,13338/modern,2669/modern,1800/modern))
chk('14000/1800 = 7.78 (about 8)',round(14000/1800,2)==7.78)
print('PASS' if ok else 'FAIL')
