"""After a successful deployment, compare public pages and indexes with the local build."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import re
import sys

site = Path('_site')
base = 'https://az9713.github.io/thermodynamics-and-its-history/'
revision = subprocess.check_output(['git','rev-parse','--short','HEAD'],text=True).strip()


def verify(file):
    path = file.relative_to(site).as_posix()
    url = base + ('' if path == 'index.html' else path)
    for version in ['', '?v='+revision]:
        response = subprocess.run(['curl','-fsSL','--max-time','45',url+version],capture_output=True)
        if not response.returncode and response.stdout == file.read_bytes():
            return True
    print('Failed:',url,response.stderr.decode()[:160])
    return False


if __name__ == '__main__':
    files = [*site.rglob('*.html'),*site.rglob('*.json'),*site.rglob('*.css'),*site.rglob('*.js')]
    if len(list(site.glob('ch*/chapter*.html'))) != 39:
        raise SystemExit('Build _site before checking Pages')
    with ThreadPoolExecutor(max_workers=4) as pool:
        passed = sum(pool.map(verify,files))
    print(f'{passed}/{len(files)} deployed pages and reading assets match')
    if passed!=len(files):
        raise SystemExit(1)

    if '--downloads' in sys.argv:
        home = (site / 'index.html').read_text()
        for ext, signature in [('pdf',b'%PDF'), ('epub',b'PK')]:
            name = 'thermodynamics.' + ext
            url = re.search(r'href="(https://github.com/az9713/thermodynamics-and-its-history/releases/download/[^"]+/' + re.escape(name) + r')"',home)[1]
            size = (Path('.ignore/editions') / name).stat().st_size
            # Do not log the short-lived signed redirect URL returned by GitHub.
            info = subprocess.check_output(['curl','-fsSIL','--max-time','60',url])
            lengths = re.findall(rb'(?im)^content-length: *(\d+)',info)
            if not lengths or int(lengths[-1]) != size:
                raise ValueError('Unexpected size for '+name)
            data = subprocess.check_output(['curl','-fsSL','--max-time','60','--max-filesize','1024','--range','0-15',url])
            if not data.startswith(signature):
                raise ValueError('Unexpected signature for '+name)
            print(name,size,'bytes, signature OK')
