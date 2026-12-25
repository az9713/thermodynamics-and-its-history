"""Fourth pass on the open subset. A worked example tests one instance only."""
import csv
import re
from collections import Counter
from functools import lru_cache
import sympy as S
from phase9_followup import atom, split_unit, CALC, FINITE
from phase9 import ROOT, inventory, pairs
from phase9_fourth import work
import hashlib

# Three previously open coordinates now pass the earlier arithmetic stages.
PROMOTED={(14,172,3),(20,1206,2),(20,1207,2)}
QUOTED={
    (11,392,2):'Biot prints a whole degree. The fraction is 228.57… .',
    (11,892,1):'The authors’ printed correction differs from adding one eighth of 99.',
    (11,896,2):'The printed carbonic acid estimate is lower by 0.02 degree.',
    (13,916,2):'The printed air example uses the quoted quotient.',
    (13,923,1):'Read 1,700 as 1.700 cubic metres. Multiplying by 0.36 gives 0.612.',
    (13,925,2):'Scale the quoted steam work from 550 to 1,000 heat units.',
    (14,358,1):'Regnault’s printed product. Section 14.97 discusses the gap.',
    (14,391,1):'Compare the thermal expansion product to the printed estimate.',
    (19,932,2):'The printed total gives 0.14124… . Replacing it with 119,680 explains 0.1413.',
    (37,1202,1):'The chapter identifies a misprinted radicand. The factor 1.085 uses 3π/8.',
    (38,1830,1):'The paper’s text and table differ in the last digit.',
    (38,1831,1):'The paper’s prose gives 10.52 as numerator. Its table uses 10.53.',
}

OPEN=set("symbol context value equation calculus function notation fragment repeat".split())


@lru_cache(maxsize=30000)
def read(t):
    t=t.strip().rstrip('\\').strip()
    t=re.sub(r'(?<=\d)(?:\^\\circ|\^\{\\circ\}|°)', '',t)
    t=t.replace(r'{\cdot}', '.')
    t=re.sub(r'(?<=\d) (?=\d{3}(?!\d))','',t)
    t=re.sub(r'(?<=\d)\{,\}(?=\d{3}(?!\d))','.',t)
    t=re.sub(r'(?<=\d)\\,(?=\d{1,3}(?!\d))','',t)
    t=re.sub(r'\\(?:mathrm\{e\}|rm e)\s*\^','e^',t)
    t=re.sub(r'(?<![a-zA-Z])e\^\{([-+.\d/ ]+)\}',r'(e)^{\1}',t)
    t=re.sub(r'\\ln\s*(\d+(?:\.\d+)?)',r'\\ln(\1)',t)
    t=t.replace('[','(').replace(']',')')
    if re.fullmatch(r'[0-9. ]+:[0-9. ]+',t):
        t=t.replace(':','/')
    floor=t.startswith(r'\lfloor') and t.endswith(r'\rfloor')
    if floor:
        t=t[7:-7]
    f=atom(t)
    if not f:
        return
    x=f.value
    if 'e' in f.symbols and '(e)^' in t and f.symbols=={'e'}:
        x=x.subs(S.Symbol('e'),S.E)
    if floor and not x.free_symbols:
        x=S.floor(x)
    if x.has(*FINITE) or x.count_ops()>25:
        return
    return x,f.scale,f.ops


def arithmetic(a,b):
    # Only interpret suffixes explicitly. Keep incompatible dimensions out.
    a,ua=split_unit(a)
    b,ub=split_unit(b)
    if ua and ua!=ub:
        return
    if ub and not re.fullmatch(r'[A-Za-z°·/^0-9 −.-]{1,16}',ub):
        return
    percent=b.endswith(r'\%') or ub in ('per cent','percent')
    if percent:
        b=b.removesuffix(r'\%').strip()
    if not re.search(r'\d',a) or not re.search(r'\d',b):
        return
    first,second=read(a),read(b)
    if not first or not second:
        return
    x,_,ops=first
    y,scale,more=second
    if x.free_symbols or y.free_symbols or not (ops or more or percent):
        return
    if percent:
        x*=100
    if not (x.is_real and y.is_real):
        return
    tol=scale/2 if scale else (S.Rational(1,2) if y.is_Integer and not more else 0)
    delta=abs(x-y)
    note=' (percent)' if percent else ' (unit label omitted)' if ub else ''
    mark=' · comma read as decimal' if re.search(r'\{,\}\d{3}(?!\d)',a+b) else ''
    if delta<=tol:
        return 'notation_match',f'{x.evalf(13)} vs {y.evalf(13)} · tolerance {tol}{note}{mark}'
    return 'candidate',f'{x.evalf(13)} vs {y.evalf(13)}'


def sample(a,b,near):
    first,second=atom(a),atom(b)
    if not first or not second or not (first.ops or second.ops):
        return
    x,y=first.value,second.value
    names=x.free_symbols | y.free_symbols
    if not names or len(names)>6 or x==y or (x-y).count_ops()>30:
        return
    # Nearest explicit numerical assignment per name, excluding the target.
    values={}
    for ref,u,v,scale in near:
        if u.is_Symbol and u in names and not v.free_symbols and v.is_real:
            if u==x and v==y or u==y and v==x:
                continue
            values.setdefault(u,(ref,v,scale))
    if values.keys()!=names:
        return
    mapping={k:values[k][1] for k in sorted(names,key=str)}
    if any(v==0 for v in mapping.values()):
        return
    lhs,rhs=x.xreplace(mapping),y.xreplace(mapping)
    if not (lhs.is_real and rhs.is_real) or lhs.has(*FINITE) or rhs.has(*FINITE):
        return
    if not lhs and not rhs:
        return
    tol=second.scale or (values[y][2] if y in values else None)
    if lhs==rhs or (tol and abs(lhs-rhs)<=tol/2):
        return 'instance',', '.join(values[k][0] for k in mapping)+f' → {lhs.evalf(12)} vs {rhs.evalf(12)}'


def alternate(a,b,near):
    # Compare residuals on the domain where both original expressions exist.
    first,second=atom(a),atom(b)
    if not first or not second:
        return
    x,y=first.value,second.value
    names=x.free_symbols|y.free_symbols
    if not names or x==y or (x-y).count_ops()>20:
        return
    for ref,u,v,scale in near:
        if (x,y)==(u,v) or (y,x)==(u,v) or not names.intersection(u.free_symbols|v.free_symbols):
            continue
        if names==u.free_symbols|v.free_symbols and (u-v).count_ops()<=20:
            if not (x-y).is_rational_function() or not (u-v).is_rational_function():
                continue
            numerator=S.together(x-y).as_numer_denom()[0]
            other=S.together(u-v).as_numer_denom()[0]
            if not numerator or not other or not numerator.free_symbols:
                continue
            ratio=S.cancel(numerator/other)
            if ratio.is_Rational and ratio!=0:
                return 'equivalent',ref+' → numerator ratio '+str(ratio)


def run():
    with (ROOT/'phase9-followup.csv').open() as f:
        todo={(int(n),int(i),int(j)):(kind,digest) for n,i,j,_,kind,_,digest in list(csv.reader(f))[1:] if kind in OPEN}
    counts=Counter()
    sources=hashlib.sha256()
    special=work.copy()
    quoted=QUOTED.copy()
    with (ROOT/'phase9-examples.csv').open('w',newline='') as stream:
        out=csv.writer(stream,lineterminator='\n')
        out.writerow(['chapter','span','pair','pair_digest','result','evidence'])
        for n in range(1,40):
            rows=[]
            pairs_by_span={}
            for i,line,t,unit in inventory(n):
                pairs_by_span[i]=list(pairs(t))
                for j,(a,op,b) in enumerate(pairs_by_span[i],1):
                    valid=(op=='=' and not CALC.search(a+b) and
                           not (n in (6,26,27) and r'\pi' in a+b))
                    u,v=atom(a),atom(b)
                    premise=(f'{i}.{j}',u.value,v.value,v.scale) if valid and u and v and u.value!=v.value else None
                    rows.append((i,line,j,a,b,valid,premise))
            for idx,(i,line,j,a,b,valid,_) in enumerate(rows):
                key=n,i,j
                if key in PROMOTED:
                    if key in todo:
                        raise ValueError('Correction no longer passes')
                    digest=hashlib.sha256(repr(pairs_by_span[i][j-1]).encode()).hexdigest()[:16]
                    sources.update(digest.encode())
                    counts['corrected']+=1
                    out.writerow([*key,digest,'corrected','Checked by the original arithmetic or number test'])
                    continue
                if key not in todo:
                    continue
                kind,digest=todo.pop(key)
                result=None
                if valid:
                    window=sorted((abs(k-idx),k) for k in range(max(0,idx-20),min(len(rows),idx+21))
                                  if idx!=k and abs(i-rows[k][0])<=24 and abs(line-rows[k][1])<=20 and rows[k][-1])
                    near=[rows[k][-1] for _,k in window]
                    result=arithmetic(a,b) or sample(a,b,near) or alternate(a,b,near)
                if key in special:
                    result='worked',special.pop(key)
                if key in quoted:
                    if not result or result[0]!='candidate':
                        raise ValueError(('Reread historical calculation',key,result))
                    result='quoted',quoted.pop(key)+' '+result[1]
                label,note=result or ('open',kind)
                if label in ('worked','quoted'):
                    sources.update(digest.encode())
                counts[label]+=1
                out.writerow([*key,digest,label,note])
            print(n,counts,flush=True)
    # Require review of the transcribed inputs if any matching chapter pair changes.
    if sources.hexdigest()!='2c2b761bf935bc6208ee71a3eb0bcd6912872119975f033f7086ce19e9f271f9':
        raise ValueError('Check the fourth-pass transcriptions against the revised text')
    if todo or special or quoted or counts["candidate"] or sum(counts.values())!=24047:
        raise ValueError('Incomplete fourth pass')


if __name__=='__main__':
    run()
