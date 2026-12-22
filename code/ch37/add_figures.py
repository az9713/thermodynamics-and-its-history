"""Place the source images and drawn figures in Chapter 37, with the Chapter 28 placement code.

Images come from ch37/img/MANIFEST.md: one table for each "## 37.k" heading, the caption in the last cell.
An image is placed only if ANCHORS names a place for it; the others are listed and not placed.
"""

from pathlib import Path
import re
from types import ModuleType

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_source = _path.read_text(encoding="utf-8")
# Ten sections: "37.10" must not be read as "37.1", so the number 10 stands first and \b closes it.
for _old, _new in (('/ "ch28"', '/ "ch37"'), ("NUMBER = 28 ", "NUMBER = 37 "), ("([1-8])", r"(10|[1-9])(?!\d)"),
                   (r"[1-8]\b", r"(?:10|[1-9])\b"), ("range(1, 9)", "range(1, 11)"),
                   ("PLACEMENTS = placements()", "PLACEMENTS = []")):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
engine = ModuleType("figure_engine")
engine.__file__ = str(_path)
exec(compile(_source, str(_path), "exec"), engine.__dict__)

# Reader captions that replace the proposed captions of the manifest. No remarks on rights.
engine.CAPTIONS = {}

# Where each source image goes, inside the section that the manifest names.
# "### Heading": after that line. "<### Heading": before it. "~words": before the paragraph that begins so.
engine.ANCHORS = {}

_position = engine.position


def position(section, anchor):
    if anchor and anchor.startswith("~"):
        hits = [m.start() for m in re.finditer(rf"^{re.escape(anchor[1:])}", section, re.M)]
        return hits[0] if len(hits) == 1 else None
    return _position(section, anchor)


engine.position = position

# The manifest's link labels name archive files; the reader gets the name of the collection.
HOSTS = (("archive.org/", "Internet Archive"), ("commons.wikimedia.org/", "Wikimedia Commons"),
         ("loc.gov/", "Library of Congress"), ("e-rara.ch/", "e-rara"))


def rows(folder=None):
    """Every manifest row with a file: name -> (caption, links, section). Section 0 is the chapter head."""
    records, section = {}, None
    path = (folder or engine.CHAPTER) / "img" / "MANIFEST.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        if line.startswith("## "):
            head = re.match(r"## (?:§\s*)?37\.(10|[1-9])(?!\d)", line)
            section = int(head[1]) if head else 0 if re.match(r"## Chapter (head|opening)", line) else None
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if section is None or not line.startswith("|") or not (match := engine.NAME.match(cells[0])):
            continue
        name = match[1]
        if not (path.parent / name).is_file():
            continue
        links = tuple((next((word for host, word in HOSTS if host in url), label), url)
                      for label, url in engine.LINK.findall(line))
        assert links and name not in records, f"missing source link or duplicate: {name}"
        records[name] = (engine.CAPTIONS.get(name, cells[-1]), links, section)
    return records


engine.manifest = lambda folder=None: {n: r for n, r in rows(folder).items() if n in engine.ANCHORS}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "column-balance.svg": (1, "<#### 6. Stokes's law, proved",
        "A column of liquid with grains, dense at the bottom and thin at the top. Beside it an arrow down for the force on each grain, an arrow down for the drift and an arrow up for diffusion, of equal length.",
        "Modern reconstruction, a schematic of (37.6). The force drives grains down, diffusion carries as many up. The places of the dots are drawn at random."),
    "sphere-streamlines.svg": (1, "<#### 7. The solution is the only one",
        "Two panels of streamlines round a sphere. Seen from the liquid at rest, the lines run along with the moving sphere near it and curve back far from it. Seen from the sphere, parallel lines from the right bend round it and close again.",
        "Modern reconstruction. The slow flow (37.8) round a sphere that moves to the right, in a plane through its center: seen from the liquid, and seen from the sphere."),
    "walks-histogram.svg": (2, "<#### 6. The shape: a limit of small steps",
        "Above, six jagged paths of position against the number of steps. Below, a histogram of the end positions of many walks, which follows a bell-shaped curve.",
        "Modern reconstruction, a simulation. Walks of 100 independent steps of $-2$ to 2 units with chances 0.1, 0.3, 0.2, 0.3, 0.1: six paths, and the ends of 20,000 walks beside the Gaussian with the same variance."),
    "spreading-gaussian.svg": (2, "<#### 7. The numbers of the paper",
        "Three bell-shaped curves about zero at the times t, 4t and 16t. Each later curve is twice as wide and half as high as the one before.",
        "Modern reconstruction. The density (37.68) at three times in the ratio 1 : 4 : 16. The widths stand in the ratio 1 : 2 : 4."),
    "strain-flow.svg": (3, "<#### 4. The heat in a large ball",
        "Two panels of streamlines in a plane. Without the sphere the lines are hyperbolas that come in from above and below and leave to the sides. With the sphere they bend round it.",
        "Modern reconstruction. The pure strain with rates 1, $-1$ and 0 along the three axes, in the plane of the first two, without and with the sphere, from (37.121)."),
    "short-and-long.svg": (4, "<### Consequence",
        "Mean square displacement against time, both on logarithmic scales. The curve starts along a straight line of slope 2 and bends over to a straight line of slope 1 near the relaxation time.",
        "Modern reconstruction. The law (37.197): straight flight at short times, the law of the paper at long times."),
    "small-turns.svg": (5, "<#### 5. The friction that belongs to the walk",
        "A path of 24 short straight stretches with small turns, and a dashed line from its start to its end. One turn is drawn enlarged with the stretch l and the angle epsilon.",
        "Modern reconstruction, a simulation in a plane of the walk with small turns: stretches of length $l$, turns by the angle $\\varepsilon$, the distance $\\Lambda$."),
    "four-counts.svg": (6, "<#### 9. What Perrin had not known",
        "Four points of grain counts 100, 47, 22.6 and 12 at heights 5, 35, 65 and 95 micrometers on a logarithmic scale, close to a straight falling line.",
        "Modern reconstruction. The four printed counts of the sixth series, and the exponential of (37.304) with $N_A=7.05\\cdot10^{23}$, set to 100 at the lowest plane."),
    "finer-marks.svg": (7, "<#### 8. The law of the displacements",
        "Two panels of one path. With a mark every 30 seconds it has ten straight segments. With a mark every second it is a dense tangle through the same ten points.",
        "Modern reconstruction, a simulation: the path of a mastic grain of radius 0.52 µm in water, marked every 30 s and every second."),
    "chance-law.svg": (8, "<#### 5. The charge",
        "Above, bars of the number of minutes with each count of particles: the ten printed minutes are bunched at 3 and 4, the bars expected by the law of chance are spread from 0 to 9. Below, a falling exponential curve for the gap between two particles.",
        "Modern reconstruction. Above, the ten single minutes of the print beside the law of chance with the mean 3.5. Below, the density (37.430) of the gaps at that rate; it is the law, not a measurement."),
    "bancelin-rows.svg": (9, "<### Consequence",
        "Seven measured points of viscosity against the volume share of the grains, up to 2.11 percent. Lines of slopes 2.5 and 2.7 pass close to the points; the line of slope 1 runs far below.",
        "Modern plot of Bancelin's seven printed rows, with lines of slopes 1, 2.5 and 2.7 through the value 0.01016 poise of water."),
    "all-values.svg": (10, "<#### 6. What the values share",
        "A list of values of the number of molecules in a gram-molecule from 1900 to May 1911, each as a point on one scale. They run from 2.1 to 7.15 times 10 to the 23; after 1906 they lie between 5.4 and 7.15.",
        "Modern plot of the values in the table above, in the order of their dates. One error bar: Perrin, May 1911, printed with the charge as probably below 2 percent. No bar is drawn where no uncertainty of the number is printed."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
    for name, (_, _, section) in sorted(rows().items(), key=lambda item: item[1][2]):
        if name not in engine.ANCHORS:
            print(f"note: no place for {name} (manifest section 37.{section})")
