"""Assemble Chapter 27: code/ch34/assemble.py with the chapter number 27."""

from pathlib import Path

_source = (Path(__file__).resolve().parents[1] / "ch34" / "assemble.py").read_text(encoding="utf-8")
assert "34" in _source
exec(compile(_source.replace("34", "27"), __file__, "exec"))
