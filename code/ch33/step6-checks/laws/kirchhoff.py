"""Algebra of Kirchhoff's chain (1860) and of the 1859 note. Run: python -X utf8 kirchhoff.py"""
import random
for _ in range(200):
    a,A,e,E,k=[random.uniform(0.05,0.9) for _ in range(5)]
    # 1859: from e(1-k-a(1-A)) = aE and 1-k-a(1-A) = A (no absorption loss elsewhere) follows e/a = E/A
    k=1-a*(1-A)-A
    assert abs((1-k-a*(1-A))-A)<1e-12
    e=a*E/A
    assert abs(e*(1-k-a*(1-A))-a*E)<1e-12 and abs(e/a-E/A)<1e-9
# 1860 section 3: sin^4 identity, its second derivative in p, and alpha=2/lambda
from math import sin,cos
for _ in range(200):
    p_,l=random.uniform(0.1,5),random.uniform(0.3,3)
    x=p_/l; al=2/l
    assert abs(sin(x)**4-(cos(4*x)-4*cos(2*x)+3)/8)<1e-12
    g=lambda q:sin(q/l)**4; h=1e-4
    d2=(g(p_+h)-2*g(p_)+g(p_-h))/h**2
    assert abs(d2-(al**2/2)*(cos(p_*al)-cos(2*p_*al)))<1e-5
print("PASS")
