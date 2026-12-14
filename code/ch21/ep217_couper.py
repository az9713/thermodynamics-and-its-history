"""Episode 21.7: Couper's note of 14 June 1858, Kekule's reply, the later accounts, and a check of the counts.

Printed numbers were read on page images: Comptes rendus 46 pp. 1157, 1158 (and pp. 1159, 1160 for the
formulae), Comptes rendus 47 pp. 378, 379, 380 (archive.org items comptesrendusheb46acad and
comptesrendusheb47acad); Annales de chimie et de physique 3e serie 53 pp. 469, 473, 477, 478, 479, 483
(archive.org item s696id13664690); Wurtz, Histoire des doctrines chimiques (1869) pp. 214, 215, 225
(archive.org item histoiredesdoctr00wurt). Phil. Mag. 4th series 16 pp. 104 to 116 and 478 to 480: OCR only.
Run:  python -X utf8 code/ch21/ep217_couper.py   (prints PASS at the end)
"""
import datetime as dt
import itertools

N = [0]


def chk(msg, cond):
    N[0] += 1
    if not cond:
        raise SystemExit("FAIL: " + msg)


D = dt.date
iv = lambda a, b: (b - a).days
WD = lambda d: d.strftime("%a")

# ---- section 1: dates (New Style) -------------------------------------------------------------------
sunto = D(1858, 3, 12)       # letter of Cannizzaro (episode 21.1)
mar58 = D(1858, 3, 16)       # date line of Kekule's second paper (episode 21.6)
may58 = D(1858, 5, 19)       # day of publication, in Kekule's words (CR 47 p. 378, IMG)
jun58 = D(1858, 6, 14)       # seance of the note (CR 46 p. 1123 head, p. 1157; CR 47 p. 378)
aug14 = D(1858, 8, 14)       # date of the paper of Clausius (episode 21.5)
aug30 = D(1858, 8, 30)       # seance of the reply (CR 47 index heading, OCR; see note 21.368)
born = D(1831, 3, 31)        # Couper (SEC)
died = D(1892, 3, 11)        # Couper (SEC)
lieben = D(1906, 3, 29)      # letter of Lieben, as printed by Anschutz 1909 (SEC)
ladenburg = D(1906, 5, 12)   # letter of Ladenburg, as printed by Anschutz 1909 (SEC)
speech = D(1890, 3, 11)      # Kekule's speech (SEC)

for d, w in ((sunto, "Fri"), (mar58, "Tue"), (may58, "Wed"), (jun58, "Mon"), (aug14, "Sat"),
             (aug30, "Mon"), (born, "Thu"), (died, "Fri"), (lieben, "Thu"), (ladenburg, "Sat"),
             (speech, "Tue")):
    chk("weekday of %s is %s" % (d, w), WD(d) == w)
chk("letter to note: 94 days", iv(sunto, jun58) == 94)
chk("date line of 16 Mar to note: 90 days", iv(mar58, jun58) == 90)
chk("19 May to note: 26 days", iv(may58, jun58) == 26)
chk("note to 14 Aug: 61 days", iv(jun58, aug14) == 61)
chk("note to reply: 77 days", iv(jun58, aug30) == 77)
chk("date line of 16 Mar to reply: 167 days", iv(mar58, aug30) == 167)
chk("19 May to reply: 103 days", iv(may58, aug30) == 103)
chk("birth to death: 22261 days", iv(born, died) == 22261)
chk("birth to death: 60 years 346 days",
    D(1891, 3, 31) - born == dt.timedelta(days=60 * 365 + 15) and iv(D(1891, 3, 31), died) == 346)
chk("age at the note: 27 years 75 days", D(1858, 3, 31) - D(1831, 3, 31) == dt.timedelta(days=27 * 365 + 7)
    and iv(D(1858, 3, 31), jun58) == 75)
chk("note to Lieben's letter: 17 454 days", iv(jun58, lieben) == 17454)
chk("note to Ladenburg's letter: 17 498 days", iv(jun58, ladenburg) == 17498)
chk("note to Lieben's letter is 48 years less 77 days (47 years 288 days)",
    D(1906, 6, 14) - jun58 == dt.timedelta(days=48 * 365 + 11) and iv(lieben, D(1906, 6, 14)) == 77)
chk("note to the speech of 1890: 11 593 days", iv(jun58, speech) == 11593)
chk("note to the first session of Karlsruhe, Mon. 3 Sept. 1860: 812 days", iv(jun58, D(1860, 9, 3)) == 812
    and WD(D(1860, 9, 3)) == "Mon")
chk("1858 to 1869 is 11 years", 1869 - 1858 == 11)
chk("1906 minus 1858 is 48 years", 1906 - 1858 == 48)

# ---- section 2: the weights of the note (equivalents 12 and 8) and the same compounds at O = 16 ----------
C, O_couper, O_kekule = 12, 8, 16
chk("CO2 of the note: 12 + 2 x 8 = 28", C + 2 * O_couper == 28)
chk("CO4 of the note: 12 + 4 x 8 = 44", C + 4 * O_couper == 44)
chk("carbonic oxide at O = 16: 12 + 16 = 28", C + 1 * O_kekule == 28)
chk("carbonic acid at O = 16: 12 + 2 x 16 = 44", C + 2 * O_kekule == 44)
chk("one atom at O = 8 is half of one at O = 16", 2 * O_couper == O_kekule)

# ---- section 3: Couper's two types, counted with M a monovalent element ------------------------------------
# first type: n C M4 - m M2 with m < n; second type: n C M4 + m C M2 with n allowed to be 0.
def units_first(n, m):
    assert 0 <= m < n
    return 4 * n - 2 * m


def units_second(n, m):
    return 4 * n + 2 * m


for n in range(1, 13):
    chk("chain value m = n-1 gives 2n+2 (n=%d)" % n, units_first(n, n - 1) == n * (4 - 2) + 2 == 2 * n + 2)
    chk("second type with n = 0 and m = n gives 2n (n=%d)" % n, units_second(0, n) == 2 * n)

# the series printed on p. 479 of the Annales, in the print's own notation C = 6 (so C2 is one atom at C = 12)
series = [("C2O2", "C2O4"), ("C4H4", "C4H6"), ("C6H6", "C6H8"), ("C8H8", "C8H10")]
hyd = [(4, 6), (6, 8), (8, 10)]            # the H counts of the three hydrocarbon pairs
for (c_sub, (lo, hi)) in zip((4, 6, 8), hyd):
    k = c_sub // 2                        # atoms of carbon at C = 12
    chk("pair C%dH%d / C%dH%d: lower = 2k" % (c_sub, lo, c_sub, hi), lo == 2 * k)
    chk("same pair: higher = 2k+2 = first type with m = k-1", hi == 2 * k + 2 == units_first(k, k - 1))
    chk("same pair: lower = second type, n = 0, m = k", lo == units_second(0, k))
    chk("the two members differ by 2", hi - lo == 2)
# oxygen pair C2O2 / C2O4: one atom of carbon at C = 12; the numbers of oxygen atoms (equivalent 8) differ by 2
chk("C2O2 / C2O4: oxygen counts 2 and 4, difference 2", 4 - 2 == 2)
# ethane and ethylene at n = 2, the two printed members: C4H6 and C4H4
chk("n = 2: higher member has 6 H, lower has 4 H", units_first(2, 1) == 6 and units_second(0, 2) == 4)

# the reply's formula: C_n H_{n(a-2)+2}; the digit a is 4 in the reading of episode 21.6, 21.325
def kek(n, a):
    return n * (a - 2) + 2


for n in range(1, 13):
    chk("with a = 4 the reply's count equals Couper's at m = n-1 (n=%d)" % n, kek(n, 4) == units_first(n, n - 1))
chk("with a = 1 the count would be 2 - n, and for n = 2 it is 0", kek(2, 1) == 0 and kek(3, 1) == -1)
chk("with a = 1 the count is not 2n+2 for any n of 1 to 12", all(kek(n, 1) != 2 * n + 2 for n in range(1, 13)))

# ---- section 4: a check on all forests of 2 to 6 atoms of carbon, one unit of M per free unit --------------
def forests(n):
    """All acyclic edge sets on n labelled vertices with every degree at most 4; yield (edges, free units)."""
    pairs = list(itertools.combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        edges = [pairs[i] for i in range(len(pairs)) if mask >> i & 1]
        deg = [0] * n
        parent = list(range(n))

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ok = True
        for a, b in edges:
            ra, rb = find(a), find(b)
            if ra == rb:
                ok = False
                break
            parent[ra] = rb
            deg[a] += 1
            deg[b] += 1
        if ok and max(deg) <= 4:
            yield len(edges), sum(4 - d for d in deg)


for n in range(2, 7):
    seen = {}
    for links, free in forests(n):
        chk("free units = 4n - 2 links (n=%d, links=%d)" % (n, links), free == 4 * n - 2 * links)
        seen[links] = seen.get(links, 0) + 1
        if links == n - 1:
            chk("a tree of %d atoms has %d free units" % (n, 2 * n + 2), free == 2 * n + 2)
    chk("every number of links 0 to n-1 occurs (n=%d)" % n, sorted(seen) == list(range(n)))
    if n == 5:
        chk("labelled trees of 5 atoms: 5**3 = 125 (Cayley), none has a degree above 4", seen[4] == 125)

# ---- section 5: the counts of the prints, by hand ---------------------------------------------------------------
chk("the note has 4 printed pages, pp. 1157 to 1160", 1160 - 1157 + 1 == 4)
chk("the long paper is pp. 469 to 489: 21 pages", 489 - 469 + 1 == 21)
chk("the English print is pp. 104 to 116: 13 pages", 116 - 104 + 1 == 13)
chk("the reply is pp. 378 to 380: 3 pages", 380 - 378 + 1 == 3)
chk("leaf = page + 6 for Comptes rendus 46: p. 1157 is leaf 1163", 1157 + 6 == 1163)
chk("leaf = page + 10 for the Annales: p. 477 is leaf 487, p. 483 is leaf 493", 477 + 10 == 487 and 483 + 10 == 493)
chk("Wurtz 1869: leaf = page + 14: p. 215 is leaf 229, p. 225 is leaf 239", 215 + 14 == 229 and 225 + 14 == 239)

print("PASS (%d checks)" % N[0])
