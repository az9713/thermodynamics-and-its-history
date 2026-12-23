"""grep.py FILE REGEX [CONTEXT] : print offsets and context of regex hits (case-insensitive, whitespace flexible)."""
import sys, re
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/sound/')
f = sys.argv[1]
if not ('/' in f or '\\' in f):
    f = SCR + f
t = open(f, encoding='utf-8', errors='replace').read()
pat = sys.argv[2].replace(' ', r'\s+')
ctx = int(sys.argv[3]) if len(sys.argv) > 3 else 200
n = 0
for m in re.finditer(pat, t, re.I):
    n += 1
    if n > int(sys.argv[4]) if len(sys.argv) > 4 else 15:
        break
    a = max(0, m.start() - ctx); b = min(len(t), m.end() + ctx)
    print('@', m.start(), '|', t[a:b].replace('\n', ' / '))
    print()
print('hits shown', min(n, 99), 'size', len(t))
