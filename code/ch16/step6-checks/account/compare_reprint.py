# Compare Tables I and II of the first printing (table1.csv, table2.csv: IMG) with the OCR of the reprint of 1882
# (Thomson, Math. and Phys. Papers vol. 1, Art. XLI, archive.org mathematicalphys01kelv; OCR file k01.txt in the scratch folder).
# The OCR prints the raised point as "-" (4-960) and orders the values by column, not by row: compare as sets of values.
import re, csv, os
from collections import Counter
here=os.path.dirname(os.path.abspath(__file__))
ocr=(__import__('os').path.expanduser('~') + r'/AppData/Local/Temp/claude/s/ch16/account/k01.txt')
L=open(ocr,encoding='utf-8').read().split('\n')
def vals(a,b):
    txt='\n'.join(L[a-1:b])
    return [round(float(x.replace('-','.')),3) for x in re.findall(r'(?<![\d.])(\d{1,3}-\d{3})(?![\d])',txt)]
def load(f,c): return [round(float(r[c]),3) for r in csv.DictReader(open(os.path.join(here,f)))]
for name,(a,b),T,lo in [('Table I',(9743,10692),load('table1.csv','mu'),0),('Table II',(10699,11990),load('table2.csv','value'),4.9)]:
    v=[x for x in vals(a,b) if x>=lo]; cv=Counter(v); ct=Counter(T)
    extra=cv-ct; missing=ct-cv
    print(name,"OCR values:",len(v),"; first printing values:",len(T))
    print("  OCR values not in the first printing (OCR error or changed digit):",sorted(extra.elements()))
    print("  first-printing values not read in the OCR:",len(list(missing.elements())),sorted(missing.elements())[:60])
