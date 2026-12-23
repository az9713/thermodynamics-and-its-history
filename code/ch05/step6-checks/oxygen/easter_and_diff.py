"""Easter 1775 (Gauss/Anonymous Gregorian algorithm) and a word diff of the three printings of Lavoisier's memoir.
The texts are the OCR texts of the scans (see report); quotes in the report were compared with the images.
usage: python -X utf8 -I easter_and_diff.py"""
import datetime, difflib, re, sys
def easter(y):
    a=y%19; b=y//100; c=y%100; d=b//4; e=b%4; f=(b+8)//25; g=(b-f+1)//3
    h=(19*a+b-d-g+15)%30; i=c//4; k=c%4; l=(32+2*e+2*i-h-k)%7; m=(a+11*h+22*l)//451
    mo=(h+l-7*m+114)//31; da=((h+l-7*m+114)%31)+1
    return datetime.date(y,mo,da)
e=easter(1775); print("Easter 1775 =",e, e.strftime("%A"))
for d in (datetime.date(1775,4,26),datetime.date(1778,8,8)):
    print(d, d.strftime("%A"), "days after Easter 1775:", (d-e).days)
SC=(__import__('os').path.expanduser('~') + "/AppData/Local/Temp/claude/s/ch05/oxygen/")
def norm(s):
    s=s.replace('ſ','s')
    return s
def grab(fn, start, end):
    L=open(SC+fn,encoding='utf8').read().split('\n')
    return L[start-1:end]
# line ranges found by grep (OCR files)
A=grab('observationsetm05pari_djvu.txt',23600,23850)   # Rozier 1775, pp. 429-433
B=grab('histoiredelacad75hist_djvu.txt',32480,32790)   # Mem. Acad. 1775 (printed 1778), pp. 520-526
C=grab('oeuvres2_djvu.txt',6943,7230)                  # Oeuvres II 1862, pp. 122-128
def clean(L):
    t=' '.join(x for x in L if x.strip())
    t=t.replace('ſ','s')
    t=re.sub(r'-\s+(?=[a-zéèêàâîôûç])','',t)  # join hyphenated line breaks (approx.)
    t=re.sub(r'\s+',' ',t)
    return t
def words(t): return re.findall(r"[\wéèêàâîôûçëïœ'’-]+",t.lower())
# cut to the memoir body
def body(t,a,b):
    i=t.find(a); j=t.find(b,i); return t[i:j]
tA=body(clean(A),'xiste-t-il',"Tome V, Part. IV") or clean(A)
print(len(tA))
for name,(x,y) in {'Rozier vs Mem':(clean(A),clean(B)),'Mem vs Oeuvres':(clean(B),clean(C))}.items():
    wx,wy=words(x),words(y)
    sm=difflib.SequenceMatcher(None,wx,wy,autojunk=False)
    print('====',name, 'ratio',round(sm.ratio(),3))
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag!='equal' and (i2-i1>1 or j2-j1>1):
            print(tag,'|',' '.join(wx[max(0,i1-3):i2+2])[:200],'||',' '.join(wy[max(0,j1-3):j2+2])[:200])
