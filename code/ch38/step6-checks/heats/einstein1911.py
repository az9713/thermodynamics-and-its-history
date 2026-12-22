"""Einstein 1911: Ann. Phys. 34, 170 (frequency from compressibility) and 35, 679 (damping, dimensions, conduction)."""
from math import pi, sqrt, exp
c = 3e10
# Ann. 34 p.173: lambda = (2 pi/sqrt 6)(6/pi)^(1/3) c N^(-1/3) M^(1/3) rho^(1/6) kappa^(1/2)
pref = 2*pi/sqrt(6)*(6/pi)**(1/3)*c
N = (pref/1.08e3)**3
print('N implied by 1.08e3: %.2e' % N); assert 6.8e23 < N < 7.0e23
print('with N=6.17e23 the coefficient is %.3g' % (pref/6.17e23**(1/3)))
# chain: eqs (1),(2a),(3) give the same lambda
M, rho, kap = 107.9, 10.5, 0.92e-12
v = M/rho; d = (6*v/(pi*7e23))**(1/3); a = 18*v/(26*kap*d*d*7e23)
lam = 2*pi*c*sqrt(3/26*M/(a*7e23))
print('silver: d=%.3g cm  a=%.3g dyn/cm  (26/3)a=%.3g  nu=%.3g 1/s  lambda=%.1f um' % (d, a, 26/3*a, c/lam, lam*1e4))
assert abs(lam - 1.08e3*M**(1/3)*rho**(1/6)*kap**.5)/lam < .01
# table p.173. kappa: Grueneisen, Ann. Phys. 25 (1908) p.848 Tab.17, column Grueneisen. M and rho: agent's handbook values (not Einstein's)
T = [('Al',27.1,2.70,1.36,45),('Cu',63.6,8.9,.74,53),('Ag',107.9,10.5,.92,73),('Au',197.2,19.3,.60,79),('Ni',58.7,8.8,.57,45),
     ('Fe',55.9,7.8,.62,46),('Pd',106.7,11.9,.57,58),('Pt',195.2,21.4,.40,66),('Cd',112.4,8.6,2.4,115),('Sn',118.7,7.3,1.9,102),
     ('Pb',207.2,11.3,2.0,135),('Bi',208.0,9.8,3.2,168)]
for el, M, rho, k, p in T:
    l = 1.08e3*M**(1/3)*rho**(1/6)*sqrt(k*1e-12)*1e4
    print('%-2s lambda %.1f printed %d  ratio %.3f' % (el, l, p, l/p)); assert abs(l/p-1) < .04, el
# p.174: silver from the heat, a = h nu/k = 162 K (Nernst)
lam_h = 4.86e-11*c/162
print('silver from a=162: lambda %.1f um, nu %.3g; ratio to elastic 73: %.2f' % (lam_h*1e4, c/lam_h, 90/73))
assert abs(lam_h*1e4-90) < .5
# Ann. 35 p.682-683
s10 = 2*1 + 16*.5 + 8*0; cube = 6/6*2 + 8*.5 + 8/3        # 3x3x3 block: 2 face on the axis, 8 edge at 45 deg, 8 corners
print('sum cos^2: Einstein 10; true simple cubic 3x3x3 block %.3f (=26/3); sphere average %.3f' % (cube, 26/3))
assert s10 == 10 and abs(cube-26/3) < 1e-12
print('rms energy change / mean energy = %.2f' % (sqrt(10/8)*pi/5))
# half-period integral: eta = (pi/2) a cos(phi) sin(alpha) A A'
for al in (.3, 1.7, 4.0):
    n = 20000; h = pi/n
    I = sum(__import__('math').sin((i+.5)*h+al)*__import__('math').cos((i+.5)*h) for i in range(n))*h
    assert abs(I - pi/2*__import__('math').sin(al)) < 1e-6
# p.688 coefficients
for NN in (6.2e23, 6.9e23, 7.0e23):
    print('N=%.2g  N^(1/3)=%.3g (printed 1.9e7)   R^(1/2)N^(1/3)=%.3g (p.689 prints 0.77e12)' % (NN, NN**(1/3), sqrt(8.31e7)*NN**(1/3)))
print('7^(1/3)=%.3f ; c/1.08e3=%.3g (printed 2.8e7); C = 2.8e7/N^(1/3) = %.2f, with 1.9e7: %.2f' % (7**(1/3), c/1.08e3, 2.8e7/7e23**(1/3), 2.8/1.9))
assert 8.4e7 < 7e23**(1/3) < 9.0e7
nu_cu = 2.8e7*63.6**(-1/3)*8.9**(-1/6)*(0.74e-12)**-.5
print('copper from compressibility nu=%.3g (printed 5.7e12); 0.75*6.6e12=%.3g (printed 5.0e12)' % (nu_cu, .75*6.6e12))
assert abs(nu_cu-5.7e12) < 1e11
# p.692-693 KCl
k1 = 4*(6.3e23)**(-2/3)*3.5e12*(74.4/4)**(-1/3)
k2 = (6.3e23)**(-4/3)/4.2e7*(74.4/2)*(74.4/4)**(1/3)*3.5e12**3/273
print('k/alpha = %.5f (printed 0.0007); k273/C = %.4f (printed 0.007); measured 0.016, 0.0166' % (k1, k2))
assert abs(k1-7e-4) < 5e-5 and abs(k2-7e-3) < 5e-4
# p.686 Nernst-Lindemann against Einstein's one-frequency formula
E = lambda u: u*u*exp(u)/(exp(u)-1)**2
for x in (.1, .2, .5, 1.0):
    print('T/(beta nu)=%.1f  one frequency %.3f  Nernst-Lindemann %.3f (units of 3R)' % (x, E(1/x), (E(1/x)+E(.5/x))/2))
print('PASS')
