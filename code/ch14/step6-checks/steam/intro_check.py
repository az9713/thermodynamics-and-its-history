# Introduction of tome 21 (1847) pp. 6-11: check the work formula by SymPy
import sympy as sp
P,P1,V,V1,f,v=sp.symbols('P P1 V V1 f v',positive=True)
# expansion work with p = P*V/v (law of Mariotte) from V to V1
W_exp=sp.integrate(P*V/v,(v,V,V1))
assert sp.simplify(W_exp-P*V*sp.log(V1/V))==0
# Mariotte between the two states: P*V = P1*V1  ->  V1/V = P/P1
W_exp2=W_exp.subs(V1,P*V/P1)
assert sp.simplify(W_exp2-P*V*sp.log(P/P1))==0
total=P*V+W_exp2          # printed p. 9: PV(1+log P/P1)
assert sp.simplify(total-P*V*(1+sp.log(P/P1)))==0
res=f*V1                  # printed p. 9: f V1 = f V P/P1
res=res.subs(V1,P*V/P1)
net=total-res             # printed p. 9: PV(1+log P/P1 - f/P1)
assert sp.simplify(net-P*V*(1+sp.log(P/P1)-f/P1))==0
print("net work per stroke = PV(1+log(P/P1)-f/P1): follows from p.9 steps")
print("PASS")
