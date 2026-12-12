# Recompute the table of Petit and Dulong 1819, p. 403 (Annales de chimie et de physique, tome 10)
# Data copied from the page image (leaf 407 of IA s3id13207780). Exact fractions.
from fractions import Fraction as F
rows = [
 ("Bismuth", "0.0288", "13.30", "0.3830"),
 ("Plomb",   "0.0293", "12.95", "0.3794"),
 ("Or",      "0.0298", "12.43", "0.3704"),
 ("Platine", "0.0314", "11.16", "0.3740"),
 ("Etain",   "0.0514", "7.35",  "0.3779"),
 ("Argent",  "0.0557", "6.75",  "0.3759"),
 ("Zinc",    "0.0927", "4.03",  "0.3736"),
 ("Tellure", "0.0912", "4.03",  "0.3675"),
 ("Cuivre",  "0.0949", "3.957", "0.3755"),
 ("Nickel",  "0.1035", "3.69",  "0.3819"),
 ("Fer",     "0.1100", "3.392", "0.3731"),
 ("Cobalt",  "0.1498", "2.46",  "0.3685"),
 ("Soufre",  "0.1880", "2.011", "0.3780"),
]
# step 5 text (EVIDENCE.md line 2974), for the comparison of the 39 numbers
step5 = {
 "Bismuth": ("0.0288","13.30","0.3830"), "Plomb": ("0.0293","12.95","0.3794"),
 "Or": ("0.0298","12.43","0.3704"), "Platine": ("0.0314","11.16","0.3740"),
 "Etain": ("0.0514","7.35","0.3779"), "Argent": ("0.0557","6.75","0.3759"),
 "Zinc": ("0.0927","4.03","0.3736"), "Tellure": ("0.0912","4.03","0.3675"),
 "Cuivre": ("0.0949","3.957","0.3755"), "Nickel": ("0.1035","3.69","0.3819"),
 "Fer": ("0.1100","3.392","0.3731"), "Cobalt": ("0.1498","2.46","0.3685"),
 "Soufre": ("0.1880","2.011","0.3780")}
nd = 0
for r in rows:
    for a, b in zip(r[1:], step5[r[0]]):
        if a != b:
            nd += 1
            print("differs", r[0], a, b)
print("numbers compared with step 5 text:", 39, "differences:", nd)

prods = []
print("%-8s %7s %6s %8s %10s %8s %7s" % ("row","c","w","printed","c*w","diff4","dev%"))
for n, c, w, p in rows:
    c, w, p = F(c), F(w), F(p)
    prods.append(p)
mean = sum(prods) / len(prods)
print("mean of the 13 printed products:", float(mean))
w1 = w2 = 0
flags = 0
devs = []
for n, c, w, p in rows:
    c, w, p = F(c), F(w), F(p)
    cw = c * w
    # rounded to 4 decimals
    cw4 = F(round(cw * 10000), 10000)
    diff = p - cw4
    dev = float((p - mean) / mean * 100)
    devs.append((n, dev))
    flag = ""
    if abs(diff) >= F(1, 10000):
        flag = "FLAG(product differs from c*w in last printed digit or more)"
        flags += 1
    print("%-8s %7s %6s %8s %10.6f %8s %+7.3f %s" % (n, float(c), float(w), float(p), float(cw), float(diff), dev, flag))
    if abs(dev) <= 1: w1 += 1
    if abs(dev) <= 2: w2 += 1
print("max product", float(max(prods)), [r[0] for r in rows if F(r[3]) == max(prods)])
print("min product", float(min(prods)), [r[0] for r in rows if F(r[3]) == min(prods)])
print("rows within 1 percent of mean:", w1, " within 2 percent:", w2)
print("max |dev| %:", max(abs(d) for _, d in devs), [n for n, d in devs if abs(d) == max(abs(x) for _, x in devs)])
print("rows whose printed product differs from c*w (4 decimals):", flags)
others = [abs(d) for n, d in devs if n not in ("Tellure", "Cobalt")]
for n, d in devs:
    if n in ("Tellure", "Cobalt"):
        s = "FLAG" if abs(d) > max(others) else "not larger than max of other 11"
        print("%s dev %+.3f%%; max |dev| of the other 11 rows %.3f%% -> %s" % (n, d, max(others), s))
# spread
print("max/min of products: %.5f" % float(max(prods) / min(prods)))
print("(max-min)/mean percent: %.3f" % float((max(prods) - min(prods)) / mean * 100))
# Authors say 'exactement'; no precision stated for specific heats except thermometer 1/200 degree
FLAG1 = [n for n, d in devs if abs(d) > 1]
print("FLAG: 'exactement' (p. 405) against rows with |dev| > 1 percent (authors state no precision for the products):", FLAG1)
# zinc and tellurium share weight 4.03
z = F("0.0927"); t = F("0.0912")
print("zinc/tellurium specific heats, same weight 4.03: ratio %.4f ; difference %.2f percent of zinc" % (float(z / t), float((z - t) / z * 100)))
# ratio bismuth weight to sulphur weight
print("weight ratios bismuth/sulphur: %.3f" % float(F("13.30") / F("2.011")))

# ---- three readings of the platinum row (the printed product does not follow from the printed c and w) ----
def stats(label, plist):
    m = sum(plist) / len(plist)
    ds = [float((p - m) / m * 100) for p in plist]
    names = [r[0] for r in rows if r[0] in keep] if label == "excluded" else None
    print("%-36s n=%d mean=%.5f max=%.4f min=%.4f spread(max-min)/mean=%.3f%%" % (
        label, len(plist), float(m), float(max(plist)), float(min(plist)), float((max(plist) - min(plist)) / m * 100)))
    return m, ds
allp = [F(r[3]) for r in rows]
print("--- reading A: platinum product as printed (0.3740) ---")
mA, dA = stats("A: printed products (13 rows)", allp)
order = sorted(zip([r[0] for r in rows], dA), key=lambda x: -abs(x[1]))
print("   largest |dev|:", [(n, round(d, 3)) for n, d in order[:3]])
print("   within 1%%: %d, within 2%%: %d" % (sum(abs(d) <= 1 for d in dA), sum(abs(d) <= 2 for d in dA)))
print("--- reading B: platinum product replaced by c x w = 0.350424 ---")
pB = [F(r[3]) if r[0] != "Platine" else F("0.0314") * F("11.16") for r in rows]
mB, dB = stats("B: platinum as c x w", pB)
order = sorted(zip([r[0] for r in rows], dB), key=lambda x: -abs(x[1]))
print("   largest |dev|:", [(n, round(d, 3)) for n, d in order[:3]])
print("   within 1%%: %d, within 2%%: %d" % (sum(abs(d) <= 1 for d in dB), sum(abs(d) <= 2 for d in dB)))
print("--- reading C: platinum row excluded (12 rows) ---")
keep = [r[0] for r in rows if r[0] != "Platine"]
pC = [F(r[3]) for r in rows if r[0] != "Platine"]
mC, dC = stats("C: platinum excluded", pC)
order = sorted(zip(keep, dC), key=lambda x: -abs(x[1]))
print("   largest |dev|:", [(n, round(d, 3)) for n, d in order[:3]])
print("   within 1%%: %d, within 2%%: %d" % (sum(abs(d) <= 1 for d in dC), sum(abs(d) <= 2 for d in dC)))
# rounding behaviour of the other differing rows: printed product against c x w (exact) for tin, silver, sulphur
for n in ("Etain", "Argent", "Soufre"):
    r = [x for x in rows if x[0] == n][0]
    cw = F(r[1]) * F(r[2]); p = F(r[3])
    print("%s: c x w = %.6f ; printed %s ; truncation %s ; rounding %s" % (n, float(cw), r[3],
          "%.4f" % (int(cw * 10000) / 10000), "%.4f" % (round(cw * 10000) / 10000)))
print("PASS")
