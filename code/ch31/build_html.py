"""Build the Chapter 31 reading copy. Argument: the manuscript path (default ch31/chapter31.md)."""

from pathlib import Path
import runpy
import sys

code = Path(__file__).resolve().parents[1]
sys.argv[1:] = sys.argv[1:] or [str(code.parent / "ch31/chapter31.md")]
runpy.run_path(str(code / "ch28" / "build_html.py"), run_name="__main__")
