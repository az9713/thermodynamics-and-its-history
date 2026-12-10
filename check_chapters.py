"""Check CHAPTER-LIST.md against the step 5 inventory in EVIDENCE.md.
Run: python check_chapters.py          (prints the checks)
     python check_chapters.py --ids    (prints each result ID)
ID of a result row: REPORT:SECTION:ROW. REPORT is A..E (inventory letter).
SECTION is the surname in the person heading, or the row group in A (T2, H).
ROW is R<n> (reports B..E) or P<n>.R<n> (report A, where R numbers restart under each P).
"""
import re, sys
RANGES = [(4380, 4816, 'A'), (2873, 3087, 'B'), (3635, 3844, 'C'), (3991, 4203, 'D'), (1915, 2197, 'E')]
ROW = re.compile(r'^[\s\-`*|]*((?:[A-Z0-9]+-)?[PR]\d+[a-z]?)\s*\|')

def ids(path='EVIDENCE.md'):
    src = open(path, encoding='utf-8').read().split('\n')
    out, nP = [], {}
    for a, b, rep in RANGES:
        sec, p = None, None
        for i in range(a - 1, b - 1):
            l = src[i]
            if l.startswith('## '):
                m = re.match(r'## (?:\d\.\d )?(.*?)(?: \(|,| —|$)', l)
                name = m.group(1).split()[-1] if m else '?'
                name = {"Hoff": "vantHoff", "Petit": "DulongPetit", "Strutt": "Rayleigh", "Kelvin": "Thomson", "Thompson": "Rumford"}.get(name, name)
                sec, p = name, None
                continue
            m = ROW.match(l)
            if not m or sec is None:
                continue
            rid = m.group(1)
            if 'P' in rid.split('-')[-1][:1]:
                p = rid
                nP[rep] = nP.get(rep, 0) + 1
                continue
            if rep == 'A':
                grp = p.split('-')[0] if p and '-' in p else sec
                out.append(f"A:{grp}:{p.split('-')[-1]}.{rid}")
            else:
                out.append(f'{rep}:{sec}:{rid}')
    return out, nP

def expand(tok):
    """A:T2:P2.R1-R3 -> three IDs; C:Carnot:R1-R6 -> six IDs."""
    m = re.match(r'^(.*?)(R)(\d+)-R(\d+)$', tok)
    if not m:
        return [tok]
    return [f'{m.group(1)}R{k}' for k in range(int(m.group(3)), int(m.group(4)) + 1)]

def main():
    all_ids, nP = ids()
    if '--ids' in sys.argv:
        print('\n'.join(all_ids)); return
    dup = {x for x in all_ids if all_ids.count(x) > 1}
    print('result rows with an ID:', len(all_ids), '| publication rows:', nP, '| duplicate IDs:', sorted(dup))
    text = open('CHAPTER-LIST.md', encoding='utf-8').read()
    chapters = re.split(r'\n### Chapter (\d+)\b', text)
    used, core_home, years, deps, visitors, fields = {}, {}, {}, {}, {}, {}
    for k in range(1, len(chapters), 2):
        n, body = int(chapters[k]), chapters[k + 1].split('\n## ')[0]
        for line in body.split('\n'):
            if line.startswith('- results:'):
                for tok in re.findall(r'[A-E]:[^:\s,]+:[PR][0-9.R\-]+', line):
                    for x in expand(tok):
                        used.setdefault(x, []).append(n)
            if line.startswith('- years:'):
                years[n] = [int(y) for y in re.findall(r'\b(1[6-9]\d\d)\b', line)]
            if line.startswith('- depends on:'):
                deps[n] = [int(y) for y in re.findall(r'\b(\d+)\b', line)]
            if line.startswith('- visitor tie:'):
                visitors[n] = line
            if line.startswith('- fields:'):
                fields[n] = line
    notused = set()
    m = re.search(r'\n## Result rows that no chapter uses\n(.*?)(\n## |\Z)', text, re.S)
    if m:
        for tok in re.findall(r'[A-E]:[^:\s,]+:[PR][0-9.R\-]+', m.group(1)):
            notused.update(expand(tok))
    known = set(all_ids)
    print('chapters:', len(years))
    print('IDs in the list that are not in EVIDENCE.md:', sorted((set(used) | notused) - known))
    print('rows in no chapter and not in the not-used list:', sorted(known - set(used) - notused))
    print('rows in two or more chapters:', {k: v for k, v in used.items() if len(set(v)) > 1})
    print('forward dependencies:', {n: [d for d in ds if d >= n] for n, ds in deps.items() if any(d >= n for d in ds)})
    ev = sorted({y for ys in years.values() for y in ys})
    gaps = sorted(((b - a, a, b) for a, b in zip(ev, ev[1:])), reverse=True)[:3]
    print('largest gaps between listed years (limit 25):', gaps)
    order = [years[n][0] for n in sorted(years)]  # the first year of the line is the order key
    print('chapters with an earlier order key than the chapter before:', [n + 1 for n in range(1, len(order)) if order[n] < order[n - 1]])
    no_vis = [n for n in sorted(years) if n not in visitors or 'none' in visitors[n].lower()]
    quoted = [n for n in sorted(visitors) if '[quote' in visitors[n]]
    N = len(years)
    print(f'visitor tie by map text or step 5: {N - len(no_vis)} of {N} = {(N - len(no_vis)) / N:.2f}; chapters with none: {no_vis}')
    print(f'visitor tie with a quote from step 5: {len(quoted)} of {N} = {len(quoted) / N:.2f}')
    # level rule: the authors of main results must be the core persons of the table
    main = {}
    for k in range(1, len(chapters), 2):
        for line in chapters[k + 1].split('\n'):
            if line.startswith('- main authors:'):
                for name in line.split(':', 1)[1].split(','):
                    main.setdefault(name.strip(), int(chapters[k]))
    core = {}
    for h, names in re.findall(r'^\| (\d+) \| (.+?) \|$', text, re.M):
        for name in names.split(','):
            core[re.sub(r'\s*\(.*?\)', '', name).strip()] = int(h)
    print('core persons in the table:', len(core))
    print('authors of a main result who are not in the core table:', sorted(set(main) - set(core)))
    print('core persons with no main result:', sorted(set(core) - set(main)))
    print('home chapter differs from the first main result:', {n: (core[n], main[n]) for n in core if n in main and core[n] != main[n]})
    for f in ('engine', 'chemist', 'physicist'):
        print('chapters with field', f, ':', [n for n in sorted(fields) if f in fields[n]])
    print('cross-over chapters:', [n for n in sorted(fields) if 'cross-over' in fields[n] and 'cross-over: none' not in fields[n]])

if __name__ == '__main__':
    main()
