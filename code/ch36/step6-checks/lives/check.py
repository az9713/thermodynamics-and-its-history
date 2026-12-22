import re,datetime,pathlib
t=pathlib.Path(__file__).resolve().parents[4].joinpath('.ignore/step6/ch36/ch36-lives.md').read_text(encoding='utf-8')
assert t.startswith('STATUS: COMPLETE')
ids=[int(x) for x in re.findall(r'^### L36-V(\d+)',t,re.M)]
assert ids==list(range(1,len(ids)+1)),ids
for b in t.split('### L36-V')[1:]:
    for k in ('- claim:','- class:','- source:','- type:','- quote:','- translation:','- edition opened:','- limits:'): assert k in b,(b[:3],k)
# weekday marks parsed from the report
M=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
found=re.findall(r'(\d{1,2}) (%s)[a-z]* (\d{4}) \((Mon|Tue|Wed|Thu|Fri|Sat|Sun)[a-z]*\.?\)'%'|'.join(M),t)
assert len(found)>=8,len(found)
for d,m,y,w in found:
    assert datetime.date(int(y),M.index(m)+1,int(d)).strftime('%a')==w,(d,m,y,w)
# each image row marked USE: a maker death year in the row, more than 70 years before 2026
use=[l for l in t.splitlines() if re.match(r'\| I\d+ \|',l) and re.search(r'\| USE',l)]
for l in use:
    years=[int(y) for y in re.findall(r'\(d\. (\d{4})',l)]
    assert years and all(y+70<2026 for y in years),l[:80]
print(len(ids),'entries;',len(found),'weekdays;',len(use),'USE rows');print('PASS')
