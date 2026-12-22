import datetime as d, pathlib, re
root = pathlib.Path(__file__).resolve().parents[4]
rep = (root/'.ignore/step6/ch34/ch34-lives.md').read_text(encoding='utf-8')
# weekdays stated in the report
for s, w in {'1900-02-02':'Fri','1900-10-07':'Sun','1900-10-19':'Fri','1900-12-14':'Fri',
             '1900-11-13':'Tue','1900-09-18':'Tue','1901-03-01':'Fri','1901-05-03':'Fri'}.items():
    assert d.date.fromisoformat(s).strftime('%a') == w, s
nums = [int(n) for n in re.findall(r'^### L34-V(\d\d)', rep, re.M)]
assert nums == list(range(1, len(nums)+1)) and nums, nums
for block in re.split(r'^### L34-V', rep, flags=re.M)[1:]:
    for f in ('claim','class','source','type','quote','translation','edition opened','limits'):
        assert f'- {f}:' in block, (block[:10], f)
# makers: dead more than 70 years at 2026
assert 2026-1918 > 70 and not 2026-1962 > 70
print('ledger entries', len(nums)); print('PASS')
