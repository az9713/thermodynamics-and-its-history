"""Chapter 17 frame: units of heat, work and temperature of Clausius 1850,
Thomson 1851 and Rankine 1850/1851, and the conversions between them.

Every number that CH17-FRAME.md prints in its unit section comes from this
script. Inputs are the numbers printed in the first printings, as the page maps
of EVIDENCE.md Part 5 (REPORT 5.1, 5.2, 5.3) give them. Output is ASCII only.

Conversion factors that are not in the papers (comparison by this book):
  FT = 0.3048 m  (the international foot; the foot of 1850 is taken as equal)
  F_TO_C = 9/5   (a temperature interval of 1 degree C = 1.8 degrees F)
Run: python code/ch17/units.py
"""
from fractions import Fraction

FT = 0.3048          # metre per foot
F_TO_C = 1.8         # degrees F per degree C (interval)

checks = []


def check(name, value, target, tol):
    ok = abs(value - target) <= tol
    checks.append((name, ok))
    print("%-62s %14.6f  target %12.6f  tol %g  %s" %
          (name, value, target, tol, "ok" if ok else "FAIL"))
    return value


print("1. J of Thomson 1851, section 29 (p. 274): 772 2/9 x 9/5")
j_exact = Fraction(772 * 9 + 2, 9) * Fraction(9, 5)
print("   772 2/9 x 9/5 =", j_exact, "(exact fraction)")
checks.append(("772 2/9 x 9/5 == 1390 exactly", j_exact == 1390))
check("772.69 x 1.8 (Joule's best value, section 29)", 772.69 * F_TO_C, 1390.842, 1e-9)
check("772.692 x 1.8 (Joule 1850, Sci. Papers p. 328)", 772.692 * F_TO_C, 1390.8456, 1e-9)
check("772 x 1.8 (Rankine's 772, supplement p. 192)", 772 * F_TO_C, 1389.6, 1e-9)

print("\n2. Feet of fall per degree C -> metres (kg.m per kg-unit of heat)")
check("Thomson J = 1390 ft -> m", 1390 * FT, 423.672, 1e-9)
check("Rankine K_W = 1252 ft -> m (paper: 381.64 m)", 1252 * FT, 381.64, 0.05)
check("Rankine 72.74 m / 0.1906 (eq. 28., p. 170)", 72.74 / 0.1906, 381.64, 0.005)
check("Rankine (27.) 7990 m / (274.6 x 0.4) (paper: 72.74 m)", 7990 / (274.6 * 0.4), 72.742, 0.001)
check("Rankine .2669 x 1.0/1.4 (paper: .1906)", 0.2669 / 1.4, 0.1906, 0.00005)
check("Rankine 229/1.8 (p. 175 prints 127.4)", 229 / F_TO_C, 127.22, 0.005)
check("Rankine 1252 ft / 1.8 (paper: 695.6 ft per deg F)", 1252 / F_TO_C, 695.6, 0.05)
check("Rankine 1389.6 ft -> m (paper: 423.54 m)", 1389.6 * FT, 423.54, 0.02)

print("\n3. Clausius's values of 1/A (kg.m per unit of heat) in Thomson's units")
for v in (370, 421, 437):
    print("   1/A = %3d kg.m  ->  %8.1f ft per deg C  ->  %7.1f ft per deg F"
          % (v, v / FT, v / FT / F_TO_C))
check("370 kg.m -> ft per deg C", 370 / FT, 1213.9, 0.05)
check("421 kg.m -> ft per deg C", 421 / FT, 1381.2, 0.05)
check("437 kg.m -> ft per deg C", 437 / FT, 1433.7, 0.05)
k_cf = FT * F_TO_C   # kg.m per kg.degC  for 1 ft.lb per lb.degF
check("factor ft.lb/(lb.degF) -> kg.m/(kg.degC)", k_cf, 0.54864, 1e-12)
for ftlb, printed in ((838, 460), (770, None)):
    print("   Joule %d ft.lb per deg F -> %.2f kg.m%s" %
          (ftlb, ftlb * k_cf, "" if printed is None else "  (Clausius p. 523 prints %d)" % printed))
check("Joule 838 ft.lb -> kg.m (Clausius prints 460)", 838 * k_cf, 460, 0.5)
for kgm in (460, 438, 425):
    print("   Clausius %d kg.m -> %.1f ft.lb per deg F" % (kgm, kgm / k_cf))
check("Clausius 438 kg.m -> ft.lb per deg F", 438 / k_cf, 798.3, 0.05)
check("Clausius 425 kg.m -> ft.lb per deg F", 425 / k_cf, 774.6, 0.05)

print("\n4. The constant a (reciprocal of the expansion coefficient of a gas)")
check("Clausius p. 378: 1/0.003665", 1 / 0.003665, 272.85, 0.005)
check("Clausius p. 378: 1/0.003670", 1 / 0.003670, 272.48, 0.005)
check("Rankine p. 152: 1/0.00364166 (paper: C = 274.6)", 1 / 0.00364166, 274.600, 0.001)
check("Rankine p. 152: 274.6 x 1.8 (paper: 494.28 F)", 274.6 * F_TO_C, 494.28, 1e-9)
check("Thomson, Part IV table: 1/0.00366 (E not printed in art. XV)", 1 / 0.00366, 273.22, 0.005)

print("\n5. Clausius's C against Thomson's mu at 100 deg C (mu = 1/C after units)")
C100 = 0.855                 # Clausius p. 507, Table I, column 'C nach Thomson'
mu100_thomson = 3.832        # implied by Thomson 1851 p. 287 table, col. 2 (REPORT 5.2)
mu_from_C = 1 / (C100 * FT)  # ft.lb per thermal unit per deg C
check("1/(0.855 x 0.3048) ft.lb per unit per deg C", mu_from_C, mu100_thomson,
      0.005 * mu100_thomson)
check("Joule's hypothesis mu = J/(a+t) at 100 deg C, J=1390, a=273", 1390 / 373, 3.7265, 0.0001)
check("C = A(a+t) at 100 deg C with 1/A = 421 (Clausius)", 373 / 421, 0.8860, 0.0001)

print("\n6. Units of heat: 0 to 1 C, 32 to 33 F, 55 to 60 F (Regnault (23b.) as printed)")


def c_water(t):              # Clausius (23b.), p. 510, t in deg C, c(0) = 1
    return 1 + 0.00004 * t + 0.0000009 * t * t


def mean_c(t1, t2, n=20000):  # mean of c over [t1, t2] (Simpson's rule)
    h = (t2 - t1) / n
    s = c_water(t1) + c_water(t2)
    for i in range(1, n):
        s += (4 if i % 2 else 2) * c_water(t1 + i * h)
    return s * h / 3 / (t2 - t1)


u_0_1 = mean_c(0.0, 1.0)
u_32_33 = mean_c(0.0, 1 / F_TO_C)
u_55_60 = mean_c((55 - 32) / F_TO_C, (60 - 32) / F_TO_C)
print("   mean c, 0 to 1 C       : %.7f" % u_0_1)
print("   mean c, 32 to 33 F     : %.7f" % u_32_33)
print("   mean c, 55 to 60 F     : %.7f" % u_55_60)
ratio = u_55_60 / u_32_33
# Closed form of the mean of (23b.) over [t1, t2]: 1 + 2e-5 (t1+t2) + 3e-7 (t1^2+t1 t2+t2^2)
def mean_exact(t1, t2):
    return 1 + 0.00002 * (t1 + t2) + 0.0000003 * (t1 * t1 + t1 * t2 + t2 * t2)
check("Simpson mean = closed form, 55-60 F", u_55_60,
      mean_exact((55 - 32) / F_TO_C, (60 - 32) / F_TO_C), 1e-12)
check("ratio unit(55-60 F) / unit(32-33 F)", ratio, 1.000737, 5e-7)
check("772.692 per 55-60 F unit -> per 32-33 F unit", 772.692 / ratio, 772.123, 0.001)
check("same, x 9/5 (per thermal unit centigrade)", 772.692 / ratio * F_TO_C, 1389.82, 0.005)
# Thomson's 772.69 for 32-33 F (section 29) against 772.12 from (23b.): Thomson's
# reduction is not printed in art. XV (REPORT 5.2); difference printed below.
print("   Thomson 772.69 minus (23b.) value 772.12 = %.2f ft.lb" % (772.69 - 772.692 / ratio))

print("\n7. Clausius's gas constant of air and the atmosphere (p. 522)")
check("R = 10333 x 0.7733 / 273 (paper prints 29.26)", 10333 * 0.7733 / 273, 29.269, 0.001)
LB = 0.45359237  # kg per pound (comparison by this book)
check("(34.) 1/A = kR/((k-1)c'), k=1.421, R=29.26, c'=0.267 (paper: 370)",
      1.421 * 29.26 / (0.421 * 0.267), 369.89, 0.005)
atm_lbft2 = 10333 / LB * FT ** 2
check("10333 kg per m^2 -> lb per sq ft", atm_lbft2, 2116.4, 0.05)

print()
n_ok = sum(1 for _, ok in checks if ok)
print("%d of %d checks pass" % (n_ok, len(checks)))
assert n_ok == len(checks), [name for name, ok in checks if not ok]
print("PASS")
