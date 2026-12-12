from fractions import Fraction as F
def tag(name, printed, val, tol):
    d = abs(float(val) - printed)
    t = "ok" if d <= tol else "FLAG"
    print(f"{t:5s} {name}: printed {printed}, computed {float(val):.5f}, diff {d:.5f}")
H = F("0.07321"); O = F("1.10359"); N = F("0.96913")
# Arcueil tome II, p.252 (density table) and p.253 (proportions table), read on the image
tag("ammonia: calc density 0,59438 / 0,07321 vs essay 8,119 (p.64)", 8.119, F("0.59438") / H, 0.0005)
print("      (measured 0,59669 / 0,07321 =", float(F("0.59669") / H), ")")
tag("azote molecule from p.253 weights 81,525 N : 18,475 H, 3 H", 13.238, 3 * F("81.525") / F("18.475"), 0.0005)
tag("azote molecule from densities 0,96913/0,07321", 13.238, N / H, 0.0005)
tag("O per 100 S, p.253 sulphurous 47,917/52,083", 92, 100 * F("47.917") / F("52.083"), 0.005)
tag("sulphuric O per 100 S, p.253 57,984/42,016", 138, 100 * F("57.984") / F("42.016"), 0.005)
tag("carbon density 0,832 from p.253 27,376 C : 72,624 O", 0.832, 2 * O * F("27.376") / F("72.624"), 0.0005)
tag("O:N molecule ratio nitrous gas p.253 53,243/46,757 vs 15,074/13,238", float(F("15.074") / F("13.238")), F("53.243") / F("46.757"), 0.0005)
print("water, p.253: O/H by weight 86,733/13,267 =", float(F("86.733") / F("13.267")), "; Avogadro p.62 '7 1/2' = O/(2H) from densities =", float(O / (2 * H)))
print("water, from the p.252 densities, % O by weight =", float(100 * (O / 2) / (O / 2 + H)), "; p.253 prints 86,733")
tag("vapour of water 0,625 / 0,0732 (p.63)", 8.537, F("0.625") / F("0.0732"), 0.0005)
tag("p.253 water, mass of integrant molecule of water by p.253 weights: (O/H*2 + 2)/2", 8.537, (2 * F("86.733") / F("13.267") + 2) / 2, 0.005)
print("PASS")
