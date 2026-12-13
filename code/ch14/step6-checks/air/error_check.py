# Regnault's error analysis of the factor H/(H'-h) (Mem. Acad. t. XXI, pp. 69 to 71, IMG leaves 103-105)
from sympy import symbols, simplify, Rational, together, diff, series, limit
H,Hp,h,e=symbols('H Hp h e',positive=True)
exact=H/(Hp-h)
obs=(H+e)/((Hp-e)-(h+e))
err=simplify(obs-exact)
printed=e*(2*H+Hp-h)/((Hp-h)*(Hp-h-2*e))      # "ou  e(2H+H'-h)/((H'-h)(H'-h-2e))"
assert simplify(err-printed)==0
print('step 1 (difference of the two factors equals the printed form): OK')
approx=e*(2*H+Hp-h)/(Hp-h)**2                   # "en négligeant 2e au dénominateur"
assert simplify(limit(err/approx,e,0)-1)==0
print('step 2 (neglect 2e: the ratio tends to 1 as e -> 0): OK')
# numerical values of p. 71: H = H' = 760, h = 190
val=(2*760+760-190)
den=(760-190)
print('2H+H\'-h =',val,'; H\'-h =',den,'; ratio',val/den,'(printed 2090/570 = 3.67)')
last=760+ Rational(1,10)*Rational(2090,570)
print('printed: 760,00 + e*3,67 ; with e = 0,1 mm the added term is',float(Rational(1,10)*Rational(2090,570)),'mm (printed 0,367)')
rel=Rational(367,1000)/760
print('0,367/760 =',float(rel),'; printed 48/100000 = 0.00048')
print('twice (maximum spread): ',float(2*rel),'; printed 96/100000 = 0.00096 ; "1/1000 environ"')
print('1/1366 =',float(Rational(1,1366)),' 1/366 =',float(Rational(1,366)))
# Babinet footnote p. 73: 0.366666... = 11/30, so alpha = 11/3000
a=Rational(11,3000); print('11/30 =',float(Rational(11,30)),' alpha = 11/3000 =',float(a),' 1/alpha =',float(1/a),' vs 0.003665: diff',float(a-Rational(3665,1000000)))
print('PASS')
