"""Place the source images and drawn figures in Chapter 34, with the Chapter 28 placement code."""

from pathlib import Path
import re
from types import ModuleType

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_source = _path.read_text(encoding="utf-8")
for _old, _new in (('/ "ch28"', '/ "ch34"'), ("NUMBER = 28 ", "NUMBER = 34 "),
                   ("PLACEMENTS = placements()", "PLACEMENTS = []")):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
engine = ModuleType("figure_engine")
engine.__file__ = str(_path)
exec(compile(_source, str(_path), "exec"), engine.__dict__)

# Reader captions and places for the manifest images. A caption that is absent takes the manifest text.
engine.CAPTIONS = {
    "vdpg-1900-p170-curves.jpg": "The isochromates leave Wien's straight lines (Fig. 1, 1900). The handwriting on the plate is a later reader's.",
    "vdpg-1900-p204-formula.jpg": "The new formula in print (p. 204). The handwriting is a later reader's.",
}
engine.ANCHORS = {
    'philmag-1900-p539-rayleigh.jpg': "#### 4. June: a doubt about Wien's law",
    'philmag-1900-p540-rayleigh.jpg': '#### 5. June: the count of modes',
    'vdpg-1900-p170-curves.jpg': '#### 4. The failure',
    'vdpg-1900-p171-observed-computed.jpg': '<#### 5. A test that needs no scale',
    'charlottenburg-hochschule-1892-front.jpg': '### Situation',
    'charlottenburg-hochschule-1892-hall.jpg': '### Situation',
    'warburg-pape-study-c1903.jpg': '~On Friday, 19 October 1900',
    'vdpg-1900-p181-minute-19-october.jpg': '### Consequence',
    'vdpg-1900-p202-planck-formula-paper.jpg': '#### 1. The result, and its premises',
    'vdpg-1900-p204-formula.jpg': '#### 5. The second integration',
    'sitzber-1900-p931-planck.jpg': '### Consequence',
    'annalen-1901-p649-rubens-kurlbaum.jpg': '### Work',
    'annalen-1901-p652-fifth-formula.jpg': '#### 4. Five formulas',
    'annalen-1901-p655-fig1-residual-rays.jpg': '#### 2. Residual rays',
    'annalen-1901-p659-fig2-curves.jpg': '#### 6. The tables',
    'annalen-1901-p660-fig3-rock-salt.jpg': "<#### 8. Can another constant save Wien's formula?",
    'vdpg-1900-p235-minute-14-december.jpg': '### Situation',
    'vdpg-1900-p237-planck-first-page.jpg': '### Work',
    'vdpg-1900-p240-ten-resonators.jpg': '#### 2. The arrangement',
    'vdpg-1900-p241-k-value.jpg': '#### 5. The short form of the number',
    'annalen-1901-p553-planck.jpg': '### Situation',
    'annalen-1901-p561-energy-element.jpg': '#### 5. Why the element is proportional to the frequency',
    'planck-1906-title.jpg': '#### 8. The book of 1906',
    'planck-1906-p154.jpg': '### Consequence',
    'annalen-1898-p759-kurlbaum.jpg': '#### 3. One constant in two units',
    'vdpg-1900-p244-molecules.jpg': "#### 3. Planck's step: one factor",
    'vdpg-1900-p245-elementary-charge.jpg': '#### 6. How accurate?',
    'annalen-1901-p564-constants.jpg': '### Consequence',
    'meyer-1899-p335-molecule-number.jpg': '#### 7. The four comparisons',
    'annalen-1900-p578-drude.jpg': '#### 7. The four comparisons',
    'thomson-electrician-1896.jpg': "<#### 8. Boltzmann's answer",
    'vdpg-1901-p76-election.jpg': "#### 8. Boltzmann's answer",
}
# In img/ and in the manifest, but not placed: no section names the university physics institute
# on the Reichstagufer or work done in it.
UNPLACED = {"guttstadt-1886-p137-institute-site-plan.jpg", "guttstadt-1886-p146-institute-floor-plans.jpg",
            "guttstadt-1886-p148-institute-section.jpg"}

# An anchor "~words" means: before the one paragraph that begins with these words.
_position = engine.position


def position(section, anchor):
    if anchor and anchor.startswith("~"):
        hits = [m.start() for m in re.finditer(rf"^{re.escape(anchor[1:])}", section, re.M)]
        return hits[0] if len(hits) == 1 else None
    return _position(section, anchor)


engine.position = position

NAME = engine.NAME
# The manifest's link labels name archive files; the reader gets the name of the collection.
HOSTS = (("archive.org/", "Internet Archive"), ("commons.wikimedia.org/", "Wikimedia Commons"),
         ("loc.gov/", "Library of Congress"),
         ("digilib.bbaw.de/", "BBAW digital library"))


def manifest(folder=None):
    """The Chapter 34 manifest: one table for each "## 34.k" heading, the caption in the last cell."""
    records, section = {}, 0
    path = (folder or engine.CHAPTER) / "img" / "MANIFEST.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        if line.startswith("## "):
            head = re.match(r"## 34\.([1-8])$", line.strip())
            section = int(head[1]) if head else 0
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not section or not line.startswith("|") or not (match := NAME.match(cells[0])):
            continue
        name = match[1]
        if name in UNPLACED or not (path.parent / name).is_file():
            continue
        links = tuple((next((word for host, word in HOSTS if host in url), label), url)
                      for label, url in engine.LINK.findall(line))
        assert links and name not in records, f"missing source link or duplicate: {name}"
        records[name] = (engine.CAPTIONS.get(name, cells[-1]), links, section)
    return records


# The two views of the Hochschule stand under 34.2 in the manifest; the text names the Hochschule in 34.4.
MOVED = {"charlottenburg-hochschule-1892-front.jpg": 4, "charlottenburg-hochschule-1892-hall.jpg": 4}
_listed = manifest


def moved(folder=None):
    return {name: (caption, links, MOVED.get(name, section))
            for name, (caption, links, section) in _listed(folder).items()}


engine.manifest = moved

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "mode-points.svg": (1, "#### 5. June: the count of modes",
        'A square grid of whole-number points. A unit square is attached to each point within the distance R of the origin. Three quarter circles have the radii R minus root 3, R and R plus h; the points between the last two form the shell.',
        'Modern reconstruction of the count in (34.2), drawn with two of the three whole numbers; in space the quarter circles are eighths of spheres and the squares are cubes. The squares stay inside the radius R and cover the smaller radius (dashed). The points between R and R + h are the shell.'),
    "isochromate-12um.svg": (2, '#### 8. What an isochromate can show',
        "Intensity at 12.3 micrometers against absolute temperature. The observed points rise from 0.040 at 287 degrees to 1.96 at 1650. Wien's values rise only to 1.23, and a horizontal line marks the limit 2.5 that Wien's formula cannot pass.",
        "Modern reconstruction. Lummer and Pringsheim, 1900, Table III at 12.3 μm: observed values (circles) and the printed Wien column (squares). The dashed curve is Wien's formula with c = 14700, scaled to the printed value at 287 degrees. The limit, 64.3 times that value, is computed in this book."),
    "reciprocal-curvature.svg": (3, "#### 3. Wien's limit, and the choice",
        'Against the energy U of one resonator: a straight line, a parabola and their sum. Line and parabola cross at U equal to beta. The sum lies close to the line at small U; the parabola is the larger part at large U.',
        "Modern reconstruction. The quantity −1/S″ as Planck's choice of 19 October gives it: the line βU/κ (Wien's limit) plus the parabola U²/κ (long waves). The two parts are equal at U = β."),
    "five-formulas-51um.svg": (4, '#### 7. The comparison',
        'Two panels against temperature at 51.2 micrometers. Above, five formulas and seven readings: the curves of Wien and Thiesen bend away from the readings, the other three lie close to them. Below, formula minus reading for Rayleigh, Lummer and Jahnke, and Planck, all between minus 5 and plus 6.',
        "Modern reconstruction. Rubens and Kurlbaum, rock salt: the readings (circles) and the five formulas as this book recomputes them, on a scale with 132 at 1273 degrees. Below, the three closest formulas minus the readings. Wien's curve differs by up to 88 and Thiesen's by up to 21, outside the lower panel."),
    "fifteen-complexions.svg": (5, '#### 3. The complexions',
        'Fifteen rows of four dots and two bars, in four groups: figures 4 0 0 (3 cases), 3 1 0 (6), 2 2 0 (3) and 2 1 1 (3).',
        'Modern reconstruction. All 15 complexions of 4 elements on 3 resonators. A dot is an element; a bar parts one resonator from the next.'),
    "staircase.svg": (5, "#### 8. How many elements one resonator has (this book's step)",
        'Probability that one resonator has n elements, for n from 0 to 40. A falling staircase for many resonators and dots for 10 resonators with 100 elements follow each other closely.',
        "Modern reconstruction, this book's step. The probability Pr(n) with 10 elements a resonator on average: the exact values (34.254) for N = 10, P = 100 (dots) and the limit (34.255) (staircase)."),
    "entropy-scaling.svg": (6, '#### 4. The displacement law for a resonator',
        'Above, the entropy of one resonator against its energy for three frequencies: three separate rising curves. Below, the same entropy against energy divided by frequency: points of all three frequencies lie on one curve.',
        'Modern reconstruction. The entropy (34.301) of one resonator, at the frequencies ν₀, 2ν₀ and 3ν₀, against U (above) and against U/ν (below).'),
    "rings-1906.svg": (6, '<### Consequence',
        'Four concentric circles around the origin in the plane of the moment and the impulse, bounding rings of equal area. The boundaries are labeled U equal to 1, 2, 3 and 4 times h nu.',
        'Modern reconstruction of the construction of § 150 of the book of 1906, not of 1900 or 1901. The curves U = nhν in the plane of the moment f and the impulse p, with the axes scaled so that the ellipses are circles. Each ring has the area h.'),
    "h-k-two-lines.svg": (7, '#### 8. How well?',
        'On logarithmic scales for h and k, a line of slope three quarters and a line of slope one cross at a small angle, at h = 6.5485 and k = 1.3458. A second point, the present values, lies above both lines.',
        'Modern reconstruction. The emission fixes k⁴/h³ (solid line) and the maximum fixes h/k (dashed line). The scales give equal lengths to equal ratios, so the lines cross at 8.1 degrees and a small shift of one line moves the crossing far. The diamond marks the present values.'),
    "chain-k-to-e.svg": (8, '#### 5. The arithmetic',
        'A chain of boxes. From k, divided by the gas constant R, comes the mass ratio omega. From omega come the molecules in a gram-molecule, the mass of a hydrogen atom, the molecules in a cubic centimeter and the elementary charge. A separate branch from k gives alpha. Each arrow names its outside input.',
        'Modern reconstruction. From the k of radiation to the constants of atoms, with the input that each step takes from outside radiation. The print does not give the charge of a gram-ion; 9654 is supplied in this book.'),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
