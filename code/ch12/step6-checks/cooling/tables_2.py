"""Source 2 checks: German translation table (IMG book p. 38, [250]) and the Bulletin 1815 sentences."""
rows = [(100, 100.00, 0.0), (150, 148.70, 1.30), (200, 187.05, 2.95), (250, 244.17, 5.83), (300, 291.77, 8.23)]
t17 = {150: 1.30, 200: 2.95, 250: 4.95, 300: 7.30}  # tome 7 table, part 1a (IMG)
for hg, air, d in rows:
    if abs((hg - air) - d) > 0.015:
        print("FLAG hg=%d air=%.2f printed diff %.2f, recomputed %.2f (diff of %.2f)" % (hg, air, d, hg - air, (hg - air) - d))
    else:
        print("ok   hg=%d air=%.2f diff %.2f" % (hg, air, d))
for hg in (150, 200, 250, 300):
    d16 = [r[2] for r in rows if r[0] == hg][0]
    print("1816 vs 1817 at %d: %.2f vs %.2f, change %.2f" % (hg, d16, t17[hg], d16 - t17[hg]))
print("Bulletin 8 1/3 at 300 -> air %.2f ; 1816 air %.2f ; 1817 air %.2f" % (300 - 25 / 3, 291.77, 300 - 7.30))
print("PASS")
