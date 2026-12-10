import gzip, json, sys, os
dl, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
for id in sys.argv[3:]:
    idx = json.load(gzip.open(os.path.join(dl, id + '_hocr_pageindex.json.gz')))
    txt = gzip.open(os.path.join(dl, id + '_hocr_searchtext.txt.gz')).read().decode('utf-8')
    with open(os.path.join(out, id + '_pages.txt'), 'w', encoding='utf-8') as f:
        for i, (a, b, *_) in enumerate(idx):
            f.write('\n=====LEAF %d=====\n' % i)
            f.write(txt[a:b])
