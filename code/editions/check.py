"""Check chapter coverage, bookmarks, links and offline content after packaging."""
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as ET
import pymupdf as pdf
import re

out = Path('.ignore/editions')
with ZipFile(out / 'thermodynamics.epub') as epub:
    assert epub.namelist()[0]=='mimetype'
    assert epub.read('mimetype')==b'application/epub+zip'
    assert epub.testzip() is None
    notes = images = maths = problems = solutions = 0
    for n in range(1,40):
        folder = f'ch{n:02}/'
        chapter = ET.fromstring(epub.read(folder+'text.xhtml'))
        ids = set(chapter.xpath('//@id'))
        assert len(ids)==len(chapter.xpath('//@id'))
        assert chapter.find('.//{*}body')[0].text.startswith(f'Chapter {n}.')
        for link in chapter.xpath('//@href'):
            assert not link.startswith('file:')
            if link.startswith('#'):
                assert link[1:] in ids
        for src in chapter.xpath('//@src'):
            assert folder+src in epub.namelist()
            images += 1
        notes += sum(key.startswith('fn:') for key in ids)
        problems += sum(bool(re.fullmatch(r'problem-\d+\.\d+',key)) for key in ids)
        solutions += sum(bool(re.fullmatch(r'solution-\d+\.\d+',key)) for key in ids)
        maths += len(chapter.findall('.//{*}math'))
    assert (images,notes,problems,solutions)==(1304,6248,333,333)
    print(f'EPUB: {maths} MathML expressions, {images} images, {notes} notes, {problems} problem pairs',flush=True)

with pdf.open(out / 'thermodynamics.pdf') as book:
    toc=book.get_toc()
    assert len(toc)==40
    for i,(_,title,start) in enumerate(toc[1:],1):
        assert title.startswith(f'{i}. ')
        assert f'Chapter {i}.' in book[start-1].get_text()
    internal=external=0
    for p in book:
        for link in p.get_links():
            if link['kind']==pdf.LINK_GOTO:
                assert 0<=link['page']<len(book)
                internal+=1
            else:
                assert link['kind']==pdf.LINK_URI and link['uri'].startswith(('http:','https:','mailto:')),link
                external+=1
        if not p.get_text().strip():
            raise ValueError(f'Empty PDF page {p.number+1}')
    print(f'PDF: {len(book)} pages, {internal} internal links, {external} external links')
