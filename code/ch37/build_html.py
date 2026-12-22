r"""Build the Chapter 37 reading copy. Argument: the manuscript path (default ch37/chapter37.md).

One change to code/ch28/build_html.py: the vendored MathJax has no \boldsymbol, and \mathbf does not
make a small Greek letter bold. So \boldsymbol before a command, as \boldsymbol\sigma, becomes \pmb.
"""

from pathlib import Path
import sys

code = Path(__file__).resolve().parents[1]
sys.argv[1:] = sys.argv[1:] or [str(code.parent / "ch37/chapter37.md")]
path = code / "ch28" / "build_html.py"
source = path.read_text(encoding="utf-8")
old = "    page = build(text,"
assert source.count(old) == 1
source = source.replace(old, '    text = re.sub(r"\\\\boldsymbol(?=[ {]*\\\\)", r"\\\\pmb", text)\n' + old)
exec(compile(source, str(path), "exec"), {"__file__": str(path), "__name__": "__main__", "__doc__": __doc__})
