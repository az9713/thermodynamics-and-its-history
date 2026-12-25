"""Build a fresh site and run its release checks, with optional scientific and browser tests."""
from argparse import ArgumentParser
from pathlib import Path
import os
import subprocess
import sys

parser = ArgumentParser(description=__doc__)
parser.add_argument('--full',action='store_true',help='Run all current chapter checks and independent calculations')
parser.add_argument('--browser',action='store_true',help='Run Playwright WebKit on the reading edition')
parser.add_argument('--baseline',help='Compare mathematics, quoted spans and links with a local Git revision')
args = parser.parse_args()
os.chdir(Path(__file__).resolve().parents[1])
if Path('_site').exists():
    sys.exit('Move the previous _site directory before building. No files were overwritten.')


def run(name,*options):
    interpreter = ['node'] if name.endswith('.cjs') else [sys.executable,'-B']
    print('Checking',name,flush=True)
    subprocess.run([*interpreter, 'code/'+name,*options],check=True)


run('check_practice.py')
run('check_reader.cjs','--models')
run('build_pages.py')
run('check_site.py')
if args.baseline:
    run('check_editorial.py',args.baseline)
if args.browser:
    run('check_reader.cjs')
if args.full:
    run('independent_science.py')
    run('verify_book.py')
if args.browser:
    run('check_mobile.cjs')
