"""Place the source images and drawn figures in Chapter 27, with the Chapter 28 placement code.

The images and their captions come from ch27/img/MANIFEST.md, one table under each "## 27.k" heading.
"""

from pathlib import Path
import re
from types import ModuleType

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_source = _path.read_text(encoding="utf-8")
for _old, _new in (('/ "ch28"', '/ "ch27"'), ("NUMBER = 28 ", "NUMBER = 27 "),
                   ("PLACEMENTS = placements()", "PLACEMENTS = []")):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
engine = ModuleType("figure_engine")
engine.__file__ = str(_path)
exec(compile(_source, str(_path), "exec"), engine.__dict__)

# The captions are the last cells of the manifest rows.
engine.CAPTIONS = {}
# "Heading": after that line. "<Heading": before it. "~words": before the one paragraph that begins so.
engine.ANCHORS = {
    "gibbs-portrait.jpg": "<### Situation",
    "yale-old-brick-row-1879.jpg": "~The son entered Yale College",
    "new-haven-view-1879.jpg": "~Gibbs had been a member of the Connecticut Academy",
    "gibbs-graphical-1873.jpg": "### Work",
    "gibbs-ts-diagram.jpg": "<#### 4. The factor between two areas",
    "gibbs-fig1-circuit-1873.jpg": "~So the ratio of area to work",
    "maxwell-fig24-1871.jpg": "~**Maxwell's figure.**",
    "gibbs-triple-projection.jpg": "<#### 8. Where the two contacts meet",
    "gibbs-surface-fig3.jpg": "<#### 9. What the distance to the surface measures",
    "maxwell-andrews-clay-1874.jpg": "<### Work",
    "maxwell-surface-legend.jpg": "#### 6. What the drawing shows at the critical point",
    "maxwell-surface-26d.jpg": "#### 6. What the drawing shows at the critical point",
    "bumstead-cast-account.jpg": "<### Consequence",
    "gibbs-equilibrium-opening.jpg": "<### Work",
    "gibbs-two-tests-1876.jpg": "~With $U$ for his $\\epsilon$",
    "gibbs-transfer-1876.jpg": "#### 4. A quantity for each component",
    "gibbs-conditions-p119.jpg": "<#### 5. Everything may cross",
    "massieu-functions-1869.jpg": "<#### The author of the two functions",
    "gibbs-massieu-note-p142.jpg": "<### Work",
    "gibbs-phase-rule.jpg": "~Two lumps of ice",
    "gibbs-triad-p153.jpg": "~The next page gives an example",
    "guthrie-1875-p59.jpg": "~Which count applies?",
    "rayleigh-1875-p311.jpg": "<#### 7. Work that could be gained",
    "gibbs-rayleigh-note-p220.jpg": "~So the printed memoir names Rayleigh",
    "gibbs-mixing.jpg": "<#### 6. Which fraction belongs inside the logarithm?",
    "gibbs-mixing-p228.jpg": "#### 8. One gas on both sides",
    "gibbs-mixing-p229.jpg": "~The increase does not shrink",
    "gibbs-cells-p510.jpg": "### Consequence",
    "gibbs-electrical.jpg": "<#### 2. A cell that is not perfect",
    "helmholtz-cell-data-1882.jpg": "~**The inference.** For the most co",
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
# The manifest's link labels name archive files; the reader gets the name of the collection.
HOSTS = (("archive.org/", "Internet Archive"), ("commons.wikimedia.org/", "Wikimedia Commons"),
         ("loc.gov/", "Library of Congress"), ("digilib.bbaw.de/", "BBAW digital library"),
         ("digital.sciencehistory.org/", "Science History Institute"))


def manifest(folder=None):
    """The Chapter 27 manifest: one table for each "## 27.k" heading, the caption in the last cell."""
    records, section = {}, 0
    path = (folder or engine.CHAPTER) / "img" / "MANIFEST.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        if line.startswith("## "):
            head = re.match(r"## 27\.([1-8])$", line.strip())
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

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "cell-two-diagrams.svg": (1, "~In the entropy–temperature diagram the cycle",
        "Above, a curved four-sided loop ABCD in the volume and pressure plane. Below, the same loop as a rectangle in the entropy and temperature plane. Isotherms are solid and isentropes dashed. Both areas are 0.5.",
        "Modern reconstruction. One cycle of an ideal gas in scaled units (gas constant 1, heat capacity at constant volume 3/2), between T = 1 and 1.5 and between S = 0 and 1, drawn twice. The curved cell and the rectangle have the same area, 0.5."),
    "supporting-plane.svg": (2, "~**A midpoint.** At $(s,v)=(3,2)$",
        "Energy against volume along the line s = 2 + v/2. The curve of homogeneous states rises from 47 at v = 1 to 48 at v = 2 and falls back to 47 at v = 3. A dashed level line at 47 joins the two contacts. A point at v = 5/4 lies above this line.",
        "Modern reconstruction. The surface (27.77) cut along s = 2 + v/2, where the supporting plane has the constant value 47. The homogeneous state at (s, v) = (21/8, 5/4) has the energy 47 + 49/256. A mixture with weight 7/8 on (5/2, 1) and 1/8 on (7/2, 3) has the same entropy and volume and the energy 47."),
    "grazing-ray.svg": (3, "<#### 4. From slope lines to contacts",
        "Two views of a curved profile of the model. Above, the model is level and two parallel rays fall at 26.57 degrees; the lower ray touches the profile at one point, with shadow on one side and light on the other. Below, the model is tilted and the rays are level.",
        "Modern reconstruction. The profile s = 5/2 of the model (27.127), with 1 cm for one unit of v and 0.05 cm for one unit of u. A ray at 26.57° grazes it where the pressure is 10 (above). Lowering the large-volume end by the same angle does this with the sun on the horizon (below)."),
    "two-criteria.svg": (4, "~Take the state on A with",
        "Entropy against energy: a solid curve A from the origin and a dashed curve B two units higher. No point of B lies at entropy 1. At energy 1 an arrow goes up from A at entropy 1 to B at entropy 3.",
        "Modern reconstruction of the two families of states (27.186). The state (1, 1) on A passes the energy test, since B never has the entropy 1. It fails the entropy test, since B has the entropy 3 at the same energy."),
    "tangent-intercept.svg": (5, "<#### 7. Which test holds when the temperature is held?",
        "Above, a rising curve U of S with a dashed tangent of slope 22 that meets the vertical axis at minus 19. Below, a falling curve F of T with the point (22, minus 19) and its dashed tangent of slope minus 4.",
        "Modern reconstruction. The constructed surface (27.77) at fixed volume v = 2. Above: the tangent to U at S = 4 has the slope T = 22 and meets the axis at F = −19. Below: that intercept, for each temperature, is F(T); its slope is minus the entropy. The polynomial is drawn beyond the range |y| ≤ 1 of (27.77)."),
    "water-lines.svg": (6, "~The inference: from successive differences",
        "Above, vapor pressure minus a straight line, against temperature, for ice (squares) and water (circles); the two curves cross near minus 0.36 degrees, where a dashed line for ice and water rises steeply. Below, the ice pressure minus the water pressure, which passes through zero at the same point.",
        "Modern reconstruction. The values of Table 27.6a joined by straight lines. Above, the line 4.600 + 0.34 t millimeters (t in degrees Celsius) is taken from both pressures, so that the two curves can be told apart; the stable part of each vapor line is solid and the other part dotted. The values cross at −0.36 °C, the difference of 0.010 mm at 0 °C being left in them. The third line, of ice with water, shows its direction only."),
    "common-tangent.svg": (6, "~Gibbs has a section",
        "Above, a curve with two minima and a dashed horizontal line touching both; two squares mark the spinodal points. Below, in the plane of x and w, a solid coexistence curve and a dashed spinodal curve meet at the lowest point, x = 1/2 and w = 2.",
        "Modern reconstruction of the model (27.329). Above: g/RT for w = 5/2, with the common tangent (circles) and the spinodal points (squares). Below: the coexisting fractions and the spinodal fractions for each w; the two curves meet at the critical point."),
    "two-walls.svg": (7, "~The premises are these. Such walls",
        "Three positions of a fixed vessel A and a sliding vessel B. When they coincide, both gases share one volume. Half drawn out, there is gas 1 alone, the mixture, and gas 2 alone. Fully drawn out, the two gases are apart.",
        "Modern reconstruction of the arrangement of this heading. The pressures under each part are those on the walls there. On vessel B they add to p₂ − (p₁ + p₂) + p₁ = 0, so drawing it out takes no work."),
    "mixing-entropy.svg": (7, "~**A small admixture.**",
        "A symmetric arch that rises from zero at x = 0 to its greatest value at x = 1/2 and falls to zero at x = 1. A point at x = 1/3 is marked with the value 0.6365.",
        "Modern reconstruction. The entropy of mixing of two ideal gases per mole of mixture, −x log x − (1 − x) log(1 − x). One mole with two moles gives 0.6365; equal amounts give log 2, the greatest value."),
    "favre-cells.svg": (8, "~**The measurement equation** is the energy",
        "Three bars for each of six cells: decrease of energy, electrical work and heat received. The heat bar is positive for the Grove cell with seven equivalents of water, the cadmium cell and one zinc series, and negative for the other three.",
        "Modern reconstruction as a chart of Favre's numbers as Gibbs prints them. The three cells with a printed work of the atmosphere (290 calories) are the last three; that term is not drawn."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
