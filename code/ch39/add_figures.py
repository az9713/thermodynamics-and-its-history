"""Place the source images and drawn figures in Chapter 39: code/ch33/add_figures.py with the data below."""

from pathlib import Path
import re
from types import ModuleType

_ch33 = Path(__file__).resolve().parents[1] / "ch33" / "add_figures.py"
_text = _ch33.read_text(encoding="utf-8")
_top = _text.split("# Reader captions for manifest images.")[0]
_anchor_part = "# An anchor \"~words\"" + _text.split("# An anchor \"~words\"")[1].split("engine.manifest = manifest")[0]
for _a, _b in (('/ "ch33"', '/ "ch39"'), ("NUMBER = 33 ", "NUMBER = 39 ")):
    assert _a in _top, _a
    _top = _top.replace(_a, _b)
exec(compile(_top, str(_ch33), "exec"), globals())
assert r"## 33\." in _text
_manifest_part = ("NAME = engine.NAME" + _text.split("NAME = engine.NAME")[1].split("# name: (section, anchor")[0]
                  ).replace(r"## 33\.", r"## 39\.")
assert '("loc.gov/", "Library of Congress"))' in _manifest_part

# The captions of the manifest are used as they stand, except these three.
engine.CAPTIONS = {
    "planck-1911-sitzber-p725.jpg": "Planck's figure of July 1911: an oscillator gains energy steadily, and it can emit, by chance, "
                                    "only when it holds a whole number of elements.",
    "s12-p115-discussion-probability.jpg": "Einstein and Lorentz ask what probability means in Planck's proof.",
    "s12-p453-nernst-poincare.jpg": "Poincaré agrees to try Nernst's way first; the note at the foot of the page adds that "
                                    "calculations made later led to a negative result.",
}

# Where each source image goes, inside the section that names what it shows.
engine.ANCHORS = {
    "rutherford-1911-nature-p82.jpg": "#### 6. Three printed statements on the origin",
    "s12-p008-lorentz-programme.jpg": "#### 8. The chairman's rules",
    "s12-p010-nernst-karlsruhe.jpg": "#### 7. Nernst and Karlsruhe",
    "brussels-place-de-brouckere-photochrom.jpg": "#### 5. Who came",
    "planck-1911-vdpg-p145.jpg": "#### 5. The energy that remains",
    "planck-1911-sitzber-p725.jpg": "#### 7. The law of July",
    "s12-p037-lorentz-eq39.jpg": "#### 5. A free electron as a test of the quanta",
    "s12-p049-rayleigh-letter.jpg": "#### 6. Rayleigh's letter and Nernst's answer",
    "s12-p054-jeans-squares.jpg": "#### 7. The squares that fill fast and slowly",
    "s12-p067-jeans-vessels.jpg": "<### Consequence",
    "s12-p085-warburg.jpg": "<### Consequence",
    "s12-p090-rubens-table.jpg": "#### 5. The long waves",
    "s12-p111-planck-eq18.jpg": "#### 5. The second theory in the report",
    "s12-p115-discussion-probability.jpg": "#### 6. The objection: a probability without a definition",
    "s12-p249-perrin-table.jpg": "#### 1. The table as printed",
    "s12-p260-copper.jpg": "#### 1. Nernst: the measured heats against two formulas",
    "s12-p269-aluminium-copper.jpg": "<#### 2. Nernst: what is called a verification",
    "s12-p303-theorem-debate.jpg": "#### 7. Do vanishing heats prove the theorem?",
    "s12-p428-einstein-enigma.jpg": "#### 9. Einstein: the fluctuations of a solid and of radiation",
    "s12-p431-einstein-discontinuities.jpg": "<#### 10. Rotation, and a pendulum",
    "poincare-1911-cr-p1107.jpg": "#### 1. The note of 4 December 1911",
    "s12-p453-nernst-poincare.jpg": "#### 3. An experiment wished for",
    "s12-p451-conclusions.jpg": "#### 1. Two premises that contradict each other",
    "curie-marie-manuel-c1911.jpg": "#### 10. What was open at the end of 1911",
    "langevin-manuel-c1911.jpg": "#### 11. Some lives after 1911",
    "onnes-nobel-portrait-1913.jpg": "#### 11. Some lives after 1911",
    "onnes-1911-mercury-curve-p820.jpg": "### Consequence",
    "onnes-1911-langevin-question-p821.jpg": "### Consequence",
}
# No section names what they show.
UNPLACED = {"brussels-grand-place-photochrom.jpg", "brussels-boulevard-du-nord-photochrom.jpg",
            "brussels-exhibition-1910-facade.jpg", "curie-pierre-marie-laboratory.jpg"}

exec(compile(_anchor_part + _manifest_part, str(_ch33), "exec"), globals())
# the manifest has typographic apostrophes and "the Council"; the book prints a straight one and "the council"
_read = engine.manifest
engine.manifest = lambda folder=None: {name: (caption.replace("’", "'").replace("The Council", "The council").replace("the Council", "the council").replace("Brussels Council", "Brussels council"), links, k) for name, (caption, links, k) in _read(folder).items()}


# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "invitation-line.svg": (1, "<#### 2. June 1910: Planck's doubt",
        "A vertical time line from June 1910 to November 1911. Open squares mark the letter of 11 June 1910, two acts of July 1910 and the invitation of 15 June 1911. Filled circles mark the opening of 30 October 1911 and the account of 16 November. A bar reaches sixteen months back from the end of October 1911 to the end of June 1910.",
        "Modern reconstruction. The dated acts from the first letter to the first printed account. Filled circles are prints of the time; open squares are letters known through later writers, and later histories."),
    "two-emission-laws.svg": (2, "<#### 8. Entropy and temperature in July",
        "Two panels of energy against time. Above, the energy rises steadily and drops by one element at random moments. Below, it rises steadily and drops to zero, only when it stands at a whole number of elements.",
        "Modern reconstruction. One random run of each law of 1911, with the same steady absorption. In February one element leaves at any moment; in July the whole energy leaves, and only at a level."),
    "number-law.svg": (2, "<#### 7. The law of July",
        "Bars for zero to four elements. The law of February gives 0.262, 0.504, 0.207, 0.026 and 0.001. The count with the same mean gives 0.500, 0.250, 0.125, 0.063 and 0.031.",
        "Modern reconstruction. The probabilities under the law of February beside those of the count with the same mean of one element. The two laws are computed, not measured."),
    "slow-filling.svg": (3, "<### Consequence",
        "A share of kT against time. The exact curve rises and levels off at one. A dashed straight line leaves zero with the same slope and passes above it.",
        "Modern reconstruction. The simplest law of approach to the full value, and its first order for short times, which is the line that rises without bound."),
    "charge-against-c2.svg": (4, "<#### 5. The long waves",
        "The unit of charge against the second radiation constant, a rising curve. Points at 14200 and 14600 give 4.32 and 4.69. Four horizontal lines of different styles mark 4.23, 4.65, 4.79 and 4.89.",
        "Modern reconstruction. The charge that follows from the radiation constants, with the two values of the second constant in question, beside four other values of the charge from the table of §39.4, drawn as level lines."),
    "slope-factor.svg": (4, "<#### 3. The constant from two temperatures",
        "A curve that starts at one and approaches the straight line of its argument. A narrow band below one is marked for Rubens, a wide band from 8 to 29 for Warburg.",
        "Modern reconstruction. The factor that says how strongly a change of the second constant shows, with the ranges of the long waves and of the short ones."),
    "equal-rings.svg": (5, "<#### 2. Four calculations from one premise",
        "Four concentric ellipses in the plane of the two coordinates of an oscillator, each ring between neighbors of equal area, with one point marked on each and at the center.",
        "Modern reconstruction, a schematic. Ellipses of constant energy that bound rings of equal area; the marked energies are whole multiples of one element."),
    "turned-axes.svg": (5, "<#### 11. Exchange, rest energy, and the constant",
        "A horizontal swing drawn twice. Along the first axes it lies on one axis. With axes turned by 45 degrees it splits into two equal dashed parts.",
        "Modern reconstruction. One motion in two systems of axes: all the energy on one axis, or half on each of the turned axes, which is not a whole multiple."),
    "thirteen-numbers.svg": (6, "<#### 2. What is new, and what has no line any longer",
        "Thirteen values of N on lines from 55 to 80, between 60 and 75. Squares mark four that use the alpha count, diamonds two from one set of grains. Rings mark five values of May 1911 near the same lines and four with no line.",
        "Modern reconstruction. The thirteen numbers of the report, marked by shared input, with the values that stood in May 1911 as open rings."),
    "grains-on-wall.svg": (6, "<#### 6. An equation without molecules",
        "Above, the density of grains against the distance from an absorbing wall at three times; the depleted layer widens. Below, the number stuck against the square root of the time, two straight lines, the upper one exact.",
        "Modern reconstruction with the data of the experiment. Grains near an absorbing wall, and the number stuck there: the exact line above, and the line from the root mean square displacement below. All the lines are computed."),
    "two-atoms.svg": (7, "<#### 6. Two frequencies, and three degrees of freedom",
        "Two atoms joined by springs to each other and to fixed walls, drawn moving the same way and moving opposite ways.",
        "Modern reconstruction, a schematic. Two atoms between fixed neighbors have two frequencies, one for motion in phase and one for opposed motion."),
    "plate-of-lorentz.svg": (7, "<#### 10. Rotation, and a pendulum",
        "A plate struck by a beam from above and a beam from below. One outgoing beam is made of a reflected share of the first and a passed share of the second.",
        "Modern reconstruction, a schematic of the plate of Lorentz. The outgoing beam on one side is a mixture of two incoming beams."),
    "fingers-and-peg.svg": (7, "<### Consequence",
        "Two pendulums. On the left two fingers slide down the thread. On the right a peg stops the thread at the lowest point.",
        "Modern reconstruction, a schematic. A slow shortening keeps the ratio of energy to frequency; a sudden one by a peg does not."),
    "finite-total.svg": (8, "~The objection about errors of observation",
        "Three curves that rise from zero to a top and fall. The curve for points at whole multiples is highest, with area 6.494. The two other weights give areas 4.354 and 2.656.",
        "Modern reconstruction. Three weights whose total energy is finite: the area under each curve measures that total, and only the first is the law of Planck."),
    "points-and-boxes.svg": (8, "<#### 8. The second theory of Planck",
        "Above, arrows at whole numbers; in the middle, boxes of width 0.4 that start at whole numbers; below, the mean energies on a logarithmic scale, which agree for small q and part for large q.",
        "Modern reconstruction. Sharp points and narrow boxes give mean energies that agree at high temperature and part in the cold."),
    "would-be-weight.svg": (8, "<#### 9. Berlin, January 1912",
        "Above, a density in steps beside a falling exponential curve. Below, their quotient for two temperatures, a saw-tooth that is different for the two.",
        "Modern reconstruction. The density of the July model divided by the canonical factor depends on the temperature, so no fixed weight produces it."),
}

engine.DRAWN["question-map.svg"] = (9, "<#### 6. Heat, work and direction",
    "Fifteen boxes in one column in four groups: heat, work and direction; gases, mixtures and elements; molecules; radiation and light. Each box holds a question, the kind of its answer and the chapters. The outline shows the kind, and a broken outline marks an open question.",
    "Modern reconstruction. The fifteen questions of the table, with the chapters that hold each answer. The shape of the outline shows the kind of answer, and a broken line marks what was open.")
engine.DRAWN["two-factors.svg"] = (9, "@39.484",
    "Three lines against the number of molecules from 60 to 75. The number of impacts rises, the push of each falls, and their product stays level.",
    "Modern reconstruction. A larger number of molecules gives more impacts, each with a smaller push; the pressure does not change, so it cannot give the number.")

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
