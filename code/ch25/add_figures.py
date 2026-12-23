"""Place the source images and drawn figures in Chapter 25, with the Chapter 28 placement code."""

from pathlib import Path
import re
from types import ModuleType

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_source = _path.read_text(encoding="utf-8")
for _old, _new in (('/ "ch28"', '/ "ch25"'), ("NUMBER = 28 ", "NUMBER = 25 "),
                   ("PLACEMENTS = placements()", "PLACEMENTS = []")):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
engine = ModuleType("figure_engine")
engine.__file__ = str(_path)
exec(compile(_source, str(_path), "exec"), engine.__dict__)

# The captions are the last cells of the manifest. Places of the manifest images:
# "### Heading": after that heading line. "<### Heading": before it. "~words": before the one
# paragraph that begins with these words.
engine.ANCHORS = {
    "chancourtois-1862-p757.jpg": "<### Work",
    "newlands-1866-p113.jpg": "<#### 3. The table of 1 March 1866",
    "newlands-1865-p83.jpg": "<#### 3. The table of 1 March 1866",
    "odling-1864-p643.jpg": "<#### 8. Odling, October 1864",
    "meyer-1864-p137.jpg": "<#### 9. Meyer, 1864, and a sheet of 1868",
    "tobolsk-1912-prokudin-gorsky.jpg": "<#### 1. Tobolsk to Petersburg, 1834 to 1855",
    "mendeleev-repin-1885.jpg": "<#### 2. Heidelberg, Karlsruhe, a chair, 1859 to 1867",
    "mendeleev-1869-sheet.jpg": "<#### 9. The days of February and March",
    "mendeleev-1869-p405.jpg": "<#### 1. What the German print changes",
    "mendeleev-1869-p406.jpg": "<#### 1. What the German print changes",
    "meyer-hornung-1883.jpg": "<#### 3. Karlsruhe, December 1869",
    "meyer-1870-k68-p10.jpg": '~"Vor Kurzem hat Mendelejeff',
    "meyer-1870-k68-p11.jpg": "~The table has nine columns",
    "mendeleev-1871-k68-p45.jpg": "#### 1. The paper and its two tables",
    "mendeleev-1871-k68-p56.jpg": "<#### 2. A group is an oxide formula",
    "mendeleev-1871-k68-p95.jpg": "<#### 10. Eka-aluminum and eka-silicon",
    "lecoq-1875-p493.jpg": "<#### 1. A line at 417",
    "mendeleev-1875-p971.jpg": "~The French note writes the symbol",
    "lecoq-1875-p1105.jpg": "~Lecoq answered",
    "lecoq-1876-p1037.jpg": "~The same note gives a density",
    "lecoq-1876-p613.jpg": "~He then mixed six preparations",
    "lecoq-1878-p942.jpg": "<#### 7. The atomic weight, April 1878",
    "nilson-1879-p647.jpg": "<#### 1. Two spectra in one field",
    "nilson-1879-p646.jpg": "<#### 3. Six weighings",
    "nilson-1879-p648.jpg": "~The limit 180 can be",
    "cleve-1879-p420.jpg": "<#### 5. Cleve changes the specimen and the formula",
    "cleve-1879-p421.jpg": "<#### 7. One vacant place",
    "cleve-1879-p422.jpg": "<#### 7. One vacant place",
    "nilson-pettersson-1878-p825.jpg": "~They measured its specific heat",
    "nilson-pettersson-1884-p989.jpg": "<#### 9. A medal for two",
    "davy-1882-p329.jpg": "<#### 9. A medal for two",
    "winkler-1886-p183.jpg": "<#### 2. The metal and the oxide",
    "winkler-1886-p203.jpg": "<#### 3. An equivalent from a sealed bulb",
    "winkler-1886-p224.jpg": "<#### 5. Eighty-six degrees, and the rule that was not printed",
    "mendeleev-1889-p648.jpg": "<#### 8. London, Tuesday 4 June 1889",
}

# An anchor "~words" means: before the one paragraph that begins with these words.
_position = engine.position


def position(section, anchor):
    if anchor and anchor.startswith("~"):
        hits = [m.start() for m in re.finditer(rf"^{re.escape(anchor[1:])}", section, re.M)]
        return hits[0] if len(hits) == 1 else None
    return _position(section, anchor)


engine.position = position

NAME = engine.NAME
# The manifest's link labels name scan leaves; the reader gets the name of the collection.
HOSTS = (("archive.org/", "Internet Archive"), ("commons.wikimedia.org/", "Wikimedia Commons"))


def manifest(folder=None):
    """The Chapter 25 manifest: one table for each "## 25.k" heading, the caption in the last cell."""
    records, section = {}, 0
    path = (folder or engine.CHAPTER) / "img" / "MANIFEST.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        if line.startswith("## "):
            head = re.match(r"## 25\.([1-8])$", line.strip())
            section = int(head[1]) if head else 0
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not section or not line.startswith("|") or not (match := NAME.match(cells[0])):
            continue
        name = match[1]
        if not (path.parent / name).is_file():
            continue
        links = tuple((next((word for host, word in HOSTS if host in url), label), url)
                      for label, url in engine.LINK.findall(line))
        assert links and name not in records, f"missing source link or duplicate: {name}"
        records[name] = (cells[-1], links, section)
    return records


engine.manifest = manifest
engine.CAPTIONS = {name: caption for name, (caption, _, _) in manifest().items()}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "telluric-screw.svg": (1, "<#### 3. Which elements stand on one vertical line",
        "Above, a helix of two turns on a cylinder with points at the numbers 16, 24 and 32; 16 and 32 stand on one vertical line and 24 on the opposite side. Below, the same surface laid flat, where the helix is a straight line.",
        "Modern reconstruction from equations (25.1) to (25.3). One turn holds 16 units. The points 16 and 32 share a generator and 24 stands opposite. The two drawings use different scales across and along the axis; the true pitch is given in the text."),
    "helix-columns.svg": (1, "<#### 4. Other helices",
        "The cylinder laid flat: columns 0 to 16 across, numbers increasing downward. Bodies with their weights stand in and near the columns 0, 7 and 8. Three straight lines of different slope join magnesium to potassium, sodium to calcium, and sulfur through iron to tellurium.",
        "Modern reconstruction. The surface laid flat, with the number increasing downward as on the printed pages. The weights are later values, those of the German abstract of 1869, and stand in for de Chancourtois’s numbers; rubidium 85 and 87 are his. The shape of a mark names the set of the section: circles for the oxygen set near column 0, triangles for the set near column 7, squares for the set near column 8. Bismuth at 210 lies below the frame."),
    "newlands-grid.svg": (2, "<#### 5. Foster's question as a test",
        "A grid of the numbers 1 to 56 in seven columns, one column for each remainder on division by 7, with the element symbols. Seven marks of different shapes show seven families; many families stand in one column. Eight cells have a heavy frame.",
        "Modern reconstruction of the numbers of 1 March 1866, set out by the remainder on division by 7, not by the columns of the printed table. Each shape marks one of seven family sets of this book. The heavy frames are the eight cells that Newlands moved off their place."),
    "newlands-permutations.svg": (2, "~The same count on the numbers of 1865",
        "A histogram of the count S over 100,000 random assignments. The counts lie between about 3 and 32, most near 13. A broken vertical line far to the right marks the value 58 of the printed table.",
        "Modern reconstruction. The wide family list: the count S in 100,000 random assignments of the labels, with a fixed seed, and the count 58 of the table of 1866. No drawing exceeded 32."),
    "weight-order-1869.svg": (3, "<#### 7. Tellurium stands before iodine",
        "The 66 entries of the Russian table listed in order of weight in three columns, with the alkali metals, halogens and oxygen family marked by squares, triangles and circles. The three marks follow one another in groups. A detail shows iodine and tellurium in the two orders.",
        "Modern reconstruction. The entries of the Russian table of 1869 in order of weight, with the print’s symbols and weights; equal weights are ordered by line. Oxygen family, halogen and alkali metal follow one another, except at iodine and tellurium (detail)."),
    "atomic-volumes.svg": (4, "<#### 7. What Meyer did not do",
        "Atomic volume against atomic weight. A rising line joins silver, cadmium, tin, antimony and iodine, then falls to tellurium. Indium at 113.4 lies on the rising part between cadmium and tin; the other choices for indium, and those for uranium and cerium, stand apart.",
        "Modern reconstruction, not Meyer’s plate III, which was not seen for this chapter. The values printed or divided in this section: the run from silver to iodine, with indium, uranium and cerium at each weight considered."),
    "table-two-map.svg": (5, "<#### 7. What a mean of neighbors assumes",
        "A map of groups I to VII and rows 1 to 12 of Table II. Four dashed cells with question marks are vacancies at 44, 68, 72 and 100. Filled cells with a star are elements whose weight or place was changed. Frames mark the four neighbors of selenium and of eka-aluminum.",
        "Modern reconstruction of groups I to VII of Table II; group VIII and the repeats in parentheses are left out. Two dots mark the cell whose four neighbors are framed."),
    "rule-errors.svg": (5, "<#### 9. Eka-boron",
        "Two dot plots of the size of the error of a rule. For the mean of two row neighbors, most of 27 cells lie at 1 or below. For the mean of four neighbors, 7 cells spread from 0 to 2.75. Three broken lines mark the later errors for germanium, scandium and gallium.",
        "Modern reconstruction. The errors of two rules on the cells of Table II whose neighbors have printed weights, rounded to the nearest eighth for stacking. The broken lines are the errors of the printed weights found later: germanium 0.32, scandium 1, gallium 1.865. A parenthesized repeat is not used as a neighbor. The paper states its rule of four neighbors for properties; the mean of weights is this book's use of its selenium example."),
    "gallium-density.svg": (6, "<#### 6. Two rules and one balance",
        "Density of gallium against date. In May 1876 the value is 4.7, near the line 4.8. In September 1876 the values 5.935 and 5.956 lie between the predicted lines 5.9 and 6.0.",
        "Modern reconstruction. The densities of May and September 1876 against three expectations: Lecoq’s mean of aluminum and indium, and Mendeleev’s two printed predictions. The values 5.935 and 5.956 differ by 0.021, so their marks overlap."),
    "scandium-q.svg": (7, "<#### 4. A place between tin and thorium",
        "The quantity Q against the number of the decomposition. Six determinations fall from 127.6 at the thirteenth to 105.83 at the twenty-first, below a line at 132 for ytterbia and far above a line at 45.94 for Cleve’s scandia.",
        "Modern reconstruction. Nilson’s six values of Q = 80 m_o/(m_s − m_o) with the value for ytterbia and Cleve’s later value for pure scandia. The two values on decomposition 13 differ by 0.04 and overlap."),
    "found-predicted.svg": (8, "<#### 7. What did not come",
        "Found divided by predicted for 15 quantities of gallium, scandium and germanium. Most lie within 3 percent of 1. The two gallium densities of May lie near 0.8, the boiling point of germanium chloride at 0.86, and the scandium oxide density at 1.09. A list below names what was open or not confirmed.",
        "Modern reconstruction of the table of this section, with a list of the open and unconfirmed entries. The ratio of two Celsius temperatures depends on the zero of the scale, so the two boiling point ratios measure less than the others."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
