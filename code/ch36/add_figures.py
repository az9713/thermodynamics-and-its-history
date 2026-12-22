"""Place the source images and drawn figures in Chapter 36: code/ch33/add_figures.py with the data below."""

from pathlib import Path
import re
from types import ModuleType

_ch33 = Path(__file__).resolve().parents[1] / "ch33" / "add_figures.py"
_text = _ch33.read_text(encoding="utf-8")
_top = _text.split("# Reader captions for manifest images.")[0]
_anchor_part = "# An anchor \"~words\"" + _text.split("# An anchor \"~words\"")[1].split("engine.manifest = manifest")[0]
for _a, _b in (('/ "ch33"', '/ "ch36"'), ("NUMBER = 33 ", "NUMBER = 36 ")):
    assert _a in _top, _a
    _top = _top.replace(_a, _b)
exec(compile(_top, str(_ch33), "exec"), globals())
assert r"## 33\." in _text
_manifest_part = ("NAME = engine.NAME" + _text.split("NAME = engine.NAME")[1].split("# name: (section, anchor")[0]
                  ).replace(r"## 33\.", r"## 36\.")
assert '("loc.gov/", "Library of Congress"))' in _manifest_part
_manifest_part = _manifest_part.replace('("loc.gov/", "Library of Congress"))',
                                        '("loc.gov/", "Library of Congress"), ("e-rara.ch/", "e-rara"))')

# Reader captions that replace the proposed captions of the manifest.
engine.CAPTIONS = {
    "bern-general-view-photochrom.jpg": "Bern, photochrom of the 1890s.",
    "london-parliament-photochrom.jpg": "London, where *Nature* was published: the Houses of Parliament. Photochrom of the 1890s.",
    "kiel-university-photochrom.jpg": "The University of Kiel, where Lenard held a chair. Photochrom of about 1890 to 1906.",
    "rome-forum-photochrom.jpg": "Rome, where Lorentz spoke in April 1908: the Forum, not the hall of the congress. Photochrom of the 1890s.",
    "breslau-university-photochrom.jpg": "The University of Breslau, not its physics institute. Photochrom of the 1890s.",
    "leiden-townhall-photochrom.jpg": "Leiden, where Lorentz dated his note of July 1908: the town hall, not the university. Photochrom of the 1890s.",
    "salzburg-photochrom.jpg": "Salzburg, where Einstein spoke on 21 September 1909. Photochrom of the 1890s.",
    "cambridge-trinity-photochrom.jpg": "Great Court of Trinity College, Cambridge; Jeans is named as a Fellow of the college in 1905. Photochrom of about 1890 to 1900.",
    "jeans-laszlo-1924.jpg": "James Jeans, painted by Philip de László in 1924, after the chapter years.",
}

# Where each source image goes, inside the section that the manifest names. "~words": before that paragraph.
engine.ANCHORS = {
    "bern-general-view-photochrom.jpg": "### Situation",
    "annalen-1905-p132-einstein.jpg": "<#### 1. The result, and its premises",
    "annalen-1905-p136-einstein.jpg": "#### 7. The same law read backward",
    "london-parliament-photochrom.jpg": "### Situation",
    "nature-1905-p559-rayleigh.jpg": "<### Work",
    "nature-1905-p54-rayleigh.jpg": "#### 2. The string, as Rayleigh counted it",
    "nature-1905-p55-rayleigh.jpg": "#### 4. “The total energy would be infinite”",
    "nature-1905-p243-rayleigh.jpg": "~On 7 July Rayleigh wrote",
    "nature-1905-p607-jeans.jpg": "### Situation",
    "cambridge-trinity-photochrom.jpg": "~Rayleigh had not seen why",
    "jeans-laszlo-1924.jpg": "<### Work",
    "philmag-1905-p91-jeans.jpg": "#### 2. Jeans's argument",
    "philmag-1905-p97-jeans.jpg": "~In the second stage",
    "nature-1905-p101-jeans.jpg": "~Jeans answered on 20 May",
    "nature-1905-p293-jeans.jpg": "#### 4. “The true value of h is h = 0”",
    "planck-1906-p179.jpg": "~Planck made this the reply",
    "annalen-1905-p143-einstein.jpg": "#### 6. The comparison",
    "kiel-university-photochrom.jpg": "### Situation",
    "annalen-1902-p149-lenard.jpg": "<### Work",
    "annalen-1905-p144-einstein.jpg": "#### 5. Light that excites light",
    "annalen-1905-p148-einstein.jpg": "#### 11. Ionization of a gas",
    "annalen-1906-p199-einstein.jpg": "### Situation",
    "rome-forum-photochrom.jpg": "### Situation",
    "lorentz-1898.jpg": "<### Work",
    "breslau-university-photochrom.jpg": "#### 6. The answer from Breslau",
    "leiden-townhall-photochrom.jpg": "#### 8. Leiden, 19 July",
    "physz-1908-p562-lorentz.jpg": "<#### 9. The spring of 1909",
    "physz-1909-p185-einstein.jpg": "### Situation",
    "physz-1909-p189-einstein.jpg": "#### 1. The result",
    "ritz-1911-frontispiece.jpg": "~The paper also began a dispute",
    "salzburg-photochrom.jpg": "### Situation",
    "physz-1909-p817-einstein.jpg": "~The text begins with the ether",
    "physz-1909-p824-einstein.jpg": "#### 1. The result",
    "physz-1909-p825-planck.jpg": "#### 7. The discussion",
}
# In img/ and in the manifest, but without a section that names what it shows.
# 36.5 does not name the plate of Lenard's curves.
UNPLACED = {"annalen-1902-taf1-lenard.jpg"}

exec(compile(_anchor_part + _manifest_part, str(_ch33), "exec"), globals())

# Each of these goes where the text names it, not under its manifest heading: 0 is the chapter head.
MOVED = {"cambridge-trinity-photochrom.jpg": 2}
_listed = engine.manifest


def _reader_form(caption):
    """Curly quotation marks, italic journal names and Greek letters, as in the text."""
    caption = re.sub(r'"([^"]*)"', "“\\1”", caption).replace("alpha and beta", r"$\alpha$ and $\beta$")
    return re.sub(r"(?<!\*)\b(Nature(?! 7)|Annalen der Physik|Philosophical Magazine|Physikalische Zeitschrift)\b(?!\*)",
                  r"*\1*", caption)


# A letter printed on two pages has two links to one archive; the caption names the archive once.
engine.manifest = lambda folder=None: {
    name: (_reader_form(caption), links[:1] if name == "nature-1905-p243-rayleigh.jpg" else links,
           MOVED.get(name, section))
    for name, (caption, links, section) in _listed(folder).items()}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "two-laws.svg": (1, "<#### 6. The gap, and this book's step",
        "Density of radiation per frequency against frequency at 300 degrees, both on logarithmic scales. The line of equal shares rises without end; the curve of Planck's law follows it at low frequencies, has a top near 2 times 10 to the 13 per second and falls steeply.",
        "Modern reconstruction. The density per frequency at 300 degrees absolute: the classical law (36.1) and Planck's law."),
    "eight-octants.svg": (2, "<#### 4. “The total energy would be infinite”",
        "A sphere in the space of three whole numbers with one eighth of its surface shaded. One point lies in the shaded part; seven squares are its mirror images in the other seven parts.",
        "Modern reconstruction. Changing the signs of the three numbers gives eight points and one standing-wave pattern of the cube, which has two directions of polarization; only one octant of the lattice counts."),
    "smooth-and-jump.svg": (3, "<#### 2. Jeans's argument",
        "Final energy of an oscillator against omega tau on a logarithmic scale. The line for the smooth force falls straight and steeply; the curve for the force with a jump falls slowly. At 10 they stand at 2.0 times 10 to the minus 8 and 9.9 times 10 to the minus 3.",
        "Modern reconstruction. The energy given to an oscillator at rest by a smooth push and by a push that starts with a jump, both of duration about $\\tau$."),
    "volume-slope.svg": (4, "<#### 10. The size of a quantum, and of the mean quantum",
        "A rising curve of ln(1 + n)/n against h nu/kT, with four marked points from 0.240 to 0.995. It approaches the line 1 of independent points at large h nu/kT.",
        "Modern reconstruction. The slope of the entropy with the volume, as a share of the slope for independent points, from Planck's law."),
    "two-metals.svg": (5, "<#### 8. The one number",
        "Two parallel straight lines of stopping potential against frequency. Each crosses zero at its own threshold; below it the line is dotted.",
        "Modern reconstruction of the prediction of 1905, not of a measurement. Two metals with assumed works of 1 and 2 electron volts: one slope, two thresholds $\\nu_1$ and $\\nu_2$."),
    "whole-multiples.svg": (6, "<#### 6. Sufficient, and in what sense necessary",
        "Two panels, for h nu equal to kT and to 5 kT. A dashed curve falls over all energies; bars stand at whole multiples of one element. The mean at the bars is 0.58 kT above and 0.034 kT below; the classical mean is kT in both.",
        "Modern reconstruction. The weights of one resonator (36.307) at whole multiples of $\\varepsilon=h\\nu$, beside the continuous exponential of the classical law. Vertical lines mark the two means."),
    "two-temperatures.svg": (7, "<#### 8. Leiden, 19 July",
        "Density of radiation per wavelength against wavelength on logarithmic scales, at 300 and 1700 degrees. The dashed lines of equal shares fall straight and lie a fixed factor apart. The solid curves of Planck's law follow them at long waves and drop steeply at short waves, the colder one first, before the visible band.",
        "Modern reconstruction with the constants of today. With equal shares a body at 300 degrees would give, at 0.5 µm, 0.18 of the density at 1700 degrees; Planck's law gives about $5\\cdot10^{-35}$ (the text finds $2\\cdot10^{-35}$ with the constants of (34.361))."),
    "mirror-faces.svg": (9, "<#### 4. Putting in Planck's law",
        "A plate seen edge on moves to the right. Thin arrows of radiation strike its back face from the left, thick arrows strike its front face from the right. An arrow below, to the left, is the net force.",
        "Modern reconstruction, a schematic of (36.484) for Planck's law: the moving plate takes more momentum on its front face than on its back face. The arrows are not to scale."),
    "two-terms.svg": (8, "<#### 8. Both terms from the modes",
        "Two falling curves on a logarithmic scale against h nu/kT. The second term lies above the first at small values and below it at large values; they cross at ln 2.",
        "Modern reconstruction. For one mode, the two terms of (36.421) are equal when the mode holds one quantum on the average."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
