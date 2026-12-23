"""merge.py [COMPLETE]: write the report file from the part files in SCR/parts (sorted by name).
Line 1 is STATUS: PARTIAL unless the argument COMPLETE is given."""
import sys, glob, os
SCR = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch11/sound/parts/')
OUT = (__import__('os').path.expanduser('~') + '/Downloads/my_history_book/.ignore/step6/ch11/ch11-sound.md')
status = 'COMPLETE' if len(sys.argv) > 1 and sys.argv[1] == 'COMPLETE' else 'PARTIAL'
parts = sorted(glob.glob(SCR + 'part*.md'))
body = '\n\n'.join(open(p, encoding='utf-8').read().strip() for p in parts)
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write(f'STATUS: {status}\n\n' + body + '\n')
print(OUT, os.path.getsize(OUT), 'bytes;', len(parts), 'parts;', status)
