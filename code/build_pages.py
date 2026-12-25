"""Build a static reading edition from the README contents and chapter HTML."""
from html import escape
from pathlib import Path
import re
import shutil
import check_sources
import phase9_site
import teaching
import reader

site = Path('_site')
site.mkdir()  # Require a clean output directory.
shutil.copy('review.html', site)
shutil.copy('sources.html', site)
shutil.copy('phases.html', site)
shutil.copytree('vendor', site / 'vendor')
shutil.copytree('reader', site / 'reader', ignore=shutil.ignore_patterns('*.inc','*.txt'))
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
body{overflow-wrap:anywhere;margin:0 auto;padding:3rem 5% 5rem;max-width:54rem;background:#0f172a;color:#e2e8f0;font:17px/1.55 system-ui,sans-serif}
h1{font:normal clamp(1.75rem,8.6vw,4.7rem)/1.05 Georgia,serif;letter-spacing:-.035em;margin:.3em 0}
h2{font:normal 1.7rem/1.3 Georgia,serif;margin:2.5rem 0 1rem;text-wrap:balance}
small,span{color:#fb923c;font:600 .88rem monospace;letter-spacing:.06em}
a{color:#5eead4;text-underline-offset:4px}a:hover,a:focus{color:white;text-decoration:underline}
ol{padding:0;list-style:none}li a{display:flex;align-items:baseline;gap:1.2em;padding:.75em 0;border-top:1px solid #334155;text-decoration:none}
</style></head><body><main>
<small>1660–1911 &nbsp; / &nbsp; 39 CHAPTERS</small>
<h1>Thermodynamics and its history</h1>
<p>Follow the study of heat, steam and atoms from Boyle’s tables to the Solvay conference.</p>
<a href="ch01/chapter01.html">Start with Chapter 1</a> · <a href="study.html">Study guide</a> · <a href="sources.html">Find a source</a> · <a href="review.html">Editorial and code review</a> · <a href="phases.html">How the book was built in eight phases</a> · <a href="phase9.html">Phase 9 mathematical audit</a>
''' + f'<p>{reader.links()}</p><p>Download all 39 chapters · {reader.downloads()}</p><nav aria-label="Table of contents">']
for heading, entries in sections:
    home.append(f'<h2>{escape(heading)}</h2><ol start="{entries[0][0]}">')
    for n, title in entries:
        home.append(f'<li><a href="{chapters[n]}"><span>{n:02}</span>{escape(title)}</a></li>')
    home.append('</ol>')
home.append('</nav></main></body></html>')
(site / 'index.html').write_text('\n'.join(home))

lessons = teaching.load()
section_count = 0
for n, path in chapters.items():
    page = teaching.chapter(Path(path).read_text(), n, lessons[n])
    page, title, count = reader.prepare(page, n, site)
    section_count += count
    (site / path).parent.mkdir()
    for asset in re.findall(r'(?:src|href)="((?:img|fig)/[^"]+)"', page):
        src = Path(path).parent / asset
        if '..' in src.parts or src.suffix not in {'.jpg', '.svg', '.gif', '.png'}:
            raise ValueError(asset)
        dest = site / src
        dest.parent.mkdir(exist_ok=True, parents=True)
        shutil.copy(src, dest)
    links = ['<a href="../index.html">Contents</a>', '<a href="../study.html">Study guide</a>', '<a href="#practice">Practice</a>']
    links += ['<a href="#sections">Sections</a>', '<a href="../search.html?ch='+str(n)+'">Search</a>', '<a href="../glossary.html">Glossary</a>']
    model = {1:'pressure',3:'ice',17:'engine',27:'mixing',29:'osmotic',37:'walk'}.get(n)
    if model:
        links.append(f'<a href="../lab.html#{model}">Interactive diagram</a>')
    if n > 1:
        links.append(f'<a href="../{chapters[n-1]}">← Chapter {n-1}</a>')
    if n < len(chapters):
        links.append(f'<a href="../{chapters[n+1]}">Chapter {n+1} →</a>')
    nav = '<nav aria-label="Book" style="display:flex;flex-wrap:wrap;gap:.2rem 1rem;font:16px system-ui">' + ''.join(links) + '</nav>'
    skip = f'<a class="skip" href="#{title}">Skip to chapter</a>'
    page = page.replace('<body>', '<body>' + skip + nav, 1).replace('</body>', nav + '</body>')
    (site / path).write_text(page)

print(f'{section_count} numbered sections')
reader.build(site, chapters)
teaching.guide(site, chapters, lessons)
check_sources.build(site)
teaching.validate(site, chapters)
phase9_site.build(site)
