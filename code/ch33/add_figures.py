"""Place the source images and drawn figures in Chapter 33, with the Chapter 28 placement code."""

from pathlib import Path
import re
from types import ModuleType

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_source = _path.read_text(encoding="utf-8")
for _old, _new in (('/ "ch28"', '/ "ch33"'), ("NUMBER = 28 ", "NUMBER = 33 "), ("([1-8])", "([1-9])"),
                   (r"[1-8]\b", r"[1-9]\b"), ("range(1, 9)", "range(1, 10)"),
                   ("PLACEMENTS = placements()", "PLACEMENTS = []")):
    assert _old in _source, _old
    _source = _source.replace(_old, _new)
engine = ModuleType("figure_engine")
engine.__file__ = str(_path)
exec(compile(_source, str(_path), "exec"), engine.__dict__)

# Reader captions for manifest images.
engine.CAPTIONS = {
    "kirchhoff-engraving-1888.jpg": "Gustav Kirchhoff. Engraving signed Kruell, printed in 1888 in *Popular Science Monthly* 33.",
    "pogg-1860-p276-openings.jpg": "Page 276 of the *Annalen*, 1860: Kirchhoff states the law and begins with two screens and their openings.",
    "pogg-1860-p292-the-task.jpg": "Page 292: to find the function of wavelength and temperature is “eine Aufgabe von hoher Wichtigkeit”, a task of great importance.",
    "pogg-1860-p300-cavity.jpg": "Page 300, section 16: the statement on the closed cavity.",
    "pogg-1860-taf3-kirchhoff-figures.jpg": "Plate III of volume 109, Figs. 1 to 4: Kirchhoff’s screens with openings and the body C. Joined from the two halves of a folded plate; figures of other papers are erased.",
    "wienber-1879-p392-two-formulas.jpg": "Page 392 of the Vienna *Sitzungsberichte*, 1879: the cooling speeds of Dulong and Petit, the values that the fourth power gives and the differences between the two. The differences that the formula of Dulong and Petit leaves stand under the table and are not in the picture.",
    "tyndall-engraving-1872.jpg": "John Tyndall. Engraving of the 1870s, *Popular Science Monthly* 2; the engraver is not identified.",
    "draper-engraving-1874.jpg": "John William Draper. Engraving of the 1870s, *Popular Science Monthly* 4, signed “Bross” or “Bruss”; the engraver is not identified, and the year of the engraver’s death was not checked.",
    "annalen-1884-p292-fourth-power.jpg": "Page 292 of Wiedemann’s *Annalen*, 1884: Boltzmann reaches the fourth power in a few lines.",
    "annalen-1884-p293-provisional.jpg": "Page 293: Boltzmann calls the calculations in many ways provisional.",
    "helmholtz-gartenlaube-1891.jpg": "Hermann von Helmholtz. Engraved portrait in *Die Gartenlaube*, 1891. The engraver is not named, and the Wikimedia Commons page of the picture states no license.",
    "university-berlin-1890s.jpg": "The University of Berlin, Unter den Linden. Photochrom of about 1890 to 1900. The photographer is not named; the Library of Congress reports no known restrictions, which is not an explicit mark of the public domain.",
    "sitzber-1893-p62-wien-law.jpg": "Page 62 of the Berlin *Sitzungsberichte*, 1893: the sentence in spaced print and the rule with the fifth power.",
    "annalen-1896-p492-paschen.jpg": "Page 492 of the *Annalen*, 1896: the end of an addition headed June, in which Paschen reports Wien’s letter; the date below it is Hannover, May 1896.",
    "annalen-1896-p669-wien.jpg": "Page 669: Wien names Paschen’s formula; signed Charlottenburg, June 1896.",
    "reichsanstalt-postcard-1913.jpg": "A postcard of 1913, later than the events. The card prints “Technische Reichsanstalt”; that it shows the Physikalisch-Technische Reichsanstalt in Charlottenburg is an inference.",
    "wien-zumbusch-1913.jpg": "Wilhelm Wien, painted by Ludwig von Zumbusch, as printed in 1913, later than the events.",
    "annalen-1895-p451-wien-lummer.jpg": "Page 451 of the *Annalen*, 1895: Wien and Lummer on the cavity method.",
    "annalen-1897-p395-lummer-pringsheim.jpg": "Page 395 of the *Annalen*, 1897: the first page of Lummer and Pringsheim, with a footnote on the start with Wien.",
    "annalen-1897-p401-cavity-vessel.jpg": "Page 401, Figs. 2 and 3: the iron cavity in its furnace, and the cavity alone.",
    "kurlbaum-duehrkoop-1907.jpg": "Ferdinand Kurlbaum. Photogravure by Rudolf Dührkoop, 1907, later than the events.",
    "annalen-1892-p221-bolometer.jpg": "Page 221 of the *Annalen*, 1892, Fig. 5: the surface bolometer of Lummer and Kurlbaum.",
    "vdpg-1899-p34-curves-february.jpg": "Page 34 of the *Verhandlungen*, 1899, Fig. 1: observed and calculated curves, February 1899.",
    "vdpg-1899-p217-november-curves.jpg": "Page 217, Fig. 1: black body, Series IV; observed and calculated curves part at long waves, November 1899.",
    "vdpg-1899-p218-november.jpg": "Page 218: the text and Table I of November 1899.",
    "university-vienna-1890s.jpg": "The main building of the University of Vienna on the Ring, not the physics institute in the Türkenstrasse. Photochrom of about 1890 to 1900. The photographer is not named; the Library of Congress reports no known restrictions, which is not an explicit mark of the public domain.",
    "sitzber-1897-p660-boltzmann-objection.jpg": "Page 660 of the Berlin *Sitzungsberichte*, 1897: the first page of Boltzmann’s objection.",
    "sitzber-1898-p475-planck-concession.jpg": "Page 475, 1898, section 26: Planck concedes that the proof of impossibility has a gap and that the theorem is false in its general form.",
    "sitzber-1899-p465-entropy.jpg": "Page 465, 1899: the entropy of a resonator, Planck’s equation (41).",
    "sitzber-1899-p479-constants.jpg": "Page 479, 1899: the constants a and b and the section on natural units.",
    "sitzber-1899-p480-units.jpg": "Page 480: the natural units of length, mass, time and temperature.",
    "vdpg-1900-p37-minutes.jpg": "Page 37 of the *Verhandlungen*, 1900: the minutes of 2 February with Thiesen, Pringsheim and Planck.",
    "annalen-1900-p730-planck.jpg": "Page 730 of the *Annalen*, 1900: equations (12) and (13), and the sentence that the increase of entropy alone allows no further conclusion.",
    "annalen-1900-p731-correction.jpg": "Page 731: Planck corrects an earlier remark.",
}

engine.CAPTIONS["stewart-engraving-1877.jpg"] = "Balfour Stewart. Engraving of 1877, *Popular Science Monthly* 11; the engraver is not identified, and the monogram on the plate was not read."

# Where each source image goes, inside the section that the manifest names.
engine.ANCHORS = {
    "kirchhoff-engraving-1888.jpg": "### Situation",
    "stewart-engraving-1877.jpg": "~A paper by Balfour Stewart, read to",
    "pogg-1860-p276-openings.jpg": "#### 3. January 1860: two openings and a thin plate",
    "pogg-1860-taf3-kirchhoff-figures.jpg": "#### 3. January 1860: two openings and a thin plate",
    "pogg-1860-p300-cavity.jpg": "<### Consequence",
    "pogg-1860-p292-the-task.jpg": "### Consequence",
    "wienber-1879-p392-two-formulas.jpg": "#### 2. The assumption, and the first table",
    "tyndall-engraving-1872.jpg": "#### 5. The range that decides",
    "draper-engraving-1874.jpg": "<#### 6. The amount of the radiation",
    "annalen-1884-p292-fourth-power.jpg": "<#### 5. The pressure $u/3$, with every premise",
    "annalen-1884-p293-provisional.jpg": "### Consequence",
    "helmholtz-gartenlaube-1891.jpg": "### Situation",
    "university-berlin-1890s.jpg": "### Work",
    "sitzber-1893-p62-wien-law.jpg": "#### 2. Wien's argument of 1893",
    "annalen-1896-p492-paschen.jpg": "#### 2. Paschen's way: a measured surface",
    "annalen-1896-p669-wien.jpg": "#### 3. Wien's way: hypotheses on molecules",
    "reichsanstalt-postcard-1913.jpg": "### Situation",
    "wien-zumbusch-1913.jpg": "<### Work",
    "annalen-1895-p451-wien-lummer.jpg": "#### 1. A hole in place of a surface",
    "annalen-1897-p395-lummer-pringsheim.jpg": "#### 2. Three heated vessels, 1897",
    "annalen-1897-p401-cavity-vessel.jpg": "<#### 3. The total radiation",
    "kurlbaum-duehrkoop-1907.jpg": "#### 3. The total radiation",
    "annalen-1892-p221-bolometer.jpg": "#### 4. From a bolometer to a spectrum",
    "vdpg-1899-p34-curves-february.jpg": "#### 5. The maximum",
    "vdpg-1899-p217-november-curves.jpg": "#### 8. November 1899",
    "vdpg-1899-p218-november.jpg": "<#### 9. What can make a drift",
    "university-vienna-1890s.jpg": "### Situation",
    "sitzber-1897-p660-boltzmann-objection.jpg": "#### 1. Boltzmann's objection, 17 June 1897",
    "sitzber-1898-p475-planck-concession.jpg": "#### 8. The concession, 7 July 1898",
    "sitzber-1899-p465-entropy.jpg": "#### 6. An entropy, by definition",
    "sitzber-1899-p479-constants.jpg": "#### 9. Two constants from two measurements",
    "sitzber-1899-p480-units.jpg": "<### Consequence",
    "vdpg-1900-p37-minutes.jpg": "### Situation",
    "annalen-1900-p731-correction.jpg": "#### 1. Why Planck went back",
    "annalen-1900-p730-planck.jpg": "#### 4. Nothing more follows",
}

# In img/ and in the manifest, but to be placed only if the text names the person.
UNPLACED = set()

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
         ("loc.gov/", "Library of Congress"))


def manifest(folder=None):
    """The Chapter 33 manifest: one table for each "## 33.k" heading, the caption in the last cell."""
    records, section = {}, 0
    path = (folder or engine.CHAPTER) / "img" / "MANIFEST.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        if line.startswith("## "):
            head = re.match(r"## 33\.([1-9])$", line.strip())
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


engine.manifest = manifest

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "two-cavities.svg": (1, "#### 4. A modern proof",
        "Two closed cavities of different walls and shapes at one temperature, joined by a small window with a filter. An arrow for the intensity of each runs into the window.",
        "Modern reconstruction, a schematic of (33.13). The filter passes one frequency, one cone of directions and one polarization, and reflects the rest."),
    "two-cooling-laws.svg": (2, "#### 3. Why the table could not decide",
        "Emission against absolute temperature from 300 to 1500, on a logarithmic scale. The curves of the fourth power and of Dulong and Petit lie close together from 353 to 513 and part above; at 1500 they stand at 262 and 5680 times the value at 373.",
        "Modern reconstruction. Total emission of one surface by the fourth power (solid) and by Dulong and Petit’s $a^t$ with a = 1·0077 (dashed), both set to 1 at 373 degrees absolute. These are the two laws, not measurements. The shaded band is the range of Stefan’s first table."),
    "cylinder-pistons.svg": (3, "#### 4. The second paper: the fourth power",
        "A cylinder between a base B and a face G, drawn twice. First the piston S moves from B to the distance a. Then a second piston T shuts B off, and S moves on by x.",
        "Modern reconstruction of the cylinder of 1884, a schematic of (33.129). S is pushed by the pressure of the radiation behind it."),
    "receding-mirror.svg": (4, "#### 4. The modern proof: one reflection",
        "A ray strikes a mirror at the angle theta to the normal and leaves at the angle theta prime, while the mirror recedes with the speed v.",
        "Modern reconstruction, the geometry of (33.189). The ray from a receding mirror has a lower frequency. The angles are not to scale."),
    "scaled-curve.svg": (4, "#### 10. The temperature, and the law",
        "One curve of arbitrary shape, scaled to the temperatures T0, 1.2 T0 and 1.4 T0. The peaks move to shorter wavelengths and rise, along one dash-dot line.",
        "Modern reconstruction of (33.201), per unit wavelength. The shape is arbitrary and is not a law of radiation: the theorem fixes only how one curve follows from another. Wavelength times T is constant at the peak, and the height goes as the fifth power of T."),
    "two-maxima.svg": (5, "#### 6. Two maxima, the total, and the shape",
        "Two curves of the same radiation against wavelength at 1500 degrees absolute. The density per wavelength peaks at 1.93 micrometers, the density per frequency at 3.21.",
        "Modern reconstruction of (33.241) at 1500 degrees absolute with 14455 micrometer degrees, Paschen’s value of April 1899. Above, per unit wavelength; below, per unit frequency. Each curve is shown as a share of its own peak."),
    "drift-of-c.svg": (6, "#### 7. One constant or many?",
        "Five values of the constant c against wavelength: 13510 at 1.21 micrometers, 13810, 14240, 14800, and 16510 at 4.96. A dotted line marks the level of the first value.",
        "Modern plot of the five printed values of February 1899, from lines of constant wavelength of one measured series (Lummer and Pringsheim). The formula of 1896 requires one value of c at all wavelengths; the values rise by 22 percent. The authors left open whether errors of observation cause the rise."),
    "reversed-wave.svg": (7, "#### 6. The oversight, 3 March 1898",
        "A resonator at the center of a mirror sphere, drawn twice. Forward, a wave leaves it and its moment dies down. Reversed, a wave closes in on it and its moment grows.",
        "Modern reconstruction, a schematic of (33.369). The moment of the reversed motion is that of the forward motion read backward in time. Rings and traces are not computed fields."),
    "entropy-slope.svg": (8, "#### 7. The equilibrium, and the distribution law",
        "Above, the entropy of one resonator against its energy, with a top at the energy b nu. Below, the slope of that curve, which falls through zero there.",
        "Modern reconstruction of (33.430) and its slope, in units of b and a. The slope is the inverse temperature; it vanishes at U = bν, the limit of infinite temperature."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
