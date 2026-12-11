import urllib.request, sys
ids = ['bim_eighteenth-century_the-life-of-the-honourab_birch-thomas_1744','bim_eighteenth-century_the-works-of-the-honoura_boyle-robert_1744_1','b30324889','bim_eighteenth-century_the-posthumous-works-of-_hooke-robert_1705','bim_early-english-books-1641-1700_a-continuation-of-new-ex_boyle-robert_1682','b30330245','b30331171_0002','bim_eighteenth-century_the-history-of-the-royal_birch-thomas_1756_1','bim_eighteenth-century_the-history-of-the-royal_birch-thomas_1756_2','bim_eighteenth-century_the-history-of-the-royal_birch-thomas_1756_3','bim_early-english-books-1641-1700_a-defence-of-the-doctrin_boyle-robert_1662']
for i in ids:
    try:
        d=urllib.request.urlopen(f'https://archive.org/download/{i}/{i}_djvu.txt',timeout=180).read()
        open(i[:40].replace('/','_')+'_'+i[-12:]+'.txt','wb').write(d); print(i,len(d))
    except Exception as e: print('ERR',i,e)
