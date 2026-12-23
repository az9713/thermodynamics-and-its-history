"""Join the part files of the lives report into the report file. Usage: build.py [COMPLETE]. Prints PASS last."""
import sys, glob, os
P = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch08/lives/parts/')
OUT = (__import__('os').path.expanduser('~') + '/Downloads/my_history_book/.ignore/step6/ch08/ch08-lives.md')
status = 'STATUS: COMPLETE' if len(sys.argv) > 1 and sys.argv[1] == 'COMPLETE' else 'STATUS: PARTIAL'
parts = sorted(glob.glob(P + 'p*.md'))
body = '\n\n'.join(open(p, encoding='utf-8').read().strip() for p in parts)
open(OUT, 'w', encoding='utf-8', newline='\n').write(status + '\n\n' + body + '\n')
print(status, len(parts), 'parts', os.path.getsize(OUT), 'bytes')
print('PASS')
