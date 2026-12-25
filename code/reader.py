"""Chapter navigation, full-text search data and glossary. No network calls."""
from html import escape, unescape
from pathlib import Path
import json
import re

import teaching

tools = [('search.html','Search'),('glossary.html','Glossary'),('lab.html','Interactive diagrams')]


def links(prefix=''):
    return ' · '.join(f'<a href="{prefix}{path}">{title}</a>' for path,title in tools)


release = 'https://github.com/az9713/thermodynamics-and-its-history/releases/download/reading-v1/'


def downloads():
    return ' · '.join(f'<a href="{release}thermodynamics.{ext}">{ext.upper()} ({size} MB)</a>'
                      for ext,size in [('pdf',656),('epub',426)])


def shell(title, body):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark"><title>{title} · Thermodynamics and its history</title>
<link rel="stylesheet" href="reader/study.css"><link rel="stylesheet" href="reader/tools.css">
</head><body class="study"><main>
<nav><a href="./">Contents</a> · {links()} · <a href="study.html">Study guide</a></nav>
<h1>{title}</h1>{body}</main></body></html>"""


def plain(html):
    return ' '.join(unescape(re.sub(r'<[^>]+>', ' ', html)).split())


def prepare(page,n,site):
    body = page.split('<body>')[1].split('</body>')[0]
    headings = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',body)
    numbered = [(key,re.sub(r'\\\((.*?)\\\)', r'\1', plain(title))) for key,title in headings if re.match(rf'{n}\.\d+ ',title)]
    if not numbered:
        raise ValueError(f'No sections in chapter {n}')
    extras = [(key,plain(title)) for key,title in headings
              if key in ('notation-of-the-chapter','notation-and-units','symbols-used-in-individual-sections',
                         'problems','solutions','not-found')]
    toc = ''.join(f'<li><a href="#{key}">{escape(label)}</a></li>' for key,label in numbered+extras)
    menu = f'''<details class="chapter-menu" id="sections"><summary>In this chapter · {len(numbered)} sections</summary>
<ul>{toc}<li><a href="#notes">Notes</a></li></ul></details>'''
    body = body.replace('<div class="footnote">','<div class="footnote" id="notes" tabindex="-1">',1)
    # Each result targets its own paragraph, heading, row or equation block.
    pieces = re.split(r'(?=<(?:p|tr|li|figcaption|h[1-4]|summary)(?: |>)|<div class="footnote")',body)
    rows = []
    label = 'Opening'
    for i,part in enumerate(pieces):
        if not part: continue
        if part.startswith('<div class="footnote"'): label='Notes'
        heading = re.match(r'<h[12] [^>]+>(.*?)</h[12]>',part)
        if heading: label = plain(heading[1])
        text = plain(part)
        if not text: continue
        anchor = re.match(r'<[^>]+? id="([^"]+)"',part)
        key = anchor[1] if anchor else f'passage-{i}'
        if not anchor:
            pieces[i] = re.sub(r'^<(\w+)',rf'<\1 id="{key}"',part,count=1)
        rows.append([key,label,text])
    (site / f'reader/index-{n}.json').write_text(json.dumps(rows,ensure_ascii=False))
    body = ''.join(pieces)
    body = re.sub(r'(<h[12] id="chapter-[^"]+")',r'\1 tabindex="-1"',body,1)
    title = re.search(r'<h[12] id="(chapter-[^"]+)"',body)[1]
    page = page.split('<body>')[0].replace('</head>', '''<link rel="stylesheet" href="../reader/tools.css">
<link rel="stylesheet" href="../reader/print.css" media="print"></head>''')
    return page+'<body>'+menu+body+'</body></html>', title, len(numbered)


def build(site,chapters):
    terms = []
    pages = {n:(site/path).read_text() for n,path in chapters.items()}
    for line in Path('reader/glossary.txt').read_text().splitlines():
        word,section,definition = line.split('|')
        n = int(section.split('.')[0])
        href = chapters[n]+'#'+teaching.target(pages[n],section)
        terms.append((word,definition,href,section))
    terms.sort(key=lambda t:t[0].casefold())
    letters = sorted({w[0] for w,*_ in terms})
    glossary = '<p>Modern meanings, with links to the historical arguments. Authors in the book sometimes use the same term differently.</p>'
    glossary += '<nav class="letters">'+''.join(f'<a href="#letter-{c}">{c}</a>' for c in letters)+'</nav>'
    for letter in letters:
        glossary+=f'<h2 id="letter-{letter}">{letter}</h2><dl>'
        for word,definition,href,section in terms:
            if word[0]==letter:
                glossary+=f'<dt>{escape(word)}</dt><dd>{escape(definition)} <a href="{href}">§{section}</a></dd>'
        glossary+='</dl><a href="#top">Back to alphabet ↑</a>'
    (site/'glossary.html').write_text(shell('Glossary',glossary).replace('class="letters"','id="top" class="letters"'))
    options=''.join(f'<option value="{n}">Chapter {n}</option>' for n in chapters)
    (site/'search.html').write_text(shell('Search the book',f"""
<p>Search chapter text, captions, tables, formula source and notes. Try <a href="?q=porous+plug">porous plug</a> or <a href="?q=Loschmidt">Loschmidt</a>. For scans, <a href="sources.html">search the notes</a>.</p>
<form action="search.html" id="search"><input type="search" required name="q" aria-label="Search phrase" placeholder="Name, phrase or equation number">
<select name="ch" aria-label="Limit by chapter"><option value="">All chapters</option>{options}</select>
<button>Search</button></form>
<noscript>Search requires JavaScript. Browse the <a href="glossary.html">glossary</a> instead.</noscript>
<p id="status" role="status"></p><div id="hits"></div><button id="more" hidden>More results</button>
<script src="reader/search.js"></script>"""))
    (site/'lab.html').write_text(shell('Interactive diagrams',Path('reader/lab.inc').read_text()))
    print(f'{len(terms)} glossary entries')
