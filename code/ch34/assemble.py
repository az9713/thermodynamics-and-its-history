"""Assemble Chapter 34: code/ch32/assemble.py with the chapter number 34; working comments removed."""

from pathlib import Path
import re
import runpy

HERE = Path(__file__).resolve()
CODE = HERE.parents[1]
_assemble = runpy.run_path(str(CODE / "ch26" / "assemble.py"))["assemble"]


def clean(*args):
    """The assembled text without the working comments of the section files."""
    return re.sub(r"[ \t]*<!--.*?-->", "", _assemble(*args), flags=re.S)


def frame_title():
    """The "## Chapter 34. ..." line of the frame."""
    frame = (CODE.parent / "ch34" / "CH34-FRAME.md").read_text(encoding="utf-8")
    return next(line for line in frame.splitlines() if line.startswith("## Chapter 34"))


_wrapper = (CODE / "ch32" / "assemble.py").read_text(encoding="utf-8")
for _old, _new in (('CHAPTER = CODE.parent / "ch32"', 'CHAPTER = CODE.parent / "ch34"'),
                   ('"## Chapter 32. Argon"', 'TITLE_34'), ("chapter32.md", "chapter34.md"),
                   ('runpy.run_path(str(CODE / "ch26" / "assemble.py"))["assemble"]', 'ASSEMBLE'),
                   ("TITLE, 32)", "TITLE, 34)")):
    assert _old in _wrapper, _old
    _wrapper = _wrapper.replace(_old, _new)
exec(compile(_wrapper, str(HERE), "exec"), {"__file__": str(HERE), "__name__": __name__, "__doc__": __doc__,
                                            "TITLE_34": frame_title(), "ASSEMBLE": clean})
