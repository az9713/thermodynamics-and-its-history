import urllib.request, urllib.parse, json, sys
qs = [
 'title:(works of the honourable robert boyle) AND year:[1744 TO 1772]',
 'title:(life of the honourable robert boyle)',
 'title:(posthumous works of robert hooke)',
 'title:(philaretus)',
 'title:(continuation of new experiments) AND creator:boyle',
 'title:(history of the royal society of london) AND creator:birch',
 'creator:(boyle, robert) AND year:[1660 TO 1692]',
 'title:(experimental philosophy) AND creator:power AND year:[1664 TO 1664]',
 'title:(new digester) AND creator:papin',
 'creator:(burnet) AND title:(funeral sermon) AND boyle',
]
for q in qs:
    u='https://archive.org/advancedsearch.php?'+urllib.parse.urlencode({'q':q,'fl[]':['identifier','title','year','creator'],'rows':15,'output':'json'},doseq=True)
    try:
        d=json.load(urllib.request.urlopen(u,timeout=60))
        print('##',q)
        for x in d['response']['docs']: print(' ',x.get('identifier'),'|',str(x.get('title'))[:90],'|',x.get('year'),'|',str(x.get('creator'))[:40])
    except Exception as e: print('ERR',q,e)
