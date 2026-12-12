"""Recompute every derived number of Avogadro's essay (Journal de physique 73, July 1811, pp. 58-76).
Inputs are the values printed in the essay (read on the page images). Exact fractions are used.
A line is 'ok' if the printed value equals the computed value rounded to the printed number of decimals,
'near' if it differs by at most one unit of the last printed digit, 'FLAG' otherwise.
The script prints PASS on its last line; FLAG lines are findings, not failures."""
from fractions import Fraction as F
import math

def D(s):
    return F(s.replace(",", "."))

flags = []
def chk(label, page, printed, computed, note=""):
    p = D(printed)
    dec = len(printed.split(",")[1]) if "," in printed else 0
    c = computed
    unit = F(1, 10 ** dec)
    diff = c - p
    if abs(diff) <= unit / 2:
        tag = "ok"
    elif abs(diff) <= unit:
        tag = "near"
    else:
        tag = "FLAG"
        flags.append(label)
    print("%-4s p.%-3s %-58s printed %-9s computed %-12.6f diff %+.6f %s" % (tag, page, label, printed, float(c), float(diff), note))

dO, dH, dN = D("1,10359"), D("0,07321"), D("0,96913")
mO = D("15,074"); mN = D("13,238")
print("# densities, air = 1 (as printed)")
chk("m_O/m_H = d_O/d_H", "59", "15,074", dO / dH)
chk("m_N/m_H = d_N/d_H", "60", "13,238", dN / dH)
print("# water")
chk("water: (15,074+2)/2", "62", "8,537", (mO + 2) / 2)
chk("water: 0,625/0,07321", "63", "8,537", D("0,625") / dH, "(p.63 prints 0,0732 for hydrogen)")
chk("water: 0,625/0,0732", "63", "8,537", D("0,625") / D("0,0732"), "printed digits of hydrogen = 0,0732")
chk("water, no partage: 15+2", "62", "17", F(17), "(15+2 as printed)")
print("# nitrous gas, oxide of azote, ammonia")
chk("nitrous gas: (15,074+13,238)/2", "63", "14,156", (mO + mN) / 2)
chk("nitrous gas: 1,03636/0,07321", "63", "14,156", D("1,03636") / dH)
chk("oxide of azote: (15,074+2*13,238)/2", "63", "20,775", (mO + 2 * mN) / 2)
chk("oxide of azote: 1,52092/0,07321", "63", "20,775", D("1,52092") / dH)
chk("ammonia: (13,238+3)/2", "64", "8,119", (mN + 3) / 2)
print("  NOTE p.64 prints the numerator '13 + 5' (zoom 9 crop). (13+5)/2 =", F(13 + 5, 2), "; (13+3)/2 =", F(13 + 3, 2), "(misprint in the print: 3 read as 5)")
print("  Dalton ammonia on p.63: 5+1 =", 5 + 1, "(printed 6); the ratio (13+3)/2 / 6 = %.4f" % float(F(8, 1) / 6))
print("# nitrous acid, p.64")
nitr = mO + 3 * (mO + mN) / 2
chk("nitrous acid: 15,074+3*14,156", "64", "57,542", mO + 3 * D("14,156"))
chk("nitrous acid mass (exact inputs)", "64", "57,542", nitr)
chk("nitrous acid density = 57,542*0,07321", "64", "4,21267", D("57,542") * dH)
print("# sulphur, p.65-66")
s = D("2,265") - dO
chk("O per 100 S from d(SO2)=2,265: 100*1,10359/(2,265-1,10359)", "65", "95,02", 100 * dO / s)
chk("95,02 + 95,02/2", "65", "142,53", D("95,02") * F(3, 2))
chk("density SO2 if 92 O per 100 S: 1,10359*(1+100/92)", "65", "2,30314", dO * (1 + F(100, 92)))
chk("density SO2 if 92,02 O: 1,10359*(1+100/92,02)", "65", "2,30314", dO * (1 + F(100, 1) / D("92,02")), "(the text then adopts 92,02, not 92)")
chk("density of sulphur gas: 1,10359*100/47,51", "66", "2,323", dO * 100 / D("47,51"))
chk("47,51 = 95,02/2", "66", "47,51", D("95,02") / 2)
chk("mass of sulphur radical: 2,323/0,07321", "66", "31,73", D("2,323") / dH)
chk("SO2 mass: (31,73+2*15,074)/2", "66", "30,94", (D("31,73") + 2 * mO) / 2)
chk("SO2 mass: 2,265/0,07321", "66", "30,94", D("2,265") / dH)
print("# Davy footnotes pp.65-66")
chk("Davy d(SO2)=2,0967 -> O per 100 S", "65n", "111", 100 * dO / (D("2,0967") - dO), "(footnote prints 111)")
chk("Davy: sulphuric acid 111,1*1,5", "65n", "167", 100 * dO / (D("2,0967") - dO) * F(3, 2))
chk("Davy radical density 1,9862/0,07321", "66n", "27,13", D("1,9862") / dH)
print("# phosphorus pp.67-68")
chk("P radical: 3*15,074*100/120", "68", "38", 3 * mO * 100 / 120, "(text: 'environ 38')")
chk("P radical, Davy 136: 3*15,074*100/136", "68n", "33", 3 * mO * 100 / 136, "(footnote: 'environ 33')")
chk("34 parts per 25 = per 100", "68n", "136", F(34, 25) * 100)
print("# carbon pp.69-70")
chk("carbon gas density 0,832/0,07321", "69", "11,36", D("0,832") / dH)
print("  implied weight ratio O:C in carbonic acid (not printed): d_C = 2*d_O*c/o  ->  c/o =", float(D("0,832") / (2 * dO)), "i.e. 100 O : %.2f C" % float(100 * D("0,832") / (2 * dO)))
chk("CO2 mass: (11,36+2*15,074)/2", "70", "20,75", (D("11,36") + 2 * mO) / 2)
chk("CO2: 1,5196/0,07321", "70", "20,75", D("1,5196") / dH)
chk("CO mass: (11,36+15,074)/2", "70", "13,22", (D("11,36") + mO) / 2)
chk("CO: 0,96782/0,07321", "70", "13,22", D("0,96782") / dH)
print("  Dalton carbon 4,4 against his oxygen: 4,4/5,5 = %.4f (if 5,5) ; Avogadro 11,36/15 = %.4f ; 11,36/15,074 = %.4f" % (4.4 / 5.5, 11.36 / 15, float(D("11,36") / mO)))
print("# oxymuriatic and muriatic gas pp.70-71")
chk("oxymuriatic mass: 2,470/0,07321", "70", "33,74", D("2,470") / dH)
chk("Davy: 74,5/2,27", "70", "32,82", D("74,5") / D("2,27"))
d_mur = (D("2,470") + dH) / 2
chk("muriatic density predicted: (2,470+0,07321)/2", "71", "1,272", d_mur)
chk("oxymuriatic density from 1,278: 2*1,278-0,07321", "71", "2,483", 2 * D("1,278") - dH)
chk("oxymuriatic mass: 2,483/0,07321", "71", "33,91", D("2,483") / dH)
chk("muriatic mass: 34,91/2", "71", "17,45", D("34,91") / 2)
chk("muriatic mass: 1,278/0,07321", "71", "17,45", D("1,278") / dH)
chk("Davy: 39/2,27", "71", "17,18", D("39") / D("2,27"))
chk("Davy oxymuriatic: 2*17,18-1", "71", "33,36", 2 * D("17,18") - 1)
print("# mercury, iron, p.71-72")
chk("Hg gas density: 1,10359*100/8,32", "71", "13,25", dO * 100 / D("8,32"))
chk("Hg mass: 13,25/0,07321", "71", "181", D("13,25") / dH)
chk("Hg mass if density 13,264: /0,07321", "71", "181", (dO * 100 / D("8,32")) / dH)
chk("Hg gas O:Hg 100:8,32 = 2*4,16", "71", "8,32", 2 * D("4,16"))
chk("doubled: 2*13,25", "72", "26,5", 2 * D("13,25"))
chk("doubled: 2*181", "72", "362", F(2 * 181))
chk("Fe red oxide: 31,8*1,5", "72", "47,7", D("31,8") * F(3, 2))
chk("Fe: 15,074*100/15,9", "72", "94", mO * 100 / D("15,9"), "(text: 'environ 94')")
print("  45/31,8 = %.4f (text: 'à peu près une fois et demie')" % float(D("45") / D("31,8")))
print("# potassium footnote p.72")
chk("K: 40,5/7,5*15,074", "72n", "81", D("40,5") / D("7,5") * mO, "(footnote: 'environ 81')")
print("# sulphuretted hydrogen, footnote pp.66-67 (Davy 1,0645)")
dHS = D("1,0645") / dH
print("  1,0645/0,07321 = %.4f" % float(dHS))
chk("radical if 2 H, volume of H2S = 2 volumes of radical: 2*14,5405-2", "67n", "27,08", 2 * dHS - 2)
chk("radical if 3 H: 2*14,5405-3", "67n", "26,08", 2 * dHS - 3)
chk("radical from H2S, one H: 14,5405-1 (footnote 66n prints 13,4)", "66n", "13,4", dHS - 1, "(13,54 by simple subtraction)")
print("# carbonate of ammonia p.73")
chk("carbonate: C+2O+N+3H = 11,36+2*15,074+13,238+3", "73", "57,75", D("11,36") + 2 * mO + mN + 3)
chk("halved", "73", "28,87", (D("11,36") + 2 * mO + mN + 3) / 2)
print("# Dalton's values as the essay gives them (pp.62-70): O 6 (or 7 1/2 by the weights); water 7; N 5; nitrous 6+5=11; oxide of azote 6+2.5=16; ammonia 5+1=6; P 8; C 4,4")
print("  Avogadro / Dalton: O/H %.3f/6 = %.3f ; N/H %.3f/5 = %.3f ; water %.3f/7 = %.3f" % (float(mO), float(mO) / 6, float(mN), float(mN) / 5, 8.537, 8.537 / 7))
print("# comparison with modern ratios (MODERN, agent's recollection of standard molar masses H2 2,016; O2 31,998; N2 28,014; no page; NOT in the essay)")
print("  O2/H2 = %.3f (Avogadro 15,074 ; diff %.2f %%) ; N2/H2 = %.3f (Avogadro 13,238 ; diff %.2f %%)" % (31.998 / 2.016, (15.074 / (31.998 / 2.016) - 1) * 100, 28.014 / 2.016, (13.238 / (28.014 / 2.016) - 1) * 100))
print("  density of hydrogen implied by the essay's pair: 0,07321 ; modern d(H2) vs air = 2,016/28,96 = %.5f (recollection)" % (2.016 / 28.96))
print("FLAGS:", flags)
print("PASS")
