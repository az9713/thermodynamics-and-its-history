"""Place the source images and drawn figures in Chapter 31, with the Chapter 28 placement code."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
import re

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_spec = spec_from_file_location("figure_engine", _path)
engine = module_from_spec(_spec)
_spec.loader.exec_module(engine)

engine.CHAPTER = _path.parents[2] / "ch31"
engine.NUMBER = 31


def manifest(folder=None):
    """The Chapter 31 manifest names the section in a "## 31.k" heading, not in the row."""
    records, section = {}, 0
    path = (folder or engine.CHAPTER) / "img" / "MANIFEST.md"
    for line in path.read_text(encoding="utf-8").split("\n## Rejected candidates")[0].splitlines():
        if heading := re.match(r"## 31\.([1-8]) ", line):
            section = int(heading[1])
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not line.startswith("|") or not (match := engine.NAME.match(cells[0])):
            continue
        name = match[1]
        if not (path.parent / name).is_file():
            continue  # a row without a file is reported by main()
        links = tuple((label.replace("`", ""), url) for label, url in engine.LINK.findall(cells[2]))
        assert section and links and name not in records, f"no section, no source link or duplicate: {name}"
        assert name in engine.CAPTIONS, f"no reader caption for {name}"
        records[name] = (engine.CAPTIONS[name], links, section)
    return records


engine.manifest = manifest

# Reader captions for manifest images.
engine.CAPTIONS = {
    "zpc-1891-p647-planck-halle.jpg": 'Page 647 of the *Zeitschrift für physikalische Chemie*, 1891: the title of Planck’s lecture and the line that dates it, Halle, 24 September 1891.',
    "clausius-vol3-1889-title.jpg": 'Title page of the third volume of Clausius’s mechanical theory of heat, edited by Max Planck and Carl Pulfrich, 1889–1891.',
    "planck-mueller-1885.jpg": 'Max Planck, October 1885, aged 27. Photograph by Friedrich Müller, Munich, from the album given to Weierstrass.',
    "kirchhoff-waerme-1894-title.jpg": 'Title page of Kirchhoff’s lectures on the theory of heat, edited by Max Planck, Leipzig, 1894.',
    "kirchhoff-waerme-1894-p145.jpg": 'Page 145 of the same book: the probability that two molecules are in a given region, written as a product of two values of *f*. The derivation that the dispute concerns begins here.',
    "annalen-1895-p221-planck-admission.jpg": 'Page 221 of the *Annalen*, 1895: Planck writes that he had made Boltzmann’s objection to himself at the time.',
    "nature-1894-p617-culverwell-question.jpg": '*Nature*, 25 October 1894, p. 617: the letter of Edward P. Culverwell of Trinity College, Dublin, with the question what the H-theorem proves. Other letters on the page are by other writers.',
    "dublin-meyers-map-1890.jpg": 'Plan of Dublin, the town from which Culverwell wrote, in *Meyers Konversations-Lexikon*, 1890.',
    "nature-1895-p415-boltzmann-schuetz.jpg": '*Nature*, 28 February 1895, p. 415: Boltzmann’s dice, and the paragraph on an idea of his old assistant, Dr. Schütz.',
    "boltzmann-stockmann.jpg": 'Ludwig Boltzmann. Studio card of N. Stockmann, Vienna, with a handwritten line that names the sitter. The lithograph of 1898 in Chapter 28 shows the same pose. The date of the card is not established.',
    "gastheorie-1896-title.jpg": 'Title page of Boltzmann’s *Vorlesungen über Gastheorie*, Part I, Leipzig, 1896.',
    "gastheorie-1896-p21.jpg": 'Page 21 of the same volume: the definition of a molecular-disordered state, and the passage to disorder as very probable.',
    "luebeck-meyers-map-1890.jpg": 'Plan of Lübeck in *Meyers Konversations-Lexikon*, 1890. It shows the town, not the halls of the meeting.',
    "tageblatt-1895-p105.jpg": 'Page 105 of the daily paper of the Lübeck meeting, 1895: Helm’s talk on energy on Tuesday 17 September, and the continuation of the discussion.',
    "zpc-1895-p305-ostwald-lecture.jpg": 'Page 305 of the *Zeitschrift*, 1895: the opening of Ostwald’s Lübeck lecture of 20 September on overcoming scientific materialism.',
    "ostwald-1903.jpg": 'Wilhelm Ostwald at a desk, with his signature: the portrait printed with volume 46 of the *Zeitschrift für physikalische Chemie*, 1903, eight years after Lübeck. No photographer is named.',
    "annalen-1896-p39-boltzmann-energetik.jpg": 'Page 39 of the *Annalen*, 1896: Boltzmann’s “A word of mathematics to energetics”.',
    "annalen-1896-p72-planck-energetik.jpg": 'Page 72 of the same volume: Planck’s paper against the newer energetics.',
    "poincare-pirou-1887.jpg": 'Henri Poincaré, photograph by Eugène Pirou, 1887.',
    "poincare-manuel.jpg": 'Henri Poincaré, photograph by Henri Manuel. The date of the photograph is not established.',
    "comptes-rendus-1889-p550-poincare.jpg": 'Page 550 of the *Comptes rendus*, 1889. Poincaré’s note on mechanical explanations of thermodynamics begins in the lower half.',
    "acta-1890-p69-theorem.jpg": 'Page 69 of the memoir in *Acta Mathematica*, 1890: Theorem I and its proof by the volumes of the regions.',
    "annalen-1896-p485-zermelo.jpg": 'Page 485 of the *Annalen*, 1896: the opening of Zermelo’s paper, with the theorem in italics.',
    "annalen-1896-p783-boltzmann-number.jpg": 'Page 783 of the *Annalen*, 1896: Boltzmann’s integral for the number of combinations, and the remark that the time for all of them to be passed through has many “Trillionen” of digits, a trillion being 10¹⁸ here.',
    "annalen-1896-p793-zermelo-reply.jpg": 'Page 793 of a later volume of the *Annalen*, 1896: the opening of Zermelo’s answer to Boltzmann.',
    "annalen-1897-p392-boltzmann-assumption.jpg": 'Page 392 of the *Annalen*, 1897: Boltzmann’s reply, with his assumption A.',
    "annalen-1897-p398-h-curve.jpg": 'From page 398 of the same reply: the printed figure of the H-curve with the level H₀, and the words that the figure is to be taken “sehr cum grano” (with much reserve).',
    "planck-thermodynamik-1897-title.jpg": 'Title page of Planck’s *Vorlesungen über Thermodynamik*, Leipzig, 1897.',
    "planck-thermodynamik-1897-p95.jpg": 'Page 95 of the same book: § 136 begins at the foot, with the question of the limits of the second law.',
    "gastheorie-1898-title.jpg": 'Title page of the *Vorlesungen über Gastheorie*, Part II, 1898.',
    "gastheorie-1898-p256.jpg": 'Page 256 of the same volume: the irreversibility without exception of general thermodynamics, and the heading of § 90 on the universe.',
}

# Where each source image goes, inside the section that the manifest names.
# "### Heading": after that heading line. "<### Heading": before it.
# Every image needs an entry: the run fails without one.
engine.ANCHORS = {
    "zpc-1891-p647-planck-halle.jpg": "### Situation",
    "planck-mueller-1885.jpg": "#### 2. Munich, 1879: nature's preference",
    "clausius-vol3-1889-title.jpg": "#### 3. 1882 and 1887: atoms, and the law without them",
    "kirchhoff-waerme-1894-title.jpg": "### Situation",
    "kirchhoff-waerme-1894-p145.jpg": "#### 2. The proof in Kirchhoff's lectures",
    "annalen-1895-p221-planck-admission.jpg": "#### 4. The editor answers",
    "dublin-meyers-map-1890.jpg": "### Situation",
    "nature-1894-p617-culverwell-question.jpg": "#### 1. Culverwell's question",
    "nature-1895-p415-boltzmann-schuetz.jpg": "#### 8. The idea of Dr. Schütz",
    "boltzmann-stockmann.jpg": "### Situation",
    "gastheorie-1896-title.jpg": "<### Work",
    "gastheorie-1896-p21.jpg": "#### 2. “A special assumption”",
    "luebeck-meyers-map-1890.jpg": "### Situation",
    "tageblatt-1895-p105.jpg": "#### 1. Three days in a gymnasium",
    "ostwald-1903.jpg": "<### Work",
    "zpc-1895-p305-ostwald-lecture.jpg": "#### 2. Ostwald's lecture: the tree and the seed",
    "annalen-1896-p39-boltzmann-energetik.jpg": "#### 3. “A word of mathematics”",
    "annalen-1896-p72-planck-energetik.jpg": "#### 4. Berlin, December 1895: a quantity that is no quantity",
    "poincare-pirou-1887.jpg": "### Situation",
    "comptes-rendus-1889-p550-poincare.jpg": "#### 1. A note of March 1889",
    "acta-1890-p69-theorem.jpg": "#### 3. Theorem I",
    "poincare-manuel.jpg": "#### 6. The theorem in its modern form",
    "annalen-1896-p485-zermelo.jpg": "#### 8. Berlin, December 1895",
    "annalen-1896-p783-boltzmann-number.jpg": "#### 4. What Boltzmann computed",
    "annalen-1896-p793-zermelo-reply.jpg": "#### 6. What the estimate assumes, and Zermelo's answer",
    "annalen-1897-p392-boltzmann-assumption.jpg": "#### 1. The assumption called A",
    "annalen-1897-p398-h-curve.jpg": "<^The order of the two limits",
    "planck-thermodynamik-1897-title.jpg": "#### 6. Berlin, April 1897: the law without exception",
    "planck-thermodynamik-1897-p95.jpg": "<#### 7. Volosca, August 1898: the second volume",
    "gastheorie-1898-title.jpg": "#### 7. Volosca, August 1898: the second volume",
    "gastheorie-1898-p256.jpg": "<^The following §90 asks",
}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "dice-curve.svg": (3, "#### 5. The dice",
        "Above, the mean ordinate falls from 1 on both sides of the starting point, near a dashed line of slope one third. Below, three bars: the ordinate rises with probability 1/9, stays with 11/18 and falls with 5/18.",
        "Modern reconstruction. Above: the mean of y, computed exactly for n = 30, after and before a place where the window of 180 throws holds 60 ones. It falls in both directions. Below: what one step of one throw does. These are probabilities for independent throws of a die, not for a gas."),
    "reversed-gas.svg": (4, "#### 8. The reversed gas",
        "H against time. It falls until the velocities are reversed, climbs back to its starting value and falls again. A run with slightly turned velocities stays low.",
        "Modern reconstruction, this book’s computation with 400 disks in a square, not Boltzmann’s spheres. H is taken over rings in the velocity plane. All velocities are reversed at t = 0.2. The values return to the start at t = 0.4 and then fall again. When each reversed velocity is also turned by a random angle of about 0.01 rad, the value at t = 0.4 stays low."),
    "carnot-work.svg": (5, "#### 4. Berlin, December 1895: a quantity that is no quantity",
        "Pressure against volume for a Carnot cycle of one mole of gas. Two isotherms and two adiabats enclose a narrow hatched area of 576.3 J.",
        "Modern reconstruction. A Carnot cycle of one mole of a monatomic ideal gas between 373.15 K and 273.15 K, with an isothermal volume ratio of 2. The hatched area is the integral of p dV around the cycle, 576.3 J. It is not zero."),
    "region-images.svg": (6, "#### 3. Theorem I",
        "Eleven rows show an interval of length 0.1 and its ten images on a circle of length 1. The fifth image is the first that overlaps the starting interval.",
        "Modern reconstruction. A motion that keeps length: each step moves a point by 0.618… around a circle of length 1. Eleven pieces of length 0.1 cannot all be separate, so two of them must overlap. Here the fifth image already meets the starting interval."),
    "closed-balls.svg": (6, "#### 4. The step that needs closed sets",
        "Above, open intervals from 0 to 1/j with no common point. Below, three stages of closed intervals, each magnified, each chosen inside the overlap of the one before with its image.",
        "Modern reconstruction. Above: nested open intervals need not have a common point. Below: the repair on the circle of the text. Each closed interval K is the middle half of the overlap W found for the one before. Each row is magnified to the width of its own K."),
    "urn-peak.svg": (7, "<^Here a difficulty that Zermelo had raised",
        "Above, the mean number of balls before and after a visit to 75 falls toward 50 on both sides, inside a band. Below, the chance that a visit to a height is a top rises with the height and is 9/16 at 75.",
        "Modern reconstruction. The steady urn model with 100 balls, not a gas. Above: mean and range from 10% to 90% at each step before and after a visit to k = 75, computed exactly. The two sides are mirror images. Below: the chance that a visit to height k is a top, a bottom or a point on a slope."),
    "urn-returns.svg": (7, "<#### 9. Boltzmann's own finite model, 1898",
        "Mean return time against number of balls on a logarithmic scale. The state with all balls in one urn climbs along a straight line to 1.27·10³⁰ steps; the even split stays below 13 steps.",
        "Modern reconstruction. The urn model, not a gas: the mean number of steps until a state returns, 1/πₖ, where πₖ is the steady chance of the state, for the state with all balls in one urn and for the even split, computed for N from 4 to 100."),
}

_position, _figure = engine.position, engine.figure


def position(section, anchor):
    """As in Chapter 28; "<^text" places before the one paragraph that begins with the text."""
    if not anchor.startswith("<^"):
        return _position(section, anchor)
    hits = [m.start() for m in re.finditer("^" + re.escape(anchor[2:]), section, re.M)]
    return hits[0] if len(hits) == 1 else None


def figure(number, name, records, folder):
    """A portrait 283 pixels wide is not enlarged to the gallery width."""
    html = _figure(number, name, records, folder)
    return html.replace('width="283"', 'width="283" style="max-width:283px"') if name == "poincare-pirou-1887.jpg" else html


engine.position, engine.figure = position, figure
engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
