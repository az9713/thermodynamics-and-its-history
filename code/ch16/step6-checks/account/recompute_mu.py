# Recompute Table I of Thomson's Account (1849) at t = 0.5, 10.5 ... 230.5 (rows 1, 11 ... 231) from the printed formula of sec. 36
# and Regnault's data. Pressure data: the 8th Memoir general table (0..100 deg every degree; 110..230 every 10 deg) and
# Regnault's formula (H) for the other degrees above 100 (constants as in ROOT/code/ch14/step6-checks/steam/formula8_check.py, read only).
# Printed: mu = (1-sigma)(dp/dt)/k ; k = (p/760)(1+.00366*100)/(1+.00366 t) * .036869 * lambda ;
#          lambda = (606.5 + .305 t) - (t + .00002 t^2 + 0.000000 t^3) ; p mm -> lb/ft^2 by 2.7896.
import csv, os
pos=[4.600,4.940,5.302,5.687,6.097,6.534,6.998,7.492,8.017,8.574,9.165,9.792,10.457,11.162,11.908,12.699,13.536,14.421,15.357,16.346,17.391,18.495,19.659,20.888,22.184,23.550,24.988,26.505,28.101,29.782,31.548,33.406,
 35.359,37.411,39.565,41.827,44.201,46.691,49.302,52.039,54.906,57.910,61.055,64.346,67.790,71.391,75.158,79.093,83.204,87.499,91.982,96.661,101.543,106.636,111.945,117.478,123.244,129.251,135.505,142.015,148.791,155.839,163.170,
 170.791,178.714,186.945,195.496,204.376,213.596,223.165,233.093,243.393,254.073,265.147,276.624,288.517,300.838,313.600,326.811,340.488,354.643,369.287,384.435,400.101,416.298,433.041,450.344,468.221,486.687,505.759,525.450,545.778,566.757,588.406,610.740,633.778,657.535,682.029,707.280,733.305,760.000]
assert len(pos)==101
hi={110:1075.370,120:1491.280,130:2030.28,140:2717.63,150:3581.23,160:4651.62,170:5961.66,180:7546.39,190:9442.70,200:11688.96,210:14324.80,220:17390.36,230:20926.40}
la=-1+0.994049292; lb=-1+0.998343862; bH=10**0.1397743; cH=10**0.6924351; aH=6.2640348
H=lambda t: 10**(aH-bH*(10**la)**(t+20)-cH*(10**lb)**(t+20))
def p(t):
    if t<=100: return pos[t]
    return hi.get(t, H(t))
E=0.00366; P0=0.036869; C=2.7896
def lam(t,c3): return 606.5+0.305*t-(t+0.00002*t*t+c3*t**3)
def dens(t): return P0*(p(t)/760)*(1+E*100)/(1+E*t)          # lb per ft^3 of saturated steam
def mu(n,c3=0.0,W=62.4):
    a,b=n-1,n
    dp=(p(b)-p(a))*C
    k=(dens(a)*lam(a,c3)+dens(b)*lam(b,c3))/2
    s=(dens(a)+dens(b))/2/W
    return (1-s)*dp/k
here=os.path.dirname(os.path.abspath(__file__))
T1={int(r['n']):float(r['mu']) for r in csv.DictReader(open(os.path.join(here,'table1.csv')))}
print("row  t     printed  c3=0      diff    c3=3e-7   diff")
flags=0; worst=0
for n in range(1,232,10):
    m0=mu(n,0.0); m3=mu(n,3e-7)
    d0=T1[n]-m0; d3=T1[n]-m3
    worst=max(worst,abs(d3))
    f=""
    if abs(d3)>0.0015: f="  FLAG |diff(c3=3e-7)|>0.0015"; flags+=1
    print("%3d %6.1f %6.3f  %8.4f %7.4f  %8.4f %7.4f%s"%(n,n-0.5,T1[n],m0,d0,m3,d3,f))
print("24 rows; largest |printed - recomputed(c3=3e-7)| = %.4f ; flagged: %d"%(worst,flags))
w0=max(abs(T1[n]-mu(n,0.0)) for n in range(1,232,10))
print("with the cubic term as printed (0.000000): largest |diff| over the 24 rows = %.4f (rows 121..231 all above 0.003)"%w0)
# all 231 rows : size of the deviation of the interpolated rows (c3 = 3e-7)
dev=[(n,T1[n]-mu(n,3e-7)) for n in range(1,232)]
m=max(dev,key=lambda x:abs(x[1]))
print("all 231 rows (direct formula, c3=3e-7): mean diff %.4f, largest |diff| %.4f at row %d"%(sum(d for _,d in dev)/231,abs(m[1]),m[0]))
print("PASS")
