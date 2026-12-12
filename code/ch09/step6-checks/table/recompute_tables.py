"""Recompute the entries of Dalton's table of 1805 (Mem. Manch. 2nd ser. vol. 1, p. 287)
and the plate of 1808 (New System, Part I, p. 219, Plate IV explanation), exact fractions.

Data are typed from the page images (leaf 313 of memoirsofliterar01lite; leaf 235 of b33286206_0001).
FLAG = printed number differs from the sum.  A FLAG is not a script failure.
The compositions of 1805 are NOT stated in the 1805 paper.  Column 'comp 1808' is the composition
that p. 219 (1808) prints for the same name; column 'agent inference' is a search result of this
script (not in either text).
"""
from fractions import Fraction as F
from itertools import product

# ---------- 1805 table, p. 287, in printed order ----------
T1805 = [
 ('Hydrogen', '1'), ('Azot', '4.2'), ('Carbone', '4.3'), ('Ammonia', '5.2'), ('Oxygen', '5.5'),
 ('Water', '6.5'), ('Phosphorus', '7.2'), ('Phosphuretted hydrogen', '8.2'), ('Nitrous gas', '9.3'),
 ('Ether', '9.6'), ('Gaseous oxide of carbone', '9.8'), ('Nitrous oxide', '13.7'), ('Sulphur', '14.4'),
 ('Nitric acid', '15.2'), ('Sulphuretted hydrogen', '15.4'), ('Carbonic acid', '15.3'), ('Alcohol', '15.1'),
 ('Sulphureous acid', '19.9'), ('Sulphuric acid', '25.4'), ('Carburetted hydrogen from stag. water', '6.3'),
 ('Olefiant gas', '5.3'),
]
assert len(T1805) == 21
w05 = {n: F(v) for n, v in T1805}

# ---------- 1808 Plate IV explanation, p. 219 ----------
E1808 = [  # (fig, name, weight)
 (1,'Hydrogen',1),(2,'Azote',5),(3,'Carbone',5),(4,'Oxygen',7),(5,'Phosphorus',9),(6,'Sulphur',13),
 (7,'Magnesia',20),(8,'Lime',23),(9,'Soda',28),(10,'Potash',42),(11,'Strontites',46),(12,'Barytes',68),
 (13,'Iron',38),(14,'Zinc',56),(15,'Copper',56),(16,'Lead',95),(17,'Silver',100),(18,'Platina',100),
 (19,'Gold',140),(20,'Mercury',167)]
assert len(E1808) == 20
w08 = {n: F(w) for _, n, w in E1808}
# compounds: (fig, name, printed weight, composition as printed {constituent: count})
C1808 = [
 (21,'Water or steam',8,{'Oxygen':1,'Hydrogen':1}),
 (22,'Ammonia',6,{'Azote':1,'Hydrogen':1}),
 (23,'Nitrous gas',12,{'Azote':1,'Oxygen':1}),
 (24,'Olefiant gas',6,{'Carbone':1,'Hydrogen':1}),
 (25,'Carbonic oxide',12,{'Carbone':1,'Oxygen':1}),
 (26,'Nitrous oxide',17,{'Azote':2,'Oxygen':1}),
 (27,'Nitric acid',19,{'Azote':1,'Oxygen':2}),
 (28,'Carbonic acid',19,{'Carbone':1,'Oxygen':2}),
 (29,'Carburetted hydrogen',7,{'Carbone':1,'Hydrogen':2}),
 (30,'Oxynitric acid',26,{'Azote':1,'Oxygen':3}),
 (31,'Sulphuric acid',34,{'Sulphur':1,'Oxygen':3}),
 (32,'Sulphuretted hydrogen',16,{'Sulphur':1,'Hydrogen':3}),
 (33,'Alcohol',16,{'Carbone':3,'Hydrogen':1}),
 (34,'Nitrous acid',31,{'Nitric acid':1,'Nitrous gas':1}),
 (35,'Acetous acid',26,{'Carbone':2,'Water or steam':2}),
 (36,'Nitrate of ammonia',33,{'Nitric acid':1,'Ammonia':1,'Water or steam':1}),
 (37,'Sugar',35,{'Alcohol':1,'Carbonic acid':1}),
]
assert len(C1808) == 17
for _, n, w, _c in C1808:
    w08[n] = F(w)

print('=== 1808 plate: printed weight against sum of constituents (p. 219) ===')
bad08 = 0
for fig, n, w, comp in C1808:
    s = sum(w08[k] * c for k, c in comp.items())
    flag = '' if s == w else '  FLAG'
    if flag: bad08 += 1
    cs = ' + '.join(f'{c} {k}' for k, c in comp.items())
    print(f'{fig:2d} {n:24s} printed {w:3d}  sum {str(s):>4s}  [{cs}]{flag}')
print('1808 plate FLAGS:', bad08)

# text of p. 215 (1808): weights stated in the text
P215 = {'Water or steam':(None,'1:7'), 'Ammonia':(None,'1:5'), 'Nitric acid':(19,None), 'Nitrous oxide':(17,None),
        'Nitrous acid':(31,None), 'Oxynitric acid':(26,None), 'Carbonic acid':(19,None)}
for n, (w, _r) in P215.items():
    if w is not None:
        pr = [c for c in C1808 if c[1] == n][0][2]
        print(f'p.215 text {n}: {w}; plate {pr}; agree: {w == pr}')
print('p.215 text: carbonic oxide "nearly 12"; plate 12')
print('p.215 text: nitrous gas atoms weigh 5 and 7 -> 12; plate 12:', w08['Azote'] + w08['Oxygen'] == 12)

# ---------- 1805 entries against the 1808 compositions (names matched by agent) ----------
MATCH = {  # 1805 name -> (1808 composition by names of 1805 table constituents)
 'Water': {'Hydrogen':1,'Oxygen':1},
 'Ammonia': {'Azot':1,'Hydrogen':1},
 'Nitrous gas': {'Azot':1,'Oxygen':1},
 'Gaseous oxide of carbone': {'Carbone':1,'Oxygen':1},
 'Nitrous oxide': {'Azot':2,'Oxygen':1},
 'Nitric acid': {'Azot':1,'Oxygen':2},
 'Sulphuretted hydrogen': {'Sulphur':1,'Hydrogen':3},
 'Carbonic acid': {'Carbone':1,'Oxygen':2},
 'Alcohol': {'Carbone':3,'Hydrogen':1},
 'Sulphuric acid': {'Sulphur':1,'Oxygen':3},
 'Carburetted hydrogen from stag. water': {'Carbone':1,'Hydrogen':2},
 'Olefiant gas': {'Carbone':1,'Hydrogen':1},
}
SIMPLE = ['Hydrogen','Azot','Carbone','Oxygen','Phosphorus','Sulphur']
print()
print('=== 1805 table: printed entry, sum by the composition that 1808 prints for the same name, FLAG ===')
print('(the 1805 paper states no composition; "not stated" for the 6 simple bodies and for entries with no 1808 composition)')
flag05 = 0
for n, v in T1805:
    p = w05[n]
    if n in SIMPLE:
        print(f'{n:40s} printed {str(v):>5s}  simple body in the table (no composition)')
        continue
    comp = MATCH.get(n)
    if comp is None:
        print(f'{n:40s} printed {str(v):>5s}  composition: not stated (no entry of this name on p. 219 of 1808)')
        continue
    s = sum(w05[k] * c for k, c in comp.items())
    fl = '' if s == p else '  FLAG'
    if fl: flag05 += 1
    cs = ' + '.join(f'{c} {k}' for k, c in comp.items())
    print(f'{n:40s} printed {str(v):>5s}  sum {str(float(s)):>5s}  diff {str(float(s-p)):>5s}  [1808 composition: {cs}]{fl}')
print('1805 FLAGS against 1808 compositions:', flag05)

# ---------- agent inference: which combination of the table's own entries gives the printed number exactly ----------
print()
print('=== agent inference (NOT in either text): sums of at most 3 units of the simple bodies, and of other entries,')
print('    that reproduce a printed 1805 number exactly (searched over counts 0..3 of the 6 simple bodies) ===')
for n, v in T1805:
    if n in SIMPLE: continue
    p = w05[n]
    hits = []
    for counts in product(range(0, 4), repeat=len(SIMPLE)):
        if sum(counts) == 0 or sum(counts) > 4: continue
        s = sum(w05[k] * c for k, c in zip(SIMPLE, counts))
        if s == p:
            hits.append(' + '.join(f'{c} {k}' for k, c in zip(SIMPLE, counts) if c))
    print(f'{n:40s} {str(v):>5s}: {hits if hits else "no combination of <=4 simple atoms"}')

# ---------- changes 1805 -> 1808 ----------
print()
print('=== changes 1805 (p. 287) -> 1808 (p. 219), entries present in both (names matched by agent) ===')
PAIR = [('Hydrogen','Hydrogen'),('Azot','Azote'),('Carbone','Carbone'),('Oxygen','Oxygen'),('Phosphorus','Phosphorus'),
        ('Sulphur','Sulphur'),('Water','Water or steam'),('Ammonia','Ammonia'),('Nitrous gas','Nitrous gas'),
        ('Gaseous oxide of carbone','Carbonic oxide'),('Nitrous oxide','Nitrous oxide'),('Nitric acid','Nitric acid'),
        ('Sulphuretted hydrogen','Sulphuretted hydrogen'),('Carbonic acid','Carbonic acid'),('Alcohol','Alcohol'),
        ('Sulphuric acid','Sulphuric acid'),('Carburetted hydrogen from stag. water','Carburetted hydrogen'),
        ('Olefiant gas','Olefiant gas')]
for a, b in PAIR:
    x, y = w05[a], w08[b]
    print(f'{a:40s} 1805 {str(float(x)):>5s}  1808 {str(float(y)):>5s}  change {str(float(y-x)):>5s}  ratio {float(y/x):.3f}')
print('only in 1805:', [n for n, _ in T1805 if n not in [a for a, _ in PAIR]])
print('only in 1808 plate (elements, 20 minus the 6 shared): ', [n for _, n, _ in E1808 if n not in ('Hydrogen','Azote','Carbone','Oxygen','Phosphorus','Sulphur')])
print('oxygen/hydrogen ratio: 1805', w05['Oxygen'], '1808', w08['Oxygen'])
print('1808 water = 8 = 1 + 7; 1805 water 6.5 = 1 + 5.5')

# the 1805 sums that flag: sulphur oxides
print()
print('check: 1805 sulphureous acid 19.9 = sulphur + oxygen?', w05['Sulphur'] + w05['Oxygen'] == w05['Sulphureous acid'])
print('check: 1805 sulphuric acid 25.4 = sulphur + 2 oxygen?', w05['Sulphur'] + 2 * w05['Oxygen'] == w05['Sulphuric acid'])
print('PASS')
