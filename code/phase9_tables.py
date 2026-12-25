"""Recalculate selected table columns from the manuscript rows without chapter scripts."""
import csv
from decimal import Decimal as D, getcontext
from datetime import date
from pathlib import Path
import re

getcontext().prec=45
root=Path(__file__).resolve().parents[1]
results=[]


def number(s):
    s=s.removesuffix(' per cent').strip('*$').replace('{,}',',').replace('−','-').replace('·','.').replace(',','.').replace('½','.5')
    scientific=re.fullmatch(r'(\d*\.?\d+)?(?:\\times)?10\^\{(\d+)\}',s)
    if scientific:
        return D(scientific[1] or '1')*10**int(scientific[2])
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

for row,check in table(2,1166,5):
    for col in (2,3):
        if row[col]!='not printed':
            check(col+2,number(row[col])/number(row[1]),3)

for row,check in table(6,631,6):
    check(4,number(row[1])+number(row[2])-number(row[3]))

previous=None
for row,check in table(8,523,7):
    day,month,year=row[0].split()
    current=date(int(year),['Jan.','Feb.','March','April'].index(month)+1,int(day))
    if previous:
        check(3,D((current-previous).days))
    previous=current

for row,check in table(9,1330,18):
    first,last=map(number,row[1:3])
    check(3,last-first)
    check(4,last/first,3)

for row,check in table(12,1540,17):
    if row[2]!='(reference)':
        check(3,100*(number(row[1])/number(row[2])-1),3)

for row,check in table(14,1121,20):
    factor=number(row[4])
    check(2,number(row[1])*factor)
    check(3,number(row[2])/D('.76'),2)
    check(5,100*(factor-1),2)

for row,check in table(14,1323,14):
    check(3,number(row[1])*number(row[2]),5)
    check(5,number(row[4])-number(row[3]))

for row,check in table(15,502,13):
    converted=number(row[1])*D('.3048')*D('1.8')
    check(2,converted,2)
    check(3,100*(converted/D('426.935')-1),2)

for row,check in table(18,899,6):
    t=number(row[0])
    for col,origin in [(2,D('273.7')),(3,D(273))]:
        check(col,100*(1+t/origin).ln()/(1+100/origin).ln(),3)
    check(4,number(row[1])-number(row[2]))
    check(5,number(row[2])-t)

for row,check in table(19,1102,9):
    diff=number(row[4])-number(row[2])
    check(5,diff)
    check(6,100*diff/number(row[2]),2)

for row,check in table(22,623,12):
    check(7,100000*(number(row[6])-number(row[5])))

for row,check in table(27,2901,6):
    heat=number(row[1])+number(row[2])-(number(row[3]) if row[3]!='none printed' else 0)
    check(4,heat)
    check(5,heat/number(row[1]),4)

for row,check in table(28,1622,16):
    check(3,number(row[2])-number(row[1]))

for row,check in table(35,224,4):
    t=number(row[0])
    check(1,D('.25'))
    check(4,D('.25')*(-t/10).exp(),4)

for start in (369,396):
    water=acid=D(0)
    for row,check in table(5,start,4):
        w,a=map(number,row[1:3])
        water+=w
        acid+=a
        check(3,water)
        check(4,acid)
        check(5,1-acid)
        check(6,a/w,2)

for row,check in table(13,1480,4):
    share=100*number(row[0])/D('426.93')
    check(1,share,1)
    check(2,share-100,1)

account=root/'code/ch16/step6-checks/account'
total=D(0)
cum={}
running=[]
with (account/'table1.csv').open() as first,(account/'table2.csv').open() as second:
    for n,(a,b) in enumerate(zip(csv.DictReader(first),csv.DictReader(second),strict=True),1):
        if int(a['n'])!=n or int(b['n'])!=n:
            raise ArithmeticError(n)
        total+=D(a['mu'])
        cum[n]=total
        running.append([n,a['mu'],b['value'],total,total-D(b['value'])])
if len(running)!=231 or [r[0] for r in running if r[-1]]!=[71,123,133,146]:
    raise ValueError('Check historical cumulative totals')
with (root/'phase9-account.csv').open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['row','increment','printed_total','independent_total','difference'])
    out.writerows(running)
for row,check in table(16,175,4):
    t=number(row[0])
    formula=100*((t+273)/273).ln()/(D(373)/273).ln()
    original=100*cum[int(t)]/cum[100]
    check(1,original,3)
    check(2,formula,3)
    check(3,original-formula,3)

for row,check in table(17,1092,4):
    check(3,number(row[1])/D('.733'),2)
    check(4,number(row[2])/D('.728'),2)
    check(5,(273+number(row[0]))/D('308.5'),2)


def coexistence(t,l,g):
    """Coupled Newton solve. Rounded volumes only initialize the two branches."""
    def p(x):
        return 8*t/(3*x-1)-3/x**2

    def slope(x):
        return 6/x**3-24*t/(3*x-1)**2

    def integral(x):
        return 8*t*(3*x-1).ln()/3+3/x

    for _ in range(12):
        dp=p(g)-p(l)
        area=integral(g)-integral(l)-p(l)*(g-l)
        if max(abs(dp),abs(area))<D('1e-35'):
            break
        dg=(area-dp*(g-l))/(dp+slope(g)*(g-l))
        dl=(dp+slope(g)*dg)/slope(l)
        l+=dl
        g+=dg
    else:
        raise ArithmeticError('Equal-area equations failed to converge')
    if not D(1)/3<l<1<g or max(slope(l),slope(g))>=0:
        raise ArithmeticError('Unstable coexistence branch')
    # Differentiate the area relation. Boundary terms cancel by pressure equality.
    latent=8*t*((3*g-1)/(3*l-1)).ln()/3
    return p(l),l,g,latent/(t*(g-l)),latent


curves={}
for row,check in table(26,2840,8):
    t=number(row[0])
    p,l,g,dp,heat=coexistence(t,number(row[2]),number(row[3]))
    curves[t]=(dp,heat)
    check(1,p,5)
    check(2,l,4)
    check(3,g,3)
for row,check in table(26,2851,8):
    dp,heat=curves[number(row[0])]
    check(1,dp,4)
    check(2,heat,3)

for row,check in table(32,151,3):
    check(2,number(row[1])+D('0.00056'))
masses=[]
for row,check in table(32,1626,6):
    if row[0]=='Mean':
        check(3,sum(masses)/len(masses),0)
    else:
        mass=32*number(row[2])/number(row[1])/1429
        masses.append(number(row[3]))
        check(3,mass,0)

for start in (904,920):
    for row,check in table(34,start,11):
        if row[0]!='∞':
            check(1,number(row[0])+273)

# A mixed-unit weight is checked against the adjacent conversion in the text.
chapter7=(root/'ch07/chapter07.md').read_text().splitlines()
converted=chapter7[771].split('these are ')[1].split(' <!--')[0].replace(' and ', ', ').replace(' ','').split(',')
for (row,check),weight in zip(table(7,763,6),converted,strict=True):
    units=[number(token) for token in row[1].split()[::2]]
    grains=sum(v*k for v,k in zip(units,[9216,576,72,1],strict=True))
    if grains!=number(weight):
        raise ArithmeticError('Chapter 7 grain conversion')

p0=D('766.5')
d1,d2=D('13.81'),D('3.611')
p1,p2=p0-d1,p0-d2
v=D('28.40')
for (row,check),value in zip(table(11,800,6),[p1,v*p1/p0,v*d1/p0,p2,v*p2/p0,v*(p2-p1)/p0],strict=True):
    check(1,value,len(row[1].split('.')[1]))
for (row,check),value in zip(table(11,891,3),[d1/(d1-d2),1+d2*p1/((p2-p1)*p2),(p0/p1).ln()/(p2/p1).ln()],strict=True):
    check(2,value,5)

base=(D(8)/11).sqrt()
for row,check in table(20,254,4):
    ratio=base
    if ':' in row[0]:
        numerator,denominator=map(number,row[0].split(':'))
        ratio=numerator/denominator
    check(1,ratio,6)
    check(2,ratio-base,6)

# Scale per cubic millimetre to per cubic centimetre, retaining the source qualifiers.
for (row,check),value in zip(table(23,599,6),[None,D('8.66e14')*1000,D('1e18')*1000,D('6e21'),D('19e18'),D('19e18')],strict=True):
    if value is not None:
        check(4,value)

# Elastic time reversal implies the reflected entries before 0.40.
forward={}
for row,check in table(31,803,11):
    t=number(row[0])
    if t<D('.2'):
        forward[t]=number(row[1])
    elif D('.2')<t<=D('.4'):
        check(1,forward[D('.4')-t])

for row,check in table(36,973,4):
    n=number(row[0])
    check(1,(1+1/n).ln(),len(row[1].split('.')[1]))
    check(2,(1+n).ln()/n,3)

for row,check in table(37,1847,3):
    if row[0]=='this book':
        for j in range(9):
            def tail(index):
                return 365*(-(D(2)*index/D('7.16'))**2).exp()
            check(j+1,tail(j)-(tail(j+1) if j<8 else 0),1)

distances={}
for crystal,start in [('fluorite',1105),('rock salt',1113)]:
    for row,check in table(39,start,5):
        temp=number(row[0])
        check(4,132*(temp-293)/980,1)
        distances[crystal+', '+row[0]]=[abs(number(row[i])-number(row[1])) for i in (2,4)]
for row,check in table(39,1125,6):
    for col,difference in enumerate(distances[row[0]],1):
        check(col,difference,1)

expected={(21,598,6),(21,598,8),(21,603,6),(21,603,8),(29,140,5),
          (22,627,8),(32,1630,4),(32,1631,4),
          (39,1107,5),(39,1111,5),(39,1115,5),(39,1119,5)}
results.sort(key=lambda row:row[:4])
if {(r[0],r[2],r[3]) for r in results if r[-1]=='review'}!=expected:
    raise ValueError('Table differences changed. Review the report.')
if len(results)!=896 or not any(r[:5]==(10,530,536,5,'30.9384') for r in results):
    raise ValueError('Table inventory or Chapter 10 quotient changed')
with (root/'phase9-tables.csv').open('w',newline='') as f:
    out=csv.writer(f,lineterminator='\n')
    out.writerow(['chapter','header_line','row_line','column','source','recalculated','tolerance','result'])
    out.writerows(results)
print(len(results),'cells in',len({(r[0],r[2]) for r in results}),'rows')
print('Mean rate',sum(rates)/len(rates),'titre',D('3.696')*2*D('11.25')*1000/(276*300*D('0.0894')))
for row in results:
    if row[-1]=='review':
        print(row)
