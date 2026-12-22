"""Chapter 30 checks: the Chapter 28 checks with the chapter number 30."""

from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).resolve().parents[1] / "ch28" / "chapter_checks.py"))["main"](30)
