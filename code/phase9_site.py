"""Build a browsable source inventory and validate its links to the independent results."""
import ast
import csv
from collections import Counter, defaultdict
import hashlib
from html import escape, unescape
import re
from decimal import Decimal
import json
from pathlib import Path
from phase9 import ROOT, TAG, inventory, pairs

revision='f573969c7b8cd717fc6005893842a290c710d290'
repo='https://github.com/az9713/thermodynamics-and-its-history'


def check_locations():
    """Locate literal evidence in registered checks without executing the science suite."""
    entry = ROOT / 'code/phase9_cases.py'
    modules = [entry] + [entry.with_name(node.module + '.py')
                         for node in ast.parse(entry.read_text()).body
                         if isinstance(node, ast.ImportFrom) and node.module
                         and node.module.startswith('phase9_')]
    locations = defaultdict(set)
    for module in modules:
        for call in ast.walk(ast.parse(module.read_text())):
            if not isinstance(call, ast.Call):
                continue
            for arg in call.args:
                if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                    locations[arg.value].add(f'{module.name}#L{call.lineno}-L{call.end_lineno}')
    # Computed descriptions and ambiguous matches have no direct link.
    return {text: next(iter(paths)) for text, paths in locations.items() if len(paths) == 1}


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
    # Chapter 10's corrected table cell is checked by phase9_tables.py.
    corrected = {
        (11, 1065, 1): ('173.0071', 'exact'),
        (19, 235, 1): ('27{,}143.4', 'rounded'),
        (23, 291, 2): ('498.1', 'rounded'),
        (37, 1658, 1): (r'1.296\cdot10^8', 'rounded'),
    }
    for (ch, span, pair), expected in corrected.items():
        _, (_, _, printed), verdict, _ = checks[ch, span][pair]
        if (printed, verdict) != expected:
            raise ValueError(f'Check corrected result in chapter {ch}, span {span}')
    with (ROOT/'phase9-derivations.csv').open() as f:
        derivations={int(r['chapter']):r for r in csv.DictReader(f)}
    if set(notes)!={key for key,rs in checks.items() if any(x[2]=='inspect' for x in rs.values())}:
        raise ValueError('Check annotations for changed comparisons')
    follow=defaultdict(dict)
    unresolved={'symbol','context','value','equation','calculus','function','notation','fragment','repeat'}
    with (ROOT/'phase9-followup.csv').open() as f:
        for n,i,j,line,kind,evidence,digest in list(csv.reader(f))[1:]:
            key=int(n),int(i)
            if int(j) in follow[key] or int(j) in checks.get(key,{}):
                raise ValueError('Duplicate follow-up')
            follow[key][int(j)]=(int(line),kind,evidence,digest)
    fourth={}
    with (ROOT/'phase9-examples.csv').open() as f:
        for n,i,j,digest,kind,evidence in list(csv.reader(f))[1:]:
            key=int(n),int(i),int(j)
            if key in fourth or not evidence or kind not in {
                    'corrected','worked','notation_match','equivalent','instance','quoted','open'}:
                raise ValueError(f'Invalid fourth pass row {key}')
            fourth[key]=(digest,kind,evidence)
    if len(fourth)!=24047:
        raise ValueError('Incomplete fourth pass')
    fifth={}
    with (ROOT/'phase9-verification.csv').open() as f:
        for n,i,j,digest,kind,evidence in list(csv.reader(f))[1:]:
            key=int(n),int(i),int(j)
            if key in fifth or not evidence or kind not in {
                    'calculation','given','historical','simplify','elimination','local','combination',
                    'evaluation_chain','index','repeat','open'}:
                raise ValueError(f'Invalid fifth pass row {key}')
            fifth[key]=(digest,kind,evidence)
    if len(fifth)!=23414:
        raise ValueError('Incomplete fifth pass')
    locations=check_locations()
    shared=Counter((n,label,note) for (n,i,j),(_,label,note) in fifth.items()
                   if label in {'calculation','historical','given'})
    table_counts=Counter()
    tables=defaultdict(list)
    with (ROOT/'phase9-tables.csv').open() as f:
        for cell in csv.DictReader(f):
            ch=int(cell['chapter'])
            table_counts[ch]+=1
            url=f"{repo}/blob/{revision}/ch{ch:02}/chapter{ch:02}.md#L{cell['row_line']}"
            source=escape(cell['source'])
            value=Decimal(cell['recalculated'])
            tol=Decimal(cell['tolerance'])
            heading=f"Line {cell['row_line']} · Column {cell['column']}"
            result='Match' if cell['result']=='match' else '<strong>Review</strong>'
            tables[ch].append(f'<p><a href="{url}">{heading}</a> · {result}<br>'
                              f'{source} → {value:.12g} · tolerance {tol}</p>')
    chapters=[]
    options=[]
    totals=Counter(repeat=0, groups=len(shared),
                   shared_pairs=sum(size for size in shared.values() if size>1),
                   targeted_pairs=sum(shared.values()))
    for n in range(1,40):
        d=derivations[n]
        lines=(ROOT/f'ch{n:02}/chapter{n:02}.html').read_text().splitlines()
        data=[]
        compared=0
        pending=0
        additions=Counter()
        new_pairs=reviewed=0
        found=False
        for i,line,tex,unit in inventory(n):
            seq=list(pairs(tex))
            results={}
            for j,(l,statement,result,value) in checks.pop((n,i),{}).items():
                if l!=line or statement!=seq[j-1]:
                    raise ValueError(f'Check changed source in {n}, span {i}')
                results[j]=[result,value,' '.join(statement)]
            opened={}
            for j in results:
                record=fourth.pop((n,i,j),None)
                if record:
                    if record[1]!='corrected' or hashlib.sha256(repr(seq[j-1]).encode()).hexdigest()[:16]!=record[0]:
                        raise ValueError('Unexpected corrected comparison')
                    results[j].append('fourth')
                    new_pairs+=1
            for j,(saved,kind,evidence,digest) in follow.pop((n,i),{}).items():
                if line!=saved or hashlib.sha256(repr(seq[j-1]).encode()).hexdigest()[:16]!=digest:
                    raise ValueError(f'Source changed in chapter {n}, span {i}, pair {j}')
                record=fourth.pop((n,i,j),None)
                if record:
                    fingerprint,label,note=record
                    if digest!=fingerprint:
                        raise ValueError('Recheck fourth pass source')
                    if label=='corrected':
                        if kind!='number':
                            raise ValueError('Missing corrected result')
                        results[j]=[kind,evidence,' '.join(seq[j-1]),'fourth']
                        new_pairs+=1
                        continue
                    if kind not in unresolved:
                        raise ValueError('Duplicate evidence')
                    if label!='open':
                        results[j]=[label,note,' '.join(seq[j-1]),'fourth']
                        new_pairs+=1
                        totals[label]+=1
                        continue
                    if note!=kind:
                        raise ValueError('Open category changed')
                if kind in unresolved:
                    if record is None:
                        raise ValueError('Missing fourth pass check')
                    fingerprint,label,note=fifth.pop((n,i,j))
                    if digest!=fingerprint or (label=='open' and note!=kind):
                        raise ValueError(f'Fifth pass source changed at {n}.{i}.{j}')
                    if label!='open':
                        results[j]=[label,note,' '.join(seq[j-1]),'fifth']
                        if (n,label,note) in shared:
                            results[j].extend([locations.get(note),shared[n,label,note]])
                        reviewed+=1
                        totals['duplicate' if label=='repeat' else label]+=1
                        continue
                    opened[j]=[kind,' '.join(seq[j-1]),evidence]
                    totals[kind]+=1
                    if evidence.startswith('Right side'):
                        totals['evaluated']+=1
                    if evidence.startswith('Same parsed'):
                        totals['linked']+=1
                else:
                    if kind in ('chain','recheck','isolate'):
                        additions[kind]+=1
                        if not evidence:
                            raise ValueError('Missing evidence')
                        if kind!='recheck':
                            for ref in evidence.split(' → ')[0].split(', '):
                                span,pair=map(int,ref.split('.'))
                                if not (1<=span<=i and 1<=pair<=(j-1 if span==i else data[span-1][3])):
                                    raise ValueError(f'Invalid premise {ref} in {n}.{i}.{j}')
                    results[j]=[kind,evidence,' '.join(seq[j-1])]
            if set(opened)|set(results)!=set(range(1,len(seq)+1)):
                raise ValueError(f'Incomplete pair inventory {n}.{i}')
            pending+=len(opened)
            annotation=notes.get((n,i))
            proof=None
            if i==int(d['span']):
                if d['tag'] not in TAG.findall(tex) or line!=int(d['line']) or hashlib.sha256(tex.encode()).hexdigest()!=d['source_sha256']:
                    raise ValueError('Check derivation '+d['tag'])
                proof=d['reasoning']
                found=True
            context=''
            if opened or any(len(record)>4 for record in results.values()):
                # Keep the formula's line and its immediate surroundings as plain text.
                start=line-1
                end=start+tex.count('\n')+1
                excerpt=' '.join(lines[max(start-1,0):end+1])
                context=unescape(re.sub(r'<[^>]+>','',excerpt)).strip()
                if len(context)>1600:
                    pos=context.find(tex[:36])
                    left=max(0,pos-550)
                    context=('…' if left else '')+context[left:left+1600]+('…' if left+1600<len(context) else '')
            data.append([line,tex,unit,len(seq),results,annotation,proof,opened,context])
            compared+=len(results)
            totals.update(spans=1,pairs=len(seq),tagged=len(TAG.findall(tex)),
                          compared=bool(results),tagged_compared=bool(results and TAG.search(tex)))
        if not new_pairs:
            raise ValueError('No additional calculations')
        for i,row in enumerate(data,1):
            for j,result in row[4].items():
                if result[0] in ('instance','equivalent','elimination','local','combination'):
                    for ref in result[1].split(' → ')[0].split(', '):
                        a,b=map(int,ref.split('.'))
                        if not (1<=a<=len(data) and 1<=b<=data[a-1][3] and (a,b)!=(i,j)):
                            raise ValueError('Invalid cross-reference')
        totals['fifth']+=reviewed
        totals['fourth']+=new_pairs
        if not additions['recheck']:
            raise ValueError(f'Missing independent check in Chapter {n}')
        totals.update(additions)
        totals['added']+=sum(additions.values())
        if not found:
            raise ValueError('Missing derivation')
        (site/f'phase9-{n}.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':')))
        path=f'ch{n:02}/chapter{n:02}.html'
        totals.update(tested=compared,open=pending)
        extra=f" · {table_counts[n]} cells" if table_counts[n] else ""
        open_link=f'<a class="open" href="#ledger" data-n="{n}" data-view="open">Inspect open pairs</a>' if pending else ''
        chapters.append(f"""<div class="row"><h3><a href="{path}">Chapter {n}</a>
        <a href="{repo}/blob/{revision}/{path}#L{d['line']}">({escape(d['tag'])})</a></h3>
        <p>{escape(d['reasoning'])}</p>
        <a class="open" href="#ledger" data-n="{n}">{compared} findings · {pending} open{extra} →</a>
        <a class="open" href="#ledger" data-n="{n}" data-view="fourth">{new_pairs} fourth-pass comparisons →</a>
        <a class="open" href="#ledger" data-n="{n}" data-view="fifth">{reviewed} fifth-pass findings →</a>
        {open_link}</div>""")
        options.append(f'<option value="{n}">Chapter {n}</option>')
    if fifth or fourth or follow or checks or totals['spans']!=85508 or sum(count.values())!=3788:
        raise ValueError('Review Phase 9 coverage and update the reporting snapshot')
    print('Phase 9',totals,count)
    cells=''.join(f'<details class="cells"><summary>Chapter {ch} · {len(entries)} cells</summary>'
                  +''.join(entries)+'</details>' for ch,entries in sorted(tables.items()))
    template=(ROOT/'phase9.html').read_text().replace('<!-- cells -->',cells)
    if totals["open"] or totals["tested"]!=5738+totals["fifth"] or totals["open"]+totals["fifth"]!=23414 or totals['fourth']!=633 or totals['added']!=474 or sum(table_counts.values())!=896:
        raise ValueError('Audit totals have changed. Review the published summary.')
    for key,value in totals.items():
        template=template.replace('<!-- '+key+' -->',f'{value:,}')
    page=template.replace('<!-- chapters -->','\n'.join(chapters)).replace('<!-- options -->',''.join(options))
    if re.search(r'<!-- [a-z_]+ -->',page):
        raise ValueError('Missing audit total in the report')
    (site/'phase9.html').write_text(page)
