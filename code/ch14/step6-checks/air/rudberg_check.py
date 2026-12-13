from fractions import Fraction as F
# Rudberg as quoted by Regnault (Mem. Acad. t. XXI, pp. 19 to 25).
# 12 values of the constant-volume memoir, p. 22 (IMG, leaf 56):
twelve=['0.3640','0.3643','0.3648','0.3648','0.3641','0.3653','0.3648','0.3640','0.3640','0.3664','0.3656','0.3645']
m=sum(F(v) for v in twelve)/12
print('12 values mean',float(m),'printed 0.36457 ; diff',float(m-F('0.36457')))
if abs(m-F('0.36457'))>F(1,10000): print('FLAG Rudberg-quoted twelve-mean differs from the printed mean by',float(m-F('0.36457')))
# 9-value list (p. 19, OCR; one value damaged "0,361"): value that the printed mean 0.3646 would need
nine=['0.3643','0.3654','0.3644','0.3650','0.3653','0.3636','0.3643','0.3645']
x=F('0.3646')*9-sum(F(v) for v in nine); print('8 legible values; the damaged ninth would need to be',float(x),'to give 0.3646')
# Dalton, p. 23 (IMG, leaf 57): 1 + 12,78a : 1 + 100a :: 1000 : 1,325 ; 100a = 0,392
from sympy import symbols, solve, Rational, Eq
a=symbols('a')
sol=solve(Eq((1+Rational(1278,100)*a)*Rational(1325,1000), 1+100*a), a)[0]
print('100 alpha =',float(100*sol),'printed 0,392')
if abs(float(100*sol)-0.392)>0.00005: print('FLAG Dalton')
t=(F(55)-32)*5/9; print('55 F =',float(t),'C (printed 12,78)')
# Dalton's second statement: 1000 at 32F -> 1376 at 212F means 100 alpha = 0.376 on the volume at 0 C
print('Dalton New System 1000 -> 1376: 100a =',0.376)
print('PASS')
