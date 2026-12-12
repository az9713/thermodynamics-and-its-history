import sys, json, urllib.request
for ID in sys.argv[1:]:
    try:
        m = json.load(urllib.request.urlopen(f"https://archive.org/metadata/{ID}", timeout=60))
        md = m.get('metadata', {})
        print(ID, '| restricted:', md.get('access-restricted-item'), '|', md.get('title'), '|', md.get('date'), '|', md.get('volume'))
        files = [f['name'] for f in m.get('files', []) if f['name'].endswith('_djvu.txt')]
        print('  txt:', files[:3])
        if files:
            data = urllib.request.urlopen(f"https://archive.org/download/{ID}/{files[0]}", timeout=120).read()
            open(f"{ID}.txt", 'wb').write(data); print('  saved', len(data))
    except Exception as e:
        print(ID, 'ERR', e)
