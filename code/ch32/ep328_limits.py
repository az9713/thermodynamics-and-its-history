"""Numbers of section 32.8: low-pressure limit (Rayleigh 1905) and the weighing of niton (1911)."""
from math import log, sqrt

# Rayleigh 1905, p. 367: B, alpha as printed, temperature C, alpha at 0 C
T = {"O2": (1.00038, -76e-5, 11.2, -94e-5), "H2": (.99974, 52e-5, 10.7, 53e-5),
     "N2": (1.00015, -30e-5, 14.9, -56e-5), "CO": (1.00026, -52e-5, 13.8, -81e-5),
     "air": (1.00023, -46e-5, 11.4, None), "CO2": (1.00279, -558e-5, 15.0, -668e-5),
     "N2O": (1.00327, -654e-5, 11.0, -747e-5)}
print("== alpha from B: 2(1-B) and exact 2(1-B)/(2B-1)")
for g, (B, a, t, a0) in T.items():
    print(f"{g:4s} linear {2*(1-B):+.5f} exact {2*(1-B)/(2*B-1):+.5f} printed {a:+.5f}")

print("== Berthelot factor to 0 C, oxygen (Tc = 155 K, T in K = 273 + t)")
h = lambda th: 1/th - 6/th**3
f = h(273/155)/h(284.2/155)
print(f"factor {f:.3f} (printed 1.236); alpha0 = {-76e-5*f:+.5f}")

# p. 369: M at one atmosphere (O2 = 32, 0 C) -> very small pressure
atm = {"N2": 28.005, "CO": 28.000, "CO2": 44.268, "N2O": 44.285}
pr = {"N2": 28.016, "CO": 28.003, "CO2": 44.014, "N2O": 43.996}
aO = T["O2"][3]
lim = {}
print("== limit values")
for g, m in atm.items():
    a = T[g][3]
    lim[g] = m*(1+a)/(1+aO)
    ex = lambda x: x  # first-order alpha
    r = lambda gas: 2*(1-T[gas][0])/(2*T[gas][0]-1) * (T[gas][3]/T[gas][1])
    mex = m*(1+r(g))/(1+r("O2"))
    print(f"{g:4s} factor {(1+a)/(1+aO):.5f} -> {lim[g]:.4f} (printed {pr[g]}); exact alpha {mex:.4f}, shift {mex-lim[g]:+.4f}")
    assert abs(lim[g]-pr[g]) < .0015
print(f"H2 at 16 C: {2.0149*1.00118:.4f} (printed 2.0173)")
print(f"N from N2: {pr['N2']/2:.3f}; from N2O: {(pr['N2O']-16)/2:.3f}; Stas 14.05, gap {14.05-pr['N2']/2:.3f}; modern 14.007")
c = (pr["CO"]-16, pr["CO2"]-32, 2*pr["CO"]-pr["CO2"])
print(f"carbon three ways: {c[0]:.3f} {c[1]:.3f} {c[2]:.3f}; spread {max(c)-min(c):.3f}")

print("== review checks")
w01 = .1*222/22400                       # mg in 0.1 cubic mm at molecular weight 222
assert abs(1/w01 - 1000) < 10
assert abs((1/1400)*22400/222 - .072) < .0005
assert abs(353/3996*.0969 - .0086) < 5e-5 and abs(17*.0887/3643 - .0004) < 5e-5
v2 = (.0969 - 353/3996*.0969 - .0152) - 17*.0887/3643
assert abs(v2 - .0727) < 1e-4, v2
assert round(32*(710e-9/(.0727*1e-6))/1.429) == 219
assert abs(1.7e-4/.6e-5 - 28) < .5 and abs(3e-5/.6e-5 - 5) < 1e-9 and abs(1.7e-4*6.94/42.39 - 3e-5) < .3e-5

print("== niton, p. 548")
rows = [  # total, pumped, decay, left, weighed (cu mm); apparent, air, glass, gas, He, true (umg), printed M
    (.0969, .0052, .0182, .0007, .0728, 721, 31, -29, 24, -8, 739, 227),
    (.1017, .0188, .0163, .0100, .0566, 477, 103, -16, 15, -7, 572, 226),
    (.1017, .0135, .0253, .0039, .0590, 577, 37, -22, 9, -10, 591, 225),
    (.0969, .0119, .0157, .0016, .0677, 673, 10, -26, 12, -6, 663, 220),
    (.0969, .0082, .0152, .0005, .0730, 704, 29, -33, 16, -6, 710, 218)]
M = []
for i, r in enumerate(rows, 1):
    tot, p, d, l, v, app, air, gl, gas, he, tr, mp = r
    m = 32*(tr*1e-9/(v*1e-6))/1.429
    M.append(mp)
    print(f"{i}: volume {tot-p-d-l:.4f} vs {v}; weight {app+air+gl+gas+he} vs {tr}; M {m:.1f} vs {mp}")
    assert abs(tot-p-d-l-v) < 2e-4 and abs(app+air+gl+gas+he-tr) <= 1 and abs(m-mp) < 1
mean = sum(M)/5
s = sqrt(sum((x-mean)**2 for x in M)/4)
print(f"mean {mean:.1f}, sd {s:.2f}, se {s/sqrt(5):.2f}, spread {max(M)-min(M)}; (mean-218.4)/se = {(mean-218.4)/(s/sqrt(5)):.1f}")

print("== experiment 5")
buoy = 19.83/760*27000
air = .522*1290*34.7/760*273/290
air35 = .522*1290*35/760*273/290
gas = .522*1290*19.8/760*273/290
print(f"buoyancy {buoy:.1f} (printed 703.8); air in tube {air35:.1f} (printed 29.2); gas {gas:.1f} (printed 16)")
print(f"pumped 353/3996*0.0969 = {353/3996*.0969:.4f} (printed 0.0082); wall 17*0.0887/3643 = {17*.0887/3643:.5f} (printed 0.0005)")
v_alt = (.0969-353/3996*.0969)*.828 - 17*.0887/3643
print(f"with 0.0086 pumped: weighed {v_alt:.4f}, M {32*(710e-9/(v_alt*1e-6))/1.429:.1f}")
print(f"0.0887*0.828 = {.0887*.828:.5f}; 0.127*0.763 = {.127*.763:.4f}")
half = 25*log(2)/-log(.828)
print(f"half-life implied {half/24:.2f} d; 8-day fraction {1-.5**(192/half):.3f} (printed 0.763)")
print(f"helium: decayed .0152 -> {4*.0152/.0224*3:.1f} ({3}x), three quarters leaves {0.75*3*4*.0152/.0224:.1f}")
print(f"density 710e-9/0.0730e-6 = {710e-9/.0730e-6:.3f} g/l; M = {710e-9/.0730e-6/1.429*32:.1f}")
print(f"xenon 0.0977 cu mm: M=128 -> {.0977*128/32*1.429*1000:.0f} umg; M=131.29 -> {.0977*131.29/32*1.429*1000:.0f}; printed 577, weighed {654-91+15}")
print(f"modern: Ra226-He4 = {226.0254103-4.002602:.3f}; Rn222 = 222.018; 222.4-222.018 = {222.4-222.0176:.2f}; 226.4-226.025 = {226.4-226.0254:.2f}")
print("== exercise 8")
print(f"28.005*(1-0.00056)/(1-0.00094) = {28.005*(1-.00056)/(1-.00094):.4f}")
print(f"with alpha at room temperature: {28.005*(1-.00030)/(1-.00076):.4f}")
assert abs(mean-223) < .5
print("== ratios and shares quoted in the text")
print(f"CO2 one part in {44.014/(44.268-44.014):.0f}; N2O one part in {43.996/(44.285-43.996):.0f}; N2O correction {100*(44.285-43.996)/43.996:.2f} %; spread of niton {100*9/mean:.1f} %")
print(f"Stas gap / two-route spread = {(14.05-14.008)/(14.008-13.998):.1f}")
chap = 28.005*(1-.00043)/(1-.00094)/2
print(f"N with Chappuis kappa: {chap:.3f}")
nr, n0 = 28.005*(1-.00030)/(1-.00076)/2, 28.005*(1-.00056)/(1-.00094)/2
print(f"room-temperature kappa: N {nr:.3f}; shift {nr-n0:.4f}, one part in {n0/(nr-n0):.0f}; Stas gap / shift {(14.05-n0)/(nr-n0):.0f}")
print(f"xenon with 130: {.0977*130/32*1.429*1000:.0f} umg")
print("PASS")
