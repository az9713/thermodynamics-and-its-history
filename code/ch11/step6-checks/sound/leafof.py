"""leafof.py FILE REGEX : print the 0-based page index (count of form feeds before the hit) and offset of each hit."""
import sys, re
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/sound/')
f = sys.argv[1]
if not ('/' in f or '\\' in f):
    f = SCR + f
t = open(f, encoding='utf-8', errors='replace').read()
print('formfeeds', t.count('\f'))
pat = sys.argv[2].replace(' ', r'\s+')
lim = int(sys.argv[3]) if len(sys.argv) > 3 else 20
n = 0
for m in re.finditer(pat, t, re.I):
    n += 1
    if n > lim:
        break
    print('offset', m.start(), 'pageidx0', t.count('\f', 0, m.start()), '|', t[m.start():m.start() + 70].replace('\n', ' / '))
