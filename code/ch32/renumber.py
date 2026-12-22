"""Chapter 32 equation tags: code/ch31/renumber.py with every 31 read as 32. Same options; try --check first."""

from pathlib import Path

_source = (Path(__file__).resolve().parents[1] / "ch31" / "renumber.py").read_text(encoding="utf-8")
exec(compile(_source.replace("31", "32"), __file__, "exec"))
