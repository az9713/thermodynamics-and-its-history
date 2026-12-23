import sys, os, re, urllib.request
# usage: python -X utf8 -I get_ocr.py ID [ID ...]  -> saves ID_djvu.txt in the S6b scratch text folder and prints a profile
D = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch10/volumes/txt')
os.makedirs(D, exist_ok=True)
for i in sys.argv[1:]:
    out = f'{D}/{i}_djvu.txt'
    if not os.path.exists(out):
        try:
            data = urllib.request.urlopen(f'https://archive.org/download/{i}/{i}_djvu.txt', timeout=300).read()
            open(out, 'wb').write(data)
        except Exception as e:
            print(i, 'ERR', e); continue
    t = open(out, encoding='utf8').read()
    print(i, len(t), '| Dalton', len(re.findall('Dalton', t)), '| INTRODUCTION', len(re.findall('INTRODUCTION', t)),
          '| Berthollet', len(re.findall('BERTHOLLET|Berthollet', t)), '|', re.sub(r'\s+', ' ', t[:200]))
