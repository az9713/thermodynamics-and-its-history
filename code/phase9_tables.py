"""Recalculate selected table columns from the manuscript rows without chapter scripts."""
import csv
from decimal import Decimal as D, getcontext
from pathlib import Path
import re

getcontext().prec=45
root=Path(__file__).resolve().parents[1]
results=[]


def number(s):
    s=s.strip('$').replace('−','-').replace('·','.').replace(',','.').replace('½','.5')
    m=re.fullmatch(r'(\d+)\\tfrac\{(\d+)\}\{(\d+)\}',s)
    if m:
        return D(m[1])+D(m[2])/D(m[3])
    return D(s)


def table(ch,start,size):
    chapter=(root/f'ch{ch:02}/chapter{ch:02}.md').read_text().splitlines()
    if not chapter[start].startswith('|--') or chapter[start+size+1].startswith('|'):
        raise ValueError((ch,start))
    for j in range(start+1,start+size+1):
        cells=[s.strip() for s in chapter[j].strip('|').split('|')]

        def check(col,value,places=None):
            target=number(cells[col])
            tol=0 if places is None else D('0.5')*D(10)**-places
            results.append((ch,start,j+1,col+1,cells[col],str(value),str(tol),
                            'match' if abs(value-target)<=tol else 'review'))
        yield cells,check


p0=D(233)/8
for row,check in table(1,673,25):
    setting=number(row[0])
    expected=p0*48/setting
    residual=number(row[3])-expected
    check(1,setting/4)
    check(5,p0+number(row[2]))
    check(6,expected)
    check(7,residual,4)
    check(8,100*residual/expected,3)

for start,size,added,initial in [(1121,10,1,42),(1136,20,2,38)]:
    prior=D(initial)
    for row,check in table(3,start,size):
        count=number(row[0])
        for vessel,col in [(D(0),6),(D('1.5'),8)]:
            check(col,prior+(212-prior)*added/(count+vessel),2)
        prior=number(row[3])

for row,check in table(4,544,11):
    check(6,number(row[3])+17500*number(row[4])/number(row[2]),2)
    check(7,number(row[5])-212)

for row,check in table(10,530,10):
    check(4,number(row[2].split()[0])/D('0.07321'),len(row[4].split('.')[1]))

for start,size in [(567,14),(586,23)]:
    for row,check in table(21,start,size):
        product=number(row[1])*number(row[2])
        check(4 if start==567 else 5,product)
        if start==586:
            check(7,product/number(row[3]),6)
            if row[0] in ('NaBr','ZnCl2'):
                corrected={'NaBr':23+80,'ZnCl2':66+71}[row[0]]*number(row[2])
                if corrected!=number(row[5]) or abs(corrected/number(row[3])-number(row[7]))>D('0.0000005'):
                    raise ArithmeticError(row[0])

for start,size in [(613,18),(638,17),(660,10)]:
    for row,check in table(25,start,size):
        a,b=map(number,row[1].split(' − '))
        check(2 if start==660 else 3,a-b)

rates=[]
for row,check in table(29,131,18):
    t,Y=map(number,row[:2])
    u=3-2*Y/D('10.21')
    rate=-u.log10()/t
    rates.append(rate)
    check(2,u,4)
    check(3,rate,5)
    check(4,rate,4)

for row,check in table(29,1945,12):
    check(3,number(row[2])/number(row[1]),4)

for ch,start,size in [(30,864,12),(33,328,9),(38,1351,12)]:
    for row,check in table(ch,start,size):
        diff=number(row[1])-number(row[2])
        check(3,-diff if ch==30 else diff)

expected={(10,536,5),(21,598,6),(21,598,8),(21,603,6),(21,603,8),(29,140,5)}
if {(r[0],r[2],r[3]) for r in results if r[-1]=='review'}!=expected:
    raise ValueError('Table differences changed. Review the report.')
with (root/'phase9-tables.csv').open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['chapter','header_line','row_line','column','source','recalculated','tolerance','result'])
    out.writerows(results)
print(len(results),'cells in',len({(r[0],r[2]) for r in results}),'rows')
print('Mean rate',sum(rates)/len(rates),'titre',D('3.696')*2*D('11.25')*1000/(276*300*D('0.0894')))
for row in results:
    if row[-1]=='review':
        print(row)
