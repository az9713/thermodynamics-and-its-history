"""Episode 10.2 (chapter 10): numbers of ch10/ep102.md (the Society of Arcueil, its three lists, the letters of 1809 to 1811, the gift to Dalton).
Run from ROOT:  python -X utf8 code/ch10/ep102_numbers.py
Sections: A the three lists of members (sets); B weekdays, intervals, ages; C the count of meetings in a year.
Nothing in this episode is a measurement, so there is no bound to compute. The two counts (24.33 meetings, 61 days) are counts of this book."""
from datetime import date

from ep10_lib import chk, truth, wd, days, ymd, finish


def sec_a():
    L1807 = {"Laplace", "C.-L. Berthollet", "Biot", "Gay-Lussac", "Humboldt", "Thenard", "Decandolle", "Collet-Descostils", "A.-B. Berthollet"}
    L1809 = L1807 | {"Malus"}
    L1817 = {"Arago", "Berard", "C.-L. Berthollet", "Biot", "Chaptal", "Decandolle", "Dulong", "Gay-Lussac", "Humboldt", "Laplace", "Poisson", "Thenard"}
    chk("A names on the list of 1807", len(L1807), 9)
    chk("A names on the list of 1809", len(L1809), 10)
    chk("A names on the list of 1817", len(L1817), 12)
    both = L1807 & L1809 & L1817
    chk("A names on all three lists", len(both), 7)
    truth("A Gay-Lussac and C.-L. Berthollet are on all three", {"Gay-Lussac", "C.-L. Berthollet"} <= both)
    chk("A on 1809, not on 1817", sorted(L1809 - L1817), ["A.-B. Berthollet", "Collet-Descostils", "Malus"])
    chk("A on 1817, not on 1809", sorted(L1817 - L1809), ["Arago", "Berard", "Chaptal", "Dulong", "Poisson"])
    chk("A 10 - 3 + 5 = 12", len(L1809) - 3 + 5, 12)
    chk("A on 1809, not on 1807", sorted(L1809 - L1807), ["Malus"])
    chk("A on 1807, not on 1817", sorted(L1807 - L1817), ["A.-B. Berthollet", "Collet-Descostils"])
    truth("A Ampere, Avogadro, Plana, Botto and Dalton are on none of the three lists",
          not ({"Ampere", "Avogadro", "Plana", "Botto", "Dalton"} & (L1807 | L1809 | L1817)))
    truth("A Arago and Dulong are on the list of 1817 only", {"Arago", "Dulong"} <= L1817 and not ({"Arago", "Dulong"} & (L1807 | L1809)))
    chk("A Humboldt and Berthollet and Biot are on all three", sorted({"Humboldt", "C.-L. Berthollet", "Biot"} & both), ["Biot", "C.-L. Berthollet", "Humboldt"])
    chk("A the seven names on all three lists", sorted(both),
        ["Biot", "C.-L. Berthollet", "Decandolle", "Gay-Lussac", "Humboldt", "Laplace", "Thenard"])


def sec_b():
    W = {(1807, 7, 9): "Thursday", (1808, 12, 31): "Saturday", (1809, 6, 7): "Wednesday", (1809, 11, 13): "Monday", (1809, 12, 11): "Monday",
         (1810, 2, 26): "Monday", (1810, 8, 1): "Wednesday", (1810, 9, 28): "Friday", (1811, 2, 21): "Thursday", (1809, 3, 1): "Wednesday"}
    for (y, m, d), w in W.items():
        chk("B weekday %d-%02d-%02d" % (y, m, d), wd(y, m, d) == w, True)
    I = [((1807, 7, 9), (1808, 12, 31), 541), ((1807, 7, 9), (1809, 6, 7), 699), ((1808, 12, 31), (1809, 6, 7), 158),
         ((1808, 12, 31), (1809, 11, 13), 317), ((1809, 6, 7), (1809, 11, 13), 159), ((1809, 11, 13), (1809, 12, 11), 28),
         ((1809, 10, 11), (1809, 12, 11), 61), ((1810, 2, 26), (1810, 8, 1), 156), ((1810, 8, 1), (1810, 9, 28), 58),
         ((1810, 2, 26), (1810, 9, 28), 214), ((1810, 9, 28), (1811, 2, 21), 146), ((1808, 12, 31), (1810, 9, 28), 636)]
    for a, b, n in I:
        chk("B days %s to %s" % (a, b), days(date(*a), date(*b)), n)
    chk("B the gift to Dalton, about 11 Oct. 1809 (chapter 9), is 284 days after the reading", days(date(1808, 12, 31), date(1809, 10, 11)), 284)
    chk("B the reading to the promise of Berthollet: 636 days", days(date(1808, 12, 31), date(1810, 9, 28)), 636)
    chk("B 156 + 58 = 214", 156 + 58, 214)
    chk("B 158 + 159 = 317 (the list falls between the reading and Thomson's letter)", 158 + 159, 317)
    chk("B age of Berthollet on 28 Sept. 1810 (born 9 Dec. 1748 by a secondary text)", ymd(date(1748, 12, 9), date(1810, 9, 28)), (61, 9, 19))
    chk("B age of Berzelius on 28 Sept. 1810 (born 20 Aug. 1779 by a secondary text)", ymd(date(1779, 8, 20), date(1810, 9, 28)), (31, 1, 8))
    chk("B age of Gay-Lussac on 31 Dec. 1808 (6 Sept. 1778 by Arago)", ymd(date(1778, 9, 6), date(1808, 12, 31)), (30, 3, 25))
    chk("B Berthollet is older than Gay-Lussac by (years, months, days, Arago's date)", ymd(date(1748, 12, 9), date(1778, 9, 6)), (29, 8, 28))
    chk("B Berthollet's age on 31 Dec. 1808", ymd(date(1748, 12, 9), date(1808, 12, 31)), (60, 0, 22))
    chk("B the preface (9 July 1807) is 541 days before the memoir: 77 weeks and 2 days", (541 // 7, 541 % 7), (77, 2))


def sec_c():
    # a meeting every 15 days: a count of this book; the preface gives no date of any meeting
    chk("C meetings in 365 days at one every 15 days", 365 / 15, 24.33, 0.005)
    chk("C meetings in the 541 days between the preface and the reading", 541 / 15, 36.07, 0.005)
    chk("C a fortnight is 14 days; 'tous les 15 jours' counts 15 (as the French count of a fortnight): 365 / 14", 365 / 14, 26.07, 0.005)


sec_a(); sec_b(); sec_c()
finish("ep102_numbers")
