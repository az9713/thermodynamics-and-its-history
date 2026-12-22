"""Join the part files into the report (order: summary, thesis, 1887, data, inputs, proofs, chains, ledger)."""
import pathlib,re
root=pathlib.Path(__file__).resolve().parents[4]/'.ignore/step6/ch30'
order='00-summary 70-thesis 10-paper1887-head 80-1887-rest 20-table 90-primary 30-additive 40-vanthoff 50-modern 60-ostwald 95-chains-ledger'.split()
text='\n'.join((root/'parts-dissociation'/(p+'.md')).read_text(encoding='utf8') for p in order)
(root/'ch30-dissociation.md').write_text(text,encoding='utf8')
ids=re.findall(r'^### L30-D(\d\d)',text,re.M)
assert text.startswith('STATUS: COMPLETE') and ids==['%02d'%i for i in range(1,len(ids)+1)]
print(len(text),'chars;',len(ids),'ledger entries');print('PASS')
