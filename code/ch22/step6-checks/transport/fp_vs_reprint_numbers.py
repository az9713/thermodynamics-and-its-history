"""fp_vs_reprint_numbers.py: numbers with 3 or more digits in the OCR of first printing pp. 49-88 against the reprint pp. 26-78; prints the numbers that occur in one text only (OCR noise is likely: check on the image)."""
import re
from collections import Counter
R = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/scientificpapers02maxwuoft/leaf%03d.txt")
F = (__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch22trans/philosophicaltra1571roya/leaf%03d.txt")
def nums(fmt, first, last, off):
    c = Counter(); where = {}
    for p in range(first, last + 1):
        t = open(fmt % (p + off), encoding="utf-8").read()
        for m in re.findall(r"\d[\d,\.\u00b7]*\d", t):
            if len(re.sub(r"\D", "", m)) >= 3:
                c[m] += 1; where.setdefault(m, p)
    return c, where
a, wa = nums(F, 49, 88, 29)
b, wb = nums(R, 26, 78, 11)
print("only in the first printing (word: first-printing page):")
print(sorted((k, wa[k]) for k in a if k not in b)[:120])
print("only in the reprint (word: reprint page):")
print(sorted((k, wb[k]) for k in b if k not in a)[:120])
print("PASS")
