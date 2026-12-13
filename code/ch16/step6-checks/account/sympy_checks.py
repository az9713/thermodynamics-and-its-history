# SymPy re-derivations of the formulas of Thomson's Account (1849). Symbols as the paper defines them.
import os, csv
import sympy as sp
# 1. mu = (1-sigma)(dp/dt)/k  (eq. 6) against the form (dp/dt)(v_s - v_w)/lambda
rho_s, rho_w, lam, dpdt = sp.symbols('rho_s rho_w lambda dpdt', positive=True)
sigma = rho_s/rho_w                      # print: ratio of the density of steam to that of water
k = lam*rho_s                            # print: latent heat of a unit volume of saturated steam = (latent heat of a pound)*(pounds per unit volume)
mu = (1-sigma)*dpdt/k
assert sp.simplify(mu - dpdt*(1/rho_s-1/rho_w)/lam) == 0
print("1. (1-sigma)(dp/dt)/k = (dp/dt)(v_s - v_w)/lambda : PASS (v = 1/rho). Assumption: k = lambda*rho_s; sigma = rho_s/rho_w.")
# 2. Table II is the cumulative sum of Table I; the effect of a unit of heat from S to T is II(S)-II(T)
here=os.path.dirname(os.path.abspath(__file__))
T1={int(r['n']):sp.Rational(r['mu']) for r in csv.DictReader(open(os.path.join(here,'table1.csv')))}
T2={int(r['n']):sp.Rational(r['value']) for r in csv.DictReader(open(os.path.join(here,'table2.csv')))}
S,T=140,30
exact=sum(T1[i] for i in range(T+1,S+1))            # integral of mu from T to S = rows T+1 ... S (row n = mean over n-1 to n)
assert exact==sum(T1[i] for i in range(1,S+1))-sum(T1[i] for i in range(1,T+1))
print("2. rows 31..140 of Table I sum to %s ; II(140)-II(30) = %s (printed II: 583.0 - 143 = 440)"%(float(exact),float(T2[S]-T2[T])))
print("   printed rule sec. 37 (rows T+1..S-1): %s ; printed rule sec. 38 (II(S)-II(T+1)): %s ; both differ from the integral by one row"%(float(sum(T1[i] for i in range(T+1,S))),float(T2[S]-T2[T+1])))
# 3. compression formula of the Appendix (eqs. 8 to 11 and 12)
E,p0,v0,t,v,V,Vp,m,P,tau,p_=sp.symbols('E p0 v0 t v V Vp mu P tau p', positive=True)
dq_dv = E*p0*v0/(m*v)                    # eq. (6): v dq/dv = E p0 v0 / mu   -> eq. (8)
Q = sp.integrate(dq_dv,(v,Vp,V))
assert sp.simplify(Q - E*p0*v0/m*sp.log(V/Vp))==0          # eq. (9)
PV = p0*v0*(1+E*t)                       # PV = P'V' = p0 v0 (1+Et)
Q10 = sp.simplify(Q.subs(p0*v0, PV/(1+E*t)))
assert sp.simplify(Q10 - E*PV/(m*(1+E*t))*sp.log(V/Vp))==0  # eq. (10)
W = sp.integrate(PV/v,(v,Vp,V))          # work spent: integral of p dv with p v = p0 v0 (1+Et)
assert sp.simplify(sp.simplify(W/Q) - m*(1+E*t)/E)==0       # eq. (11)
print("3. Q = (E p0 v0/mu) ln(V/V'), W = p0 v0 (1+Et) ln(V/V'), W/Q = mu(1+Et)/E : PASS. Assumptions: p v = p0 v0 (1+Et) (Boyle, Gay-Lussac) and eq. (6) for a gas.")
# eq. (12): B = A + E^2 p/(mu (1+Et)^2): heat at constant pressure for a unit volume, expansion E tau/(1+Et)
dv = E*tau/(1+E*t)                       # expansion of a unit volume at constant pressure for a rise tau (print p. 569)
heat = (E*p0*v0/m)*dv
unit = heat.subs(p0*v0, p_/(1+E*t))      # unit volume: p = p0 v0 (1+Et)
assert sp.simplify(unit - E**2*p_*tau/(m*(1+E*t)**2))==0
print("   eq. (12) excess of specific heats B - A = E^2 p / (mu (1+Et)^2) : PASS (per unit volume, v = 1; first order in tau)")
# 4. numerical value of the duty of a unit of heat: mu(1+Et)/E at t = 0 with E = .00366 and mu(0) = 4.967
print("4. mu(1+Et)/E at t=0: %.1f (printed 1357.1) ; Joule 760*1.8 = 1368 lies at t=10 to 16 deg (printed 1368.7 to ~1373)"%(4.967/0.00366))
print("PASS")
