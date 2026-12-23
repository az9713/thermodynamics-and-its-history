"""Chapter 26 checks: code/ch34/chapter_checks.py with the chapter number 26.

code/ch26/chapter_checks.py stays as it is, because Chapters 28 to 39 load its functions.
Run directly, it reads only the older form of the symbol tables and problems.
"""

from pathlib import Path

_source = (Path(__file__).resolve().parents[1] / "ch34" / "chapter_checks.py").read_text(encoding="utf-8")
for _old, _new in ((r"|\bL34-[A-Z]?\d+|\bREPORT 40\b", r"|\bL-L26-[A-Z]?\d+|\bREPORT 30\b"),
                   ('BASE["main"](34)', 'BASE["main"](26)')):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
exec(compile(_source, __file__, "exec"))
