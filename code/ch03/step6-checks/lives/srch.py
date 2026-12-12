import sys, json, urllib.request, urllib.parse
qs = sys.argv[1:]
for q in qs:
    u = "https://archive.org/advancedsearch.php?" + urllib.parse.urlencode([('q',q),('fl[]','identifier'),('fl[]','title'),('fl[]','year'),('fl[]','volume'),('rows','25'),('output','json')])
    try:
        d = json.load(urllib.request.urlopen(u, timeout=60))
        print('##', q)
        for x in d['response']['docs']: print(' ', x.get('identifier'),'|',x.get('year'),'|',x.get('volume'),'|',str(x.get('title'))[:90])
    except Exception as e: print('ERR', q, e)
