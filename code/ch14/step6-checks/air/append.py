import sys
p=(__import__('os').path.expanduser('~') + '/Downloads/my_history_book/.ignore/step6/ch14/ch14-air.md')
src=sys.argv[1]
a=open(p,encoding='utf-8').read(); b=open(src,encoding='utf-8').read()
open(p,'w',encoding='utf-8').write(a.rstrip('\n')+'\n'+b); print(len(a+b))
