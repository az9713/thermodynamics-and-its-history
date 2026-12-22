"""Chapter 32 equation tags: code/ch31/renumber.py with every 31 read as 32. Same options; try --check first.

Limit: a section label such as "Exercise (32.2)" reads as an equation tag. If a tag of that number
moves, the label moves too. Look at the labels after a run.
"""

from pathlib import Path

_source = (Path(__file__).resolve().parents[1] / "ch31" / "renumber.py").read_text(encoding="utf-8")
exec(compile(_source.replace("31", "32"), __file__, "exec"))
