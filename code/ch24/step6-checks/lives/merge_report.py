import sys, glob, os
status = sys.argv[1]
d = '.ignore/step6/ch24/parts-lives/'
parts = sorted(glob.glob(d + 'part*.md'))
body = ''
for p in parts:
    t = open(p, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    lines = t.split('\n')
    if lines and lines[0].startswith('STATUS:'):
        t = '\n'.join(lines[1:]).lstrip('\n')
    body += t.rstrip('\n') + '\n\n'
out = 'STATUS: ' + status + '\n\n' + body.rstrip('\n') + '\n'
open('.ignore/step6/ch24/ch24-lives.md', 'w', encoding='utf-8', newline='').write(out)
b = open('.ignore/step6/ch24/ch24-lives.md', 'rb').read()
assert b'\r' not in b and not b.startswith(b'\xef\xbb\xbf')
first = b.split(b'\n')[0].decode()
assert first == 'STATUS: ' + status
print(len(parts), 'parts', len(b), 'bytes', first)
print('PASS')
