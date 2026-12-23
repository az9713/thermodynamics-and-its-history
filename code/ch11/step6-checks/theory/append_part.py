"""Append a scratch part file to the report. python -X utf8 -I append_part.py PART.md"""
import sys
R = (__import__('os').path.expanduser('~') + '/Downloads/my_history_book/.ignore/step6/ch11/ch11-theory.md')
t = open(sys.argv[1], encoding='utf8').read()
open(R, 'a', encoding='utf8', newline='\n').write(t)
print(len(t), 'chars appended')
