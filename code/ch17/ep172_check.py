"""Self-check of an episode file of chapter 17 (frame, Part 3.3):
- each \\tag{17.k} is inside the block of the episode, none is used twice;
- each fixed number of the frame (Part 4) for the episode is present;
- each note [^17k-n] used in the text has one definition, and each definition is used;
- word counts (body without notes; notes; total).
Run: python code/ch17/ep172_check.py   (checks ep172.md)
     The function check_episode is also used by ep173_check.py."""
import re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]

def words(s):
    s = re.sub(r'<!--.*?-->', ' ', s, flags=re.S)
    s = re.sub(r'\$\$.*?\$\$', ' ', s, flags=re.S)      # display math not counted
    s = re.sub(r'\$[^$]*\$', ' x ', s)                   # inline math = one word
    s = re.sub(r'\[\^\d+-\d+\]', ' ', s)
    return len(re.findall(r"[A-Za-z0-9\u00c0-\u017f][\w'\u00c0-\u017f.,-]*", s))

def check_episode(ep, lo, hi, fixed):
    text = (ROOT / 'ch17' / ('ep%d.md' % ep)).read_text(encoding='utf-8')
    ok = True
    tags = re.findall(r'\\tag\{17\.(\d+)([a-z]?)\}', text)
    nums = [int(n) for n, _ in tags]
    full = ['%s%s' % t for t in tags]
    out = [n for n in nums if not lo <= n <= hi]
    dup = sorted({f for f in full if full.count(f) > 1})
    miss = [f for f in fixed if f not in nums]
    print('tags used:', ', '.join('17.' + f for f in full))
    print('outside block %d-%d: %s' % (lo, hi, out or 'none'))
    print('used twice: %s' % (dup or 'none'))
    print('fixed numbers missing: %s' % (miss or 'none'))
    ok &= not out and not dup and not miss
    pre = '%d-' % ep
    body, _, notes = text.partition('\n[^' + pre)
    notes = '[^' + pre + notes
    used = set(re.findall(r'\[\^(' + pre + r'\d+)\](?!:)', body))
    defs = re.findall(r'^\[\^(' + pre + r'\d+)\]:', text, flags=re.M)
    ddup = sorted({d for d in defs if defs.count(d) > 1})
    undefined = sorted(used - set(defs), key=lambda s: int(s.split('-')[1]))
    unused = sorted(set(defs) - used, key=lambda s: int(s.split('-')[1]))
    print('notes used %d, defined %d; undefined: %s; unused: %s; defined twice: %s'
          % (len(used), len(defs), undefined or 'none', unused or 'none', ddup or 'none'))
    ok &= not undefined and not unused and not ddup
    bad_words = [w for w in ('it can be shown', 'it is easy to see', 'obviously')
                 if w in body.lower()]
    print('forbidden phrases: %s' % (bad_words or 'none'))
    ok &= not bad_words
    print('words: body %d, notes %d, total %d' % (words(body), words(notes), words(text)))
    return ok

if __name__ == '__main__':
    fixed = [20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
    assert check_episode(172, 20, 39, fixed)
    print('PASS')
