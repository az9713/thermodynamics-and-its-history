"""Place the source images and drawn figures in Chapter 38: code/ch33/add_figures.py with the data below."""

from pathlib import Path
import re
from types import ModuleType

_ch33 = Path(__file__).resolve().parents[1] / "ch33" / "add_figures.py"
_text = _ch33.read_text(encoding="utf-8")
_top = _text.split("# Reader captions for manifest images.")[0]
_anchor_part = "# An anchor \"~words\"" + _text.split("# An anchor \"~words\"")[1].split("engine.manifest = manifest")[0]
for _a, _b in (('/ "ch33"', '/ "ch38"'), ("NUMBER = 33 ", "NUMBER = 38 ")):
    assert _a in _top, _a
    _top = _top.replace(_a, _b)
exec(compile(_top, str(_ch33), "exec"), globals())
assert r"## 33\." in _text
_manifest_part = ("NAME = engine.NAME" + _text.split("NAME = engine.NAME")[1].split("# name: (section, anchor")[0]
                  ).replace(r"## 33\.", r"## 38\.")
assert '("loc.gov/", "Library of Congress"))' in _manifest_part
_manifest_part = _manifest_part.replace('("loc.gov/", "Library of Congress"))',
                                        '("loc.gov/", "Library of Congress"), '
                                        '("gdz.p.sub.uni-goettingen.de/", "Göttingen library, GDZ"))')

# The captions of the manifest are used as they stand.
# Captions in US spelling and with curly quotation marks; the manifest keeps its own wording.
engine.CAPTIONS = {
    "haber-1908-p202.jpg": "Haber records a private message from Nernst about lower figures (p. 202, footnote).",
    "bunsen-1870-taf1.jpg": "Bunsen's ice calorimeter, Fig. 1 of the plate to Bunsen's paper (1870).",
    "diamond-meyers-plate-c1885.jpg": "Precious stones in an encyclopedia plate of about 1885; number 7 is a diamond in its rock.",
    "eucken-1909-p586.jpg": "\u201cThe substance itself is the calorimeter\u201d (this book's translation): Eucken's vessel (1909).",
    "nernst-1911-p435.jpg": "One part of the theorem is now \u201can experimental fact\u201d (Nernst, 1911, p. 435).",
}

# Where each source image goes, inside the section that the manifest names. "~words": before that paragraph.
engine.ANCHORS = {
    "weber-zipfel-c1890.jpg": "### Situation",
    "hohenheim-renz-1845.jpg": "~The paper states where the work was done",
    "weber-1875-p367.jpg": "<### Work",
    "bunsen-1870-taf1.jpg": "#### 1. The ice calorimeter",
    "diamond-meyers-plate-c1885.jpg": "#### 2. The diamonds and the nine groups",
    "weber-1875-p398.jpg": "<#### 3. From a mean heat to the heat at one temperature",
    "weber-1875-p400.jpg": "#### 3. From a mean heat to the heat at one temperature",
    "goettingen-johanniskirche-1904.jpg": "### Situation",
    "nernst-1906-p1.jpg": "<### Work",
    "nernst-1906-p39.jpg": "### Consequence",
    "nernst-1906-fig1-p40.jpg": "#### 6. The constants from vapor pressures",
    "nernst-1906-p28.jpg": "#### 8. Six tests",
    "einstein-1907-p180.jpg": "#### 1. The aim, and the change of a weight",
    "einstein-1907-p186.jpg": "#### 4. The shape of the curve",
    "einstein-1907-p190.jpg": "#### 7. The diamond",
    "karlsruhe-view-photochrom.jpg": "### Situation",
    "haber-orlik-1922.jpg": "~The memoir had taken Haber",
    "haber-1908-p202.jpg": "#### 3. The value of 1905 and the letter",
    "karlsruhe-kaiserstrasse-photochrom.jpg": "<#### 4. Two new measurements",
    "haber-1908-p204.jpg": "#### 4. Two new measurements",
    "hamburg-harbour-photochrom.jpg": "#### 5. Hamburg, May 1907",
    "eucken-1909-p586.jpg": "<### Work",
    "nernst-1911-p398.jpg": "#### 2. The body as its own calorimeter",
    "nernst-1910-p276.jpg": "#### 7. What vanishing heats give",
    "zurich-lake-photochrom-1893.jpg": "#### 10. March 1910",
    "einstein-1911-p173.jpg": "#### 10. Silver",
    "nernst-1911-fig2-p82.jpg": "### Situation",
    "nernst-1911-curves-p308.jpg": "#### 4. The fall is slower",
    "prague-castle-photochrom.jpg": "### Situation",
    "einstein-1911-p686.jpg": "#### 3. A proof sheet, and two frequencies in turn",
    "einstein-1911-p694.jpg": "#### 4. A distribution of frequencies",
    "nernst-1911-p435.jpg": "#### 7. What the heats prove",
    "nernst-liebermann-1912.jpg": "### Consequence",
}
# In img/ and in the manifest, but without a section that names what it shows.
UNPLACED = set()

exec(compile(_anchor_part + _manifest_part, str(_ch33), "exec"), globals())

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "heat-of-diamond.svg": (1, "<#### 4. Diamonds at red and white heat",
        "Two panels against temperature. Above, the heat per gram of diamond counted from 0 degrees rises ever more steeply through nine measured points. Below, nine difference quotients rise from 0.064 to 0.303; the last is marked twice, at the printed temperature 247 and at 257 degrees. A thin line for the formula of 1872 runs from 0 to 200 degrees.",
        "Modern reconstruction from Weber's nine groups. Above, the heat per gram of diamond; below, the specific heat as difference quotients, with the last one at the printed and at the right midpoint. The line is the formula of 1872."),
    "free-constant.svg": (2, "<### Consequence",
        "Against temperature from 0 to 500 K, one rising curve for the heat given out and three curves for the greatest work. All four start at 1.57 calories. Only the work curve with B equal to zero starts level. The three work curves cross zero at 293, 369.5 and 466 K.",
        "Modern reconstruction for sulfur, per gram, with B in calories per gram and degree. Both laws allow all three curves of the greatest work $A$; the hypothesis selects the one with $B=0$, which starts level."),
    "diamond-band.svg": (4, "<#### 7. The diamond",
        "Atomic heat against temperature from 20 to 1300 K. The curves for one frequency and for bands of finite width run together above 300 K. Below 150 K the curve with bands turns upward, to 5.15 calories at 23 K, while the curve for one frequency falls to zero.",
        "Modern reconstruction. Bands of allowed energy differ from Weber's twelve values by 0.115 calories (root mean square), the best single sharp frequency by 0.123; that one has θ = 1293 K, not the value plotted here. The rise of the dashed curve in the cold belongs to the formula with bands (see the text); none of the twelve values lies there."),
    "diamond-curve.svg": (4, "<#### 8. What the paper itself doubts",
        "Atomic heat of diamond against temperature from 0 to 1300 K. One curve rises from zero toward the line at 5.94. Twelve points lie near it, the coldest above it. A diamond mark at 530 K shows the corrected value of one point.",
        "Modern reconstruction. The formula with one frequency beside the twelve values from Weber's measurements, and the one value moved to its right temperature."),
    "ammonia-yield.svg": (5, "<### Consequence",
        "Ammonia at equilibrium at one atmosphere against temperature from 600 to 1050 degrees, on a logarithmic scale. Haber's formula runs through the measured points. Jost's fit lies below it. At 1000 degrees the formula with the theorem lies 7 times below the measured point and 4.6 times below Jost. A single mark for the value chosen in 1905 lies above all.",
        "Modern reconstruction of the printed formulas and values. The curves are computed; the round points are measured; the open diamond is the value that was chosen in 1905."),
    "two-spheres.svg": (7, "<#### 3. The energy of the swing at the melting point",
        "Two neighbor spheres with a gap between them, drawn at rest and, dotted, after each has swung inward by half the gap, so that they touch.",
        "Modern reconstruction, a schematic of Lindemann's picture: at the melting point each sphere swings far enough to close half of the gap. The gap is drawn large."),
    "twenty-six.svg": (7, "#### 8. Einstein: a spring to each of 26 neighbors",
        "A block of three by three by three points. Around the middle atom are 6 face neighbors, 12 edge neighbors and 8 corner neighbors, with a dashed sphere that passes outside the six face neighbors and inside the edge and corner neighbors.",
        "Modern reconstruction. The 26 neighbors of one atom in a simple cubic block, and the sphere of radius $d$ on which the computation of Einstein places all of them. Einstein's $d$ is 1.24 times the spacing of the block, so the sphere passes outside the six neighbors at the faces."),
    "silver-wavelengths.svg": (7, "<#### 12. The note of 30 January 1911",
        "A wavelength axis with four marks for silver, at 58.6, 72.7, 84.4 and 90.0 micrometers. The first three come from spring models, the last from the measured heats.",
        "Modern reconstruction. The wavelength for silver depends on the length chosen in the model of springs; the last mark comes from the measured heats."),
    "copper-two-terms.svg": (8, "<#### 6. Diamond, and frequencies read from light",
        "Atomic heat of copper from 20 to 92 K on a logarithmic scale. At 23.5 K the measured value is about 1.4 times the curve with two terms and about 10 times the curve with one term.",
        "Modern reconstruction. Measured values of copper, two of them at 87 K, beside the computed curves with one term and with two terms."),
}

engine.DRAWN["slow-share.svg"] = (9, "<#### 5. Heat conduction, which neither theory explains",
    "Heat against temperature, both on logarithmic scales. The curves for one frequency and for two frequencies drop ever more steeply in the cold. The curve for a spread of frequencies becomes a straight line that falls as the third power of the temperature.",
    "Modern reconstruction. A share of slow vibrations changes the fall in the cold. The density shown is the example of this book, not a computation for a real solid.")

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
