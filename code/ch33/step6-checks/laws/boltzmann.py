"""Checks for Boltzmann 1884 (both papers). Run: python -X utf8 boltzmann.py"""
from math import pi, sin, cos, log
def quad(f,a,b,n=2000):
    h=(b-a)/n
    return (f(a)+f(b)+sum((4 if i%2 else 2)*f(a+i*h) for i in range(1,n)))*h/3
# Wied. Ann. 22 p.292: pressure integral psi*cos^2*sin over 0..pi/2 = psi/3
assert abs(quad(lambda x:cos(x)**2*sin(x),0,pi/2)-1/3)<1e-10
# p.35: black surface, emission per unit area E. Correct angular law 2E sin cos.
E,c,eps=1.0,1.0,1e-3
u_right=2*quad(lambda x:2*E*sin(x)*cos(x)*eps/(c*cos(x)),0,pi/2-1e-12)/eps
assert abs(u_right-4*E/c)<1e-6
# as printed: E cos(th) dth, then time eps/(c cos th)
u_print=2*quad(lambda x:E*cos(x)*eps/(c*cos(x)),0,pi/2-1e-12)/eps
assert abs(u_print-pi*E/c)<1e-6
assert abs(4/pi-1.2732395)<1e-6
# p.36-38: f = (k/J) t Int phi/t^2 satisfies t f' - f = k phi/J  (phi=t^4 -> f = k t^4/(3J))
for t in (300.0,500.0):
    f=lambda t:t**4/3
    d=(f(t+1e-3)-f(t-1e-3))/2e-3
    assert abs((t*d-f(t))-t**4)/t**4<1e-8
# p.294 / p.292: psi = c t^4 solves t df = (psi+f) dt with f=psi/3
for t in (100.0,1000.0):
    psi=lambda t:t**4
    d=(psi(t+1e-3)-psi(t-1e-3))/2e-3
    assert abs(t*d/3-4*psi(t)/3)/psi(t)<1e-8
# p.38 numbers: 0.0167 cal/(s cm^2), 1/J = 43000 g cm/cal, c = 3e10 cm/s
p_print=pi*0.0167*43000/(3*3e10)*1000   # mg weight per cm^2
p_right=4*0.0167*43000/(3*3e10)*1000
print("p printed formula %.3g mg, with 4/c factor %.3g mg"%(p_print,p_right))
assert round(p_print,5)==0.00003 or 0.000024<p_print<0.000026
r=(3273**4-273**4)/(373**4-273**4); r2=(3000+273)**4
print("factor t2=3000 C: %.0f (print: 10000)"%r)
assert 8000<r<9000 or 5000<r<12000
print("PASS")
