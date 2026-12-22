"""Assemble Chapter 39: code/ch32/assemble.py with the chapter number 39 and nine sections."""

from pathlib import Path
import re

HERE = Path(__file__).resolve()
CODE = HERE.parents[1]
engine = {"__file__": str(CODE / "ch26" / "assemble.py"), "__name__": "assembler"}
source = Path(engine["__file__"]).read_text(encoding="utf-8")
for old, new in (("range(1, 9)", "range(1, 10)"), ("[0-8]-", "[0-9]-")):
    assert source.count(old) == 1, old
    source = source.replace(old, new)
exec(compile(source, engine["__file__"], "exec"), engine)

wrapper = (CODE / "ch32" / "assemble.py").read_text(encoding="utf-8")
for old, new in (('CHAPTER = CODE.parent / "ch32"', 'CHAPTER = CODE.parent / "ch39"'),
                 ('"## Chapter 32. Argon"', 'TITLE_39'), ("chapter32.md", "chapter39.md"),
                 ('runpy.run_path(str(CODE / "ch26" / "assemble.py"))["assemble"]', 'ASSEMBLE'),
                 ("TITLE, 32)", "TITLE, 39)")):
    assert old in wrapper, old
    wrapper = wrapper.replace(old, new)


def clean(*args):
    """The assembled text without the working comments of the section files."""
    return re.sub(r"[ \t]*<!--.*?-->", "", engine["assemble"](*args), flags=re.S)


def frame_title():
    """The "## Chapter 39. ..." line of the frame."""
    frame = (CODE.parent / "ch39" / "CH39-FRAME.md").read_text(encoding="utf-8")
    return next(line for line in frame.splitlines() if line.startswith("## Chapter 39"))


exec(compile(wrapper, str(HERE), "exec"), {"__file__": str(HERE), "__name__": __name__, "__doc__": __doc__,
                                           "TITLE_39": frame_title(), "ASSEMBLE": clean})
