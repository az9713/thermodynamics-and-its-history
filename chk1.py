import re
p='ch13/ep131.md'
t=open(p,encoding='utf8').read()
t=t.replace("the ledger row `13:L-V13-6` carries","the row `13:L-V13-6` carries").replace("The ledger row of Trevithick and Vivian carries","The row of Trevithick and Vivian carries")
open(p,'w',encoding='utf8').write(t)
macros=sorted(set(re.findall(r'\\[A-Za-z]+',t)))
print(macros)
print(re.findall(r'\\tag\{[^}]*\}',t))
for w in ['cycle','réversible','reversible','second law','Carnot\'s function']:
    for m in re.finditer(w,t,flags=re.I):
        print(w, t[max(0,m.start()-60):m.end()+40].replace('\n',' '))
# footnote check
refs=set(re.findall(r'\[\^(131-\d+)\]',t)); defs=set(re.findall(r'^\[\^(131-\d+)\]:',t,flags=re.M))
print(sorted(refs-defs), sorted(defs-refs))
print(len(t.split()))
# dollar parity
print(t.count('$$')%2, (t.replace('$$','').count('$'))%2)
