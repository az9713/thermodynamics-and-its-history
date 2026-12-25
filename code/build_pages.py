"""Build a static reading edition from the README contents and chapter HTML."""
from html import escape
from pathlib import Path
import re
import shutil
import check_sources
import teaching

site = Path('_site')
site.mkdir()  # Require a clean output directory.
shutil.copy('review.html', site)
shutil.copy('sources.html', site)
shutil.copytree('vendor', site / 'vendor')
shutil.copytree('reader', site / 'reader')
base = 'https://az9713.github.io/thermodynamics-and-its-history/'
contents = Path('README.md').read_text().split('## Contents\n')[1].split('\n## ')[0]
chapters = {}
sections = []
for line in contents.splitlines():
    if line.startswith('**Part '):
        sections.append((line.strip('*'), []))
    match = re.fullmatch(r'(\d+)\. \[(.+)\]\((.+)\)', line)
    if match:
        number, title, url = match.groups()
        n = int(number)
        path = f'ch{n:02}/chapter{n:02}.html'
        if url != base + path or n != len(chapters) + 1:
            raise ValueError(f'Unexpected chapter link: {line}')
        chapters[n] = path
        sections[-1][1].append((n, title))
if len(chapters) != 39 or len(sections) != 6:
    raise ValueError('Expected 39 chapters in six parts')

home = ['''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="dark">
<title>Thermodynamics and its history · Contents</title>
<style>
body{margin:0 auto;padding:3rem 5% 5rem;max-width:54rem;background:#0f172a;color:#e2e8f0;font:17px/1.55 system-ui,sans-serif}
h1{font:normal clamp(2.6rem,7vw,4.7rem)/1.05 Georgia,serif;letter-spacing:-.035em;margin:.3em 0}
h2{font:normal 1.7rem/1.3 Georgia,serif;margin:2.5rem 0 1rem;text-wrap:balance}
small,span{color:#fb923c;font:600 .88rem monospace;letter-spacing:.06em}
a{color:#5eead4;text-underline-offset:4px}a:hover,a:focus{color:white;text-decoration:underline}
ol{padding:0;list-style:none}li a{display:flex;align-items:baseline;gap:1.2em;padding:.75em 0;border-top:1px solid #334155;text-decoration:none}
</style></head><body><main>
<small>1660–1911 &nbsp; / &nbsp; 39 CHAPTERS</small>
<h1>Thermodynamics and its history</h1>
<p>Follow the study of heat, steam and atoms from Boyle’s tables to the Solvay conference.</p>
<a href="ch01/chapter01.html">Start with Chapter 1</a> · <a href="study.html">Study guide</a> · <a href="sources.html">Find a source</a> · <a href="review.html">Editorial and code review</a>
<nav aria-label="Table of contents">''']
for heading, entries in sections:
    home.append(f'<h2>{escape(heading)}</h2><ol start="{entries[0][0]}">')
    for n, title in entries:
        home.append(f'<li><a href="{chapters[n]}"><span>{n:02}</span>{escape(title)}</a></li>')
    home.append('</ol>')
home.append('</nav></main></body></html>')
(site / 'index.html').write_text('\n'.join(home))

lessons = teaching.load()
for n, path in chapters.items():
    page = teaching.chapter(Path(path).read_text(), n, lessons[n])
    (site / path).parent.mkdir()
    for asset in re.findall(r'(?:src|href)="((?:img|fig)/[^"]+)"', page):
        src = Path(path).parent / asset
        if '..' in src.parts or src.suffix not in {'.jpg', '.svg', '.gif', '.png'}:
            raise ValueError(asset)
        dest = site / src
        dest.parent.mkdir(exist_ok=True, parents=True)
        shutil.copy(src, dest)
    links = ['<a href="../index.html">Contents</a>', '<a href="../study.html">Study guide</a>', '<a href="#practice">Practice</a>']
    if n > 1:
        links.append(f'<a href="../{chapters[n-1]}">← Chapter {n-1}</a>')
    if n < len(chapters):
        links.append(f'<a href="../{chapters[n+1]}">Chapter {n+1} →</a>')
    nav = '<nav aria-label="Book" style="display:flex;flex-wrap:wrap;gap:1em;font:16px system-ui">' + ''.join(links) + '</nav>'
    page = page.replace('<body>', '<body>' + nav, 1).replace('</body>', nav + '</body>')
    (site / path).write_text(page)

teaching.guide(site, chapters, lessons)
check_sources.build(site)
teaching.validate(site, chapters)
