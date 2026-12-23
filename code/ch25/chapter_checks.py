"""Chapter 25 checks: code/ch34/chapter_checks.py with the chapter number 25."""

from pathlib import Path

_source = (Path(__file__).resolve().parents[1] / "ch34" / "chapter_checks.py").read_text(encoding="utf-8")
for _old, _new in ((r"|\bL34-[A-Z]?\d+|\bREPORT 40\b", r"|\bL-L25-[A-Z]?\d+|\bREPORT 29\b"),
                   ('BASE["main"](34)', 'BASE["main"](25)')):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
exec(compile(_source, __file__, "exec"))
