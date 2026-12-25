"""Add the reading edition's practice material without renumbering the textbook."""
from html import escape
from pathlib import Path
import re
import editorial


def load():
    lessons = {}
    for line in Path('study/practice.txt').read_text().splitlines():
        section, *fields = line.split('|')
        n = int(section.split('.')[0])
        if n in lessons or len(fields) != 5 or not all(fields):
            raise ValueError(f'Invalid practice entry {section}')
        lessons[n] = (section, *map(escape, fields))
    if set(lessons) != set(range(1, 40)):
        raise ValueError('Expected a lesson for each chapter')
    return lessons


def target(page, section):
    matches = re.findall(r'<h[23] id="([^"]+)">' + re.escape(section) + ' ', page)
    if len(matches) != 1:
        raise ValueError(f'Expected one section {section}')
    return matches[0]


def chapter(page, n, lesson):
    section, question, example, exercise, hint, answer = lesson
    extra = {13:'heat', 17:'heat', 18:'heat', 24:'reverse', 28:'reverse',
             31:'reverse', 37:'atoms', 39:'atoms'}.get(n)
    links = f'<a href="#{target(page, section)}">Read §{section}</a>'
    if n == 37:
        links += ' · <a href="#fig37-9">Figure 37.9</a>'
    if extra:
        links += f' · <a href="../study.html#{extra}">Compare chapters</a>'
    block = f"""
<aside class="practice" id="practice" aria-label="Chapter practice">
<small>CHAPTER {n} &nbsp; / &nbsp; PRACTICE</small>
<p><strong>{question}</strong></p>
<details><summary>Worked example</summary><p>{example}</p></details>
<p><strong>Try it.</strong> {exercise}</p>
<details><summary>Hint</summary><p>{hint}</p></details>
<details><summary>Check your answer</summary><p>{answer}</p></details>
<nav>{links} · <a href="#problems">Problems</a> · <a href="#solutions">Solutions</a></nav>
</aside>"""
    if n == 13:
        page = page.replace('<p><em>The six gaps.', '<p id="six-gaps"><em>The six gaps.', 1)
    page, lead = editorial.prepare(page, n)
    title = re.search(r'<h[12] id="chapter-.*?</h[12]>', page)
    page = page[:title.end()] + lead + block + page[title.end():]
    page = page.replace('</head>', '<link rel="stylesheet" href="../reader/study.css"></head>')
    before, rest = page.split('<h2 id="problems">')
    problems, solutions = rest.split('<h2 id="solutions">')
    labels = []
    for kind, text in [('Problem', problems), ('Solution', solutions)]:
        labels.append(re.findall(r'<p><strong>' + kind + r' (\d+\.\d+)', text))
    if not labels[0] or labels[0] != labels[1] or len(set(labels[0])) != len(labels[0]):
        raise ValueError(f'Unpaired exercises in chapter {n}')
    for label in labels[0]:
        for kind, other, action in [('Problem','solution','See solution'), ('Solution','problem','Back to problem')]:
            prefix = f'<p><strong>{kind} {label}'
            pattern = re.escape(prefix) + r'(?!\d)([^<]*)</strong>'
            replacement = (f'<p id="{kind.lower()}-{label}"><strong>{kind} {label}'+r'\1</strong> '
                           f'<a class="pair" href="#{other}-{label}">{action} {label}</a> ')
            if kind == 'Problem':
                problems, count = re.subn(pattern, replacement, problems)
            else:
                solutions, count = re.subn(pattern, replacement, solutions)
            if count != 1:
                raise ValueError(f'Unexpected label {kind} {label}')
    return before + '<h2 id="problems">' + problems + '<h2 id="solutions">' + solutions


def guide(site, chapters, lessons):
    template = Path('study/guide.html').read_text()
    def section_link(match):
        section = match[1]
        path = chapters[int(section.split('.')[0])]
        return path + '#' + target((site / path).read_text(), section)

    template = re.sub(r'@([0-9]+\.[0-9]+)', section_link, template)
    index = []
    for n, path in chapters.items():
        index.append(f'<li><a href="{path}#practice">{lessons[n][1]}</a></li>')
    (site / 'study.html').write_text(template.replace('<!-- index -->', '\n'.join(index)))


def validate(site, chapters):
    """Check the generated guide, chapter practice links and both sides of each pair."""
    from collections import Counter
    from posixpath import dirname, join, normpath

    pages = {name: (site / name).read_text() for name in [*chapters.values(), 'study.html', 'lab.html', 'glossary.html']}
    ids = {name: Counter(re.findall(r'\bid="([^"]+)"', html)) for name, html in pages.items()}
    pairs = 0
    for name, html in pages.items():
        if name in chapters.values():
            panel = html.split('<aside class="practice"')[1].split('</aside>')[0]
            if panel.count('<details>') != 3 or ids[name]['practice'] != 1:
                raise ValueError(f'Bad practice panel in {name}')
            for anchor in ids[name]:
                if anchor.startswith(('problem-', 'solution-')) and re.fullmatch(r'\w+-\d+\.\d+', anchor):
                    kind, number = anchor.split('-')
                    other = 'solution' if kind == 'problem' else 'problem'
                    prefix = f'<p id="{anchor}">'
                    if f'href="#{other}-{number}"' not in html.split(prefix)[1].split('</p>')[0]:
                        raise ValueError(f'Missing return link for {anchor}')
                    pairs += kind == 'problem'
        for path, fragment in re.findall(r'href="([^"#]*)#([^"]+)"', html):
            if ':' in path:
                continue
            dest = normpath(join(dirname(name), path)) if path else name
            if ids[dest][fragment] != 1:
                raise ValueError(f'{name} links to invalid {dest}#{fragment}')
    if pairs != 333:
        raise ValueError(f'Expected 333 problem and solution pairs, got {pairs}')
    print(f'Validated {len(chapters)} practice panels and {pairs} problem and solution pairs')
