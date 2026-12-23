import os, glob
R = (__import__('os').path.expanduser('~') + r'\Downloads\my_history_book')
os.chdir(R)
for n in range(1, 40):
    nn = f'{n:02d}'
    st = []
    if glob.glob(f'.ignore/step6/ch{nn}/TASK-*.md'): st.append('S6a')
    reps = glob.glob(f'.ignore/step6/ch{nn}/ch{nn}-*.md')
    if reps:
        comp = sum(1 for r in reps if open(r, encoding='utf-8', errors='ignore').readline().startswith('STATUS: COMPLETE'))
        st.append(f'S6b {comp}/{len(reps)}')
    if os.path.exists(f'CH{nn}-PLAN.md'): st.append('S6c')
    if os.path.exists(f'ch{nn}/CH{nn}-FRAME.md'): st.append('W1a')
    if os.path.exists(f'ch{nn}/img/MANIFEST.md'): st.append('W1b')
    eps = glob.glob(f'ch{nn}/ep{n}[0-9]*.md')
    if eps: st.append(f'W2 {len(eps)}ep')
    if os.path.exists(f'ch{nn}/chapter{nn}.md'): st.append('W3')
    if os.path.exists(f'ch{nn}/chapter{nn}.html'): st.append('W4')
    if os.path.exists(f'ch{nn}/REVIEW-A.md'): st.append('VA')
    if os.path.exists(f'ch{nn}/REVIEW-B.md'): st.append('VB')
    if os.path.exists(f'ch{nn}/FIXES.md'): st.append('R')
    print(nn, ' '.join(st))
