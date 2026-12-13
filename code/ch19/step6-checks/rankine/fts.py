"""Archive.org full-text search (read only). Usage: python -X utf8 -I fts.py "phrase" YEAR_FROM YEAR_TO
Prints id | year | title for hits whose year is in the range, oldest first. Last line PASS."""
import json, sys, urllib.parse, urllib.request

phrase, y0, y1 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
q = '"%s"' % phrase.replace('"', '')
rows = []
for page in (1, 2, 3):
    u = 'https://archive.org/services/search/beta/page_production/?' + urllib.parse.urlencode(
        {'service_backend': 'fts', 'user_query': q, 'hits_per_page': '50', 'page': str(page)})
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-client'}), timeout=60).read().decode()
    except Exception as e:
        print('ERR page', page, e)
        break
    hits = json.loads(r).get('response', {}).get('body', {}).get('hits', {}).get('hits', [])
    for h in hits:
        f = h.get('fields', {})
        y = str(f.get('year') or f.get('date') or '')[:4]
        if y.isdigit() and y0 <= int(y) <= y1:
            rows.append((int(y), f.get('identifier'), (f.get('title') or '')[:70]))
    if len(hits) < 50:
        break
for y, i, t in sorted(rows):
    print(i, '|', y, '|', t)
print('rows in range', len(rows))
print('PASS')
