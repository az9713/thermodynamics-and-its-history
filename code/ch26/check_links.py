"""Check Chapter 26 anchors, links and images: the Chapter 28 script with the add_figures.py beside this file."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / "ch28" / "check_links.py"), run_name="__main__")
