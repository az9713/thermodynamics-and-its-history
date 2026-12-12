"""grep an OCR file with whitespace-tolerant regex; print offsets and context.
python -X utf8 -I grep_ocr.py FILE PATTERN [CONTEXT=200] [MAXHITS=40]"""
import sys, re
f, pat = sys.argv[1], sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 200
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 40
t = open(f, encoding='utf8', errors='replace').read()
pat = pat.replace(' ', r'\s+')
n = 0
for m in re.finditer(pat, t, re.I):
    n += 1
    if n > mx: break
    a, b = max(0, m.start() - ctx), min(len(t), m.end() + ctx)
    print(f'--- hit {n} @ {m.start()}')
    print(t[a:b].replace('\n', ' | '))
print('total hits shown', min(n, mx), 'of', n if n <= mx else '>' + str(mx))
