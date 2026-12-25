"""Review every pair left outside arithmetic.csv. Record conditional evidence and open work.

The symbols are local placeholders. A neighbouring relation is a possible premise,
never a licence to assume the physical model or to copy a published answer.
"""
from collections import Counter
from phase9_steps import checks as step_checks
import csv
from functools import lru_cache
import hashlib
import re
import sympy as S
import phase9 as book
from phase9_rechecks import rechecks
from phase9_context import contextual, detail, isolate

book.S = S
ROOT = book.ROOT
SIMPLE = re.compile(r'(?:[a-zA-Z]|\\[a-zA-Z]+)(?:_(?:\{[^{}]+\}|[a-zA-Z0-9]))?')
CALC = re.compile(r'\\(?:int|oint|prod|sum|lim|partial|nabla|infty)\b|(?:\bd[A-Za-z]+/d|\\frac\{d[^{}]*\}\{d)')
UNIT = re.compile(r'\s*(?:\\[ ,])?\\(?:text|mathrm)\{([^{}]{1,20})\}\s*$')
FINITE = (S.zoo,S.nan,S.oo,-S.oo)


def split_unit(t):
    m=UNIT.search(t)
    if m and m.start()>0 and t[m.start()-1]!='_':
        return t[:m.start()].strip(),m[1]
    return t,''


@lru_cache(maxsize=24000)
def atom(t):
    if not t or len(t)>180 or CALC.search(t):
        return
    t=re.sub(r'_(?:\{\\(?:rm|mathrm)\s*([a-zA-Z]+)\})',r'_{\1}',t)
    t=re.sub(r"([A-Za-z])('+)(?![A-Za-z_])",lambda m:m[1]+'_{prime'+str(len(m[2]))+'}',t)
    if re.search(r"[a-zA-Z0-9_]\s*'\s*|\\(?:vec|bar|hat|dot|ddot)\b",t):
        return
    if re.search(r'(?:[a-zA-Z]_\d|[a-zA-Z]_\{[^}]+\})\s*\(',t):
        return
    try:
        return book.parse(t)
    except (ValueError,TypeError,ZeroDivisionError,IndexError,OverflowError):
        return


def number_reads(t):
    """Unambiguous syntax first. Keep ambiguous thousands interpretations separate."""
    if re.search(r'(?<!\d)\d+\{,\}\d{3}(?!\d)', t):
        for mark,label in [('', 'grouped digits'),('.', 'decimal comma')]:
            candidate=re.sub(r'(?<=\d)\{,\}(?=\d{3}(?!\d))',mark,t)
            if mark=='' and re.search(r'(?<!\d)0\{,\}',t):
                continue
            if (form:=atom(candidate)) and not form.symbols:
                yield form,label
    elif (form:=atom(t)) and not form.symbols:
        yield form,''


def numeric(a,b,unit):
    x,ux=split_unit(a)
    y,uy=split_unit(b)
    if ux and uy and ux!=uy or ux and not uy or x==y:
        return
    if not re.search(r'\d',x) or not re.search(r'\d',y):
        return
    if uy and not re.fullmatch(r'[A-Za-z°·/^0-9 −.-]{1,16}',uy):
        return
    if x.startswith('|') and x.endswith('|'):
        x=r'\sqrt{('+x[1:-1]+')^2}'
    if x.startswith(r'\pm') and y.startswith(r'\pm'):
        x,y=x[3:],y[3:]
    if re.fullmatch(r'\d+\s*:\s+.*',x):
        x=x.split(':',1)[1]
    for lhs,lmark in number_reads(x):
        for rhs,rmark in number_reads(y):
            if lmark and rmark and lmark!=rmark:
                continue
            if not lhs.ops and not rhs.ops:
                continue
            test=book.check(lhs,rhs,unit)
            if test and test[0] in ('exact','rounded','whole','scaled'):
                note=lmark or rmark or 'numerical factors'
                if uy:
                    note+=' (unit label excluded)'
                val=lhs.value if lhs.ops else rhs.value
                return 'number',f'{note} · {val.evalf(12)}'


def zero(value):
    if value.has(*FINITE):
        return False
    if value==0:
        return True
    if value.count_ops()>36 or not value.is_rational_function():
        return False
    return S.cancel(value)==0


def precision(y):
    if y.scale:
        return y.scale/2
    if not y.ops and not y.symbols and y.value.is_Integer:
        return S.Integer(0)
    return None


def direct_derivative(a,b,history):
    fmt=r'(?:\\partial\s*([a-zA-Z])\s*/\s*\\partial\s*([a-zA-Z])|\\[td]?frac\{\\partial\s*([a-zA-Z])\}\{\\partial\s*([a-zA-Z])\}|d([a-zA-Z])/d([a-zA-Z]))'
    m=re.fullmatch(fmt,a)
    if not m or not (v:=atom(b)):
        return
    name,var=[s for s in m.groups() if s]
    for ref,x,y in reversed(history):
        if x==S.Symbol(name) and S.Symbol(var) in y.free_symbols and zero(S.diff(y,S.Symbol(var))-v.value):
            return 'derivative',ref


def proof(left,right,history):
    x,y=left.value,right.value
    if not left.ops+right.ops or not (left.symbols or right.symbols):
        return
    if zero(x-y):
        return 'algebra','zero residual'
    symbols=x.free_symbols | y.free_symbols
    if not symbols or (x-y).count_ops()>32:
        return
    for ref,a,b in reversed(history):
        if (x==a and y==b) or (x==b and y==a) or a==b:
            continue
        if not symbols.intersection(a.free_symbols|b.free_symbols):
            continue
        if (a-b).count_ops()>27:
            continue
        for key,value in ((a,b),(b,a)):
            if not key.free_symbols or value.has(key) or not (x.has(key) or y.has(key)):
                continue
            u,v=x.xreplace({key:value}),y.xreplace({key:value})
            if u.has(*FINITE) or v.has(*FINITE):
                continue
            if u==v or (u.free_symbols==v.free_symbols and zero(u-v)):
                return 'substitution',ref
        # Equations equivalent after clearing denominators on their common domain.
        if symbols==a.free_symbols|b.free_symbols and len(symbols)>1 and x!=a and y!=b:
            nx=S.together(x-y).as_numer_denom()[0]
            na=S.together(a-b).as_numer_denom()[0]
            if nx and na and (zero(nx-na) or zero(nx+na)):
                return 'rearrangement',ref


def local_number(left,right,history):
    x,y=left.value,right.value
    tol=precision(right)
    if tol is None or not x.free_symbols or y.free_symbols or not y.is_real:
        return
    known={}
    for ref,key,value in history:
        if key.is_Symbol and not value.free_symbols and value.is_real:
            known[key]=(value,ref)
    formula=x
    refs=[]
    if x.is_Symbol:
        for ref,key,value in reversed(history):
            if x==key and value.free_symbols and x not in value.free_symbols and value.count_ops()>0:
                formula=value
                refs=[ref]
                break
    if formula.is_Symbol or not formula.free_symbols or not formula.free_symbols<=known.keys():
        return
    args={k:known[k][0] for k in formula.free_symbols}
    if len(args)>6 or not formula.is_rational_function():
        return
    value=formula.xreplace(args)
    if value.has(*FINITE) or value.is_real is not True or not value.is_number:
        return
    refs.extend(sorted(known[k][1] for k in args))
    if abs(value-y)<=tol:
        return 'evaluation',', '.join(refs)+' → '+str(value.evalf(12))


def classify(a,b):
    if not a or not b or a.count('{')!=a.count('}') or b.count('{')!=b.count('}'):
        return 'fragment'
    if a==b:
        return 'repeat'
    if CALC.search(a+b):
        return 'calculus'
    if re.search(r'\\(?:ln|log|exp|sin|cos|tan|Gamma|sqrt|arctan)\b',a+b):
        return 'function'
    x,y=atom(a),atom(b)
    if x and x.value.is_Symbol and not x.ops:
        if y and not y.symbols:
            return 'value'
        if SIMPLE.fullmatch(a):
            return 'symbol'
    if re.search(r'\\(?:text|mathrm|rm)\b',a+b):
        return 'notation'
    if x and y:
        return 'equation'
    return 'context'


def run():
    tested={(int(row['chapter']),int(row['span']),int(row['pair'])) for row in csv.DictReader((ROOT/'arithmetic.csv').open())}
    counts=Counter()
    remaining=step_checks.copy()
    targeted=rechecks.copy()
    with (ROOT/'phase9-followup.csv').open('w',newline='') as stream:
        out=csv.writer(stream,lineterminator='\n')
        out.writerow(['chapter','span','pair','line','category','premises_or_result','pair_digest'])
        for ch in range(1,40):
            history=[]
            for i,l,t,unit in book.inventory(ch):
                history=[item for item in history if item[0]>=i-48 and item[1]>=l-60][-64:]
                seq=list(book.pairs(t))
                for j,(a,rel,b) in enumerate(seq,1):
                    refs=[entry[2:] for entry in history if entry[0]>=i-12 and entry[1]>=l-18][-16:]
                    use_pi=ch not in (6,26,27) or r'\pi' not in a+b
                    left,right=atom(a),atom(b)
                    if (ch,i,j) not in tested:
                        outcome=None
                        if use_pi and a!=b and a and b and not re.search(r'\\(?:vec|hat|dot|bar)\b',a+b):
                            outcome=numeric(a,b,unit if j==len(seq) else '')
                            if not outcome and rel=='=':
                                outcome=direct_derivative(a,b,refs)
                                if not outcome and left and right and not CALC.search(a+b):
                                    outcome=proof(left,right,refs) or local_number(left,right,refs)
                        if (ch,i,j) in remaining:
                            outcome=('step',remaining.pop((ch,i,j)))
                        kind,evidence=outcome or (classify(a,b),'')
                        if not outcome:
                            extended=[item[2:] for item in history]
                            extra=None
                            if (use_pi and rel=='=' and not CALC.search(a+b)
                                and not re.search(r'\\(?:vec|hat|dot|bar)\b',a+b)):
                                extra=contextual(left,right,extended) or isolate(left,right,refs)
                            if (ch,i,j) in targeted:
                                extra=('recheck',targeted.pop((ch,i,j)))
                            if extra:
                                kind,evidence=extra
                            else:
                                evidence=detail(left,right,kind,extended)
                        counts[kind]+=1
                        digest=hashlib.sha256(repr((a,rel,b)).encode()).hexdigest()[:16]
                        out.writerow([ch,i,j,l,kind,evidence,digest])
                    if use_pi and rel=='=' and left and right and left.value!=right.value and (left.symbols or right.symbols):
                        history.append((i,l,f'{i}.{j}',left.value,right.value))
            print(ch,counts,flush=True)
    if targeted or remaining or sum(counts.values())!=25364:
        raise ValueError(('Check changed pair inventory',remaining))


if __name__=='__main__':
    run()
