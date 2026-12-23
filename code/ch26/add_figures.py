"""Place the source images and drawn figures in Chapter 26, with the Chapter 28 placement code.

Anchors, captions, text alternatives and source links come from ch26/FIGURES.md.
"""

from pathlib import Path
import re
from types import ModuleType

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_source = _path.read_text(encoding="utf-8")
for _old, _new in (('/ "ch28"', '/ "ch26"'), ("NUMBER = 28 ", "NUMBER = 26 "),
                   ("PLACEMENTS = placements()", "PLACEMENTS = []")):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
engine = ModuleType("figure_engine")
engine.__file__ = str(_path)
exec(compile(_source, str(_path), "exec"), engine.__dict__)

# "Heading": after that line. "<Heading": before it. "@26.k": after that display.
# "~words": before the one paragraph that begins with these words.
_position = engine.position


def position(section, anchor):
    if anchor and anchor.startswith("~"):
        hits = [m.start() for m in re.finditer(rf"^{re.escape(anchor[1:])}", section, re.M)]
        return hits[0] if len(hits) == 1 else None
    return _position(section, anchor)


# The reader gets the name of the collection, not the page of the archive file.
HOSTS = (("archive.org/", "Internet Archive"), ("commons.wikimedia.org/", "Wikimedia Commons"),
         ("upload.wikimedia.org/", "Wikimedia Commons"), ("e-rara.ch/", "ETH Library, e-rara"),
         ("rijksmuseum.nl/", "Rijksmuseum"), ("nd.edu/", "University of Notre Dame"))
_text = (engine.CHAPTER / "FIGURES.md").read_text(encoding="utf-8")
_images, engine.ANCHORS, engine.DRAWN = {}, {}, {}
for _section, _table in re.findall(r"^### §26\.([1-8])\n(.*?)(?=^### |\Z)", _text, re.M | re.S):
    for _line in _table.splitlines():
        _cells = [cell.strip() for cell in _line.strip("|").split("|")]
        if not (_match := re.match(r"\[([\w.-]+)\]\(img/", _cells[0])):
            continue
        _name, (_, _anchor, _caption, _links) = _match[1], _cells
        _sources = tuple((next(word for host, word in HOSTS if host in url), url)
                         for _, url in engine.LINK.findall(_links))
        assert _sources and _name not in _images, f"missing source link or duplicate: {_name}"
        engine.ANCHORS[_name], _images[_name] = _anchor, (_caption, _sources, int(_section))
for _name, _section, _anchor, _body in re.findall(
        r"^## \[([\w.-]+)\]\(fig/[^)]*\) \(§26\.([1-8]), `([^\n]*)`\)\n(.*?)(?=^#|\Z)", _text, re.M | re.S):
    _alt, _caption = (re.search(rf"\*\*{word}\.\*\* (.*)", _body)[1] for word in ("Text alternative", "Caption"))
    engine.DRAWN[_name] = (int(_section), _anchor, _alt, _caption)


def manifest(folder=None):
    return dict(_images)


engine.position, engine.manifest, engine.CAPTIONS = position, manifest, _images
engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
