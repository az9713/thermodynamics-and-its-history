import re,sys,subprocess,os
def get(p):
    f=f'w{p}.html'
    if not os.path.exists(f) or os.path.getsize(f)<20000:
        subprocess.run(['curl','-s','-L','-m','90','-A','research-client/1.0','-o',f,f'http://web.archive.org/web/2025id_/https://einsteinpapers.press.princeton.edu/vol5-doc/{p}'])
    s=open(f,'rb').read()
    try: s=s.decode('utf-8')
    except: s=s.decode('cp1252','replace')
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    t=re.sub(r'\s+',' ',re.sub(r'<[^>]+>',' ',t))
    a=t.find('Page Images') ;i=t.find('( %d of'%p)
    j=t.find('Previous Page Next Page')
    print('== leaf',p,':',t[i:j][:4500])
    m=re.findall(r'https://einsteinpapers[^"\' ]+\.jpg\?zoomFactor=1\.5[^"\' ]*',s)
    if m: open(f'img{p}.url','w').write(m[0].replace('&amp;','&'))
for p in sys.argv[1:]: get(int(p))
