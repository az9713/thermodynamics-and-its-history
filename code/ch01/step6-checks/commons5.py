import sys; sys.path.insert(0,'.')
import commons, json
T=['Johann Kerseboom (d.1708) - Robert Boyle (1627–1691) - RS.9546 - Royal Society.jpg','The Shannon Portrait of the Hon Robert Boyle.jpg','Jacobus Houbraken Robert Boyle.jpg','Richard Boyle, Robert Boyle\'s Father.jpg','1stEarlOfCork.jpg','Boyle air pump.jpg','Robertboyle newexperiments.jpg','New Experiments Physico-Mechanical.jpg','Micrographia title page.gif','Towneley Hall, Burnley.jpg','Boyle-Hooke plaque, University College, Oxford.JPG','Peter Lely (1618-1680) (and studio attributed to) - William Brouncker (1620–1684), 2nd Viscount Brouncker.jpg','Edme Mariotte.png','Detail Acad Sciences1666.jpg','Denis Papin (cropped).jpg','Boyle-Papin-Digester.jpg','Francis Bacon and William Brouncker flanking a bust of King Wellcome V0006674.jpg','Francis Wheatley - Lismore Castle, Ireland - Google Art Project.jpg','Portrait of a Mathematician 1680c.jpg','Robert Hooke portrait.jpg']
# titles with long Brouncker name may fail; fine
d=commons.api(action='query',titles='|'.join('File:'+t for t in T[:20]),prop='imageinfo',iiprop='url|extmetadata',iiextmetadatafilter='Artist|DateTimeOriginal|Credit|LicenseShortName|ImageDescription|Restrictions')
import re,html
for pg in d['query']['pages'].values():
    ii=pg.get('imageinfo',[{}])[0]; m=ii.get('extmetadata',{})
    g=lambda k: re.sub(r'\s+',' ',re.sub(r'<[^>]+>','',html.unescape(m.get(k,{}).get('value','')))).strip()
    print('###',pg['title'],'| missing' if 'missing' in pg else '')
    print('  date:',g('DateTimeOriginal')[:50],'| artist:',g('Artist')[:80],'| lic:',g('LicenseShortName'),'| credit:',g('Credit')[:120])
    print('  desc:',g('ImageDescription')[:260])
