# code/ch13/ep138_dates.py -- the dates, counts and printed numbers of episode 13.8, checked by assertion.
# Printed data are typed from the page images read by the writer of 13.8 (see the notes of ep138.md).
# Modern values only through code/ch13/ch13_modern_values.py (NIST SP 811 B.8).
# Run from the book root:  python -X utf8 code/ch13/ep138_dates.py     (prints PASS at the end)
import contextlib
import io
import os
import runpy
from datetime import date
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
N = 0


def check(cond, label):
    global N
    assert cond, "FAILED: " + label
    N += 1


def section(t):
    print("\n== " + t + " ==")


def wd(d):
    return d.strftime("%A")


def pct(x, ref):
    return (float(x) / float(ref) - 1.0) * 100.0


_b = io.StringIO()
with contextlib.redirect_stdout(_b):
    mv = runpy.run_path(os.path.join(HERE, "ch13_modern_values.py"))
check(_b.getvalue().strip().endswith("PASS"), "ch13_modern_values.py prints PASS")
kgm_IT = mv["kgm"]["IT"]

# ------------------------------------------------------------------------------------------
section("A. weekdays and day counts")
d_minute = date(1832, 12, 31)
d_preface = date(1837, 6, 29)
d_seance = {"4 Jan": date(1858, 1, 4), "11 Jan": date(1858, 1, 11), "18 Jan": date(1858, 1, 18),
            "15 Mar": date(1858, 3, 15), "22 Mar": date(1858, 3, 22), "19 Apr": date(1858, 4, 19)}
d_death = date(1864, 1, 28)
for k, d in d_seance.items():
    check(wd(d) == "Monday", "the séance of %s 1858 is a Monday" % k)
    print(k, d, wd(d))
check(wd(d_minute) == "Monday", "31 Dec 1832 is a Monday")
check(wd(d_death) == "Thursday", "28 Jan 1864 is a Thursday")
check(wd(d_preface) == "Thursday", "29 Jun 1837 is a Thursday")
print("31 Dec 1832", wd(d_minute), "; 29 Jun 1837", wd(d_preface), "; 28 Jan 1864", wd(d_death))

days_wait = (d_seance["22 Mar"] - d_minute).days
check(days_wait == 9212, "31 Dec 1832 to 22 Mar 1858 is 9212 days")
check((d_seance["22 Mar"] - date(1857, 12, 31)).days == 81, "31 Dec 1857 to 22 Mar 1858 is 81 days")
check(1858 - 1832 == 26, "26 by the difference of the years")
check(date(1857, 12, 31).year - d_minute.year == 25, "25 whole years")
# the leap days between 31 Dec 1832 and 31 Dec 1857: 1836, 1840, 1844, 1848, 1852, 1856 -> 6
check((date(1857, 12, 31) - d_minute).days == 25 * 365 + 6, "25 years hold 6 leap days (1836 to 1856)")
check(days_wait == 25 * 365 + 6 + 81, "9125 + 6 + 81 = 9212")
check((d_seance["22 Mar"] - d_seance["11 Jan"]).days == 70, "11 Jan to 22 Mar 1858 is 70 days")
check((d_seance["19 Apr"] - d_seance["22 Mar"]).days == 28, "22 Mar to 19 Apr 1858 is 28 days")
check((d_seance["22 Mar"] - d_seance["15 Mar"]).days == 7, "15 Mar to 22 Mar 1858 is 7 days")
check((d_seance["19 Apr"] - d_seance["11 Jan"]).days == 98, "11 Jan to 19 Apr 1858 is 98 days")
days_to_death = (d_death - d_seance["22 Mar"]).days
check(days_to_death == 2138, "22 Mar 1858 to 28 Jan 1864 is 2138 days")
check(date(1863, 3, 22) < d_death < date(1864, 3, 22), "the death falls in the sixth year after the election")
check((d_preface - d_minute).days == 1641, "31 Dec 1832 to 29 Jun 1837 is 1641 days")
check(1837 - 1834 == 3 and 1843 - 1834 == 9 and 1843 - 1837 == 6, "3, 9 and 6 years between the prints by the years")
for born in (date(1799, 1, 26), date(1799, 2, 26)):
    age = d_seance["22 Mar"].year - born.year - ((d_seance["22 Mar"].month, d_seance["22 Mar"].day) < (born.month, born.day))
    check(age == 59, "age 59 at the election, birth %s" % born)
    age_d = d_death.year - born.year - ((d_death.month, d_death.day) < (born.month, born.day))
    check(age_d == (65 if born.month == 1 else 64), "age 65 (born 26 Jan) or 64 (born 26 Feb) at the death, birth %s" % born)

# ------------------------------------------------------------------------------------------
section("B. the election of 22 March 1858 (CR 46 p. 564, IMG)")
votes = {"Clapeyron": 43, "Barre de Saint-Venant": 12, "Foucault": 3, "Phillips": 2}
check(sum(votes.values()) == 60, "43 + 12 + 3 + 2 = 60 votes")
check(votes["Clapeyron"] > 60 // 2, "43 is more than half of 60")
check(F(votes["Clapeyron"], 60) == F(43, 60) and round(43 / 60 * 100, 1) == 71.7, "43 of 60 is 71.7 per cent")
check(votes["Clapeyron"] - votes["Barre de Saint-Venant"] == 31, "43 - 12 = 31")
check(round(43 / 12, 2) == 3.58, "43 / 12 = 3.58")
check(round(12 / 60 * 100, 1) == 20.0 and round(3 / 60 * 100, 1) == 5.0 and round(2 / 60 * 100, 1) == 3.3, "20.0, 5.0 and 3.3 per cent")
print("43/60 = %.1f per cent" % (43 / 60 * 100))

# ------------------------------------------------------------------------------------------
section("C. the three prints: the second table (1834 p. 185, English p. 372, German p. 580) and the vapour table")
t_rows = [0, 35.5, 78.8, 100, 156.8]
left = [F("1.586"), F("1.292"), F("1.142"), F("1.102"), F("1.072")]
right = {"1834": [F("1.410"), F("1.365"), F("1.208"), F("1.106"), F("1.078")],
         "1837": [F("1.410"), F("1.365"), F("1.208"), F("1.106"), F("1.078")],
         "1843": [F("1.410"), F("1.365"), F("1.208"), F("1.115"), F("1.076")]}
vapour = {"1834": (F("1.115"), F("1.076")), "1837": (F("1.115"), F("1.076")), "1843": (F("1.115"), F("1.076"))}
check(right["1834"] == right["1837"], "the right column of 1837 equals that of 1834")
diff = [i for i in range(5) if right["1843"][i] != right["1837"][i]]
check(diff == [3, 4], "the German right column differs from the English only at 100 and 156.8")
check(right["1843"][3] == vapour["1843"][0] and right["1843"][4] == vapour["1843"][1], "German: right column = vapour table (1,115; 1,076)")
check(right["1837"][3] != vapour["1837"][0] and right["1837"][4] != vapour["1837"][1], "English: right column differs from the vapour table at both rows")
check(right["1837"][3] - vapour["1837"][0] == F("-0.009") and right["1837"][4] - vapour["1837"][1] == F("0.002"), "-0,009 and +0,002")
check(round(float(F("0.009") / F("1.115") * 100), 2) == 0.81, "0,009 is 0.81 per cent of 1,115")
check(round(float(F("0.002") / F("1.076") * 100), 2) == 0.19, "0,002 is 0.19 per cent of 1,076")
for key in ("1837", "1843"):
    rel = [float((left[i] - right[key][i]) / left[i] * 100) for i in range(5)]
    print(key, [round(x, 2) for x in rel])
rel37 = [round(float((left[i] - right["1837"][i]) / left[i] * 100), 1) for i in range(5)]
rel43 = [round(float((left[i] - right["1843"][i]) / left[i] * 100), 1) for i in range(5)]
check(rel37 == [11.1, -5.7, -5.8, -0.4, -0.6], "English/1834: left minus right as share of left: 11.1, -5.7, -5.8, -0.4, -0.6 (as 13.7)")
check(rel43 == [11.1, -5.7, -5.8, -1.2, -0.4], "German: 11.1, -5.7, -5.8, -1.2, -0.4")
check(abs(float(right["1843"][3] - left[3])) == 0.013 or round(float(right["1843"][3] - left[3]), 3) == 0.013, "German 100 degrees: right - left = 0,013")
check(round(float(right["1837"][3] - left[3]), 3) == 0.004, "English 100 degrees: right - left = 0,004")
check(round(float(F(1) / right["1843"][3]), 4) == 0.8969 and round(float(F(1) / right["1837"][3]), 4) == 0.9042, "1/1,115 = 0.8969 and 1/1,106 = 0.9042")
check(round(float(F(1) / right["1843"][4]), 4) == 0.9294 and round(float(F(1) / right["1837"][4]), 4) == 0.9276, "1/1,076 = 0.9294 and 1/1,078 = 0.9276")
check(round(float(F(1) / right["1843"][4]), 3) == 0.929 and round(float(F(1) / F("1.075")), 4) == 0.9302, "0.929, not 0,930; 1/1,075 = 0.9302")
# ratios of Clausius (as 13.7, 13.270): C at 35.5 as unit
c = {k: [F(1) / x for x in right[k]] for k in right}
r_183 = [float((F(1) / [F("1.365"), F("1.208"), F("1.115"), F("1.076")][i]) / (F(1) / F("1.365"))) for i in range(4)]
check([round(x, 2) for x in r_183] == [1.00, 1.13, 1.22, 1.27], "ratios from the vapour table: 1,00; 1,13; 1,22; 1,27")
r_eng = float((F(1) / F("1.106")) / (F(1) / F("1.365")))
check(round(r_eng, 3) == 1.234 and round(r_eng, 2) == 1.23, "with 1,106 the third ratio is 1.234, 1,23")
r_ger = float((F(1) / F("1.115")) / (F(1) / F("1.365")))
check(round(r_ger, 3) == 1.224 and round(r_ger, 2) == 1.22, "with 1,115 the third ratio is 1.224, 1,22")

# ------------------------------------------------------------------------------------------
section("D. the misprints of 1834 compared with the two prints (images)")
# (place in 1834, English page, English reading, German page, German reading)
rows = [("p. 165 pv = R(267 + v)", "357", "kept", None, None),
        ("p. 169 inverted fraction", "360", "kept", "449", "kept"),
        ("p. 175 V for v", None, None, None, None),
        ("p. 177 P for p", "366", "kept", None, None),
        ("p. 186 1 + 0/0,421", "373", "kept", "582", "corrected"),
        ("p. 186 C = 1/410", "373", "kept", "582", "kept"),
        ("p. 189 phi(p, z)", "375", "kept", "584", "kept")]
eng_seen = [r for r in rows if r[2]]
ger_seen = [r for r in rows if r[4]]
check(len(rows) == 7, "seven places")
check(len(eng_seen) == 6 and all(r[2] == "kept" for r in eng_seen), "English: 6 compared, 6 kept")
check(len(ger_seen) == 4, "German: 4 compared")
check(sum(r[4] == "kept" for r in ger_seen) == 3 and sum(r[4] == "corrected" for r in ger_seen) == 1, "German: 3 kept, 1 corrected")
check(len([r for r in rows if not r[4]]) == 3, "German: 3 places not compared")
check(len([r for r in rows if not r[2]]) == 1, "English: 1 place not compared")

# ------------------------------------------------------------------------------------------
section("E. the printed pages and the leaves of the images (tested pairs)")
# English print, IA item scientificmemoir37tayl: image index n = page + 11 (file leaf = page + 12)
eng_pairs = {347: 358, 357: 368, 360: 371, 364: 375, 366: 377, 371: 382, 372: 383, 373: 384, 374: 385, 375: 386, 376: 387}
check(all(n == p + 11 for p, n in eng_pairs.items()), "English: n = page + 11")
check(359 - 12 == 347, "English: leaf 359 of the djvu text is p. 347 (OCR head of Art. XV)")
# German print No. 8, item sim_annalen-der-physik_1843_59_8: n = page - 513
g8 = {565: 52, 579: 66, 580: 67, 582: 69, 584: 71, 585: 72, 586: 73}
check(all(n == p - 513 for p, n in g8.items()), "German No. 8: n = page - 513")
# German No. 7, item sim_annalen-der-physik_1843_59_7: pages as printed and as seen
g7 = {"446": 93, "449 (Clapeyron, inverted fraction)": 112, "451": 114, "463 (printed)": 110, "464 (printed)": 111}
check(g7["449 (Clapeyron, inverted fraction)"] - g7["451"] == -2, "German No. 7: 449 two images before 451")
# Comptes rendus 46, IA item comptesrendusheb46acad: n = page + 5 (file leaf = page + 6)
cr = {84: 89, 85: 90, 545: 550, 564: 569, 773: 778}
check(all(n == p + 5 for p, n in cr.items()), "Comptes rendus 46: n = page + 5")
cr_leaf = {564: 570, 773: 779, 84: 90}
check(all(leaf == p + 6 for p, leaf in cr_leaf.items()), "Comptes rendus 46: leaf = page + 6 (djvu.xml)")

# ------------------------------------------------------------------------------------------
section("F. page counts of the three prints")
p1834 = 190 - 153 + 1
p_eng = 376 - 347 + 1
p_ger2 = 586 - 566 + 1
check(p1834 == 38, "1834: pp. 153 to 190 = 38 pages")
check(p_eng == 30, "English: pp. 347 to 376 = 30 pages")
check(p_ger2 == 21, "German No. 8: pp. 566 to 586 = 21 pages")
check(170 - 153 == 17, "the German note gives p. 170, 17 pages after p. 153")
check(round(p_eng / p1834, 2) == 0.79, "30/38 = 0.79")

# ------------------------------------------------------------------------------------------
section("G. Laboulaye, CR 46 p. 773 (IMG), and the numbers of the print")
a, b, c_, joule = 113, 125, 140, 430
check(F(b, a).limit_denominator(1000) == F(125, 113) and round(125 / 113, 3) == 1.106, "125/113 = 1.106")
check(c_ == b * F(112, 100), "140 = 125 x 1.12 exactly (the print: 'l'augmenter de 12 pour 100')")
check(round(140 / 430, 3) == 0.326 and round(430 / 140, 2) == 3.07, "140/430 = 0.326; 430/140 = 3.07")
check(round(float(kgm_IT), 2) == 426.93, "one kilocalorie (IT) is 426.93 kg m")
for v, lab, ex in ((a, "113", -73.5), (b, "125", -70.7), (c_, "140", -67.2), (joule, "430", 0.7)):
    d = pct(v, kgm_IT)
    check(round(d, 1) == ex, "%s against 426.93: %.1f per cent" % (lab, d))
    print(lab, "%.1f per cent against 426.93" % d)

print("\n%d checks" % N)
print("PASS")
