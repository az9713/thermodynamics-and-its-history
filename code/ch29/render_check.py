"""Chapter 29: the Chapter 28 script, which takes the chapter data from the add_figures.py beside this file."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / "ch28" / "render_check.py"), run_name="__main__")
