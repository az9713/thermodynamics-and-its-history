import sys,os,urllib.request,concurrent.futures as cf
base=sys.argv[1]
jobs=[]
def add(id_,folder,leaves,suffix='_w1000'):
    for n in leaves:
        fn=os.path.join(base,folder,f'leaf{n}.jpg')
        if not os.path.exists(fn) or os.path.getsize(fn)<5000:
            jobs.append((f'https://archive.org/download/{id_}/page/leaf{n}{suffix}.jpg',fn))
add('transactionsofro20royal','trse',[5,6,7,8]+list(range(177,243)))
add('sim_annalen-der-physik_1850_81_9','ann',range(174,180))
add('sim_the-edinburgh-new-philosophical-journal_april-1849-october-1849_47','enpj',range(36,55))
add('londonedinburghd02lond','pm2',[74,75,76,77,78,79,522,523,524,525,526])
def get(j):
    url,fn=j
    for k in range(3):
        try:
            req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
            d=urllib.request.urlopen(req,timeout=120).read()
            open(fn,'wb').write(d); return fn,len(d)
        except Exception as e:
            err=e
    return fn,str(err)
with cf.ThreadPoolExecutor(6) as ex:
    for r in ex.map(get,jobs): print(r)
