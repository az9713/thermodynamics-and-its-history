"""Build a browsable source inventory and validate its links to the independent results."""
import csv
from collections import Counter, defaultdict
import hashlib
from html import escape
import json
from pathlib import Path
from phase9 import ROOT, TAG, inventory, pairs

revision='f685a8ce4e040773bb22cbfab5ac471c2d7a5a1c'
repo='https://github.com/az9713/thermodynamics-and-its-history'


def build(site):
    notes={}
    for row in (ROOT/'phase9-notes.txt').read_text().splitlines():
        keys,kind,note=row.split(' | ')
        ch,ids=keys.split()
        for i in ids.split(','):
            notes[int(ch),int(i)]=[kind,note]
    checks=defaultdict(dict)
    count=Counter()
    with (ROOT/'arithmetic.csv').open() as f:
        for n,i,l,j,a,op,b,result,value in list(csv.reader(f))[1:]:
            key=int(n),int(i)
            if int(j) in checks[key]:
                raise ValueError('Duplicate comparison')
            checks[key][int(j)]=(int(l),(a,op,b),result,value)
            count[result]+=1
    with (ROOT/'phase9-derivations.csv').open() as f:
        derivations={int(r['chapter']):r for r in csv.DictReader(f)}
    if set(notes)!={key for key,rs in checks.items() if any(x[2]=='inspect' for x in rs.values())}:
        raise ValueError('Check annotations for changed comparisons')
    chapters=[]
    options=[]
    totals=Counter()
    for n in range(1,40):
        d=derivations[n]
        data=[]
        compared=0
        found=False
        for i,line,tex,unit in inventory(n):
            seq=list(pairs(tex))
            results={}
            for j,(l,statement,result,value) in checks.pop((n,i),{}).items():
                if l!=line or statement!=seq[j-1]:
                    raise ValueError(f'Check changed source in {n}, span {i}')
                results[j]=[result,value,' '.join(statement)]
            annotation=notes.get((n,i))
            proof=None
            if i==int(d['span']):
                if d['tag'] not in TAG.findall(tex) or line!=int(d['line']) or hashlib.sha256(tex.encode()).hexdigest()!=d['source_sha256']:
                    raise ValueError('Check derivation '+d['tag'])
                proof=d['reasoning']
                found=True
            data.append([line,tex,unit,len(seq),results,annotation,proof])
            compared+=len(results)
            totals.update(spans=1,pairs=len(seq),tagged=len(TAG.findall(tex)),
                          compared=bool(results),tagged_compared=bool(results and TAG.search(tex)))
        if not found:
            raise ValueError('Missing derivation')
        (site/f'phase9-{n}.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        path=f'ch{n:02}/chapter{n:02}.html'
        chapters.append(f"""<div class="row"><h3><a href="{path}">Chapter {n}</a>
        <a href="{repo}/blob/{revision}/{path}#L{d['line']}">({escape(d['tag'])})</a></h3>
        <p>{escape(d['reasoning'])}</p>
        <a class="open" href="#ledger" data-n="{n}">{len(data):,} spans · {compared} comparisons →</a></div>""")
        options.append(f'<option value="{n}">Chapter {n}</option>')
    if checks or totals['spans']!=85508 or sum(count.values())!=3787:
        raise ValueError('Review Phase 9 coverage and update the reporting snapshot')
    print('Phase 9',totals,count)
    template=(ROOT/'phase9.html').read_text()
    (site/'phase9.html').write_text(template.replace('<!-- chapters -->','\n'.join(chapters))
        .replace('<!-- options -->',''.join(options)))
