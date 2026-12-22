# Checks of numbers in Clausius, Die kinetische Theorie der Gase (1889-91). Offline.
import numpy as np
from scipy.integrate import quad
from scipy.special import erf

# Section III: eta = 1/3 delta l (rbar/ubar) <u^2/r_u>, Maxwell speeds, unit mean square per axis
f = lambda u: np.sqrt(2/np.pi)*u*u*np.exp(-u*u/2)
ubar = np.sqrt(8/np.pi)
def r_u(u):  # mean relative speed of a molecule of speed u against a Maxwellian gas
    return np.sqrt(2/np.pi)*np.exp(-u*u/2) + (u + 1/u)*erf(u/np.sqrt(2))
rbar = quad(lambda u: r_u(u)*f(u), 0, 30)[0]
assert abs(rbar/ubar - np.sqrt(2)) < 1e-9
I = quad(lambda u: u*u/r_u(u)*f(u), 1e-9, 30)[0]
k_free = rbar/ubar*I/3/ubar          # eta = k_free * delta * l * ubar
k_p = k_free*np.sqrt(8/np.pi)        # eta = k_p * l * sqrt(p delta)
k_mn = k_p/np.sqrt(2)                # eta = k_mn * sqrt(m)/(pi sigma^2) * sqrt(p/N)
print(k_free, k_p, k_mn)
assert abs(k_p - 0.5588) < 5e-4 and abs(k_mn - 0.395) < 5e-4

# eqs (23)-(25): sqrt(p0 delta0') and the constant of (25)
s = np.sqrt(1033.3*980.9*0.0012932)
assert abs(s - 36.204) < 2e-3 and abs(0.5588*s - 20.23) < 5e-3

# p.103 footnote and p.35
u2 = 3*980.896*1033.3*773.3
assert abs(np.sqrt(u2) - 48500) < 20 and abs(u2/1e4 - 235130) < 10
for rho, v in ((1.1056, 461), (0.9713, 492), (0.06926, 1844)):
    assert abs(485/np.sqrt(rho) - v) < 1.5
assert abs(1.5*(1.410 - 1) - 0.615) < 1e-9

# Section II (11a): (5/16) N(4 pi s^3/3)/V equals the first-order Enskog contact factor (5/12) pi n s^3
assert abs((5/16)*(4/3) - 5/12) < 1e-12
# equal speeds (1858): rbar/u = 4/3
assert abs(quad(lambda t: 2*np.sin(t/2)*np.sin(t)/2, 0, np.pi)[0] - 4/3) < 1e-9
print("PASS")
