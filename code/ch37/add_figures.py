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
engine.CAPTIONS = {
    "melbourne-from-exhibition-dome-1908.jpg": "A view of Melbourne in 1908.",
    "lwow-university-1904.jpg": "The university in Lemberg, from a city album of 1904.",
    "paris-pantheon-photochrom.jpg": "The Panthéon, in the quarter of the Sorbonne, photochrom of the 1890s.",
    "zurich-bahnhofplatz-polytechnikum-photochrom.jpg": "A view of Zurich, photochrom of the 1890s.",
    "chicago-state-street-photochrom.jpg": "A street in Chicago about 1900.",
    "manchester-physics-lecture-theatre-1906.jpg": "A lecture room of the physics department at Manchester in 1906.",
    "ostwald-cattell-beals-1904.jpg": "Wilhelm Ostwald, left, and J. McKeen Cattell at St. Louis in 1904.",
    "annalen-1905-p560-einstein.jpg": "The end of the paper of May 1905, with the wish that a researcher may soon decide the question, signed in Bern (p. 560).",
    "annalen-1905-p559-einstein.jpg": "The mean displacement grows as the square root of the time: 0.8 µm in one second in the printed example (p. 559).",
    "annalen-1906-p306-einstein.jpg": "The result of 1906: a molecular radius and N = 4.15·10²³, signed in Bern in January 1906 (p. 306).",
    "annalen-1906-p762-smoluchowski.jpg": "Smoluchowski's answer to Nägeli, with the comparison to a gambler (p. 762).",
    "annalen-1911-p592-einstein.jpg": "The factor 2.5 and the new value N = 6.56·10²³ (p. 592).",
    "cracow-collegium-novum-lepszy-1906.jpg": "The Collegium Novum, the main building of the university in Cracow, from a book of 1906.",
    "perrin-leon-1918.jpg": "Jean Perrin in 1918, in the uniform of a commandant, in a color photograph by Auguste Léon.",
    "manchester-physical-laboratories-1906.jpg": "An architect's drawing of the physical laboratories at Manchester, printed in 1906.",
    "chicago-ryerson-laboratory-1916.jpg": "The physics laboratory of the University of Chicago, from a history of the university printed in 1916.",
    "annalen-1911-p591-einstein.jpg": "The correction of 1911, as printed: it names Bancelin (here “Bacelin”), says that Bancelin worked at Perrin's prompting, and says that Hopf found the error (p. 591).",
    "dunedin-harbour-jackson-1895.jpg": "The harbor of Dunedin at sunset, photographed by W. H. Jackson in 1895.",
    "ostwald-outlines-1912-title.jpg": "The title page of the English translation of Ostwald's Outlines of General Chemistry, 1912.",
}

# Where each source image goes, inside the section that the manifest names.
# "### Heading": after that line. "<### Heading": before it. "~words": before the paragraph that begins so.
engine.ANCHORS = {
    "annalen-1905-p549-einstein.jpg": "#### 1. The results, and their premises",
    "annalen-1905-p554-einstein.jpg": "#### 5. A balance of force and diffusion",
    "dunedin-harbour-jackson-1895.jpg": "~The relation (37.1) stands in two further prints",
    "dunedin-report-1904-title.jpg": "#### 9. Sutherland: the same relation, and a sliding surface",
    "dunedin-report-1904-p119-sutherland.jpg": "~In June 1905",
    "melbourne-from-exhibition-dome-1908.jpg": "~Sutherland was born",
    "annalen-1905-p559-einstein.jpg": "#### 7. The numbers of the paper",
    "annalen-1905-p560-einstein.jpg": "#### 9. Solving for the number",
    "annalen-1906-p289-einstein.jpg": "<### Work",
    "annalen-1906-p296-einstein.jpg": "#### 4. The heat in a large ball",
    "annalen-1906-p306-einstein.jpg": "#### 8. The numbers of April 1905 and January 1906",
    "annalen-1906-p371-einstein.jpg": "<### Work",
    "annalen-1906-p376-einstein.jpg": "#### 4. Grains at different heights",
    "annalen-1906-p379-einstein.jpg": "#### 7. Progress and rotation",
    "annalen-1906-p756-smoluchowski.jpg": "### Situation",
    "lwow-university-1904.jpg": "~Marian Smoluchowski was born",
    "smoluchowski-1913.jpg": "~Later than this section",
    "cracow-collegium-novum-lepszy-1906.jpg": "~The question of the paper is mechanical",
    "annalen-1906-p762-smoluchowski.jpg": "#### 2. The gambler",
    "annalen-1906-p772-smoluchowski.jpg": "#### 9. The judgment on Einstein",
    "perrin-leon-1918.jpg": "#### 1. Perrin until 1908",
    "paris-pantheon-photochrom.jpg": "### Situation",
    "comptes-rendus-1908-p967-perrin.jpg": "#### 2. The note of May 1908",
    "perrin-grains-fig3.jpg": "<#### 5. Counting the layers",
    "perrin-paths-fig6.jpg": "#### 7. The drawn paths",
    "comptes-rendus-1909-p549-perrin.jpg": "#### 9. Large spheres: translation and rotation",
    "prsa-1908-p141-rutherford-geiger.jpg": "### Situation",
    "manchester-physics-lecture-theatre-1906.jpg": "<### Work",
    "manchester-physical-laboratories-1906.jpg": "~Rutherford, born in Nelson",
    "prsa-1908-p143-rutherford-geiger.jpg": "#### 2. Too small to see",
    "prsa-1908-p171-rutherford-geiger.jpg": "#### 8. The number of atoms",
    "zurich-bahnhofplatz-polytechnikum-photochrom.jpg": "### Situation",
    "annalen-1911-p591-einstein.jpg": "#### 3. The place of the error",
    "annalen-1911-p592-einstein.jpg": "#### 8. What the corrected law gives",
    "chicago-state-street-photochrom.jpg": "### Situation",
    "millikan-1912.jpg": "~At the University of Chicago Robert",
    "chicago-ryerson-laboratory-1916.jpg": "<### Work",
    "physrev-1911-p352-millikan.jpg": "#### 1. One drop",
    "physrev-1911-p377-millikan.jpg": "#### 4. The result and its four items",
    "ostwald-1905.jpg": "#### 9. Ostwald's preface",
    "ostwald-cattell-beals-1904.jpg": "~The chemist Wilhelm Ostwald wrote",
    "ostwald-outlines-1912-title.jpg": "<### Consequence",
}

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
        "Modern plot of the values in the table above, in the order of their dates. The plot counts in $10^{23}$, the table in $10^{22}$. One error bar: Perrin, May 1911, printed with the charge as probably below 2 percent. No bar is drawn where no uncertainty of the number is printed."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
    for name, (_, _, section) in sorted(rows().items(), key=lambda item: item[1][2]):
        if name not in engine.ANCHORS:
            print(f"note: no place for {name} (manifest section 37.{section})")
