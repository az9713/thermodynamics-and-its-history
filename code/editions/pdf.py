"""Combine the 39 print files, preserving local destinations and adding linked contents."""
from pathlib import Path
import re
import pymupdf as pdf

out = Path('.ignore/editions')
url = 'https://az9713.github.io/thermodynamics-and-its-history/'
book = pdf.open()
ink = (.06,.12,.21)
sea = (.08,.39,.41)
gold = (1,.64,.32)
white = (.94,.97,1)
titles = re.findall(r'^\d+\. \[(.*?)\]\(',Path('README.md').read_text(),re.M)
assert len(titles) == 39
for _ in range(4):
    book.new_page(width=648,height=864)
cover = book[0]
cover.draw_rect(cover.rect,fill=ink,color=None)
cover.insert_text((54,82),'READING EDITION     /     1660 - 1911',fontsize=14,color=gold)
cover.insert_text((54,212),'Thermodynamics\nand its history',fontsize=60,fontname='tiro',color=white)
cover.insert_text((55,362),'Heat, steam and atoms in 39 chapters',fontsize=21,color=white)
for curve in range(5):
    points = [(54+x,700-(145+32*curve)/(1+x/165)) for x in range(541)]
    cover.draw_polyline(points,color=gold if curve==4 else (.25,.67,.66),width=1.5)
cover.insert_text((54,773),'FROM BOYLE TO THE SOLVAY COUNCIL',fontsize=13,color=gold)
cover.insert_text((54,802),'Open the contents or use the chapter bookmarks.',fontsize=13,color=white)
cover.insert_link({'kind':pdf.LINK_GOTO,'from':pdf.Rect(48,751,550,816),'page':1})
toc = [[1,'Contents',2]]
links = 0
for i,title in enumerate(titles):
    n = i+1
    dest = len(book)
    with pdf.open(out/f'{n:02}.pdf') as source:
        # Chromium reuses names (e.g. "solutions") in every chapter. Bind each
        # local destination to its actual page object before merging name trees.
        for page in source:
            for link in page.get_links():
                if link['kind'] == pdf.LINK_NAMED:
                    x,y = link['to']
                    obj = source.page_xref(link['page'])
                    source.xref_set_key(link['xref'],'Dest',f'[{obj} 0 R /XYZ {x} {y} 0]')
                    links += 1
                if 'file:' in link.get('uri',''):
                    raise ValueError('Local URL in PDF')
        del page  # Release the last page cache before copying its updated destinations.
        book.insert_pdf(source)
    toc.append([1,f'{n}. {title}',dest+1])
    contents = book[1+i//13]
    row = i%13
    if not row:
        contents.insert_text((54,80),'Contents',fontname='tiro',fontsize=38,color=ink)
        contents.insert_text((482,77),f'PAGE {1+i//13} OF 3',fontsize=12,color=sea)
    y=128+row*43
    contents.draw_line((54,y-20),(594,y-20),color=(.76,.8,.82))
    contents.insert_text((54,y),f'{n:02}',fontsize=12,color=sea)
    text = title.replace('’',"'").replace('–','-')
    size=min(14,448/pdf.get_text_length(text,fontname='tiro',fontsize=1))
    contents.insert_text((92,y),text,fontname='tiro',fontsize=size,color=ink)
    contents.insert_text((558,y),str(dest+1),fontsize=12,color=sea)
    contents.insert_link({'kind':pdf.LINK_GOTO,'from':pdf.Rect(52,y-18,593,y+15),'page':dest})
    if row==12:
        contents.insert_text((54,713),'Page numbers above refer to the PDF. Footers count pages within each chapter.',fontsize=11,color=ink)
        contents.insert_text((54,737),'AI-assisted text under human direction. No subject expert has reviewed the whole book.',fontsize=11,color=ink)
        contents.insert_text((54,756),'Check the cited evidence. Some image attributions are uncertain. No new license is granted.',fontsize=11,color=ink)
        contents.insert_text((54,795),'Online edition and study guide',fontsize=12,color=sea)
        contents.insert_link({'kind':pdf.LINK_URI,'from':pdf.Rect(51,777,255,807),'uri':url})
        contents.insert_text((310,795),'Sources and rights records',fontsize=12,color=sea)
        contents.insert_link({'kind':pdf.LINK_URI,'from':pdf.Rect(308,777,537,807),'uri':'https://github.com/az9713/thermodynamics-and-its-history'})
    print(n,dest+1,links,flush=True)
book.set_toc(toc)
book.set_metadata({'title':'Thermodynamics and its history','subject':'Heat, steam and atoms'})
path = out/'thermodynamics.pdf'
book.save(path,garbage=1,deflate=True)
book.close()
with pdf.open(path) as test:
    assert test.get_toc()==toc
    count = 0
    for page in test:
        for link in page.get_links():
            if link['kind']==pdf.LINK_GOTO:
                assert 0<=link['page']<len(test)
                count+=1
    assert count >= links + 40, (count,links)
    print(len(test),'pages,',count,'internal links')
