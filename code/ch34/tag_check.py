"""Chapter 34 equation tags (34.1) to (34.480): code/ch33/tag_check.py for eight sections. Read only.

A section may refer to any display of another section: the reference passes if the tag exists
in the chapter and fails ("has no tag") if it does not.
"""

from pathlib import Path

_source = (Path(__file__).resolve().parents[1] / "ch33" / "tag_check.py").read_text(encoding="utf-8")
for _old, _new in (("FIXED = {1, 121, 181, 241, 421}", "FIXED = {1, 61, 121, 241, 242, 361}"),
                   ("range(1, 10)", "range(1, 9)"),
                   ("elif k and owner(n) != k and n not in FIXED:", "elif False:")):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
assert _source.count("range(1, 9)") == 2
exec(compile(_source.replace("33", "34"), __file__, "exec"))
