"""Package the browser's MathML output as a reflowable EPUB 3 book."""
from datetime import datetime, timezone
from html import escape
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZIP_STORED
from lxml import etree as ET
import re
import sys

out = Path('.ignore/editions')
book = 'Thermodynamics and its history'
base = 'https://az9713.github.io/thermodynamics-and-its-history/'
css = """
body{font:1em/1.5 serif;margin:4%}
h1,h2,h3,h4,summary,small{font-family:sans-serif;line-height:1.28;break-after:avoid}
h1{font-size:1.65em}h2{font-size:1.35em}h3{font-size:1.15em}
figure{margin:1em 0;text-align:center}img{max-width:100%;max-height:82vh;height:auto}
figcaption{text-align:left;font-size:.9em}.lead{font-size:1.2em}
table{border-collapse:collapse;font-size:.84em;max-width:100%;overflow-wrap:anywhere}
th,td{border:1px solid;padding:.2em}p,li,code{overflow-wrap:anywhere}
math[display=block]{overflow:auto;max-width:100%;margin:1em 0}
#practice{border-inline-start:.2em solid #c77a35;padding-left:.8em}
.footnote{font-size:.92em}a{text-decoration:underline}
"""
preface = """<body xmlns="http://www.w3.org/1999/xhtml"><p>1660–1911　 /　 39 CHAPTERS</p>
<h1>Thermodynamics and its history</h1><p class="lead">Heat, steam and atoms, from Boyle’s measurements to the first Solvay council.</p>
<h2>Reading edition</h2>
<p>Begin with the question and exercise in each chapter. The worked example and answer are expanded for offline reading. Each numbered problem links to its solution and back. The chapter notes preserve the original sources and qualifications.</p>
<p>This edition uses MathML. For exceptionally wide equations or tables, try landscape view or the <a href="https://az9713.github.io/thermodynamics-and-its-history/">online edition</a>. The <a href="https://az9713.github.io/thermodynamics-and-its-history/study.html">study guide</a> and interactive figures require a connection.</p>
<h2>Provenance</h2>
<p>AI agents prepared this book under human direction. No subject expert has signed off on the complete text. Check the cited evidence before relying on a claim.</p>
<p>Sources and rights assessments for historical pictures are in the chapter manifests in the <a href="https://github.com/az9713/thermodynamics-and-its-history">repository</a>. Some attributions remain uncertain. No new license is granted here.</p></body>"""

def chapter(n):
    path = out / f'{n:02}.xml'
    root = ET.parse(path).getroot()
    title = root[0].text
    for el in root.iter():
        for key in list(el.attrib):
            if key.startswith('data-') or key in ('style','class') and el.tag.startswith('{http://www.w3.org/1998/Math/MathML}'):
                del el.attrib[key]
        if el.get('href','').startswith(('img/','fig/')):
            el.set('href',base + f'ch{n:02}/' + el.get('href'))
    return title, ET.tostring(root,encoding='unicode')

def page(title, body, prefix=''):
    return f'''<?xml version="1.0" encoding="utf-8"?>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en" lang="en">
<head><title>{escape(title)}</title><link rel="stylesheet" type="text/css" href="{prefix}book.css"/></head>
{body}</html>'''

def package(numbers):
    manifest, spine, toc = [], [], []
    with ZipFile(out / 'thermodynamics.epub', 'w', ZIP_DEFLATED) as z:
        z.writestr('mimetype','application/epub+zip',compress_type=ZIP_STORED)
        z.writestr('META-INF/container.xml','''<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="book.opf" media-type="application/oebps-package+xml"/></rootfiles></container>''')
        def put(name, data, kind='application/xhtml+xml', props='', title=''):
            uid = f'r{len(manifest)}'
            attr = f' properties="{props}"' if props else ''
            manifest.append(f'<item id="{uid}" href="{name}" media-type="{kind}"{attr}/>')
            if title:
                spine.append(f'<itemref idref="{uid}"/>')
                toc.append(f'<li><a href="{name}">{escape(title)}</a></li>')
            z.writestr(name,data)
        put('book.css',css,'text/css')
        put('start.xhtml',page(book,preface),title=book)
        for n in numbers:
            title, body = chapter(n)
            folder = f'ch{n:02}'
            put(f'{folder}/text.xhtml',page(title,body,'../'),props='mathml',title=title)
            for src in sorted(set(re.findall(r'<img [^>]*src="([^"]+)"',body))):
                img = Path('_site',folder,src)
                mime = {'.jpg':'jpeg','.svg':'svg+xml','.png':'png','.gif':'gif'}[img.suffix]
                put(f'{folder}/{src}',img.read_bytes(),'image/'+mime)
        nav = '<body><nav epub:type="toc"><h1>Contents</h1><ol>'+''.join(toc)+'</ol></nav></body>'
        put('nav.xhtml',page('Contents',nav),props='nav')
        modified = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        z.writestr('book.opf',f'''<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="book">
<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
<dc:identifier id="book">{base}</dc:identifier><dc:title>{book}</dc:title>
<dc:language>en</dc:language><meta property="dcterms:modified">{modified}</meta>
</metadata><manifest>{''.join(manifest)}</manifest><spine>{''.join(spine)}</spine></package>''')

if __name__ == '__main__':
    package(list(map(int,sys.argv[1:])) or range(1,40))
