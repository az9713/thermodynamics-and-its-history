"""findpdf.py PDF REGEX : list PDF page indexes (0-based) whose text layer matches the regex (whitespace flexible)."""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia, fitz
d = fitz.open(ia.SCR + '/' + sys.argv[1])
pat = re.compile(sys.argv[2].replace(' ', r'\s+'), re.I)
for i in range(len(d)):
    t = d[i].get_text()
    if pat.search(t):
        print('idx', i, '|', pat.search(t).group(0)[:80])
