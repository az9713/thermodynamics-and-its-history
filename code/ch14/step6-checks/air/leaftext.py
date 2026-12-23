# Build per-leaf OCR text of BHL mmoiresdelacad21memo from the djvu.xml (leaf = 1-based image number). Writes leaves.json in scratch.
import re,json,sys
X=open((__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch14/air/mem21.xml'),encoding='utf-8').read()
objs=X.split('<OBJECT ')[1:]
leaves=[]
for o in objs:
    lines=[]
    for ln in re.findall(r'<LINE>(.*?)</LINE>',o,flags=re.S):
        w=re.findall(r'<WORD[^>]*>(.*?)</WORD>',ln,flags=re.S)
        lines.append(' '.join(w))
    t='\n'.join(lines)
    t=t.replace('&apos;',"'").replace('&quot;','"').replace('&amp;','&').replace('&lt;','<').replace('&gt;','>')
    leaves.append(t)
json.dump(leaves,open((__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch14/air/leaves.json'),'w',encoding='utf-8'))
print(len(leaves)); print(leaves[48][:200].replace('\n',' | '))
print('PASS')
