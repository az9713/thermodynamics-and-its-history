"""welter_search.py : download the OCR of the Annales de chimie et de physique, tomes 3 to 30 (1816 to 1825) and the Table
(IA s3id132076xx to s3id132079xx) and list every hit of 'Welter' and of 'rapport des chaleurs' / 'chaleur(s) specifique(s) des gaz'.
Writes SCR/welter_hits.txt. Prints PASS at the end."""
import sys, os, re, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ia
IDS = {3:'s3id13207680',4:'s3id13207750',5:'s3id13207690',7:'s3id13207740',8:'s3id13207760',9:'s3id13207770',10:'s3id13207780',
       11:'s3id13207790',12:'s3id13207800',13:'s3id13207810',14:'s3id13207820',16:'s3id13207840',17:'s3id13207850',18:'s3id13207860',
       19:'s3id13207870',20:'s3id13207880',21:'s3id13207890',22:'s3id13207900',23:'s3id13207910',24:'s3id13207920',25:'s3id13207930',
       26:'s3id13207940',27:'s3id13207950',28:'s3id13207960',29:'s3id13207970',30:'s3id13207980','T':'s3id13207990'}
S6A = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/s6a/')
out = []
for t, id_ in IDS.items():
    path = S6A + id_ + '_djvu.txt'
    if not os.path.exists(path):
        path = ia.SCR + '/' + id_ + '_djvu.txt'
    if not os.path.exists(path):
        ia.get(f'https://archive.org/download/{id_}/{id_}_djvu.txt', path)
    txt = open(path, encoding='utf-8', errors='replace').read()
    n = 0
    for m in re.finditer(r'Welter|rapport\s+des\s+(?:deux\s+)?chaleurs|chaleurs?\s+sp[ée]cifiques?\s+des\s+gaz', txt, re.I):
        n += 1
        a = max(0, m.start() - 160); b = min(len(txt), m.end() + 200)
        out.append(f'### tome {t} ({id_}) offset {m.start()} page-feed {txt.count(chr(12), 0, m.start())}: ' + re.sub(r'\s+', ' ', txt[a:b]))
    print('tome', t, id_, len(txt), 'hits', n)
open(ia.SCR + '/welter_hits.txt', 'w', encoding='utf-8').write('\n\n'.join(out))
print('PASS', len(out))
