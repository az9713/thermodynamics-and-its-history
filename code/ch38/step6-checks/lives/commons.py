import json,sys,time,urllib.request,urllib.parse,re
def api(p):
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(p,format='json'))
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'research-client/1.0'}),timeout=40))
        except Exception as e: time.sleep(8); err=e
    print('ERR',err); return {}
strip=lambda s:re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',str(s))).strip()[:110]
def info(title=None,search=None,n=8):
    p=dict(action='query',prop='imageinfo',iiprop='extmetadata|size')
    if search: p.update(generator='search',gsrsearch=search,gsrnamespace=6,gsrlimit=n)
    else: p['titles']=title
    for pg in api(p).get('query',{}).get('pages',{}).values():
        ii=pg.get('imageinfo',[{}])[0]; m=ii.get('extmetadata',{})
        g=lambda k:strip(m.get(k,{}).get('value',''))
        print(pg['title'],'|',ii.get('width'),'x',ii.get('height'),'|a:',g('Artist'),'|d:',g('DateTimeOriginal'),'|l:',g('LicenseShortName'),'|c:',g('Credit')[:80])
    time.sleep(1.5)
for q in sys.argv[1:]:
    print('##',q)
    if q.startswith('File:'): info(title=q)
    else: info(search=q)
