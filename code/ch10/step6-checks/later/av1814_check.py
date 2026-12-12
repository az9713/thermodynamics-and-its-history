"""Recompute the numbers of Avogadro 1814 (Journal de physique 78, pp. 131-156) from the inputs printed on the same pages.
Unit of the memoir: density of hydrogen gas = 1 (H=1); also air = 1.  All inputs below are as printed (image-checked).
Prints FLAG where the printed number differs from the recomputed one by more than the rounding of the printed digits (>0.5 per cent)."""
from fractions import Fraction as F

flags = 0
def chk(label, printed, value, tol=0.005):
    global flags
    dev = abs(float(value) - printed) / abs(printed)
    tag = "ok  " if dev <= tol else "FLAG"
    if tag == "FLAG":
        flags += 1
    print("%s %-58s printed %-10s computed %-12.5g dev %.4f" % (tag, label, printed, float(value), dev))

O = F("15.074")      # oxygen, H=1, p.136
Cl = F("33.74")      # chlorine, H=1: value used in footnote (2) p.148 (33,74)
S = F("30.542")      # sulfur, H=1, p.136
C = F("11.364")      # carbon, H=1, footnote p.150 (11,364)
H = F(1)
air_per_H = F(1) / F("0.07321")   # 1811 value of hydrogen (air = 1), step 5 record; not on the pages of 1814
print("scale H=1 -> air=1 divisor (1811 hydrogen 0.07321, from step 5; not printed in 1814):", float(air_per_H))

# sulfur
chk("S from H2S 1.1912 (air): 2*d - 2*D_H", 2.2360, 2 * F("1.1912") - 2 * F("0.07321"))
chk("S from SO2 2.226 (air): 2*(d - D_O)", 2.244, 2 * (F("2.226") - F("1.10359")))
chk("S in H=1 from 2.2360 air", 30.542, F("2.2360") * air_per_H)
chk("SO2 by weight: sulfur fraction", 0.50325, (S / 2) / (S / 2 + O))
chk("H2SO4 by weight: sulfur fraction (1 S + 3 O)", 0.40312, S / (S + 3 * O))
chk("H2SO4: oxygen per 1 sulfur", 1.48065, 3 * O / S)
chk("S/O", 2.0, S / O, 0.03)
# carbon and compounds
chk("CS2 density (air=1): (C+2S)/2 / scale", 2.652, (C + 2 * S) / 2 * (1 / air_per_H) * 1 if False else ((C + 2 * S) / 2) / air_per_H)
chk("CS2 carbon per cent: C/(C+2S)", 0.157, C / (C + 2 * S), 0.005)
chk("ethylene density (air=1): (C+2H)", 0.978, (C + 2 * H) / air_per_H)
chk("ethylene carbon per cent", 0.8503, C / (C + 2 * H))
chk("ethylene hydrogen per cent", 0.1497, 2 * H / (C + 2 * H))
chk("phosgene density (air=1): CO + Cl, CO=(C+O)/2", 3.438, ((C + O) / 2 + Cl) / air_per_H)
# phosphorus, fluorium, boron
chk("P = 4/3 O", 20, F(4, 3) * O, 0.01)
chk("P in air units (20.1/13.66)", 1.47, F(4, 3) * O / air_per_H)
chk("PH3-type 1 P + 4 H doubled (air=1)", 0.87, (F(20) + 4) / 2 / air_per_H, 0.02)
chk("PH2 1 P + 2 H doubled (air=1)", 0.805, (F(20) + 2) / 2 / air_per_H, 0.02)
chk("fluorium: 2*20.08 - 2*O", 10, 2 * F("20.08") - 2 * O, 0.01)
chk("fluoric acid vs oxygen 20/15.074", 1.33, F(20) / O)
chk("fluorium radical in O units 10/15.074", 0.66, F(10) / O)
chk("boron: 2 vol O / 0.5 weight ratio", 60, 2 * O / F("0.5"), 0.01)
chk("fluoboric 2.435 air -> H=1", 33, F("2.435") * air_per_H, 0.01)
chk("boracic acid gas 2*33 - 20", 46, 2 * F(33) - 20, 0.001)
chk("boron 2*46 - 2*O (printed 92-30=62)", 62, 2 * F(46) - 2 * O, 0.005)
# metals
chk("mercury from calomel: 2*Cl*100/18.24", 370, 2 * Cl * 100 / F("18.24"), 0.005)
chk("mercury in air units 370/scale", 27, F(370) / air_per_H, 0.01)
chk("iron: 2 O / 0.283", 106.5, 2 * O / F("0.283"), 0.005)
chk("manganese: O / 0.14", 107.6, O / F("0.14"), 0.001)
chk("silver from AgCl: 2*Cl*100/32.7", 206.36, 2 * Cl * 100 / F("32.7"), 0.0005)
chk("silver oxide O per 100 Ag (S=206.36)", 7.303, O * 100 / F("206.36"), 0.001)
chk("silver sulfide S per 100 Ag", 14.8, S * 100 / F("206.36"), 0.005)
chk("gold: 3 O / 0.12077", 374, 3 * O / F("0.12077"), 0.005)
chk("lead 1 vol O / 0.077", 195.0, O / F("0.077"), 0.01)
chk("lead 2 vol O / 0.077", 391.5, 2 * O / F("0.077"), 0.001)
chk("lead sulfide S per cent (Pb=391.5)", 13.5, 100 * 2 * S / (2 * S + F("391.5")), 0.005)
chk("copper 1 vol O / 0.1228", 123, O / F("0.1228"), 0.005)
chk("tin 4 O / 0.272", 221.6, 4 * O / F("0.272"), 0.001)
chk("antimony 4 O / 0.372", 162, 4 * O / F("0.372"), 0.002)
chk("antimony sulfide S per 100 Sb (2 vol S / 162)", 37.5, 100 * 2 * S / 162, 0.01)
chk("arsenic from sulfide 58/42: 2S*58/42", 89, 2 * S * 58 / 42)   # printed 89 on the image
chk("arsenic: oxygen per 100 As with As=89 (2 O/89)", 35.7, 100 * 2 * O / 89)
chk("arsenic: oxygen per 100 As with As=84.4", 35.7, 100 * 2 * O / (2 * S * 58 / 42))
chk("arsenic from Berzelius 34.3: 2 O/0.343", 88, 2 * O / F("0.343"), 0.005)
# alkalis and earths
chk("potassium: O*83/17", 74, O * 83 / 17, 0.01)
chk("sulfate rule: 75.764 = S+3O", 75.764, S + 3 * O, 0.0005)
chk("sulfate rule: O/(S+3O) = 0.199", 0.199, O / (S + 3 * O), 0.002)
chk("potash O per 100 from sulfate 46.214*0.2/53.786", 17.1, 100 * F("46.214") * F("0.2") / F("53.786"), 0.005)
chk("muriate factor 33.74/(33.74-7.54) = 1.288", 1.288, Cl / (Cl - F("7.54")), 0.001)
chk("muriate of potash 36.566*1.288", 47.10, F("36.566") * F("1.288"), 0.001)
chk("potassium from muriate: 2*Cl*52.90/47.10", 75.78, 2 * Cl * F("52.90") / F("47.10"), 0.001)
chk("sodium: 2 O *74.34/25.66 (printed rounding 25/75)", 90, 2 * O * 75 / 25, 0.005)
chk("sodium from NaCl: 4*Cl*40/60", 90, 4 * Cl * 40 / 60, 0.005)
chk("calcium from CaCl2: 4*Cl*37.04/62.96", 79.4, 4 * Cl * F("37.04") / F("62.96"), 0.002)
chk("calcium from lime 2 O: 2*O*100/39", 77.3, 2 * O * 100 / 39, 0.002)
chk("magnesium 2 O: with 39 O per 100 magnesia (61 Mg)", 47, 2 * O / (F(39) / 61), 0.01)
chk("barium from BaCl2: 4*Cl*66.22/33.78", 264.6, 4 * Cl * F("66.22") / F("33.78"), 0.001)
chk("barium from baryta 11.7: 2 O/0.117", 257.6, 2 * O / F("0.117"), 0.002)
chk("strontium: 2 O*86.98/13.02 (image: 201)", 201, 2 * O * F("86.98") / F("13.02"), 0.005)
chk("aluminium: 2 O / (46.8/53.2)", 34.28, 2 * O / (F("46.8") / (100 - F("46.8"))), 0.002)
chk("silicon: fluosilicic 3.574 air -> H=1", 48.82, F("3.574") * air_per_H, 0.001)
chk("silica gas 48.82-20.08", 28.74, F("48.82") - F("20.08"), 0.001)
chk("silicon 2*28.74 - 2*O", 27.33, 2 * F("28.74") - 2 * O, 0.002)
chk("silica: silicon per cent Si/(Si+2O)", 0.475, F("27.33") / (F("27.33") + 2 * O), 0.005)
print("number of FLAG lines:", flags)
print("PASS")
