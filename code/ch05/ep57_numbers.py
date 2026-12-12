# code/ch05/ep57_numbers.py -- every number of episode 5.7 (ch05/ep57.md) that is not a printed number of a source.
# Dates, weekdays, intervals, ages (completed years, months, days), the table of names with its counts,
# and the one quantity that Scheele prints (50 Unzen Waßer for 1 Unze Salpeter) with the reason that the
# frame's quantity N of 5.1 cannot be formed from it. Exact arithmetic (datetime, Fraction, SymPy). No float.
# Data typed inline from EVIDENCE.md Part 10 (REPORT 10.3 parts D, E, F; REPORT 10.4 section 5), LEDGER.md
# (L-O5-1 to 31, tie events T-4), LIVES.md line 1112 on, and the page images read by the writer of 5.7
# (Nordenskiöld pp. 402, 406, 407; Scheele 1777 pp. 16 of the Vorbericht and 38; Hist. 1777 pp. 22, 23).
# Run from ROOT:  python -X utf8 code/ch05/ep57_numbers.py      (prints PASS at the end)
import datetime
from datetime import date as D
from fractions import Fraction as F

import sympy as sp

N_CHECKS = 0


def check(cond, label):
    global N_CHECKS
    assert cond, "FAILED: " + label
    N_CHECKS += 1


def section(title):
    print("\n== " + title + " ==")


def age(b, d):
    """completed years, months, days from b to d"""
    y = d.year - b.year
    m = d.month - b.month
    dd = d.day - b.day
    if dd < 0:
        m -= 1
        prev_end = d.replace(day=1) - datetime.timedelta(days=1)
        dd += prev_end.day
    if m < 0:
        y -= 1
        m += 12
    return y, m, dd


def wd(d):
    return d.strftime("%A")


def days(a, b):
    return (b - a).days


# ---------------------------------------------------------------------------------------------
section("1. Dates of the episode and their weekdays (all New Style)")
letter = D(1774, 9, 30)
priestley_extract = D(1774, 8, 1)          # Priestley vol. 2 p. 34
lav_reading = D(1774, 11, 12)               # Rozier Dec. 1774 p. 448
lav_repeat_first = D(1775, 2, 28)           # Rozier May 1775 p. 429 note (28 Feb, 1 and 2 Mar 1775)
priestley_pt = D(1775, 3, 15)               # PT 65 p. 384
lav_26apr75 = D(1775, 4, 26)
last_uppsala = D(1775, 4, 18)               # last Uppsala letter
first_koping = D(1775, 10, 10)              # first Köping letter
mid_1775 = D(1775, 7, 14)                   # 13 Jul 1777 minus 730 days
lav_phos = D(1777, 4, 16)
lav_resp = D(1777, 5, 8)
remis = D(1777, 5, 10)                      # "Remis le 10 Mai 1777"
bergman = D(1777, 7, 13)
lav_8aug78 = D(1778, 8, 8)
lav_synth = D(1783, 6, 24)                  # CHAPTER-LIST.md, chapter 6 entry
cav_1784 = D(1784, 1, 15)                   # CHAPTER-LIST.md, chapter 6 entry
cav_received = D(1766, 5, 12)
sch_b, sch_d = D(1742, 12, 9), D(1786, 5, 21)
lav_b, lav_b_nor, lav_d = D(1743, 8, 26), D(1743, 8, 16), D(1794, 5, 8)
pri_b_ns, pri_b_os_as_printed, pri_d = D(1733, 3, 24), D(1733, 3, 13), D(1804, 2, 6)
cav_b = D(1731, 10, 10)

wk = {
    letter: "Friday", priestley_extract: "Monday", lav_reading: "Saturday", priestley_pt: "Wednesday",
    lav_26apr75: "Wednesday", lav_phos: "Wednesday", lav_resp: "Thursday",
    remis: "Saturday", bergman: "Sunday", lav_8aug78: "Saturday",
}
for d_, w_ in wk.items():
    check(wd(d_) == w_, "weekday of %s is %s" % (d_, w_))
# Weekdays of the births and deaths are not asserted: the calendar of Stralsund in 1742 is not checked (LIVES.md).
for d_ in (sch_b, sch_d, last_uppsala, first_koping, lav_synth, cav_1784, lav_d, pri_d):
    print(d_, wd(d_))
check(wd(lav_synth) == "Tuesday", "24 June 1783 a Tuesday")
check(wd(cav_1784) == "Thursday", "15 January 1784 a Thursday")
check(wd(last_uppsala) == "Tuesday", "18 April 1775 a Tuesday")
check(wd(first_koping) == "Tuesday", "10 October 1775 a Tuesday")

# ---------------------------------------------------------------------------------------------
section("2. Intervals in days (5.211, 5.212 and the order of the dates)")
iv = {}
iv["extract_to_letter"] = days(priestley_extract, letter)
iv["letter_to_reading"] = days(letter, lav_reading)
iv["letter_to_26apr75"] = days(letter, lav_26apr75)
iv["letter_to_bergman"] = days(letter, bergman)
iv["letter_to_mid1775"] = days(letter, mid_1775)
iv["bergman_minus_mid"] = days(mid_1775, bergman)
iv["phos_to_resp"] = days(lav_phos, lav_resp)
iv["26apr75_to_bergman"] = days(lav_26apr75, bergman)
iv["bergman_to_8aug78"] = days(bergman, lav_8aug78)
iv["letter_to_8aug78"] = days(letter, lav_8aug78)
iv["lastU_to_firstK"] = days(last_uppsala, first_koping)
iv["bergman_to_synth"] = days(bergman, lav_synth)
iv["aug78_to_synth"] = days(lav_8aug78, lav_synth)
iv["bergman_to_cav84"] = days(bergman, cav_1784)
iv["cav66_to_cav84"] = days(cav_received, cav_1784)
iv["end1777_to_end1780"] = days(D(1777, 12, 31), D(1780, 12, 31))
iv["priestleyPT_to_bergman"] = days(priestley_pt, bergman)
iv["letter_to_remis"] = days(letter, remis)
for k, v in iv.items():
    print(k, v)
check(iv["letter_to_bergman"] == 1017, "30 Sept 1774 to 13 July 1777 = 1017 days")
check(bergman - datetime.timedelta(days=730) == mid_1775, "730 days before 13 July 1777 = 14 July 1775")
check(iv["letter_to_mid1775"] == 287, "30 Sept 1774 to 14 July 1775 = 287 days")
check(iv["bergman_minus_mid"] == 730, "14 July 1775 to 13 July 1777 = 730 days")
check(iv["extract_to_letter"] == 60, "1 Aug 1774 to 30 Sept 1774 = 60 days")
check(iv["letter_to_reading"] == 43, "30 Sept 1774 to 12 Nov 1774 = 43 days")
check(iv["letter_to_26apr75"] == 208, "30 Sept 1774 to 26 Apr 1775 = 208 days")
check(iv["phos_to_resp"] == 22, "16 Apr 1777 to 8 May 1777 = 22 days")
check(iv["end1777_to_end1780"] == 1096, "the volume of 1777 printed in 1780: 1096 days after the end of its year")
check(iv["lastU_to_firstK"] == 175, "18 Apr 1775 to 10 Oct 1775 = 175 days")
check(iv["letter_to_remis"] == 953, "30 Sept 1774 to 10 May 1777 = 953 days")
check(iv["26apr75_to_bergman"] == 809 and iv["letter_to_8aug78"] == 1408, "26 Apr 1775 to 13 Jul 1777 = 809 days; 30 Sept 1774 to 8 Aug 1778 = 1408 days")
check(iv["bergman_to_synth"] == 2172 and iv["aug78_to_synth"] == 1781 and iv["bergman_to_cav84"] == 2377, "hand-on intervals to chapter 6")
check(iv["cav66_to_cav84"] == 6457 and iv["priestleyPT_to_bergman"] == 851, "6457 days and 851 days")
check(iv["bergman_to_8aug78"] == 391, "13 July 1777 to 8 Aug 1778 = 391 days")
# The letter precedes by 1017 days the book; the interval is one number, and it is not the age of the manuscript.
check(F(1017, 365) < 3 and F(1017, 365) > 2, "1017 days is between 2 and 3 years")
check(F(730, 1017) < 1, "the 'almost two years' (730 days) is less than the interval 1017 days")
# the letter is earlier than every one of the dates of 5.5 and 5.6 except Priestley's extraction of 1 Aug. 1774
check(letter < lav_reading < lav_26apr75 < bergman < lav_8aug78, "order of the dates of 5.7")
check(priestley_extract < letter, "Priestley's extraction (1 Aug 1774) precedes the letter")
# The month of the visit of 5.5 is October 1774: the first possible day of October is the day after the letter.
check((D(1774, 10, 1) - letter).days == 1, "1 Oct 1774 is one day after the letter (days of the visit not found)")

# ---------------------------------------------------------------------------------------------
section("3. Ages")
check(age(letter, bergman) == (2, 9, 13), "30 Sept 1774 to 13 July 1777: 2 y 9 m 13 d")
check(age(sch_b, last_uppsala) == (32, 4, 9), "Scheele at his last Uppsala letter (18 Apr 1775)")
print("Scheele at the letter", age(sch_b, letter), "at the Vorbericht", age(sch_b, bergman), "at death", age(sch_b, sch_d))
check(age(sch_b, letter) == (31, 9, 21), "Scheele at the letter 31 y 9 m 21 d")
check(age(sch_b, bergman) == (34, 7, 4), "Scheele at Vorbericht 34 y 7 m 4 d")
check(age(sch_b, sch_d) == (43, 5, 12), "Scheele at death 43 y 5 m 12 d")
check(age(sch_b, D(1775, 11, 30)) == (32, 11, 21), "Scheele at the end of Nov 1775 (Gahn's extract, day not printed): 32 y 11 m 21 d")
print("Lavoisier at the letter", age(lav_b, letter), "at the Vorbericht", age(lav_b, bergman))
check(age(lav_b, letter) == (31, 1, 4), "Lavoisier at the letter, birth 26 Aug 1743: 31 y 1 m 4 d")
check(age(lav_b_nor, letter) == (31, 1, 14), "Lavoisier at the letter, birth 16 Aug 1743 (Nordenskiöld p. 402): 31 y 1 m 14 d")
print("Priestley at the letter", age(pri_b_ns, letter), age(pri_b_os_as_printed, letter))
check(age(pri_b_ns, letter) == (41, 6, 6), "Priestley at the letter (24 Mar 1733 NS): 41 y 6 m 6 d")
print("Scheele-Lavoisier birth gap", days(sch_b, lav_b), days(sch_b, lav_b_nor))
check(days(sch_b, lav_b) == 260 and days(sch_b, lav_b_nor) == 250, "Lavoisier is younger than Scheele by 260 days (26 Aug) or 250 days (16 Aug)")
check(age(sch_b, lav_b) == (0, 8, 17), "260 days = 8 m 17 d after 9 Dec 1742")
check(age(sch_b, lav_b_nor) == (0, 8, 7), "250 days = 8 m 7 d")
print("letter to Scheele's death", age(letter, sch_d), days(letter, sch_d))
check(age(letter, sch_d) == (11, 7, 21), "30 Sept 1774 to 21 May 1786: 11 y 7 m 21 d")
print("Cavendish at the reading of 1784", age(cav_b, cav_1784), "paper received to reading", age(cav_received, cav_1784))
check(age(cav_b, cav_1784) == (52, 3, 5), "Cavendish at 15 Jan 1784: 52 y 3 m 5 d")
check(age(cav_received, cav_1784) == (17, 8, 3), "12 May 1766 to 15 Jan 1784: 17 y 8 m 3 d")
check(age(lav_b, lav_synth) == (39, 9, 29), "Lavoisier at 24 June 1783: 39 y 9 m 29 d")

# ---------------------------------------------------------------------------------------------
section("4. The names, as each document prints them: the table and its counts")
# (name as printed, who gives it, to what, document, date of the act (as printed), year of the print, reading)
names = [
    ("dephlogisticated air",        "Priestley",           "own air",        "Phil. Trans. 65 p. 387",            "15 Mar. 1775", 1775, "IMG"),
    ("plus respirable",              "Lavoisier",           "own air",        "Rozier, Obs. sur la physique V p. 433", "26 Apr. 1775", 1775, "IMG (report A.3)"),
    ("air éminemment pur",          "Hist. de l'Académie",  "Lavoisier's air", "Hist. 1775 p. 10",                  "printed 1778", 1778, "IMG"),
    ("air déflogistiqué",           "Hist. de l'Académie",  "Priestley's air", "Hist. 1775 p. 10",                  "printed 1778", 1778, "IMG"),
    ("air éminemment respirable",   "Lavoisier",           "own air",        "Mém. Acad. 1775 pp. 521, 525, 526",  "8 Aug. 1778", 1778, "IMG pp. 520-521 (report A.3)"),
    ("Feuerluft",                    "Scheele",             "own air",        "Chem. Abhandlung 1777 (Vorrede; p. 38)", "13 Jul. 1777", 1777, "IMG"),
    ("phlogisticirte Luft",         "Bergman",             "Priestley's air", "Vorbericht p. 4",                    "13 Jul. 1777", 1777, "IMG (report D.2)"),
    ("air déphlogistiqué ou air éminemment respirable", "Lavoisier", "own air", "Mém. 1777 pp. 66-67",             "16 Apr. 1777", 1780, "OCR"),
    ("air vital",                    "Hist. de l'Académie",  "own air (nous)", "Hist. 1777 p. 23",                  "printed 1780", 1780, "IMG"),
]
check(len(names) == 9, "nine entries of the table of names")
# names that one author gives to the air as his own: Priestley, Lavoisier, Scheele, the Académie (Hist. 1777)
authors_own = {n[1] for n in names if n[2].startswith("own air")}
print("authors who name the air as their own:", sorted(authors_own))
check(authors_own == {"Priestley", "Lavoisier", "Scheele", "Hist. de l'Académie"}, "four authors name the air as their own")
# the four names the frame counts, one for each of the four authors, as the chapter states them
four = {"Priestley": "dephlogisticated air", "Scheele": "Feuerluft",
        "Lavoisier": "air éminemment respirable", "Hist. de l'Académie": "air vital"}
check(len(four) == 4 and all(any(n[0] == v and n[1] == k for n in names) for k, v in four.items()), "the four names are in the table")
# the distinct forms printed in the documents read, with the names that the Hist. 1777 p. 23 lists as given by others
others_on_p23 = ["air pur", "air respirable", "air éminemment respirable"]
forms = {n[0] for n in names} | set(others_on_p23)
print("distinct forms:", len(forms))
check(len(forms) == 11, "eleven distinct printed forms (nine table entries and two more on Hist. 1777 p. 23: air pur, air respirable)")
# no form contains 'oxyg'
check(not any("oxyg" in f.lower() or "oxig" in f.lower() for f in forms), "no form contains 'oxyg'")
# the years of the prints
check(max(n[5] for n in names) == 1780 and min(n[5] for n in names) == 1775, "prints from 1775 to 1780")
check(sum(1 for n in names if n[5] == 1780) == 2, "two entries printed in 1780")
check(len({n[0] for n in names if n[1] == "Lavoisier"}) == 3, "Lavoisier's own memoirs print three forms: plus respirable; éminemment respirable; the double form of 1777")

# ---------------------------------------------------------------------------------------------
section("5. The one quantity Scheele prints (p. 38, section 35) and why N cannot be formed from it")
# 1 Unze Salpeter gives Feuerluft that fills the space of 50 Unzen Waßer.
m_s = F(1)    # ounces of saltpetre (Unze)
V_w = F(50)   # ounces of water that fill the space of the air (Unzen Waßer)
v_S = V_w / m_s
check(v_S == 50, "volume of the air per unit weight of saltpetre: 50 (water ounces per saltpetre ounce)")
# The quantity N of 5.1: N = V / w_g with V in grain measures (the volume of one grain of water) and w_g in grains.
# For Scheele V = 50 ounces of water in volume; the weight w_g of the air is not printed.
V, w_g, N = sp.symbols("V w_g N", positive=True)
sol = sp.solve(sp.Eq(N * w_g, V), N)
check(sol == [V / w_g], "N = V / w_g")
# With V = 50 (water-ounce volumes, the unit of water cancelling only if the ounce of saltpetre and the ounce of water are one unit)
Nexpr = sol[0].subs(V, 50)
check(sp.simplify(Nexpr * w_g - 50) == 0, "N w_g = 50: one equation, two unknowns")
check(Nexpr.free_symbols == {w_g}, "N depends on the unprinted weight w_g of the air")
# a bound that needs no data of the air: none. The printed 50 gives v_S only.
print("v_S =", v_S, "; N = 50 / w_g with w_g not printed")

# ---------------------------------------------------------------------------------------------
section("6. Counts of the documents of the episode")
docs_img = {  # documents of 5.7 read on page images by the writer of 5.7 or by the step 6 agents
    "Scheele 1777 Vorbericht p. 16": "IMG", "Scheele 1777 p. 38": "IMG",
    "Nordenskiöld p. 402": "IMG", "Nordenskiöld p. 406": "IMG", "Nordenskiöld p. 407": "IMG",
    "Hist. 1777 p. 22": "IMG", "Hist. 1777 p. 23": "IMG",
}
check(len(docs_img) == 7 and set(docs_img.values()) == {"IMG"}, "seven page images seen for 5.7 by its writer")
check(letter.year == 1774 and bergman.year == 1777, "letter 1774, book 1777")

print("\nchecks run: %d" % N_CHECKS)
print("PASS")
