"""Assemble Chapter 26 without the working comments: code/ch34/assemble.py with the chapter number 26.

code/ch26/assemble.py stays as it is, because Chapters 28 to 39 load its function.
"""

from pathlib import Path

_source = (Path(__file__).resolve().parents[1] / "ch34" / "assemble.py").read_text(encoding="utf-8")
assert "34" in _source
exec(compile(_source.replace("34", "26"), __file__, "exec"))
