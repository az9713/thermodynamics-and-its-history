"""code/ch09/ep99_numbers.py  --  chapter 9, episode 9.9 (Manchester, 1808 to 1810: the plates).
Standalone: inline data, exact Fractions. Every number printed in ch09/ep99.md that is not a printed number comes from a section of this file.
Inputs are printed numbers of Dalton, A New System of Chemical Philosophy, Part I (Manchester 1808): pp. 213 to 216 (the rules and the
conclusions), pp. 219 to 220 (the explanation of Plate IV) and Plate IV itself (page images read; leaf = page + 16), the preface (leaves 13 and 14,
page images: dated "MAY, 1808"), Dalton's table of 1805 (p. 287 of the volume of 1805, printed numbers as ported in code/ch09/units.py section 9),
and the dates of the documents of 1809 and 1810.
Run:  python -X utf8 -I code/ch09/ep99_numbers.py      (add -v to print the values; last line PASS)
Sections: 0 dates, weekdays, intervals, ages, pages; 1 Plate IV: the 17 sums and the number of simple atoms against the headings;
2 the elements that enter the compounds; 3 the rules of p. 214 against the plate; 4 the table of 1805 against 1808, with the bound from the
half units of both printed numbers; 5 the sulphur entries of 1805; 6 p. 220: soda and potash against Davy's range."""
import itertools
import sys
from datetime import date
from fractions import Fraction as F

VERBOSE = "-v" in sys.argv
N = 0
FAILS = []


def chk(label, got, want, tol=0):
    global N
    N += 1
    if isinstance(got, (tuple, list)):
        ok = len(got) == len(want) and all(abs(F(a) - F(b)) <= F(tol) for a, b in zip(got, want))
        if not ok:
            FAILS.append(f"{label}: got {got!r}, want {want!r}")
    elif abs(F(got) - F(want)) > F(tol):
        FAILS.append(f"{label}: got {float(F(got))!r}, want {float(F(want))!r}")


def truth(label, cond):
    global N
    N += 1
    if not cond:
        FAILS.append(label)


def say(*a):
    if VERBOSE:
        print(*a)


def wd(y, m, d):
    return date(y, m, d).strftime("%A")


def add_ym(d, years, months):
    import calendar
    mm = d.month - 1 + months
    y, m = d.year + years + mm // 12, mm % 12 + 1
    return date(y, m, min(d.day, calendar.monthrange(y, m)[1]))


def ymd(d1, d2):
    y = d2.year - d1.year
    if (d2.month, d2.day) < (d1.month, d1.day):
        y -= 1
    months = 0
    while add_ym(d1, y, months + 1) <= d2:
        months += 1
    return y, months, (d2 - add_ym(d1, y, months)).days


def days(d1, d2):
    return (d2 - d1).days


def corners(fn, centers, halves):
    vals = []
    for s in itertools.product([-1, 1], repeat=len(centers)):
        vals.append(fn(*[c + sg * h for c, sg, h in zip(centers, s, halves)]))
    return min(vals), max(vals)


# ---- printed inputs ---------------------------------------------------------------------------------------------------
# Plate IV, p. 219: figures 1 to 20 (name, weight); hydrogen is the unit ("denoted by unity", p. 215)
E1808 = [(1, 'Hydrogen', 1), (2, 'Azote', 5), (3, 'Carbone', 5), (4, 'Oxygen', 7), (5, 'Phosphorus', 9), (6, 'Sulphur', 13), (7, 'Magnesia', 20),
         (8, 'Lime', 23), (9, 'Soda', 28), (10, 'Potash', 42), (11, 'Strontites', 46), (12, 'Barytes', 68), (13, 'Iron', 38), (14, 'Zinc', 56),
         (15, 'Copper', 56), (16, 'Lead', 95), (17, 'Silver', 100), (18, 'Platina', 100), (19, 'Gold', 140), (20, 'Mercury', 167)]
# figures 21 to 37 (name, printed weight, printed composition); the compositions are printed on p. 219
C1808 = [(21, 'Water or steam', 8, {'Oxygen': 1, 'Hydrogen': 1}), (22, 'Ammonia', 6, {'Azote': 1, 'Hydrogen': 1}),
         (23, 'Nitrous gas', 12, {'Azote': 1, 'Oxygen': 1}), (24, 'Olefiant gas', 6, {'Carbone': 1, 'Hydrogen': 1}),
         (25, 'Carbonic oxide', 12, {'Carbone': 1, 'Oxygen': 1}), (26, 'Nitrous oxide', 17, {'Azote': 2, 'Oxygen': 1}),
         (27, 'Nitric acid', 19, {'Azote': 1, 'Oxygen': 2}), (28, 'Carbonic acid', 19, {'Carbone': 1, 'Oxygen': 2}),
         (29, 'Carburetted hydrogen', 7, {'Carbone': 1, 'Hydrogen': 2}), (30, 'Oxynitric acid', 26, {'Azote': 1, 'Oxygen': 3}),
         (31, 'Sulphuric acid', 34, {'Sulphur': 1, 'Oxygen': 3}), (32, 'Sulphuretted hydrogen', 16, {'Sulphur': 1, 'Hydrogen': 3}),
         (33, 'Alcohol', 16, {'Carbone': 3, 'Hydrogen': 1}), (34, 'Nitrous acid', 31, {'Nitric acid': 1, 'Nitrous gas': 1}),
         (35, 'Acetous acid', 26, {'Carbone': 2, 'Water or steam': 2}),
         (36, 'Nitrate of ammonia', 33, {'Nitric acid': 1, 'Ammonia': 1, 'Water or steam': 1}),
         (37, 'Sugar', 35, {'Alcohol': 1, 'Carbonic acid': 1})]
# the headings of the plate, counted on the page image: figures 21-25 Binary, 26-29 Ternary, 30-33 Quaternary,
# 34 Quinquenary, 35 Sextenary, 36-37 Septenary (the heading "Quinquenary & Sextenary" covers 34 and 35)
HEAD = {21: 2, 22: 2, 23: 2, 24: 2, 25: 2, 26: 3, 27: 3, 28: 3, 29: 3, 30: 4, 31: 4, 32: 4, 33: 4, 34: 5, 35: 6, 36: 7, 37: 7}
# table of 1805 (printed numbers, one decimal), matched by name to the plate of 1808
PAIR = [('Hydrogen', 'Hydrogen', '1', 1), ('Azot', 'Azote', '4.2', 5), ('Carbone', 'Carbone', '4.3', 5), ('Oxygen', 'Oxygen', '5.5', 7),
        ('Phosphorus', 'Phosphorus', '7.2', 9), ('Sulphur', 'Sulphur', '14.4', 13), ('Water', 'Water or steam', '6.5', 8),
        ('Ammonia', 'Ammonia', '5.2', 6), ('Nitrous gas', 'Nitrous gas', '9.3', 12), ('Gaseous oxide of carbone', 'Carbonic oxide', '9.8', 12),
        ('Nitrous oxide', 'Nitrous oxide', '13.7', 17), ('Nitric acid', 'Nitric acid', '15.2', 19),
        ('Sulphuretted hydrogen', 'Sulphuretted hydrogen', '15.4', 16), ('Carbonic acid', 'Carbonic acid', '15.3', 19),
        ('Alcohol', 'Alcohol', '15.1', 16), ('Sulphuric acid', 'Sulphuric acid', '25.4', 34),
        ('Carburetted hydrogen from stag. water', 'Carburetted hydrogen', '6.3', 7), ('Olefiant gas', 'Olefiant gas', '5.3', 6)]
W = {n: F(w) for _, n, w in E1808}
for _fig, _n, _w, _c in C1808:
    W[_n] = F(_w)


def atoms(name):
    """number of simple atoms in a compound, expanded down to the elements"""
    for _f, n, _w, comp in C1808:
        if n == name:
            return sum(c * atoms(k) for k, c in comp.items())
    return 1


def elements_of(name):
    for _f, n, _w, comp in C1808:
        if n == name:
            out = {}
            for k, c in comp.items():
                for e, m in elements_of(k).items():
                    out[e] = out.get(e, 0) + c * m
            return out
    return {name: 1}


# ---- §0 dates, weekdays, intervals, ages, pages -------------------------------------------------------------------------
def sec0():
    truth("0 6 Nov. 1805 (the Advertisement of the volume of 1805) is a Wednesday", wd(1805, 11, 6) == "Wednesday")
    truth("0 10 Nov. 1805 (Dalton to his brother: preparing a work for the press) is a Sunday", wd(1805, 11, 10) == "Sunday")
    truth("0 31 Dec. 1808 is a Saturday", wd(1808, 12, 31) == "Saturday")
    truth("0 13 Nov. 1809 is a Monday and 15 Nov. 1809 a Wednesday", (wd(1809, 11, 13), wd(1809, 11, 15)) == ("Monday", "Wednesday"))
    truth("0 11 Dec. 1809 is a Monday", wd(1809, 12, 11) == "Monday")
    truth("0 27 Jan. 1810 is a Saturday", wd(1810, 1, 27) == "Saturday")
    truth("0 5 Sept. 1766 (Dalton's birth by the usual statement, type H) is a Friday", wd(1766, 9, 5) == "Friday")
    chk("0 2 days from Thomson's letter (13 Nov. 1809) to Davy's (15 Nov. 1809)", days(date(1809, 11, 13), date(1809, 11, 15)), 2)
    chk("0 11 Oct. 1809 to 11 Dec. 1809 is 61 days (the present of Berthollet 'about two months ago')", days(date(1809, 10, 11), date(1809, 12, 11)), 61)
    # the 1151 days of the frame run to 31 Dec. 1808; the preface is dated May 1808 with no day
    chk("0 6 Nov. 1805 to 31 Dec. 1808 = 1151 days (to the date of Gay-Lussac's reading, not to the preface)", days(date(1805, 11, 6), date(1808, 12, 31)), 1151)
    chk("0 27 June 1800 to 31 Dec. 1808 = 3109 days", days(date(1800, 6, 27), date(1808, 12, 31)), 3109)
    lo, hi = days(date(1805, 11, 6), date(1808, 5, 1)), days(date(1805, 11, 6), date(1808, 5, 31))
    chk("0 6 Nov. 1805 to the preface (May 1808, no day): from 907 to 937 days", (lo, hi), (907, 937))
    lo2, hi2 = days(date(1800, 6, 27), date(1808, 5, 1)), days(date(1800, 6, 27), date(1808, 5, 31))
    chk("0 27 June 1800 to the preface: from 2865 to 2895 days", (lo2, hi2), (2865, 2895))
    say("0 intervals to the preface", lo, hi, lo2, hi2)
    chk("0 the preface (May 1808) to 13 Nov. 1809: from 531 to 561 days", (days(date(1808, 5, 31), date(1809, 11, 13)), days(date(1808, 5, 1), date(1809, 11, 13))), (531, 561))
    chk("0 31 Dec. 1808 to 13 Nov. 1809 = 317 days", days(date(1808, 12, 31), date(1809, 11, 13)), 317)
    truth("0 Dalton at 31 Dec. 1808 is 42 y 3 m 26 d", ymd(date(1766, 9, 5), date(1808, 12, 31)) == (42, 3, 26))
    a1, a2 = ymd(date(1766, 9, 5), date(1808, 5, 1)), ymd(date(1766, 9, 5), date(1808, 5, 31))
    truth("0 Dalton at the preface (May 1808): 41 y 7 m 26 d on 1 May to 41 y 8 m 26 d on 31 May", (a1, a2) == ((41, 7, 26), (41, 8, 26)))
    say("0 ages at the preface", a1, a2)
    truth("0 23 Dec. 1802 to 1 Oct. 1810 = 7 y 9 m 8 d (the day of Oct. 1810 is not printed: a lower bound)", ymd(date(1802, 12, 23), date(1810, 10, 1)) == (7, 9, 8))
    chk("0 1802 to 1810 is 8 calendar years (Henry's paper of Dec. 1802 to the dedication of Oct. 1810)", 1810 - 1802, 8)
    # pages
    chk("0 leaf = page + 16: p. 213 is leaf 229, p. 219 leaf 235, p. 220 leaf 236", (213 + 16, 219 + 16, 220 + 16), (229, 235, 236))
    chk("0 'atom' first used on p. 49, 164 pages before p. 213", 213 - 49, 164)
    chk("0 the weights are listed on p. 73, 140 pages before p. 213 (OCR)", 213 - 73, 140)
    chk("0 the chapter on synthesis runs pp. 213 to 216, 4 pages, then the explanation of the plates pp. 217 to 220, 4 pages", (216 - 213 + 1, 220 - 217 + 1), (4, 4))
    chk("0 the preface: 'delayed the work nearly a year' and 'another year' to complete; Part II is of 1810: 2 years after 1808", 1810 - 1808, 2)
    chk("0 the lectures of the spring of 1807 to the preface of May 1808: 1 calendar year", 1808 - 1807, 1)


# ---- §1 Plate IV: the 17 sums and the atoms ------------------------------------------------------------------------------
def sec1():
    chk("1 Plate IV: 20 elements (figures 1 to 20)", len(E1808), 20)
    chk("1 Plate IV: 17 compound atoms (figures 21 to 37)", len(C1808), 17)
    w = {n: F(x) for _, n, x in E1808}
    ok = 0
    for fig, n, printed, comp in C1808:
        s = sum(w[k] * c for k, c in comp.items())
        w[n] = F(printed)
        if s == printed:
            ok += 1
        say("1 fig.", fig, n, printed, "=", " + ".join(f"{c}x{w[k]}" for k, c in comp.items()), "=", s)
    chk("1 17 of 17 printed weights equal the sum of the constituents", ok, 17)
    chk("1 the largest weights: gold 140 and mercury 167; the smallest: hydrogen 1", (max(x for _, _, x in E1808), min(x for _, _, x in E1808)), (167, 1))
    truth("1 every printed weight of the plate is a whole number", all(F(x).denominator == 1 for _, _, x in E1808) and all(F(x).denominator == 1 for _, _, x, _c in C1808))
    # the text of p. 215
    for n, x in (('Nitric acid', 19), ('Nitrous oxide', 17), ('Nitrous acid', 31), ('Oxynitric acid', 26), ('Carbonic acid', 19)):
        chk("1 p. 215 text: %s %d equals the plate" % (n, x), w[n], x)
    chk("1 p. 215: the atoms of nitrous gas weigh 5 and 7 and the plate prints 12", w['Azote'] + w['Oxygen'], 12)
    chk("1 p. 215: water 1 : 7 'nearly' and the plate prints 8 = 1 + 7", w['Hydrogen'] + w['Oxygen'], 8)
    chk("1 p. 215: ammonia 1 : 5 'nearly' and the plate prints 6 = 1 + 5", w['Hydrogen'] + w['Azote'], 6)
    chk("1 p. 215: carbonic oxide 'nearly 12' and the plate prints 12", w['Carbone'] + w['Oxygen'], 12)
    # the number of simple atoms against the headings counted on the plate
    for fig, n, printed, comp in C1808:
        chk("1 fig. %d %s: %d simple atoms equal the heading of the plate" % (fig, n, HEAD[fig]), atoms(n), HEAD[fig])
    chk("1 the compounds by heading: binary 5, ternary 4, quaternary 4, quinquenary 1, sextenary 1, septenary 2",
        tuple(sum(1 for f in HEAD if HEAD[f] == k) for k in (2, 3, 4, 5, 6, 7)), (5, 4, 4, 1, 1, 2))
    chk("1 compositions with a compound as a constituent: figures 34, 35, 36, 37 (4 of 17)",
        sum(1 for _f, _n, _x, comp in C1808 if any(k in W and k not in [e for _, e, _ in E1808] for k in comp)), 4)
    chk("1 the weight of an atom of nitrous acid, by the elements: 2 azote + 3 oxygen = 31", 2 * w['Azote'] + 3 * w['Oxygen'], 31)
    chk("1 sugar by the elements: 4 carbone + 1 hydrogen + 2 oxygen = 35", 4 * w['Carbone'] + w['Hydrogen'] + 2 * w['Oxygen'], 35)
    truth("1 sugar by the elements is {Carbone 4, Hydrogen 1, Oxygen 2}", elements_of('Sugar') == {'Carbone': 4, 'Hydrogen': 1, 'Oxygen': 2})


# ---- §2 the elements that enter the compounds ------------------------------------------------------------------------------
def sec2():
    used = set()
    for _f, n, _x, _c in C1808:
        used |= set(elements_of(n))
    truth("2 the 17 compounds contain only hydrogen, azote, carbone, oxygen and sulphur", used == {'Hydrogen', 'Azote', 'Carbone', 'Oxygen', 'Sulphur'})
    chk("2 5 of the 20 elements enter a compound of the plate; 15 do not", (len(used), 20 - len(used)), (5, 15))
    notused = [n for _, n, _ in E1808 if n not in used]
    truth("2 phosphorus, the 2 earths, ... , mercury: 15 names", len(notused) == 15 and 'Phosphorus' in notused and 'Mercury' in notused)
    chk("2 the 17 weights of the compounds are fixed by 5 weights of elements: 1, 5, 5, 7, 13", sorted(W[n] for n in used), [1, 5, 5, 7, 13])
    # hence the 17 sums test only arithmetic: if the 5 element weights are whole numbers, every sum is a whole number
    truth("2 with the 5 element weights as printed, each of the 17 sums is a whole number (so the 17 of 17 cannot test a measurement)",
          all(F(W[n]).denominator == 1 for _f, n, _x, _c in C1808))


# ---- §3 the rules of p. 214 against the plate ---------------------------------------------------------------------------------
def sec3():
    # pairs of simple bodies and the compounds of the plate that contain exactly those two simples with no other (figures 21 to 33)
    pairs = {}
    for fig, n, printed, comp in C1808:
        if all(k in [e for _, e, _ in E1808] for k in comp):
            pairs.setdefault(tuple(sorted(comp)), []).append((fig, HEAD[fig]))
    say("3 pairs", pairs)
    chk("3 the 13 compounds of figures 21 to 33 are of 7 pairs of simples", (sum(len(v) for v in pairs.values()), len(pairs)), (13, 7))
    # rule: k combinations of one pair -> predicted multiset of headings (rules 1 to 4)
    pred = {1: [2], 2: [2, 3], 3: [2, 3, 3], 4: [2, 3, 3, 4]}
    agree = 0
    miss = []
    for pair, lst in sorted(pairs.items()):
        got = sorted(h for _f, h in lst)
        if got == pred[len(lst)]:
            agree += 1
        else:
            miss.append((pair, got, pred[len(lst)]))
    chk("3 rules 1 to 4 give the headings of 4 of the 7 pairs (H-O, H-N, N-O, C-O)", agree, 4)
    truth("3 they do not give carbone-hydrogen (3 compounds: 2, 3, 4 against 2, 3, 3), sulphur-hydrogen and sulphur-oxygen (1 compound each: heading 4 against 2)",
          sorted(m[0] for m in miss) == [('Carbone', 'Hydrogen'), ('Hydrogen', 'Sulphur'), ('Oxygen', 'Sulphur')])
    say("3 misses", miss)
    na = pairs[('Azote', 'Oxygen')]
    truth("3 azote and oxygen: 4 combinations (figures 23, 26, 27, 30), headings 2, 3, 3, 4 as rule 4", sorted(h for _f, h in na) == [2, 3, 3, 4])
    truth("3 by the elements, the 2 ternary ones are 2 azote + 1 oxygen and 1 azote + 2 oxygen", {tuple(sorted(elements_of(n).items())) for _f, n, _x, _c in C1808 if _f in (26, 27)} ==
          {(('Azote', 2), ('Oxygen', 1)), (('Azote', 1), ('Oxygen', 2))})


# ---- §4 1805 against 1808, with the bound from the half units of both printed numbers -----------------------------------------
def sec4():
    chk("4 18 entries are in both tables", len(PAIR), 18)
    for a, b, x, y in PAIR:
        chk("4 plate value of %s is %d" % (b, y), W[b], y)
    changes = {a: F(y) - F(x) for a, b, x, y in PAIR}
    truth("4 17 rise or stay and 1 falls (sulphur, -1.4)", [k for k, v in changes.items() if v < 0] == ['Sulphur'] and changes['Sulphur'] == F("-1.4"))
    truth("4 hydrogen is the only entry that does not change", [k for k, v in changes.items() if v == 0] == ['Hydrogen'])
    chk("4 changes: oxygen +1.5, azot +0.8, carbone +0.7, water +1.5, nitrous gas +2.7, sulphuric acid +8.6",
        [changes[k] for k in ('Oxygen', 'Azot', 'Carbone', 'Water', 'Nitrous gas', 'Sulphuric acid')], [F("1.5"), F("0.8"), F("0.7"), F("1.5"), F("2.7"), F("8.6")])
    ratios = {a: F(y) / F(x) for a, b, x, y in PAIR}
    truth("4 largest ratio 1808/1805: sulphuric acid 1.339; smallest: sulphur 0.903",
          (max(ratios, key=ratios.get), round(float(max(ratios.values())), 3), min(ratios, key=ratios.get), round(float(min(ratios.values())), 3)) == ('Sulphuric acid', 1.339, 'Sulphur', 0.903))
    truth("4 oxygen 1.273, azot 1.190, carbone 1.163, phosphorus 1.250", [round(float(ratios[k]), 3) for k in ('Oxygen', 'Azot', 'Carbone', 'Phosphorus')] == [1.273, 1.190, 1.163, 1.250])
    chk("4 water: 1805 6.5 = 1 + 5.5 and 1808 8 = 1 + 7", (1 + F("5.5"), 1 + 7), (F("6.5"), 8))
    chk("4 oxygen to hydrogen: 1805 11/2 and 1808 7", (F("5.5"), F(7)), (F(11, 2), 7))
    # the bound: x is printed to one decimal (half unit 0.05); y is a whole number (half unit 0.5); hydrogen is the unit, so excluded
    rise = fall = 0
    for a, b, x, y in PAIR:
        if a == 'Hydrogen':
            continue
        lo, hi = corners(lambda yy, xx: yy / xx, [F(y), F(x)], [F("0.5"), F("0.05")])
        if lo > 1:
            rise += 1
        if hi < 1:
            fall += 1
        say("4", a, float(lo), float(F(y) / F(x)), float(hi))
    chk("4 on the half units of both printed numbers, 16 entries rise outside the bound", rise, 16)
    chk("4 on the half units of both printed numbers, 1 entry falls outside the bound (sulphur)", fall, 1)
    lo, hi = corners(lambda yy, xx: yy / xx, [F(7), F("5.5")], [F("0.5"), F("0.05")])
    chk("4 oxygen ratio bound 6.5/5.55 to 7.5/5.45", (lo, hi), (F(13, 2) / F("5.55"), F(15, 2) / F("5.45")))
    truth("4 oxygen ratio bound is 1.171 to 1.376 and contains the quotient 1.273", (round(float(lo), 3), round(float(hi), 3)) == (1.171, 1.376) and lo < ratios['Oxygen'] < hi)
    lo, hi = corners(lambda yy, xx: yy / xx, [F(13), F("14.4")], [F("0.5"), F("0.05")])
    truth("4 sulphur ratio bound is 0.865 to 0.941 and lies below 1", (round(float(lo), 3), round(float(hi), 3)) == (0.865, 0.941) and hi < 1)
    lo, hi = corners(lambda yy, xx: yy / xx, [F(34), F("25.4")], [F("0.5"), F("0.05")])
    truth("4 sulphuric acid ratio bound is 1.316 to 1.361 and contains the quotient 1.339", (round(float(lo), 3), round(float(hi), 3)) == (1.316, 1.361) and lo < F(34) / F("25.4") < hi)
    chk("4 smallest lower end of the ratio bound among the 16 rising entries is above 1 (sulphuretted hydrogen 15.5/15.45)",
        min(corners(lambda yy, xx: yy / xx, [F(y), F(x)], [F("0.5"), F("0.05")])[0] for a, b, x, y in PAIR if a not in ('Hydrogen', 'Sulphur')), F("15.5") / F("15.45"))
    chk("4 only in 1805: phosphuretted hydrogen, ether, sulphureous acid (21 - 18 = 3)", 21 - 18, 3)
    chk("4 only on the plate: 14 elements (20 - 6) and 5 compounds beyond the 12 of the 1805 table that are matched (17 - 12)", (20 - 6, 17 - 12), (14, 5))
    chk("4 the 1805 table has 21 entries: 6 simple bodies and 15 compounds; the 18 matched are 6 and 12", (6 + 15, 6 + 12), (21, 18))
    truth("4 the 1805 weights have one decimal and the 1808 weights are whole numbers", all(F(x).denominator in (1, 2, 5, 10) for _a, _b, x, _y in PAIR) and all(isinstance(y, int) for _a, _b, _x, y in PAIR))


# ---- §5 the sulphur entries of 1805 (exact sums; a reconstruction, not a statement of Dalton) -----------------------------------
def sec5():
    s, o, h = F("14.4"), F("5.5"), F(1)
    chk("5 1805 sulphuric acid 25.4 = sulphur 14.4 + 2 oxygen 11.0", s + 2 * o, F("25.4"))
    chk("5 1805 sulphureous acid 19.9 = sulphur 14.4 + 1 oxygen 5.5", s + o, F("19.9"))
    chk("5 1805 sulphuretted hydrogen 15.4 = sulphur 14.4 + 1 hydrogen", s + h, F("15.4"))
    chk("5 1808 sulphuric acid 34 = sulphur 13 + 3 oxygen 21", F(13) + 3 * 7, 34)
    chk("5 1808 sulphuretted hydrogen 16 = sulphur 13 + 3 hydrogen", F(13) + 3, 16)
    chk("5 the 1805 sulphuric acid sum with the composition of 1808 is 14.4 + 16.5 = 30.9 (printed 25.4; difference 5.5)", s + 3 * o, F("30.9"))
    chk("5 the 1805 sulphuretted hydrogen sum with the composition of 1808 is 14.4 + 3 = 17.4 (printed 15.4; difference 2.0)", s + 3 * h, F("17.4"))


# ---- §6 p. 220: soda and potash, Davy's range --------------------------------------------------------------------------------------
def sec6():
    chk("6 soda: 28 = 21 + 7", F(21) + 7, 28)
    chk("6 potash: 42 = 35 + 7", F(35) + 7, 42)
    chk("6 oxygen in soda 7/28 = 25 per cent and metal 21/28 = 75 per cent", (F(7, 28) * 100, F(21, 28) * 100), (25, 75))
    chk("6 oxygen in potash 7/42 = 16.667 per cent; printed 16.7 is inside half of its last unit (0.05)", F(7, 42) * 100, F("16.7"), F("0.05"))
    chk("6 metal in potash 35/42 = 83.333 per cent; printed 83.3 is inside half of its last unit (0.05)", F(35, 42) * 100, F("83.3"), F("0.05"))
    chk("6 the two printed shares of potash add to 100", F("83.3") + F("16.7"), 100)
    # the bound of the oxygen share from the half units of the printed 7 and 28 (and of 35 and 42)
    lo, hi = corners(lambda o, t: 100 * o / t, [F(7), F(28)], [F("0.5"), F("0.5")])
    truth("6 soda: oxygen share 22.81 to 27.27 per cent from the half units of 7 and 28", (round(float(lo), 2), round(float(hi), 2)) == (22.81, 27.27))
    lo2, hi2 = corners(lambda o, t: 100 * o / t, [F(7), F(42)], [F("0.5"), F("0.5")])
    truth("6 potash: oxygen share 15.29 to 18.07 per cent from the half units of 7 and 42", (round(float(lo2), 2), round(float(hi2), 2)) == (15.29, 18.07))
    # Davy as quoted on p. 220 (page image, crop of the line): potash largest 17, soda largest 26; smallest 13 and 19; parts in 100
    dsoda, dpot = (F(19), F(26)), (F(13), F(17))
    chk("6 Dalton's 25 for soda is inside Davy's range 19 to 26 (and inside the range widened by the half unit 0.5)", int(dsoda[0] - F("0.5") <= 25 <= dsoda[1] + F("0.5")), 1)
    chk("6 Dalton's 16.7 for potash is inside Davy's range 13 to 17", int(dpot[0] <= F("16.7") <= dpot[1]), 1)
    truth("6 the two bounds for soda overlap", lo <= dsoda[1] + F("0.5") and dsoda[0] - F("0.5") <= hi)
    # a sensitivity, not a bound: the reading '20' of the largest soda figure (the OCR text) would put Dalton's 25 outside
    chk("6 sensitivity: if Davy's largest soda figure were 20, Dalton's 25 would be 4.5 above it even after the half unit 0.5 (outside)", F(25) - (F(20) + F("0.5")), F("4.5"))
    chk("6 Davy's range for soda is 7 parts wide (26 - 19) and for potash 4 parts wide (17 - 13)", (dsoda[1] - dsoda[0], dpot[1] - dpot[0]), (7, 4))


def main():
    for f in (sec0, sec1, sec2, sec3, sec4, sec5, sec6):
        f()
    print(N, "checks")
    if FAILS:
        for x in FAILS:
            print("FAIL", x)
        sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
