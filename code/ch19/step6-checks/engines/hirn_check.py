"""Recomputation of Hirn's steam-engine balance of heat as printed in "Theorie mecanique de la chaleur" (Paris,
Gauthier-Villars, 1865; archive id `bub_gb_JY1EKAwlbToC`, pp. 44-46) and of small numbers of Recherches sur
l'equivalent mecanique de la chaleur (Colmar 1858; `recherchessurlq00hirngoog`, pp. 26, 34).
Values of pp. 44-45 were read on the page images (IMG); the p. 46 small-machine values are OCR only (OCR).
FLAG = difference larger than one unit of the last printed digit. Last line PASS."""
flags = []

def cmp(name, printed, mine, tol):
    d = mine - printed
    tag = "ok" if abs(d) <= tol else "FLAG"
    if tag == "FLAG":
        flags.append(name)
    print("%-58s printed %-9.5g mine %-10.6g diff %+.4g tol %g %s" % (name, printed, mine, d, tol, tag))

def case(name, pi0, n, f, i, S, T, q0p, q1p, dqp, c=0.5, lat=606.5, k=0.305):
    """q0 = pi0 (606.5 + 0.305 t + c S - f); q1 = n (f - i); t = T - S as printed (T = temperature of the steam
    at saturation for the boiler pressure, t = 148.3 or 152.2 as printed in the formula)."""
    q0 = pi0 * (lat + k * T + c * S - f)
    q1 = n * (f - i)
    cmp(name + " q0", q0p, q0, 0.011)
    cmp(name + " q1", q1p, q1, 0.011)
    cmp(name + " dq = q0 - q1 (printed difference)", dqp, q0p - q1p, 0.011)
    return q0 - q1

print("== 1865 p. 44-45 (IMG): Grande machine a 27 tours, 1st experiment, P = 4.5 atm, F = 11250 kgm/s = 150 ch")
d1a = case("1A (S 91.7, no coefficient change)", 0.34554, 5.8401, 37.28, 5.1, 91.7, 148.3, 228.16, 187.82, 40.34)
d1b = case("1B", 0.41111, 5.8401, 44.2, 5.1, 91.7, 148.3, 268.61, 228.35, 40.26)
d1c = case("1C (S = 0)", 0.46927, 6.0912, 42.51, 5.03, 0.0, 148.3, 286.38, 228.3, 38.08)
print("== 2nd experiment, P = 5 atm, F = 8700 kgm/s = 116 ch, S = 93")
d2a = case("2A", 0.23548, 5.8718, 25.05, 3.2, 93.0, 152.2, 158.81, 128.3, 30.51)
d2b = case("2B (the print writes 0.44 . 93 here)", 0.32307, 5.8718, 34.323, 3.2, 93.0, 152.2, 214.88, 182.75, 32.13, c=0.44)
print("== 1865 p. 46 (OCR), Petite machine a 93 tours, P = 3.75 atm, F = 90 kgm = 6750 kgm/s")
d3a = case("3A (OCR; i = 9 / 8.07 read as 8.07)", 0.1902, 5.8135, 27.03, 8.07, 100.0, 142.0, 127.90, 100.81, 21.5, c=0.44)
print("  Hirn's own comparison (p. 44-45): the steam spent rises 0.34554 -> 0.41111 -> 0.46927 kg per s while delta q stays 40.34, 40.26, 38.08")
print("  F / delta q (kgm per calorie) with the printed F and printed delta q (my quotient; Hirn writes the symbol, p. 44, not the value):")
for nm, F, dq in (("1A", 11250, 40.34), ("1B", 11250, 40.26), ("1C", 11250, 38.08), ("2A", 8700, 30.51), ("2B", 8700, 32.13)):
    print("   %s  %.1f" % (nm, F / dq))
print("  (the 1865 print itself says on p. 47 that the work F was only partly measured, so F / delta q is not an equivalent; no equivalent is printed on pp. 44-47)")

print("== 1858 pp. 26 and 34 (OCR for p. 26 and 34)")
cmp("1/0.002691 (mean of table A, p. 26)", 371.6, 1 / 0.002691, 0.1)
cmp("0.00262 and 0.00278 -> 381.2 and 359.7", 381.2, 1 / 0.00262, 0.1)
cmp("   second end", 359.7, 1 / 0.00278, 0.1)
cmp("friction of piston, p. 34: 400 x 0.28 (kg)", 112, 400 * 0.28, 0.01)
cmp("   x 1.8 m stroke (kgm)", 201.6, 112 * 1.8, 0.01)
cmp("   / 371.6 (calories)", 0.542, 201.6 / 371.6, 0.0005)
cmp("p. 26 (OCR): 0.985 = 1 - 0.015", 0.985, 1 - 0.015, 0.0)
print("flags:", flags)
print("PASS")
