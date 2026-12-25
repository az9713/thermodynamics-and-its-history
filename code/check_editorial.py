"""Compare the built reading edition with a local pre-edit Git revision."""
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys


def compare(baseline):
    totals = Counter()
    patterns = {
        'fragment IDs': r'\bid="([^"]+)"',
        'links': r'href="([^"]+)"',
        'math spans': r'\\\(.*?\\\)|\\\[.*?\\\]',
        'image references': r'<img [^>]*?src="([^"]+)"',
    }
    for n in range(1, 40):
        path = Path(f'ch{n:02}/chapter{n:02}.html')
        old = subprocess.check_output(['git', 'show', f'{baseline}:{path}']).decode()
        new = (Path('_site') / path).read_text()
        if new.count('class="lead"') != 1 or new.index('class="lead"') > new.index('id="practice"'):
            raise ValueError(f'Check the opening of {path}')
        for name, pattern in patterns.items():
            before, after = (re.findall(pattern, text, re.S) for text in (old, new))
            if Counter(before) - Counter(after):
                raise ValueError(f'{path} lost {name}')
            if name == 'math spans' and before != after:
                raise ValueError(f'Check math order or additions in {path}')
            totals[name] += len(before)
        # Compare the chapter files before inserting teaching content or navigation.
        for pattern in (r'“[^“”\n]+”', r'"[^"\n]+"'):
            before, after = (Counter(re.findall(pattern, re.sub(r'<[^>]*>', '', text)))
                             for text in (old, path.read_text()))
            if before - after:
                raise ValueError(f'Inspect changed quoted spans in {path}: {before - after}')
        totals['calculation links'] += new.count('blob/main/code/')
    print(dict(totals))


if __name__ == '__main__':
    compare(sys.argv[1] if len(sys.argv) > 1 else '63470cc')
