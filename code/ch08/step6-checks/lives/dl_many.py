"""Download the OCR texts of the items of the lives task (one process). Prints PASS last."""
import urllib.request, os
S = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch08/lives/')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120 Safari/537.36'}
ITEMS = ['memoirofsirbenja00elli', 'royalinstitution00jonerich', 'royalinstitutio00jonegoog',
         'memoirslifesirh00davygoog', 'memoirslifesirh01davygoog', 'b3377965x', 'collectedworkss01davygoog']
for i in ITEMS:
    try:
        r = urllib.request.Request('https://archive.org/download/%s/%s_djvu.txt' % (i, i), headers=UA)
        b = urllib.request.urlopen(r, timeout=300).read()
        open(S + i + '.txt', 'wb').write(b)
        print(i, len(b))
    except Exception as e:
        print(i, 'FAIL', e)
print('PASS')
