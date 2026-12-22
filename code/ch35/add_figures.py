"""Place the source images and drawn figures in Chapter 35: code/ch33/add_figures.py with the data below."""

from pathlib import Path
from types import ModuleType

_ch33 = Path(__file__).resolve().parents[1] / "ch33" / "add_figures.py"
_text = _ch33.read_text(encoding="utf-8")
_top = _text.split("# Reader captions for manifest images.")[0]
_anchor_part = "# An anchor \"~words\"" + _text.split("# An anchor \"~words\"")[1].split("engine.manifest = manifest")[0]
for _a, _b in (('/ "ch33"', '/ "ch35"'), ("NUMBER = 33 ", "NUMBER = 35 ")):
    assert _a in _top, _a
    _top = _top.replace(_a, _b)
exec(compile(_top, str(_ch33), "exec"), globals())
assert r"## 33\." in _text
_manifest_part = ("NAME = engine.NAME" + _text.split("NAME = engine.NAME")[1].split("# name: (section, anchor")[0]
                  ).replace(r"## 33\.", r"## 35\.")
assert '("loc.gov/", "Library of Congress"))' in _manifest_part
_manifest_part = _manifest_part.replace('("loc.gov/", "Library of Congress"))',
                                        '("loc.gov/", "Library of Congress"), ("e-rara.ch/", "e-rara"))')

# Reader captions that replace the proposed captions of the manifest.
engine.CAPTIONS = {
    "gibbs-1902-title.jpg": "The title page of Gibbs’s *Elementary Principles in Statistical Mechanics*, 1902. Pencil marks are a reader’s.",
    "yale-old-library.jpg": "Yale College, the Old Library. Printed card of the Detroit Photographic Co., 1901.",
    "yale-phelps-hall-1901.jpg": "Yale College, Phelps Hall and the Lyceum. Detroit Photographic Co., 1901.",
    "yale-vanderbilt-hall-1901.jpg": "New Haven, Vanderbilt Hall, about 1901. The photograph is attributed to William Henry Jackson.",
    "yale-alumni-hall-1901.jpg": "Yale, Alumni Hall, about 1901. The photograph is attributed to William Henry Jackson.",
    "einstein-habicht-solovine-1903.jpg": "Einstein with Conrad Habicht and Maurice Solovine, about 1903. Studio photograph, Emil Vollenweider und Sohn, Bern.",
    "bern-telegraph-building-1895.jpg": "The Federal Telegraph Building in Bern, built 1891 to 1893, print of 1895. In June 1902 the Patent Office was on its upper floors, according to the website einstein-website.de.",
    "bern-zytglogge-photochrom.jpg": "Bern, the Zytglogge. Photochrom of about 1890 to 1900.",
    "aarau-aerial-mittelholzer.jpg": "Aarau from the air. Photograph by Walter Mittelholzer, between 1918 and 1937, later than Einstein’s school year there.",
    "zurich-limmatquai-polytechnic.jpg": "Zurich, the Limmatquai, with the Polytechnic on the hill. Photochrom of about 1890 to 1900.",
    "leipzig-university-mendebrunnen.jpg": "Leipzig, where the *Annalen* were published: the University and the Mende fountain. Photochrom of about 1890 to 1900.",
    "einstein-1911-p176.jpg": "Page 176 of the note of 1910: the sentences on Gibbs’s book.",
    "gibbs-1902-p033-canonical.jpg": "Page 33: the canonical distribution, “the most simple case conceivable”. Pencil marks are a reader’s.",
    "gibbs-1902-p043.jpg": "Page 43: the differentiation that leads to the thermodynamic form, (105) to (107).",
    "gibbs-1902-p044.jpg": "Page 44: the equation of the thermodynamic form, (108) to (116).",
    "gibbs-1902-p-x.jpg": "Page x of the preface: the degrees of freedom of a diatomic gas. Pencil marks are a reader’s.",
    "gibbs-1902-p072.jpg": "Page 72: the average square of the anomaly of the energy, (205).",
    "gibbs-1902-p115.jpg": "Page 115: the opening of Chapter X, on systems that all have the same energy. Pencil marks are a reader’s.",
    "gibbs-1902-p145.jpg": "Page 145: the stirred coloring matter and the order of the two limits. Pencil marks are a reader’s.",
    "gibbs-1902-p146.jpg": "Page 146: the cylinder with a black sector of 90°.",
    "gibbs-1902-p188.jpg": "Page 188: generic and specific phases. Pencil marks are a reader’s.",
    "einstein-1902-p417.jpg": "*Annalen der Physik* (4) 9, page 417: the first page of the paper of 1902.",
    "einstein-1902-p433.jpg": "Page 433, the last page, dated Bern, June 1902.",
    "einstein-1898.jpg": "Einstein in 1898, as a student. Studio portrait, photographer unknown.",
    "einstein-1903-p170.jpg": "*Annalen der Physik* (4) 11, page 170: the first page of the paper of 1903.",
    "einstein-1903-p187.jpg": "Page 187: the second law, and the date, Bern, January 1903.",
    "einstein-1904-p354.jpg": "*Annalen der Physik* (4) 14, page 354: the first page of the paper of 1904.",
    "einstein-1904-p359.jpg": "Page 359: the number for κ from Meyer’s count.",
    "einstein-1904-p360.jpg": "Page 360: the spread of the energy.",
    "einstein-1904-p361.jpg": "Page 361: the application to radiation.",
    "einstein-1904-p362.jpg": "Page 362: the wavelength of the maximum, and the date, 27 March 1904.",
    "einstein-1911-p175.jpg": "*Annalen der Physik* (4) 34, page 175: the note of 1910, with the mention of P. Hertz.",
}

# Where each source image goes, inside the section that the manifest names. "~words": before that paragraph.
engine.ANCHORS = {
    "yale-phelps-hall-1901.jpg": "### Situation",
    "yale-old-library.jpg": "#### 1. Systems, phases, ensemble",
    "yale-vanderbilt-hall-1901.jpg": "#### 7. The volume does not depend on the coordinates chosen",
    "yale-alumni-hall-1901.jpg": "#### 9. When the density stays at each phase",
    "gibbs-1902-title.jpg": "### Consequence",
    "gibbs-1902-p033-canonical.jpg": "#### 2. The choice",
    "gibbs-1902-p043.jpg": "#### 6. The differential equation",
    "gibbs-1902-p044.jpg": "<#### 7. Two systems worked by hand",
    "gibbs-1902-p072.jpg": "#### 1. The mean square of the anomaly",
    "gibbs-1902-p-x.jpg": "#### 9. Six degrees of freedom against five",
    "gibbs-1902-p115.jpg": "#### 1. A part of a shell",
    "gibbs-1902-p145.jpg": "#### 2. The stirred liquid",
    "gibbs-1902-p146.jpg": "#### 4. The cylinder with a black sector",
    "gibbs-1902-p188.jpg": "#### 1. Two definitions of a phase",
    "einstein-1898.jpg": "~The way to that desk",
    "aarau-aerial-mittelholzer.jpg": "~The register of the Polytechnic",
    "zurich-limmatquai-polytechnic.jpg": "~No assistant",
    "bern-zytglogge-photochrom.jpg": "### Situation",
    "bern-telegraph-building-1895.jpg": "~The physics had a longer history",
    "einstein-1902-p417.jpg": "#### 1. The result",
    "einstein-habicht-solovine-1903.jpg": "~By the time the third paper was issued",
    "einstein-1902-p433.jpg": "### Consequence",
    "einstein-1903-p170.jpg": "#### 1. Any equations with one integral",
    "einstein-1903-p187.jpg": "#### 7. The inequality of the second law",
    "leipzig-university-mendebrunnen.jpg": "~Three months before",
    "einstein-1905-p921.jpg": "~The new paper begins from the old one",
    "einstein-1904-p354.jpg": "#### 1. The entropy of one energy",
    "einstein-1904-p359.jpg": "#### 3. What κ is",
    "einstein-1904-p360.jpg": "#### 4. The spread of the energy",
    "einstein-1904-p361.jpg": "#### 5. A space full of radiation",
    "einstein-1904-p362.jpg": "~The paper cites nothing for this number",
    "einstein-1911-p175.jpg": "#### 6. Later: the comment of 1910",
    "einstein-1911-p176.jpg": "<### Consequence",
}
engine.CAPTIONS["einstein-1905-p921.jpg"] = ("*Annalen der Physik* (4) 17, page 921: the end of the paper of 1905 on moving "
                                             "bodies, with the thanks to M. Besso.")
UNPLACED = set()

exec(compile(_anchor_part + _manifest_part, str(_ch33), "exec"), globals())

# Each of these goes where the text names it, not under its manifest heading: 0 is the chapter head.
MOVED = {"leipzig-university-mendebrunnen.jpg": 0, "einstein-1905-p921.jpg": 8, "einstein-habicht-solovine-1903.jpg": 9}
_listed = engine.manifest
engine.manifest = lambda folder=None: {name: (caption, links, MOVED.get(name, section))
                                       for name, (caption, links, section) in _listed(folder).items()}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "pendulum-cell.svg": (1, "<### Consequence",
        "Four panels of the angle and momentum plane at times 0, 5, 10 and 20. A small square becomes a long curved band between two closed curves of constant energy.",
        "Modern reconstruction. A box of phases of the pendulum: the area stays 0.25, and the boundary grows from 2.00 to 7.11."),
    "energy-spread.svg": (3, "<#### 6. The higher powers",
        "Three curves of the density of energy divided by its mean, for 2, 20 and 200 squares. The curve for 2 falls from the left edge; the curve for 200 is a narrow peak at 1.",
        "Modern reconstruction. The density in energy of the canonical ensemble for $n$ squares, the energy divided by its mean."),
    "shell-and-bath.svg": (4, "<#### 3. Gibbs's argument for the bath",
        "Density on a logarithmic scale against the square of the coordinate. The canonical law is a straight line; the exact curve for a bath of 10 squares falls away and ends; the curve for 100 squares stays near the line.",
        "Modern reconstruction. One square with a bath of $m$ squares and one total energy $E=(m+1)\\Theta/2$: the exact density and the canonical limit."),
    "stirred-cylinder.svg": (5, "<#### 5. The two orders",
        "Four disks at times 0, 10, 30 and 100 with 32 fixed cells. A black quarter is drawn out into thinner and thinner spiral bands.",
        "Modern reconstruction of the cylinder with a black sector, angular velocity $r^2$. Each point keeps its color; the value from the 32 fixed cells falls from 1.386."),
    "rigid-turn.svg": (5, "~The pendulum is Gibbs",
        "Three disks with a black quarter turned by zero, an eighth and a quarter of a half turn, with 32 fixed cells.",
        "Modern reconstruction. Equal periods: the disk turns rigidly, and the value from the cells falls to 1.040 and returns to 1.386."),
    "generic-phases.svg": (6, "<#### 2. Numbers that vary",
        "Left, a square of the two positions with its diagonal and two points that mirror each other. Right, the triangle above the diagonal with one of the two points.",
        "Modern reconstruction. Two like molecules on a line of length 2: specific phases with density 1/4 and generic phases with density 1/2."),
    "two-chains.svg": (8, "<#### 9. A modern argument for the inequality",
        "Two columns of boxes joined by arrows. The column of 1902 goes from mechanics to the uniform density on the shell; the column of 1903 goes from any equations through premises B1 to B4.",
        "Modern reconstruction. Premises of the papers of 1902 and 1903 up to the density on the shell, and premise B4; the premises on the contact of two parts and on the size of the bath are not drawn. A dashed box is assumed; a solid box is derived."),
    "size-of-space.svg": (9, "<#### 6. Later: the comment of 1910",
        "Three parallel falling lines on logarithmic scales: the edge of the radiation space for q of 0.1 and of 1, and the printed wavelength of the maximum.",
        "Modern reconstruction. The edge of the space, $\\sqrt[3]{v}$, and the printed $\\lambda_m=0.293/T$. Each line varies as $1/T$; the constant depends on $q$."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
