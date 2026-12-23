"""Render Chapter 26 at 1400, 768 and 390 px: the Chapter 38 script with the add_figures.py beside this file."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / "ch38" / "render_check.py"), run_name="__main__")
