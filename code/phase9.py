"""Read chapter HTML directly. Emit exact, rounded and unresolved pair comparisons."""
import csv
import functools
import html
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SPAN = re.compile(r'\\\(.*?\\\)|\\\[.*?\\\]', re.S)
TAG = re.compile(r'\\tag\{([^{}]+)\}')



def inventory(n):
    text = (ROOT / f'ch{n:02}/chapter{n:02}.html').read_text()
    last, line = 0, 1
    for i, m in enumerate(SPAN.finditer(text), 1):
        line += text.count('\n', last, m.start())
        last = m.start()
        suffix = text[m.end():m.end()+30].strip()
        unit = ('%' if re.match(r'%|per cent\b|percent\b', suffix) else
                'million' if suffix.startswith('million') else '')
        yield i, line, html.unescape(m[0][2:-2]).strip(), unit


def pairs(tex):
    clean = TAG.sub('', tex).replace('&', '')
    clean = re.sub(r'\\(?:begin|end)\{(?:aligned|gathered|split)\}', '', clean)
    clean = re.sub(r'\\(?:left|right|[bB]igg?[lr]?)\b', '', clean)
    clean = clean.replace('{,}', '§').replace(r'\,','¤').replace(r'\;', ' ')
    clean = re.sub(r'(?<=\d),(?=\d)', '¶',clean)
    for chunk in re.split(r'\\\\|[,;]|\\qquad\b|\\quad\b', clean):
        seq = re.split(r'(=|\\approx\b)', chunk.strip().rstrip('.'))
        for k in range(1, len(seq), 2):
            yield tuple(s.strip().replace('§','{,}').replace('¤',r'\,').replace('¶',',') for s in seq[k-1:k+2])


TOKEN = re.compile(r'\\[A-Za-z]+|\d+(?:\.\d+)?|.', re.S)
GREEK = set('alpha beta gamma delta epsilon varepsilon eta theta vartheta kappa lambda mu nu xi pi rho varrho sigma tau phi varphi chi psi omega Gamma Delta Theta Lambda Sigma Phi Omega'.split())


class Formula:
    """Small explicit grammar. Reject unsupported syntax instead of evaluating source code."""
    def __init__(self, text):
        text = re.sub(r'(?<=\d)\\,(?=\d{3}(?!\d))','',text)
        if not text or len(text)>240:
            raise ValueError
        text = re.sub(r'(?<=\d)\^\{\\circ\}(?=\.\d)','',text)
        text = re.sub(r'(?<=\d)\{\\cdot\}(?=\d)', '.', text)
        text = re.sub(r'(?<=\d)\{,\}(?=\d{3}(?:\.|\{,\}\d{3}))', '', text)
        if re.search(r'(?<![\d.])[1-9]\d*\{,\}\d{3}(?!\d)',text):
            raise ValueError
        text = re.sub(r'\\(?:times|cdot)(?![a-zA-Z])', '*', text)
        text = re.sub(r'\\(?:[!,:; ]|thinspace\b)', ' ', text.replace('{,}', '.')).strip()
        text = re.sub(r'(?<!\d)\.(?=\d)','0.',text)
        # A mixed numeral is accepted only with an unsigned integer and a proper fraction.
        def mixed(m):
            num,den=(int(t.strip('{}')) for t in m.groups()[1:])
            if not 0<num<den:
                raise ValueError
            return f'({m[1]}+{num}/{den})'
        text=re.sub(r'(?<![\d.])(\d+)\s*\\t?frac\s*(\{\d+\}|\d)\s*(\{\d+\}|\d)',mixed,text)
        if re.search(r'\d\s*\\[td]?frac|[a-zA-Z]\s*\(',text.replace(r'\pi','').replace(r'\ln','')):
            raise ValueError
        text = re.sub(r'_\{([a-zA-Z0-9]+)\}', r'_\1',text)
        text = text.replace('−','-').replace('×','*')
        self.ts = [t for t in TOKEN.findall(text) if not t.isspace()]
        self.i = 0
        self.ops = 0
        self.symbols = set()
        self.scale = None
        # Unbraced single digits and braced exponents have the same place value.
        text = re.sub(r'\^(\d)$',r'^{\1}',text)
        scientific = re.fullmatch(r'[+-]?(\d+)(?:\.(\d+))?\s*\*\s*10\^\{(-?\d{1,2})\}',text)
        if len(self.ts)>85:
            raise ValueError
        self.value = self.expr()
        if scientific:
            self.scale = S.Integer(10)**(int(scientific[3])-len(scientific[2] or ''))
        elif self.ops:
            self.scale = None
        if self.peek() or self.value.has(S.zoo, S.nan, S.oo, -S.oo):
            raise ValueError

    def peek(self):
        return self.ts[self.i] if self.i < len(self.ts) else ''

    def take(self):
        t = self.ts[self.i]
        self.i += 1
        return t

    def atom(self, single=False):
        t = self.take()
        if t in ('(', '{'):
            v = self.expr()
            if self.take() != {'(':')','{':'}'}[t]:
                raise ValueError
            return v
        if t[0].isdigit():
            if single and len(t)>1:
                if '.' in t:
                    raise ValueError
                self.ts.insert(self.i,t[1:])
                t=t[0]
            if len(t)>32:
                raise ValueError
            if '.' in t:
                self.scale = S.Rational(1,10**len(t.split('.')[1]))
            return S.Rational(t)
        if t in (r'\frac',r'\tfrac',r'\dfrac'):
            self.ops += 1
            a,b = self.atom(True), self.atom(True)
            return a/b
        if t == r'\ln':
            self.ops+=1
            if self.peek() in ('(', '{'):
                return S.log(self.atom())
            if not self.peek().isdigit() or self.i+1!=len(self.ts):
                raise ValueError
            return S.log(self.atom())
        if t == r'\sqrt':
            self.ops += 1
            return S.sqrt(self.atom(True))
        if t == r'\pi' and self.peek()!='_':
            return S.pi
        if t.isascii() and (t.isalpha() or (t.startswith('\\') and t[1:] in GREEK)):
            if self.peek()=='_' and not single:
                self.take()
                sub = self.take()
                if not sub.isalnum():
                    raise ValueError
                t += '_'+sub
            self.symbols.add(t)
            return S.Symbol(t)
        raise ValueError

    def product(self):
        sign = self.take() if self.peek() in ('+','-') else '+'
        v = S.Integer(-1 if sign=='-' else 1)
        op = '*'
        while True:
            a = self.atom()
            if self.peek()=='^':
                self.take()
                exponent = self.atom(True)
                if (not exponent.is_Rational or abs(exponent)>100 or
                    (a.free_symbols and (not exponent.is_Integer or abs(exponent)>6)) or
                    (not exponent.is_Integer and (a.is_positive is not True or exponent.q>100))):
                    raise ValueError
                a = a**exponent
                self.ops += 1
            v = v*a if op=='*' else v/a
            if self.peek() in ('',')','}','+','-'):
                return v
            if self.peek() in ('*','/'):
                op = self.take()
            elif self.peek()[0].isdigit() or op=='/':
                raise ValueError
            else:
                op='*'
            self.ops += 1

    def expr(self):
        v = self.product()
        while self.peek() in ('+','-'):
            self.ops += 1
            v += self.product()
        return v


def compare(a,b):
    x,y = a.value,b.value
    if not a.ops+b.ops:
        return
    if a.symbols or b.symbols:
        if not x.free_symbols or x.free_symbols!=y.free_symbols or (x-y).count_ops()>42:
            return
        if x==y or S.cancel(x-y)==0:
            return 'identity','0'
        return
    d = x-y
    if d==0 or d.has(S.log) and S.expand_log(d)==0:
        return 'exact','0'
    if d.is_real is not True:
        return
    for lhs,rhs in [(a,b),(b,a)]:
        if rhs.scale and abs(d) <= rhs.scale/2:
            return 'rounded', str(lhs.value.evalf(16))
    if not b.ops and y.is_Integer and abs(d) <= S.Rational(1,2):
        return 'whole',str(x.evalf(16))
    return 'inspect',str(d.evalf(12))


def check(a,b,unit):
    if unit:
        factor = 100 if unit=='%' else S.Rational(1,1000000)
        if not b.ops and not a.symbols and not b.symbols and a.ops and a.value.is_real is True:
            value = a.value * factor
            if value==b.value or b.scale and abs(value-b.value)<=b.scale/2:
                return 'scaled',str(value.evalf(16))
        return
    return compare(a,b)


@functools.lru_cache(maxsize=20000)
def parse(t):
    return Formula(t)


def consequence(left,right,previous):
    """Check by substituting other clauses of the same display, one premise at a time."""
    x=left.value
    y=right.value
    if not (x.free_symbols or y.free_symbols) or not (left.ops or right.ops):
        return
    for j,a,b in previous:
        if not a.free_symbols or a==b or not a.free_symbols.intersection(x.free_symbols|y.free_symbols):
            continue
        if a==x and b==y or a==y and b==x or b.has(a):
            continue
        if not (x.has(a) or y.has(a)) or (x-y).count_ops()+b.count_ops()>38:
            continue
        l=x.xreplace({a:b})
        r=y.xreplace({a:b})
        if (l-r).has(S.zoo,S.nan,S.oo,-S.oo):
            continue
        if l==r or (l.free_symbols==r.free_symbols and S.cancel(l-r)==0):
            return 'conditional',str(j)


def run():
    from collections import Counter
    counts = Counter()
    with (ROOT/'arithmetic.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['chapter','span','line','pair','left','relation','right','result','value_or_difference'])
        for n in range(1,40):
            for i,line,tex,unit in inventory(n):
                counts['spans']+=1
                seq = list(pairs(tex))
                previous=[]
                for j,(a,r,b) in enumerate(seq,1):
                    counts['pairs']+=1
                    if a==b:
                        continue
                    try:
                        if n in (6,26) and r'\pi' in a+b:
                            continue
                        scale=unit if j==len(seq) else ''
                        if b.endswith(r'\%'):
                            scale='%'
                            right=parse(b[:-2].strip())
                        else:
                            right=parse(b)
                        left=parse(a)
                        result=check(left,right,scale)
                        if not result and not scale and r=='=':
                            result=consequence(left,right,previous)
                            previous.append((j,left.value,right.value))
                    except (IndexError,ValueError,ZeroDivisionError,TypeError):
                        continue
                    if result and result[0]=='inspect':
                        # Historical solidus followed by a coefficient and a power of ten.
                        grouped=re.sub(r'/\s*(\d+(?:\.\d+)?\s*\\(?:times|cdot)\s*10\^(?:\{-?\d+\}|\d))',r'/(\1)',a)
                        if grouped!=a:
                            try:
                                test=compare(parse(grouped),right)
                                if test and test[0] in ('exact','rounded','whole'):
                                    result=('grouped',str(parse(grouped).value.evalf(16)))
                            except (IndexError, ValueError, TypeError,ZeroDivisionError):
                                pass
                    if result:
                        counts[result[0]]+=1
                        out.writerow([n,i,line,j,a,r,b,*result])
            print(n,counts,flush=True)


if __name__=='__main__':
    import sympy as S
    run()
