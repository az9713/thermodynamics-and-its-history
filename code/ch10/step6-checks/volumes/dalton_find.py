import re, sys
# usage: python -X utf8 -I dalton_find.py OCRFILE REGEX [width]  -> prints hits with nearest preceding running head (OCR, approximate)
f, rx = sys.argv[1], sys.argv[2]
w = int(sys.argv[3]) if len(sys.argv) > 3 else 250
t = re.sub(r'\s+', ' ', open(f, encoding='utf8').read())
H = [(m.start(), m.group(0)) for m in re.finditer(r'(?<![\d.])(\d{2,3}) [A-Z][A-Z ,&]{3,40}\.|[A-Z][A-Z ,&]{3,40}\. (\d{2,3})(?![\d])', t)]
for m in re.finditer(rx, t):
    h = m.start()
    prev = [x[1] for x in H if x[0] < h][-1:]
    print(h, prev, '|', t[max(0, h - w):h + w], '\n')
