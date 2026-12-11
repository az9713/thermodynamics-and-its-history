import urllib.request, urllib.parse, json, sys, re, html
import time
def api(**p):
    p['format']='json'
    u='https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for k in range(6):
        try:
            time.sleep(3)
            return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60))
        except Exception as e:
            if '429' in str(e): time.sleep(20*(k+1)); continue
            raise
    raise RuntimeError('429 persists')
def cat(name,limit=60):
    d=api(action='query',list='categorymembers',cmtitle='Category:'+name,cmtype='file',cmlimit=limit)
    return [x['title'] for x in d['query']['categorymembers']]
def subcats(name):
    d=api(action='query',list='categorymembers',cmtitle='Category:'+name,cmtype='subcat',cmlimit=50)
    return [x['title'] for x in d['query']['categorymembers']]
def info(titles):
    out={}
    for i in range(0,len(titles),20):
        d=api(action='query',titles='|'.join(titles[i:i+20]),prop='imageinfo',iiprop='url|extmetadata|size',iiextmetadatafilter='Artist|DateTimeOriginal|ObjectName|Credit|LicenseShortName|ImageDescription|Permission|Restrictions|Categories')
        for pg in d['query']['pages'].values():
            ii=pg.get('imageinfo',[{}])[0]
            m=ii.get('extmetadata',{})
            g=lambda k: re.sub(r'<[^>]+>','',html.unescape(m.get(k,{}).get('value',''))).strip()
            out[pg['title']]=dict(artist=g('Artist')[:100],date=g('DateTimeOriginal')[:60],lic=g('LicenseShortName'),desc=g('ImageDescription')[:150],credit=g('Credit')[:100],w=ii.get('width'),h=ii.get('height'))
    return out
if __name__=='__main__':
    for c in sys.argv[1:]:
        try:
            fs=cat(c); print('##',c,len(fs),'subcats:',subcats(c)[:12])
            for t,v in info(fs[:40]).items(): print(' ',t,'|',v['date'],'|',v['artist'],'|',v['lic'],'|',v['desc'][:110])
        except Exception as e: print('ERR',c,e)
