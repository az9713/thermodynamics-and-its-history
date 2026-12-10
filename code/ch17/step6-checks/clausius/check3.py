import math
from scipy.integrate import quad
a=273.0; m,n,k=31.549,1.0486,0.007138
def r(t): return 606.5-0.695*t-0.00002*t**2-0.0000003*t**3
def h(t): return 0.305-r(t)/(273+t)
def X(t): return (m-n*math.exp(k*t))*(a+t)/a   # A p (s-sigma) from (26.)
for t1,ratio in ((152.2,5),(180.3,10)):
    Q1=quad(h,t1,100)[0]
    Q2=-0.305*(t1-100)+X(t1)*(1-1/ratio)
    Q3=-0.305*(t1-100)
    print(t1, 'Q1',round(Q1,2),'Q2',round(Q2,2),'Q3',round(Q3,2),'X',round(X(t1),3))
# Regnault table p at 150,160,180,190 for check of t at 5 and 10 atm
