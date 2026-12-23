"""Search an OCR text. Usage: grep.py FILE REGEX [CTX=300] [MAX=12] ; or grep.py FILE @OFFSET [CTX=1500].
Prints PASS last."""
import sys, re
S = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch08/')
f, pat = sys.argv[1], sys.argv[2]
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 300
mx = int(sys.argv[4]) if len(sys.argv) > 4 else 12
p = f if ':' in f else S + f
t = open(p, encoding='utf-8', errors='replace').read()
t = re.sub(r'\s+', ' ', t)
if pat.startswith('@'):
    o = int(pat[1:])
    print(t[max(0, o - ctx // 3):o + ctx])
else:
    n = 0
    last = -10**9
    for m in re.finditer(pat, t, re.I):
        if m.start() - last < ctx:
            continue
        last = m.start()
        n += 1
        if n > mx:
            break
        hd = None
        for h in re.finditer(r'(?:Life of Count R\w+\.?\s*(\d{1,3})\b)|(?:\b(\d{1,3})\s+Life of Count R\w+)', t[max(0, m.start() - 6000):m.start()]):
            hd = h.group(1) or h.group(2)
        print('--- offset', m.start(), '| Ellis running head before it:', hd)
        print(t[max(0, m.start() - ctx):m.start() + ctx].replace('\n', ' '))
    print('matches shown', min(n, mx), 'of', len(re.findall(pat, t, re.I)))
print('PASS')

