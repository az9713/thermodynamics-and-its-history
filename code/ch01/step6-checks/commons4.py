import sys; sys.path.insert(0,'.')
import commons
qs=['Katherine Jones Viscountess Ranelagh portrait','Lady Ranelagh Boyle sister portrait','Towneley Hall Burnley','Richard Towneley astronomer portrait','Henry Power physician Halifax','Stalbridge manor house Boyle','Gresham College Old Royal Exchange 17th century','Franciscus Linus Jesuit','Pall Mall seventeenth century Ranelagh house','Dijon 17th century view','Shannon portrait Robert Boyle','Boyle air pump 1660 plate Hawksbee OR "Machina Boyleana" engraving','High Street Oxford Boyle plaque','Robert Boyle Kerseboom Royal Society','Philosophical Transactions 1665 title page','Micrographia title page 1665','Boyle Defence of the doctrine title page 1662','Hooke Micrographia flea scheme', 'Mariotte Essai de la nature de l air 1679 title']
for q in qs:
    try:
        d=commons.api(action='query',list='search',srsearch=q,srnamespace=6,srlimit=6)
        print('##',q)
        for x in d['query']['search']: print('   ',x['title'][:110])
    except Exception as e: print('ERR',q,e)
