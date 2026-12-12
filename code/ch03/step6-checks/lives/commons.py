import sys, json, urllib.request, urllib.parse, re, time
UA={'User-Agent':'research-script/1.0'}
def api(p):
    p.update(format='json')
    r=urllib.request.Request("https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode(p),headers=UA)
    for k in range(4):
        try:
            time.sleep(1.5); return json.load(urllib.request.urlopen(r,timeout=60))
        except Exception as e:
            print('retry',e); time.sleep(10)
    return {'query':{'pages':{},'categorymembers':[],'search':[]}}
def strip(s): return re.sub(r'<[^>]+>','',s or '').replace('\n',' ').strip()[:160]
def info(titles):
    out=[]
    for i in range(0,len(titles),40):
        d=api({'action':'query','prop':'imageinfo','iiprop':'extmetadata|size','titles':'|'.join(titles[i:i+40])})
        for pg in d['query']['pages'].values():
            ii=pg.get('imageinfo',[{}])[0]; m=ii.get('extmetadata',{})
            g=lambda k: strip(m.get(k,{}).get('value'))
            out.append((pg['title'],g('ObjectName') or g('ImageDescription'),g('Artist'),g('DateTimeOriginal'),g('LicenseShortName'),g('Credit'),ii.get('width'),ii.get('height')))
    return out
mode=sys.argv[1]
for arg in sys.argv[2:]:
    print('########', arg)
    if mode=='cat':
        d=api({'action':'query','list':'categorymembers','cmtitle':'Category:'+arg,'cmtype':'file','cmlimit':'60'})
        t=[x['title'] for x in d['query']['categorymembers']]
    else:
        d=api({'action':'query','list':'search','srsearch':arg,'srnamespace':6,'srlimit':'12'})
        t=[x['title'] for x in d['query']['search']]
    for r in info(t): print(' | '.join(str(x) for x in r))
