"""cut.py FILE START END : print text between offsets with whitespace collapsed."""
import sys, re
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/sound/')
f = sys.argv[1]
if not ('/' in f or '\\' in f):
    f = SCR + f
t = open(f, encoding='utf-8', errors='replace').read()
a, b = int(sys.argv[2]), int(sys.argv[3])
print(re.sub(r'[ \t]+', ' ', re.sub(r'\n\s*\n+', '\n', t[a:b])))
