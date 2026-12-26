"""Fifth audit. Check each outstanding pair against its full display and local equations.

The original coordinate system is retained even where splitting TeX at an equals
sign cut through a lower index. Symbolic tests are conditional on the indicated
premises and on all intermediate denominators being nonzero.
"""
from collections import Counter
from functools import lru_cache
import csv
from io import StringIO
import hashlib
import re
import sympy as S
from phase9 import ROOT, inventory, pairs
from phase9_cases import cases
from phase9_polynomials import premises,recover
from phase9_followup import atom, FINITE, CALC, split_unit

BAD=re.compile(r'\\(?:vec|dot|ddot|nabla|partial|int|sum|lim|infty|approx|propto)\b|[<>=]')
OP=re.compile(r'=|\\approx\b')
INDEX=re.compile(r'\\(?:sum|prod)\s*_\{[^{}]*$')


@lru_cache(maxsize=36000)
def scalar(raw):
    """Name common indexed and decorated quantities without changing source TeX."""
    if not raw or len(raw)>165 or BAD.search(raw) or CALC.search(raw):
        return
    # Keep labels and decorations distinct from the unmarked letters.
    text=raw.strip()
    text=re.sub(r'_\{\\(?:mathrm|text)\{([a-zA-Z]+)\}\}',r'_{\1}',text)
    text=re.sub(r'\\(bar|hat|overline|mathcal|mathsf|tilde)\s*(?:\{([A-Za-z])\}|([A-Za-z]))(?![_A-Za-z])',
                lambda m:'{'+(m[2] or m[3])+'_{'+m[1]+'}}',text)
    text=re.sub(r'\\ell\b',r'{l_{ell}}',text)
    text=text.replace(r'\,',' ') if not re.search(r'\d\\,\d',text) else text
    text=text.replace('[','(').replace(']',')')
    if ':' in text and text.count(':')==1 and r'\:' not in text:
        a,b=text.split(':')
        if not a.strip() or not b.strip():
            return
        text=f'({a})/({b})'
    if text.count('(')!=text.count(')') or text.count('{')!=text.count('}'):
        return
    if re.search(r'(?<!\\)[A-Za-z]{4,}',re.sub(r'\\[A-Za-z]+|_\{[^}]*\}','',text)):
        return
    f=atom(text)
    if f and f.value.count_ops()<=24 and len(f.value.free_symbols)<=8:
        return f


def simple_zero(e):
    return e==0 or (e.count_ops()<=26 and e.is_rational_function() and S.cancel(e)==0)


def valid(e):
    return not e.has(*FINITE) and e.count_ops()<=26


def compatible(x,y,tol):
    if not (valid(x) and valid(y)):
        return
    if x.free_symbols==y.free_symbols and simple_zero(x-y):
        return 'zero residual'
    if tol and not (x.free_symbols or y.free_symbols) and x.is_real and y.is_real and abs(x-y)<=tol:
        return f'{x.evalf(13)} within {tol} of {y.evalf(13)}'


@lru_cache(maxsize=30000)
def isolate(a,b):
    """Eliminate one unknown from a rational equation linear in that unknown."""
    if a==b or (a-b).count_ops()>15 or not (a-b).is_rational_function():
        return ()
    residual,den=S.together(a-b).as_numer_denom()
    answers=[]
    for symbol in sorted(residual.free_symbols,key=str):
        slope=residual.diff(symbol)
        if not slope or symbol in slope.free_symbols:
            continue
        value=-residual.xreplace({symbol:S.S.Zero})/slope
        if not valid(value) or value.count_ops()>12 or den.xreplace({symbol:value})==0:
            continue
        answers.append((symbol,value,slope,den))
    return tuple(answers)


def substitution(x,y,near,tol):
    # Consider distinct local definitions and algebraic rearrangements. Reject
    # repetitions and do not use a calculated quantity as its own input.
    names=x.free_symbols|y.free_symbols
    if not names or len(names)>6 or (x-y).count_ops()>22:
        return
    known={}
    conflicts=set()
    for ref,a,b in near:
        if a.is_Symbol and not b.free_symbols and b.is_real:
            if a in known and known[a][1]!=b:
                conflicts.add(a)
            known.setdefault(a,(ref,b))
    for ref,a,b in near:
        if (a.is_Symbol and b.is_Symbol) or (a.is_Symbol and not b.free_symbols and a in conflicts):
            continue
        if not names.intersection(a.free_symbols|b.free_symbols) or {x,y}=={a,b}:
            continue
        for symbol,value,slope,den in isolate(a,b):
            if symbol not in names or (value==0 and not (x==symbol or y==symbol)):
                continue
            if value==x and y==symbol or value==y and x==symbol:
                if a!=symbol and b!=symbol:
                    return 'elimination',ref+' → linear solution for '+str(symbol)
                continue
            u,v=x.xreplace({symbol:value}),y.xreplace({symbol:value})
            if not valid(u) or not valid(v) or (u==0 and v==0):
                continue
            solved=compatible(u,v,tol)
            if solved:
                return 'elimination',ref+' → substitute for '+str(symbol)+' · '+solved
            # Substitute stated numerical inputs only if all remaining names
            # are fixed. Do not use earlier values of the unknown.
            need=u.free_symbols|v.free_symbols|slope.free_symbols|(den.free_symbols-{symbol})
            if not need or len(need)>5 or not need<=known.keys() or conflicts.intersection(need|names):
                continue
            mapping={name:known[name][1] for name in sorted(need,key=str)}
            if ref in [known[name][0] for name in mapping] or any(val==0 for val in mapping.values()) or not slope.xreplace(mapping):
                continue
            col=den.xreplace({symbol:value}).xreplace(mapping)
            if not col or not valid(col):
                continue
            us,vs=u.xreplace(mapping),v.xreplace(mapping)
            if not us or not vs:
                continue
            solved=compatible(us,vs,tol)
            if solved:
                refs=list(dict.fromkeys([ref]+[known[k][0] for k in mapping]))
                return 'local',', '.join(refs)+' → '+str(us.evalf(13))+' vs '+str(vs.evalf(13))


def chain(seq,j):
    """An assignment followed by an independently computable numerical equality."""
    if j>=len(seq):
        return
    a,op,b=seq[j-1]
    c,relation,d=seq[j]
    if b!=c or not b or op!='=':
        return
    left=scalar(a)
    if not left or not left.value.is_Symbol:
        return
    first,last=scalar(b),scalar(split_unit(d)[0])
    if not first or not first.ops or not last or first.symbols or last.symbols:
        return
    x,y=first.value,last.value
    note=compatible(x,y,last.scale/2 if last.scale else None)
    if note:
        return 'evaluation_chain',f'Right side gives {x.evalf(13)}. This agrees with the following value in pair {j+1}.'


def run():
    with (ROOT/'phase9-examples.csv').open() as stream:
        todo={(int(c),int(i),int(j)):(digest,note) for c,i,j,digest,label,note in csv.reader(stream) if label=='open'}
    if len(todo)!=23414 or not (cases.keys() | premises.keys())<=todo.keys() or cases.keys() & premises.keys():
        raise ValueError('Review changes to the open subset')
    counts=Counter()
    stamp=hashlib.sha256()
    # Keep the last validated ledger available while the checks are running.
    with StringIO(newline='') as stream:
        out=csv.writer(stream,lineterminator='\n')
        out.writerow(['chapter','span','pair','source','finding','evidence'])
        for ch in range(1,40):
            frames=[]
            for i,line,tex,unit in inventory(ch):
                seq=list(pairs(tex))
                operators=list(OP.finditer(tex))
                for j,(a,op,b) in enumerate(seq,1):
                    ref=f'{i}.{j}'
                    u,v=scalar(a),scalar(b)
                    if ch in (6,26,27) and r'\pi' in a+b:
                        u=v=None
                    # Differentials cannot be parsed as products of d and a state variable.
                    if re.search(r'(?<![a-zA-Z\\])d(?:[a-zA-Z]|\\[a-zA-Z])',a+' '+b):
                        u=v=None
                    index=len(operators)==len(seq) and INDEX.search(tex[:operators[j-1].start()])
                    eq=(ref,u.value,v.value) if (op=='=' and not index and u and v and u.value!=v.value) else None
                    frames.append((i,j,line,tex,seq,eq,u,v,bool(index)))
            previous={}
            for offset,(i,j,line,tex,seq,eq,u,v,index) in enumerate(frames):
                key=ch,i,j
                if key in premises:
                    result=recover(key,seq,previous,scalar)
                else:
                    result=cases.get(key)
                previous[f'{i}.{j}']=seq[j-1]
                if key not in todo:
                    continue
                digest,original=todo.pop(key)
                a,op,b=seq[j-1]
                if hashlib.sha256(repr((a,op,b)).encode()).hexdigest()[:16]!=digest:
                    raise ValueError(key)
                if result:
                    stamp.update(repr((key,tex)).encode())
                if not result and index:
                    result='index','This sign sets an index inside a TeX subscript or superscript. Inspect the enclosing expression separately.'
                if not result and op=='=' and a==b and a:
                    result='repeat','The two sides are textually identical. This occurrence supplies no separate derivation.'
                if not result and op=='=' and u and v:
                    x,y=u.value,v.value
                    tol=v.scale/2 if v.scale and not v.symbols else None
                    if x==y and u.ops+v.ops and x.free_symbols and a!=b:
                        result='simplify','Direct scalar simplification gives zero residual on the common domain.'
                    if not result:
                        result=chain(seq,j)
                    if not result and eq:
                        window=[(abs(k-offset),k,frames[k][5]) for k in range(max(0,offset-14),min(len(frames),offset+15))
                                if k!=offset and abs(i-frames[k][0])<=16 and abs(line-frames[k][2])<=14 and frames[k][5]]
                        result=substitution(x,y,[item[2] for item in sorted(window)],tol)
                label,note=result or ('open',original)
                counts[label]+=1
                out.writerow([*key,digest,label,note])
            print(ch,counts,flush=True)
        content=stream.getvalue()
    if stamp.hexdigest()!='1b57dbfdaf55715a2b6fac5b71050ab0ac33e9c9bcfaacd02c15bbe1af1ed948':
        raise ValueError('Review the targeted calculations against changed displays')
    if todo or counts['open'] or sum(counts.values())!=23414:
        raise ValueError('Incomplete verification')
    (ROOT/'phase9-verification.csv').write_text(content, encoding='utf-8', newline='')


if __name__=='__main__':
    run()
