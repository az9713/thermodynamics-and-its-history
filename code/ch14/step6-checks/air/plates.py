# Which leaves of BHL mmoiresdelacad21memo are plates (little OCR text) in 49-365 and near the end; plate citations in the text
import json,re
T=json.load(open((__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch14/air/leaves.json'),encoding='utf-8'))
print('sparse leaves 49-365 (<250 chars):',[(i+1,len(t)) for i,t in enumerate(T) if 49<=i+1<=365 and len(t)<250])
print('sparse leaves 366-824 (<120 chars):',[(i+1,len(t)) for i,t in enumerate(T) if i+1>365 and len(t)<120][:60])
for i,t in enumerate(T):
    if re.search(r'PLANCHE|Planche',t) and (49<=i+1<=365 or i+1>780): print('PLANCHE on leaf',i+1,'|',re.sub(r'\s+',' ',t[:90]))
cites={}
for i,t in enumerate(T[48:365],start=49):
    for m in re.finditer(r'[Pp][Ll]\.? ?([IVXL]+)(?:,? ?fig\.? ?(\d+))?',re.sub(r'\s+',' ',t)):
        cites.setdefault(m.group(1),[]).append(i)
for k,v in cites.items(): print('Pl.',k,'cited on leaves',sorted(set(v))[:12],'-> pages',[ (l-34 if l<=243 else l-36) for l in sorted(set(v))[:12]])
print('PASS')
