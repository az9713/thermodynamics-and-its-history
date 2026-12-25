"""Editorial checks and formatting specific to the public reading edition."""
from pathlib import Path
import re

# Keep the quoted labels and translations about Pfeffer’s solution.
QUOTED = ['"1 per cent"', '“1 per cent”', '“by weight per cent”',
          '“experiments with 1 per cent cane sugar solution”', '“made by weight per cent”']


def check_style(text):
    for phrase in QUOTED:
        if text.count(phrase) != 1:
            raise ValueError(f'Check the historical wording in Chapter 29: {phrase}')
        text = text.replace(phrase, '')
    if re.search(r'\bper cent\b', text):
        raise ValueError('Review new uses of “per cent” in Chapter 29')


def calculation(match, n):
    path = Path(match[1])
    if path.parent == Path('.'):
        path = Path(f'code/ch{n:02}') / path
    if not path.is_file() or not path.is_relative_to(f'code/ch{n:02}'):
        raise ValueError(f'Check calculation reference {path}')
    label = {
        'units': 'unit conversions and checks', 'fire_gain': 'mass gain calculation',
        'rar_check': 'rarefaction check', 'martine1740': 'Martine’s measurements',
        'latent_1781_1783': 'latent heat calculation',
    }.get(path.stem)
    if not label:
        section, key = path.stem.split('_', 1)
        label = {
            'tables': 'table calculations', 'sympy': 'symbolic derivation',
            'numbers': 'numerical calculations', 'letters': 'letter chronology',
            'cavendish1785': 'Cavendish calculation',
        }[key] + f' for §{n}.{section[2 + len(str(n)):]}'
    return f'<a href="https://github.com/az9713/thermodynamics-and-its-history/blob/main/{path}">{label}</a>'


def prepare(page, n):
    manuscript = Path(f'ch{n:02}/chapter{n:02}.md').read_text()
    if n == 29:
        check_style(manuscript)
        check_style(page)
    if n in (1, 2) and re.search(r'\b(?:main agent|step 6 agent|task text of step 6)\b', page):
        raise ValueError('Check for production notes in the reading edition')
    # Only replace standalone script names in notes. Keep literal code examples intact.
    def note(m):
        return re.sub(r'<code>((?:code/ch\d\d/)?[\w/-]+\.py)</code>',
                      lambda ref: calculation(ref, n), m[0])
    page = re.sub(r'<li id="fn:[^"]+">.*?</li>', note, page, flags=re.S)
    # Put the book's own question before practice and the lists of dates and people.
    if n <= 27:
        pattern = r'<h3 id="(the-question(?:-of-the-chapter)?)">[^<]+</h3>\s*<p>([^<]+)</p>'
    else:
        pattern = r'<blockquote>\s*<p><strong>Question\.</strong> ([^<]+)</p>\s*</blockquote>'
    opening = re.search(pattern, page)
    if not opening or '?' not in opening.groups()[-1]:
        raise ValueError(f'Check opening in Chapter {n}')
    question = opening.groups()[-1]
    if question not in manuscript:
        raise ValueError(f'Opening differs from Chapter {n} manuscript')
    anchor = opening[1] if n <= 27 else 'chapter-question'
    lead = f'<p class="lead" id="{anchor}">{question}</p>'
    return page[:opening.start()] + page[opening.end():], lead
