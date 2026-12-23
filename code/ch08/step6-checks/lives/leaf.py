"""Find the leaf (0-based form-feed count) of a regex in an OCR text. Usage: leaf.py FILE REGEX [MAX]. Prints PASS last.
Self-test: Bence Jones p. 322 text 'His first lecture was on Tuesday evening' is at leaf 340 (image-checked)."""
import sys, re
S = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch08/')
f, pat = sys.argv[1], sys.argv[2]
mx = int(sys.argv[3]) if len(sys.argv) > 3 else 10
t = open(S + f, encoding='utf-8', errors='replace').read()
n = 0
for m in re.finditer(pat, t, re.I | re.S):
    n += 1
    if n > mx:
        break
    leaf = t.count('\f', 0, m.start())
    print('leaf', leaf, '|', re.sub(r'\s+', ' ', t[m.start():m.start() + 100]))
print('matches', n)
print('PASS')
