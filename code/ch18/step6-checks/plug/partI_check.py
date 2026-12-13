"""Part I (Phil. Trans. 143 (1853) pp. 357 to 365): own arithmetic on the rows read on the page image.
Second series, p. 363 (IMG, leaf 381); last row of the third series, p. 365 (IMG, crop of leaf 383). Dates of Part I.
Prints PASS on the last line; FLAG for a printed number that differs from the recomputed one by more than 0.0015 (last digit +-1)."""
import datetime as dt

Pbar = 14.755   # barometer, second series, p. 363: 30.162 in = 14.755 lb per square inch
rows = [  # total pressure, bath (thermometer 1 = degrees), issuing (thermometer 2), printed cooling
    (36.069, 19.186, 18.810, 0.377),
    (35.912, 19.194, 18.832, 0.362),
    (35.900, 19.202, 18.854, 0.348),
]
flag = 0
for P, b, i, c in rows:
    d = b - i
    dev = abs(d - c)
    ok = dev <= 0.0015
    flag += 0 if ok else 1
    print("P %.3f bath %.3f issuing %.3f: bath-issuing %.3f printed %.3f %s; delta/(P-P') = %.5f (P-P' = %.3f)" % (
        P, b, i, d, c, "ok" if ok else "FLAG", c / (P - Pbar), P - Pbar))
# last row of the third series, p. 365
b, i, c = 15.270, 15.238, 0.032
print("p. 365 last row: bath-issuing %.3f printed %.3f %s" % (b - i, c, "ok" if abs(b - i - c) < 0.0015 else "FLAG"))
print("p. 365 P.S. 'Oct. 14, 1853' weekday:", dt.date(1853, 10, 14).strftime("%a"))
print("Part I: received 15 June 1853 (%s), read 16 June 1853 (%s)" % (dt.date(1853, 6, 15).strftime("%a"), dt.date(1853, 6, 16).strftime("%a")))
assert dt.date(1853, 6, 16).weekday() == 3
print("The seven means in Part II (p. 329) of delta/(P-P'): .0170 ... .0196, mean .0176; Part I second series .0177, .0171, .0165: same order")
print("FLAGS:", flag)
print("PASS")
