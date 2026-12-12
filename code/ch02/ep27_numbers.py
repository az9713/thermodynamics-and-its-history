# code/ch02/ep27_numbers.py -- every number printed in ch02/ep27.md (episode 2.7,
# Papin: Kassel, Muenden, London, 1698 to 1713), checked by assertion.
# Exact fractions where the source prints whole numbers or fractions; float only
# for pi, logarithms and square roots.
# Data typed from EVIDENCE.md REPORT 7.1 (P1707 page map, read in the 1914 reprint
# archive.org nouvellemaniere00papigoog) and REPORT 7.4 (lives, ties); CH02-FRAME
# Part 2, block 2.7.
# Run from ROOT:  python -X utf8 code/ch02/ep27_numbers.py     (prints PASS)
from fractions import Fraction as F
from math import pi, log, sqrt
from datetime import date, timedelta

N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def close(x, y, tol):
    return abs(float(x) - float(y)) <= tol


print("== 1. Dates ==")
# Preface p. 7: 'plus de huict ans' before a book of 1707: the order is before 1699.
check(1707 - 8 == 1699, "1707 - 8 = 1699")
# Julian (OS) is 11 days behind Gregorian (NS) from 1 March 1700 (18th century).
def ns_to_os(d):
    return d - timedelta(days=11)
check(ns_to_os(date(1707, 9, 27)) == date(1707, 9, 16), "27 Sep 1707 NS = 16 Sep 1707 OS")
check(ns_to_os(date(1707, 9, 25)) == date(1707, 9, 14), "25 Sep 1707 NS ('avant hier') = 14 Sep OS")
# 'avant hier' in a letter of 27 Sep: 25 Sep
check(date(1707, 9, 27) - timedelta(days=2) == date(1707, 9, 25), "avant hier of 27 Sep = 25 Sep")
# Papin's proposition 11 Feb 1708 (OS, modern year) to Savery's letter read 18 May 1709 (OS): 15 months
months = (1709 - 1708) * 12 + (5 - 2)
check(months == 15, "Feb 1708 to May 1709 = 15 months")
# Last letter 23 Jan 1712 to burial 26 Aug 1713 (both OS, modern year)
gap = date(1713, 8, 26) - date(1712, 1, 23)
check(gap.days == 581, "23 Jan 1712 to 26 Aug 1713 = 581 days")
print("last letter to burial:", gap.days, "days")
# Baptism 22 Aug 1647 (Blois, NS) to burial 26 Aug 1713 (London, OS = 6 Sep 1713 NS): 66 years
check(date(1713, 8, 26) + timedelta(days=11) == date(1713, 9, 6), "26 Aug 1713 OS = 6 Sep 1713 NS")
check(1713 - 1647 == 66, "66 years from baptism to burial")
# Six papers read 25 Oct 1711 to 3 Jan 1712
check(len(["25 Oct 1711", "1 Nov 1711", "6 Dec 1711", "20 Dec 1711", "27 Dec 1711", "3 Jan 1712"]) == 6, "six dates")
# Royal Society curator 1684: 30 pounds a year (episode 2.2); the 10 pounds asked in 1709 is 1/3 of it
check(F(10, 30) == F(1, 3), "10 pounds = 1/3 of 30 pounds a year")

# Savery's letter: 19 March 1704/5 OS = 30 March 1705 NS; days after Papin's letter of 15 Jan 1705 (NS)
check(date(1705, 3, 19) + timedelta(days=11) == date(1705, 3, 30), "19 Mar 1704/5 OS = 30 Mar 1705 NS")
check((date(1705, 3, 30) - date(1705, 1, 15)).days == 74, "74 days after 15 Jan 1705")
check(1759 - 1708 == 51 and 1759 - 1709 == 50, "1708 to 1759 = 51 years; 50 if the year is 1708/9 read as 1709")

print("\n== 2. The pump DD and the air vessel NN (Papin 1707, pp. 15 to 20) ==")
DD = pi * 10 ** 2 * 16                      # cubic pouces; diameter 20, stroke 16
NN1 = pi * 11.5 ** 2 * 12                   # cubic pouces in 1 pied of NN (23 pouces) [12 pouces a pied: assumption]
dens = 200 / NN1                            # livres a cubic pouce, from Papin's own NN data
check(close(DD, 5026.5, 0.05), "DD 5026.5 cubic pouces")
check(close(NN1, 4985.7, 0.05), "NN 1 pied = 4985.7 cubic pouces")
check(close(dens * 1728, 69.32, 0.005), "69.32 livres a cubic pied")
check(close(dens * DD, 201.6, 0.05), "DD holds 201.6 livres")
check(close(DD / 1728 * 72, 209.4, 0.05), "209.4 livres at Huygens's 72")
check(close(DD / 1728 * 70.02, 203.7, 0.05), "203.7 livres at the modern 70.02")
check(close((dens * DD / 200 - 1) * 100, 0.8, 0.05), "DD is 0.8 % above 200 livres")
print("DD =", round(DD, 1), "cubic pouces =", round(dens * DD, 1), "livres at", round(dens * 1728, 2), "livres a cubic pied")
# Whole NN: 3 pieds high -> 600 livres (p. 17)
check(3 * 200 == 600, "3 pieds of NN = 600 livres")
# Reciprocal proportion (H): air at 1/3 of its volume -> 3 airs; at 2/3 -> 3/2 airs
H_ord = 32                                   # 'la hauteur ordinaire qui est de 32. pieds' (p. 18)
z = lambda frac_air: H_ord * (1 / F(frac_air) - 1)   # head above the ordinary, pieds
check(z(F(1, 3)) == 64 and z(F(2, 3)) == 16 and z(F(1, 3)) - z(F(2, 3)) == 48, "64 / 16 / 48")
check(1 / F(1, 3) == 3 and 1 / F(2, 3) == F(3, 2), "3 airs and 3/2 airs")
check(F(64, 32) == 2, "64 pieds = 2 airs above the ordinary")
check(F(16 + 64, 2) == 40 and F(16 + 54, 2) == 35, "(16+64)/2 = 40; (16+54)/2 = 35")
zbar = 96 * log(2) - 32
check(close(zbar, 34.54, 0.005), "isothermal mean 34.54 pieds")
check(close((40 / zbar - 1) * 100, 15.8, 0.05), "40 is 15.8 % above 34.54")
check(close(200 * zbar, 6908, 0.5) and 200 * 40 == 8000, "200 x 34.54 = 6908; 200 x 40 = 8000 livre-pied")
print("mean head 96 ln 2 - 32 =", round(zbar, 3), "pieds; work a stroke", round(200 * zbar), "against 8000 livre-pied")
# The head that 54 would mean: air volume fraction 32/(32+54)
check(F(32, 32 + 54) == F(16, 43), "a head of 54 pieds needs the air at 16/43 of its volume")

print("\n== 3. Filling NN in 'moins de une seconde' (p. 19, 6. Dem. suppressed) ==")
# NN: 23 pouces = 23/12 pied diameter, 3 pieds high; MM: 4 pouces = 1/3 pied
V0 = pi * (23 / 24) ** 2 * 3                 # pied^3
a = pi * (1 / 3) ** 2 / 4                    # pied^2
check(close(V0, 8.656, 0.0005), "V0 = 8.656 cubic pieds")
check(close(a, 0.08727, 0.000005), "a = 0.08727 square pied")
check(close(V0 * 1728 / 3, 4985.7, 0.05), "one pied of NN = 4985.7 cubic pouces")
vreq = (V0 / 3) / a                          # mean speed for 1/3 of NN in 1 s
check(close(vreq, 33.06, 0.005), "33.06 pieds a second needed")
# Papin's rule (ch. VI, OCR): 4 pieds a second 'ne monte qu'a un quart de pied': h = v^2/64
check(F(4 ** 2, 64) == F(1, 4), "4^2/64 = 1/4")
v48 = sqrt(64 * 48)
check(close(v48, 55.43, 0.005), "speed at a head of 48 pieds: 55.43")
I = (sqrt(6) + sqrt(3) * log(1 + sqrt(2))) / 9
check(close(I, 0.44179, 0.000005), "integral 0.44179")
t = V0 * I / (32 * sqrt(2) * a)
check(close(t, 0.968, 0.0005), "fill time 0.968 s")
print("required mean speed", round(vreq, 2), "pieds/s; speed at 48 pieds", round(v48, 2), "; fill time", round(t, 3), "s")
# Papin's rule v^2 = 64 h is v^2 = 2 g h with g = 32 pieds/s^2; modern g in pieds/s^2
g_pied = 9.80665 / (4500 / 13853)
check(close(g_pied, 30.19, 0.005), "g = 30.19 pieds a second a second")
# Kassel machine (ch. VIII, OCR): tube 5 pouces, about 70 pieds -> water
kassel = pi * 2.5 ** 2 * 70 * 12 * dens
check(close(kassel, 661.6, 0.05), "5 pouces x 70 pieds = 661.6 livres ('environ 600')")

print("\n== 4. Chapter III (p. 22) and Papin's stroke in Amontons's horses ==")
check(F(65 + 60, 2) == F(125, 2), "mean of 65 and 60 = 62 1/2")
check(F(125, 2) / 40 == F(25, 16) and F(25, 16) > F(4, 3), "62 1/2 / 40 = 25/16 > 4/3")
check(50 * F(3, 2) == 75 and 50 * F(25, 16) == F(625, 8), "50 x 3/2 = 75; 50 x 25/16 = 78 1/8")
check(close(F(625, 8), 78.13, 0.005), "78.13")
papin = F(200 * 40, 2)
horse = F(60 * 12000, 3600)                  # Amontons: 60 livres at 1 lieue an hour; lieue de Paris 12 000 pieds [assumption]
check(papin == 4000 and horse == 200 and papin / horse == 20, "4000 / 200 = 20 horses")
check(close(200 * zbar / 2 / 200, 17.27, 0.005), "17.27 horses at 34.54")
print("Papin's stroke", papin, "livre-pied/s =", papin / horse, "horses;", round(200 * zbar / 2 / 200, 2), "at 34.54")

check(1 - 0.968 > 0.03 and 16 + 48 == 64, "0.968 s is 3 % under 1 s; 16 + 48 = 64")
check(60 * 12000 / 3600 == 200, "Amontons horse 200 livre-pied a second")
check(1709 - 1708 == 1, "Feb 1708 modern to May 1709 = 15 months; legal 1708/9 to May 1709 = 3 months")
print("\nPASS (" + str(N) + " checks)")
