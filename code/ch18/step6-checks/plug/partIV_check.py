"""Part IV (Phil. Trans. 152 (1862) pp. 579-589; read on the image: pp. 579, 586, 587, 589) and Part III (1860) head.
1. The printed 'Theoretical cooling effect' = 0.92 (273.7/t)^2 (air) and 4.64 (273.7/t)^2 (carbonic acid), p. 587.
2. The numbers of Part II quoted in Part IV p. 579 against Part II p. 336 table (carbonic acid: cooling 5.049 for 60.601 lb).
3. 100 inches of mercury in lb per square inch with the print's factor .299218/2114.
Prints PASS last; FLAG where printed - recomputed > 0.015 (last printed digit +-1)."""
import datetime as dt

flag = 0
air = [(0, .92, .92), (7.1, .88, .87), (39.5, .75, .70), (92.8, .51, .51)]
co2 = [(0, 4.64, 4.64), (7.4, 4.37, 4.4), (35.6, 3.41, 3.63), (54.0, 2.95, 3.23), (93.5, 2.16, 2.57), (97.5, 2.14, 2.52)]
for name, c0, rows in (("air", .92, air), ("CO2", 4.64, co2)):
    for t, act, th in rows:
        calc = c0 * (273.7 / (273.7 + t)) ** 2
        ok = abs(calc - th) <= 0.015
        flag += 0 if ok else 1
        print("%-3s t=%5.1f printed theoretical %.2f recomputed %.3f actual %.2f (actual - theory %+.2f) %s" % (name, t, th, calc, act, act - th, "ok" if ok else "FLAG"))
# the print's remark: 'law ... very closely' for air, 'deviation' for carbonic acid: actual - theory at 97.5 C
# conversion factor of p. 587: .299218/2114 ; 100 in Hg in lb per square foot
f = 0.299218 / 2114
print("100 inches of mercury = %.1f lb per square foot = %.2f lb per square inch (from 29.9218 in = 2114 lb/ft^2)" % (1 / f, 1 / f / 144))
# Part II numbers quoted in Part IV p. 579
print("CO2 at 12.844: 5.049/60.601 = %.4f (Part IV prints .0833)" % (5.049 / 60.601))
r = 3.586 / 74.938
print("CO2 at 91.516: 3.586/74.938 = %.4f (Part IV prints .0474 at 91.52)" % r)
if abs(r - 0.0474) > 0.0001:
    flag += 1
    print("FLAG Part IV's .0474 differs from the recomputed %.4f by %.4f" % (r, r - 0.0474))
print("air Part II mean .0176 per lb/in^2 at 17.125; the formula of p. 587 at 17.125 in per 100 in Hg: %.3f -> per lb/in^2 %.4f" % (
    .92 * (273.7 / (273.7 + 17.125)) ** 2, .92 * (273.7 / (273.7 + 17.125)) ** 2 / (1 / f / 144)))
# dates
for y, m, d in ((1860, 6, 21), (1862, 6, 19), (1853, 6, 16)):
    print(dt.date(y, m, d).isoformat(), dt.date(y, m, d).strftime("%a"))
assert dt.date(1860, 6, 21).weekday() == 3 and dt.date(1862, 6, 19).weekday() == 3
print("FLAGS:", flag)
print("PASS")
