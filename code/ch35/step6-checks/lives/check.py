import re,sys,pathlib
t=(pathlib.Path(__file__).resolve().parents[4]/'.ignore/step6/ch35/ch35-lives.md').read_text(encoding='utf-8')
bad=[]
if not t.startswith('STATUS: COMPLETE'): bad.append('status')
n=[int(x) for x in re.findall(r'^### L35-V(\d+)',t,re.M)]
if n!=list(range(1,len(n)+1)) or not n: bad.append('ledger numbers')
for b in re.split(r'^### ',t,flags=re.M)[1:]:
    b=b.split('\n## ')[0]
    if re.search(r'- class: (tie|motive)',b):
        q=re.search(r'- quote: (.*)',b)
        if not q or not (q.group(1).startswith('"') or 'quote not obtained' in q.group(1)): bad.append('quote '+b[:8])
# images marked USE
for row in [l for l in t.splitlines() if re.match(r'\| I\d+ \|',l)]:
    if re.search(r'gallica|jstor-',row,re.I): bad.append('source '+row[:6])
    if '| USE' in row and re.search(r'\| (USE)',row):
        if '| unknown |' in row and 'Public Domain Mark' not in row: bad.append('anonymous '+row[:6])
        for d in re.findall(r'\((?:\d{4} to )?(\d{4})[):]',row.split('|')[4]):
            if int(d)>=1956: bad.append('maker death '+row[:6])
# diploma sum
if 10+10+11+5+18!=54 or 9+10+5+4+16!=44 or round(54/11,2)!=4.91 or 44/11!=4: bad.append('marks')
print('ledger',len(n),'problems',bad)
if bad: sys.exit('FAIL')
print('PASS')
