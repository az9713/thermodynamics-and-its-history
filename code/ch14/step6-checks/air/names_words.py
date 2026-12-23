# First-use pages of names and words in memoirs 1-5 (OCR; page = leaf-34 to p.209, leaf-36 from p.237; 210-236 uncertain)
import re,sys
import json
import re as _re
T=[_re.sub(r'\s+',' ',_re.sub(r'-\s*\n\s*','',t)) for t in json.load(open((__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch14/air/leaves.json'),encoding='utf-8'))]
def page(leaf):
    if leaf<=243: return str(leaf-34)
    if leaf>=273: return str(leaf-36)
    return '%d-%d(?)'%(leaf-36,leaf-34)
rng=[(49,364)]
pats={'Gay-Lussac':r'Gay-?Lussac','Dalton':r'Dalton','Rudberg':r'Rudberg','Magnus':r'Magnus','Dulong':r'Dulong','Petit':r'Petit','Biot':r'\bBiot','Arago':r'Arago','Pouillet':r'Pouillet','Babinet':r'Babinet','Despretz':r'Despretz','Bravais':r'Bravais','Izarn':r'Izarn','Bertrand':r'Bertrand','Lissajous':r'Lissajous','Silbermann':r'Silbermann','Berzelius':r'Berz[ée]lius','Bunten':r'Bunten','Golaz':r'Golaz','Gilbert':r'Gilbert','Lavoisier':r'Lavoisier','Laplace':r'Laplace','Lamé':r'Lam[ée]\b','Biot+Arago':r'Biot et Arago','Schumacher':r'Schumacher','Fortin':r'Fortin','Gambey':r'Gambey','Pelouze':r'Pelouze','Dumas':r'\bDumas','Thenard':r'Th[ée]nard','Mariotte':r'Mariotte','Delaroche':r'Delaroche','B[ée]rard':r'B[ée]rard','Laroche':r'Laroche','Pambour':r'Pambour','Ampère':r'Amp[èe]re','Clément':r'Cl[ée]ment','Desormes':r'Desormes','Poisson':r'Poisson','Kupffer':r'Kupffer','Bessel':r'Bessel','Bohnenberger':r'Bohnenberger','Fresnel':r'Fresnel','Deleuil':r'Deleuil','Salleron':r'Salleron','Fastré':r'Fastr[ée]','Haüy':r'Ha[üu]y','Stas':r'\bStas\b','Marignac':r'Marignac','Erdmann':r'Erdmann','Marchand':r'Marchand','Svanberg':r'Svanberg','Thomson':r'Thomson','Saussure':r'Saussure','Morin':r'Morin\b','Berthollet':r'Berthollet','Davy':r'\bDavy','Priestley':r'Priestley','Humboldt':r'Humboldt','Brewster':r'Brewster'}
words={'thermomètre à air':r'thermom[èe]tre\s+[àa]\s+air','force élastique':r'force\s+[ée]lastique','coefficient de dilatation':r'coefficient\s+de\s+dilatation','loi de Mariotte':r'loi\s+de\s+Mariotte','loi de Gay-Lussac':r'loi\s+de\s+Gay-?Lussac','cubique':r'cubique','dilatation cubique':r'dilatation\s+cubique','thermomètre normal':r'thermom[èe]tre\s+normal','chaleur spécifique':r'chaleur\s+sp[ée]cifique','force expansive':r'force\s+expansive','tension':r'\btension\b','fluides élastiques':r'fluides\s+[ée]lastiques','pression':r'\bpression\b','degré':r'\bdegr[ée]s?\b','température':r'temp[ée]rature'}
def scan(d,label):
    print('==',label)
    for k,p in d.items():
        rx=re.compile(p,re.I); hits=[]
        for leaf in range(49,365+1):
            if leaf>=len(T): break
            for m in rx.finditer(T[leaf-1]):  # leaf index guess: T[leaf-1]
                hits.append((leaf,m.start()))
        if hits:
            l=hits[0][0]; s=T[l-1][max(0,hits[0][1]-70):hits[0][1]+90].replace('\n',' ')
            allp=sorted(set(page(h[0]) for h in hits),key=lambda x:int(x.split('-')[0]))
            print('%-22s n=%3d first p.%s | pages %s'%(k,len(hits),page(l),','.join(allp[:40])))
        else: print('%-26s none'%k)
scan(pats,'names'); scan(words,'words')
print('PASS')
