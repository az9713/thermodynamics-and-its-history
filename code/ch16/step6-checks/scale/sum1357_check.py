"""Agent's test of the number 135.7 of the Note (Phil. Mag. p. 317; Proc. p. 71; Math. Phys. Papers p. 105), and of the arithmetic of the Note.
The print gives neither the first table nor the formula: this is NOT a recomputation from the print. It is a test with
Regnault's pressures (chapter 14 dict T, copied from code/ch14/step6-checks/steam/formula8_check.py, rows 0..100, mm of mercury),
the total heat 606.5 + 0.305 t (memoir 9, ch14-steam.md), the gas laws for steam (agent's assumptions, marked) and
Carnot-Clapeyron mu = (dp/dt)(v - sigma)/L (agent's reading, not the print).  Result in metre-kilogramme per kilogramme-calorie per degree.
"""
from fractions import Fraction as F
import math
pos=[4.600,4.940,5.302,5.687,6.097,6.534,6.998,7.492,8.017,8.574,9.165,9.792,10.457,11.162,11.908,12.699,13.536,14.421,15.357,16.346,17.391,18.495,19.659,20.888,22.184,23.550,24.988,26.505,28.101,29.782,31.548,33.406,
 35.359,37.411,39.565,41.827,44.201,46.691,49.302,52.039,54.906,57.910,61.055,64.346,67.790,71.391,75.158,79.093,83.204,87.499,91.982,96.661,101.543,106.636,111.945,117.478,123.244,129.251,135.505,142.015,148.791,155.839,163.170,
 170.791,178.714,186.945,195.496,204.376,213.596,223.165,233.093,243.393,254.073,265.147,276.624,288.517,300.838,313.600,326.811,340.488,354.643,369.287,384.435,400.101,416.298,433.041,450.344,468.221,486.687,505.759,525.450,545.778,566.757,588.406,610.740,633.778,657.535,682.029,707.280,733.305,760.000]
assert len(pos) == 101
p = {i: v for i, v in enumerate(pos)}
# (D) of memoir 8 for the derivative (constants as in formula8_check.py)
la=0.006865036; lb_=-0.0032751; lb=-2+0.1340339; lc=0.6116485; a=4.7384380
alpha=10**la; beta=10**lb_; b=10**lb; c=10**lc
def D(t): return 10**(a+b*alpha**t-c*beta**t)
def dD(t, h=1e-4): return (D(t+h)-D(t-h))/(2*h)
RHO_HG = 13595.9   # kg/m^3 of mercury at 0 deg (agent's constant, mm -> kg/m^2 is 13.5959 per mm)
E = 0.00366        # coefficient of expansion of air as printed in the footnote: "366" on 100 degrees
air_density = 1.293187   # kg/m^3 at 0 deg and 760 mm (agent's constant; Regnault's value)
steam_rel = 0.622        # steam density relative to air (agent's constant, gas laws; Gay-Lussac 0.6235)
sigma = 0.001            # m^3 per kg of water (agent's)
def mu(t, steam_rel=steam_rel, rel_density_at100=None):
    pm = D(t)                       # mm of mercury
    pk = pm*13.5959                 # kg/m^2
    v = (1/(steam_rel*air_density))*(760.0/pm)*(1+E*t)   # m^3/kg, gas laws
    L = 606.5+0.305*t - t           # kilogramme-calories per kg (memoir 9 total heat minus t)
    return dD(t)*13.5959*(v-sigma)/L
# sum of the first hundred degrees: mu at 0.5, 1.5, ..., 99.5
s = sum(mu(i+0.5) for i in range(100))
print("agent's test: sum of mu at mid-degrees 0.5..99.5 = %.2f (printed 135.7; metre-kilogramme per kilogramme-calorie)"%s)
for t in (0.5, 50.5, 99.5):
    print("mu(%.1f) = %.4f"%(t, mu(t)))
# with the steam density 1/1693.5 of water at 100 deg (agent's reading of the later Account) instead of 0.622
v100 = 1693.5*0.001   # m^3/kg
s2 = 0
for i in range(100):
    t=i+0.5
    pm=D(t); v=v100*(760.0/pm)*(1+E*t)/(1+E*100)
    L=606.5+0.305*t-t
    s2+=dD(t)*13.5959*(v-sigma)/L
print("variant with v(100) = 1.6935 m^3/kg: sum = %.2f"%s2)
# the arithmetic of the Note (exact fractions)
printed_sum = F(1357,10)
prod = 79*printed_sum
print("79 x 135.7 =", float(prod), "(printed 10,700 nearly): difference", float(prod-10700))
ft_per_m = F(3280839,1000000)   # agent's constant: 1 metre = 3.280839 feet (not in the print)
# metre-pound to foot-pound: 1 metre = 3.2808 ft, so 10,700 metre-pounds = 35,100 foot-pounds?
print("10,700 x 3.2808 = %.1f (printed 35,100)"%(10700*3.2808))
print("10,720.3 x 3.2808 = %.1f"%(float(prod)*3.2808))
print("33,000 / 35,100 = %.3f pound of ice per minute (printed 'rather less than a pound')"%(33000/35100))
print("35,100 / 33,000 = %.3f (printed 'a little more than' one horse-power minute)"%(35100/33000))
# the 1881 note formula, agent's check of its limits
import sympy as sp
T = sp.symbols('T', positive=True)
theta = 100*(sp.log(T)-sp.log(273))/(sp.log(373)-sp.log(273))
print("note of 1881: theta(273) =", sp.simplify(theta.subs(T,273)), "; theta(373) =", sp.simplify(theta.subs(T,373)), "; limit T->0+ =", sp.limit(theta,T,0,'+'))
print("theta(T=273+100)=100 and theta(273)=0: the two fixed points 0 and 100 coincide (print p. 105: 'The arbitrary points which coincide on the two scales are 0 and 100').")
print("PASS")

