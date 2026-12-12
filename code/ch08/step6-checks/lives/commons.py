"""Search Wikimedia Commons file pages; print title, date, license, artist. Plain client name, 4 s wait.
usage: python -X utf8 -I commons.py "query1" "query2" ..."""
import sys, time, json, urllib.request, urllib.parse, re
UA = 'history-book-research/1.0'
def get(params):
    url = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    return json.load(urllib.request.urlopen(req, timeout=40))
for q in sys.argv[1:]:
    print('=== ', q)
    try:
        r = get({'action': 'query', 'format': 'json', 'generator': 'search', 'gsrsearch': q, 'gsrnamespace': 6,
                 'gsrlimit': 6, 'prop': 'imageinfo', 'iiprop': 'extmetadata|url', 'iiextmetadatafilter': 'LicenseShortName|DateTimeOriginal|Artist|ImageDescription'})
        for p in r.get('query', {}).get('pages', {}).values():
            ii = p.get('imageinfo', [{}])[0]; m = ii.get('extmetadata', {})
            g = lambda k: re.sub('<[^>]+>', '', m.get(k, {}).get('value', ''))[:90]
            print(p['title'], '|', g('LicenseShortName'), '|', g('DateTimeOriginal'), '|', g('Artist'))
    except Exception as e:
        print('ERR', e)
    time.sleep(4)
print('PASS')
