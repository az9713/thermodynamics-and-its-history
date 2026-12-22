"""Chapter 33 equation tags: code/ch31/renumber.py with every 31 read as 33 and nine sections.
Same options; try --check first.

Limit: a label such as "EXERCISE (33.3)" reads as an equation tag. If a tag of that number moves,
the label moves too. Look at the labels after a run.
"""

from pathlib import Path

_source = (Path(__file__).resolve().parents[1] / "ch31" / "renumber.py").read_text(encoding="utf-8")
assert _source.count("range(1, 9)") == 1
exec(compile(_source.replace("31", "33").replace("range(1, 9)", "range(1, 10)"), __file__, "exec"))
