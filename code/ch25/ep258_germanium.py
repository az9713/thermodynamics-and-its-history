"""Winkler, J. prakt. Chem. 34 (1886), 182–183, 201–203, 212, 224.
Every arithmetic expression is a ratio of the published decimals, not a
claim about hidden extra digits of a balance or about an intended correction.
"""
from datetime import date,timedelta
from fractions import Fraction as F

count = 0
def check(test):
    global count
    assert test
    count += 1

def near(a,s):
    check(abs(a-F(s))<F(1,2*10**len(s.split('.')[1])))

for d in [25,26,27]:
    check(date(1886,2,d).weekday()==d-22)
check(date(1886,2,14)+timedelta(days=12)==date(1886,2,26))
check(date(1886,2,15)+timedelta(days=12)==date(1886,2,27))
telegram=date(1886,2,17)+timedelta(days=12)
check(telegram==date(1886,3,1) and telegram.weekday()==0)
check((telegram-date(1886,2,26)).days==3)
check(date(1889,6,4).weekday()==1)
check(1889-1869==20)
def numbers(s):
    return list(map(F,s.split()))

for measured, predicted, diff, percent in [
        ('72.32','72','0.32','0.444'), ('5.469','5.5','-0.031','-0.564'),
        ('4.703','4.7','0.003','0.0638'),('1.887','1.9','-0.013','-0.684')]:
    check(F(measured)-F(predicted)==F(diff))
    near(100*F(diff)/F(predicted),percent)
ge, o2, cl4=numbers('72.32 31.92 141.48')
check(ge+o2==F('104.24') and ge+cl4==F('213.80'))
near(ge/F('5.469'),'13.224')
near((ge+o2)/F('4.703'),'22.165')
near((ge+cl4)/F('1.887'),'113.302')
near((ge+cl4)/F('1.887'),'113.3')
check(F('113.3')-113==F('0.3'))
check(86-100==-14)
check((57+115)==2*86)

# Titre inversion. No volumes supplied.
rows=[
    ('0.1067 0.076112 66.177 72.31','71.3327','56.8582'),
    ('0.1258 0.083212 66.146 72.41','66.1463','72.4096'),
    ('0.2223 0.147136 66.188 72.27','66.1880','72.2746'),
    ('0.2904 0.192190 66.182 72.29','66.1811','72.2969')]
weights=[]
reported=[]
percentages=[]
for line,pct,wt in rows:
    x,y,p,a=numbers(line)
    inferred=cl4*(x/y-1)
    inferred_p=cl4*(100/p-1)
    near(100*y/x,pct)
    near(inferred,wt)
    near(inferred_p,line.split()[-1])
    check(100*cl4/(cl4+inferred)==100*y/x)
    weights.append(inferred)
    reported.append(a)
    percentages.append(p)
    if round(100*y/x,3)!=p:
        print('FLAG:',line,'masses give',float(100*y/x),float(inferred))
    if x==F('0.1067'):
        check(x*p/100==F('0.070610859'))
        near(100*y/p,'0.115013')
    # Existence of a pair consistent with rounding, holding exact printed y
    if x!=F('0.1067'):
        check(abs(100*y/p-x)<=F('0.00005'))
    else:
        check(100*(y-F('0.0000005'))/(x+F('0.00005'))>F('71.29')>p+F('0.0005'))
check(sum(reported)/4==ge)
near(sum(weights)/4,'68.460')
near(sum(weights[1:])/3,'72.3271')
near(sum(weights[1:])/3,'72.33')
check(sum(percentages)/4==F('66.17325'))
near(sum(percentages)/4,'66.17')
near(100*cl4/(cl4+ge),'66.17')
near(100*ge/(cl4+ge),'33.83')
near(100*ge/(ge+o2),'69.38')
near(100*o2/(ge+o2),'30.62')
check(F('70.38')+F('29.62')==100)
check(F('70.38')-F('69.38')==F('30.62')-F('29.62')==1)
beta=(F('1.9')/F('1.887')-1)/18
near(beta*10000,'3.827')
check(F('1.887')*(1+18*beta)==F('1.9'))
print(count,'checks')
print('PASS')
