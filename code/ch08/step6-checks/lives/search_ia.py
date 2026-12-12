"""Search archive.org by title/creator/year. Usage: search_ia.py 'QUERY' [ROWS]. Prints PASS last."""
import sys, urllib.request, urllib.parse, json
q = sys.argv[1]
rows = sys.argv[2] if len(sys.argv) > 2 else '25'
u = 'https://archive.org/advancedsearch.php?q=%s&fl[]=identifier&fl[]=title&fl[]=year&fl[]=creator&rows=%s&output=json' % (urllib.parse.quote(q), rows)
r = urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36'})
d = json.loads(urllib.request.urlopen(r, timeout=120).read())
for x in d['response']['docs']:
    print(x.get('identifier'), '|', x.get('year'), '|', str(x.get('title'))[:90], '|', str(x.get('creator'))[:40])
print('found', d['response']['numFound'])
print('PASS')
