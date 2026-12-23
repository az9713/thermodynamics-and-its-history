"""Word-level diff of the Alembic Club Reprint No. 4 extract of Dalton Part II (Appendix) against the OCR of the first printing.
Run: python -X utf8 -I alembic_diff.py. Prints each difference (opcode, Alembic words, first-printing words). OCR noise is not filtered."""
import re, difflib
S = (__import__('os').path.expanduser('~') + '/AppData/Local/Temp/claude/s/ch10/s6a/')
def norm(s): return re.sub(r'\s+', ' ', s)
al = norm(open(S + 'b2168764x_djvu.txt', encoding='utf8').read())
i = al.find('Some observations on nitric acid'); j = al.find('ESSAY ON A MANNER OF DETER')
A = al[i:j]
A = re.sub(r'(26 Dalton\.|Nezv System of Chemical Philosophy\. 27|28 Avogadro\.)', ' ', A)
for name in ('b33286206_0002', '10072346bsb'):
    t = norm(open(S + name + '_djvu.txt', encoding='utf8').read())
    k = t.find('Some observations on nitric acid')
    if k < 0:  # the BSB OCR garbles the first words
        k = t.rfind('other compounds of azote') - 25
    e = t.find('1.97 hydrogen', k)
    B = t[k:e + 30]
    B = re.sub(r'(556 APPENDIX\.|APPENDIX\. 557|558 APPENDIX\.|APPENDIX\. 559|\bvu\b)', ' ', B)
    aw, bw = A.split(), B.split()
    sm = difflib.SequenceMatcher(None, aw, bw, autojunk=False)
    print('==', name, 'words alembic', len(aw), 'first printing', len(bw), 'ratio', round(sm.ratio(), 4))
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op != 'equal':
            print(op, '| ALEMBIC:', ' '.join(aw[a1:a2])[:120], '| PRINT:', ' '.join(bw[b1:b2])[:120])
