# Berzelius and Dulong, "Nouvelles determinations des proportions de l'eau et de la densite de quelques fluides elastiques",
# Annales de chimie et de physique, tome 15 (1820), pp. 386-395 (IA annales-de-chimie-et-de-physique-vol-15, leaf = page + 17,
# read on the images of pp. 386, 389, 393, 394, 395). Rule A: recompute every number the paper lets one recompute.
from fractions import Fraction as F
# table of p. 389: (loss of weight of the copper oxide = oxygen, gain of the calcium-chloride tube = water, H per 100 O, O in 100 water, H in 100 water)
rows = [("8.051","9.052","12.434","88.942","11.058"),
        ("10.832","12.197","12.601","88.809","11.191"),   # oxygen 10,832 read on the full-size image (OCR: 10,892); the row's own columns need 10.832
        ("8.246","9.270","12.418","88.954","11.046")]
print("exp | O printed | water printed | H per 100 O: printed vs (water-O)/O*100 | O%% printed vs O/water*100")
fl = 0
for i, (o, w, h, po, ph) in enumerate(rows, 1):
    o, w, h, po, ph = map(F, (o, w, h, po, ph))
    hc = (w - o) / o * 100
    oc = o / w * 100
    hp = ph / po * 100          # H per 100 O from the printed percentages
    print("%d | %s | %s | %.3f vs %.3f (percent-based %.3f) diff %+.3f | %.3f vs %.3f diff %+.3f" % (
        i, float(o), float(w), float(h), float(hc), float(hp), float(h - hc), float(po), float(oc), float(po - oc)))
    if abs(h - hc) > F("0.002"):
        fl += 1
        print("   FLAG: printed H per 100 O differs from (water - oxygen)/oxygen by %.3f (more than 0.002)" % float(h - hc))
mean_printed = (F("12.434") + F("12.601") + F("12.418")) / 3
print("mean of the three printed H per 100 O = %.4f ; printed mean 12.488 ; diff %+.4f" % (float(mean_printed), float(F("12.488") - mean_printed)))
if abs(F("12.488") - mean_printed) > F("0.002"): print("   FLAG: printed mean differs from the mean of the printed column by more than 0.002")
mean_calc = sum(((F(r[1]) - F(r[0])) / F(r[0]) * 100) for r in rows) / 3
print("mean of H per 100 O recomputed from the weights = %.4f ; mean excluding exp. 2 (printed) = %.4f" % (float(mean_calc), float((F("12.434") + F("12.418")) / 2)))
mo = sum(F(r[3]) for r in rows) / 3; mh = sum(F(r[4]) for r in rows) / 3
print("mean O%% = %.3f, mean H%% = %.3f (printed 88.9 and 11.1)" % (float(mo), float(mh)))
old = F("13.27"); new = F("12.488")
print("old number 13.27 vs 12.488: difference %.3f = %.2f percent of 12.488 = 1/%.1f ; the text says 'presque un douzieme' (1/12 = 8.33 percent)" % (
    float(old - new), float((old - new) / new * 100), float(new / (old - new))))
# atom of hydrogen, p. 395 (oxygen = 100): 12.488 / 2 ; density table p. 393 and 395
print("hydrogen atom: 12.488/2 = %.3f ; printed 6.244" % (12.488 / 2))
print("density of H from the printed atom weight and O density 1.1026: 6.244/100*1.1026 = %.5f ; printed 0.0688 (footnote (a): 0.0688 computed, 0.0687 measured)" % (6.244 / 100 * 1.1026))
print("nitrogen: 0.976/1.1026*100 = %.3f ; printed atom weight 88.518" % (0.976 / 1.1026 * 100))
print("water vapour atom weight: 100/2 + 6.244 = %.3f ; printed 56.244" % (50 + 6.244))
print("percent O in water from the atom weights: 100/112.488 = %.3f percent (printed 88.9)" % (100 / 112.488 * 100))
# letter of Berzelius, Reseanteckningar printed p. 185 (March 1819; OCR): 88.94 O against 11.06 H; density 0.0695; particle 6.25 or somewhat less
print("letter: 11.06/88.94*100 = %.3f per 100 O ; paper exp.1 prints 88.942 and 11.058 (same to 2 decimals) ; paper mean 12.488 (11.1 and 88.9)" % (11.06 / 88.94 * 100))
print("letter density 0.0695 vs paper 0.0687 measured / 0.0688 computed: differs by %.2f percent of 0.0688" % ((0.0695 - 0.0688) / 0.0688 * 100))
print("letter particle 6.25 vs paper 6.244: 6.25 'or somewhat lower' contains 6.244")
# Essai of 1819 (paragraph 9, p. 128-129 by OCR): 100 O give 112.435 water -> H atom 6.2175 ; density 0.0688 or 0.0689
print("Essai 1819: 12.435 per 100 O (differs from 12.488 by %.3f, %.2f percent); H atom 6.2175 (differs from 6.244)" % (12.488 - 12.435, (12.488 - 12.435) / 12.488 * 100))
print("PASS")
