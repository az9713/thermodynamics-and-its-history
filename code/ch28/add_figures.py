"""Place the source images and drawn figures in Chapter 28 (idempotent).

Images come from ch28/img/MANIFEST.md, which names the section of each one.
"""

from argparse import ArgumentParser
from collections import Counter
from html import escape
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from PIL import Image


CHAPTER = Path(__file__).resolve().parents[2] / "ch28"
NUMBER = 28  # code/ch29/add_figures.py loads this module and replaces the chapter data
LINK = re.compile(r"\[([^\]]+)\]\((https://(?:[^()\s]+|\([^()\s]*\))+)\)")
NAME = re.compile(r"^`?([\w.-]+\.(?:jpe?g|png))`?", re.I)

# Reader captions. A manifest image that is absent here takes the manifest text.
CAPTIONS = {
    "strutt-1870-letter.jpg": "Maxwell to Strutt, Glenlair, 6 December 1870: the simultaneous reversal and the opening of the doorkeeper proposal. A page of the family edition of 1924, printed by the recipient’s son.",
    "thomson-1874-opening.jpg": "The first page of William Thomson’s signed article in Nature, 9 April 1874, with the abstract reversal argument in the lower half.",
    "thomson-1874-signature.jpg": "The end of Thomson’s article: the appendix with the probability calculation and the signature.",
    "maxwell-gravity-1873.jpg": "The first page of the printing of Maxwell’s paper on the final state in Nature, 23 October 1873, with its series of equations.",
    "boltzmann-urn-reprint.jpg": "Boltzmann’s 15 rows of ordered energies with their multiplicities, in the reprint of 1909. The same table is on p. 379 of the 1877 printing.",
    "boltzmann-permutability-reprint.jpg": "Equation (65) with the factor outside the measure, in the reprint of 1909.",
    "mercury-apparatus.jpg": "Part of Plate VI of the Annalen, 1876. Figures 1 to 3 belong to Kundt and Warburg: one end of the sounding tube (Fig. 1), the heating boxes over the burners (Fig. 2) and their cross-section (Fig. 3); Figs. 1 and 2 continue on the facing leaf. The other drawings, among them those numbered 7 to 11, belong to other articles. The engraver is not named.",
    "mercury-table.jpg": "The 16 observations of Kundt and Warburg (1876) and the reported ratio 1.186 of the two heat ratios. Stars mark trials from the earlier communication.",
    "cambridge-1878-minutes.jpg": "The minutes of the Cambridge Philosophical Society for 6 May 1878 record Maxwell’s paper and the deferral of its publication.",
    "maxwell-cambridge-1879.jpg": "The opening of Maxwell’s article, “Read May 6, 1878”, in the Cambridge Transactions, printed in 1879.",
    "strutt-reid-royal-society.jpg": 'John William Strutt, Lord Rayleigh. Painting by George Reid (died 1913), undated; Royal Society.',
    "thomson-annan-c1900.jpg": 'William Thomson, Lord Kelvin, beside his marine compass binnacle. Photograph by T. & R. Annan & Sons, about 1900, restored by Adam Cuerden.',
    "tait-reid-nationalgalleries.jpg": 'Peter Guthrie Tait. Painting by George Reid (died 1913), undated; National Galleries of Scotland.',
    "maxwell-katherine-1869.jpg": 'Katherine Clerk Maxwell, 1869, cropped from a photograph of her and James Clerk Maxwell. Photographer unknown.',
    "boltzmann-fenzl-lithograph-1898.jpg": 'Ludwig Boltzmann. Lithograph by Rudolf Fenzl, 1898.',
    "boltzmann-graz-group-1887.jpg": 'A group in Graz, October 1887. The Wikimedia Commons description names Ludwig Boltzmann among the men, with Nernst, Streintz, Arrhenius and others; the image itself carries no names.',
    "kundt-album-1885.jpg": 'August Kundt, carte de visite, 1885. The photographer is not named.',
    "warburg-album-1885.jpg": 'Emil Warburg, carte de visite, 1885. The photographer is not named.',
    "watson-mactutor-1903.jpg": 'Henry William Watson. Artist unknown, undated, before 1903.',
}

# Where each source image goes, inside the section that the manifest names.
# "### Heading": after that heading line. "<### Heading": before it. "@28.86": after that display equation.
ANCHORS = {
    "strutt-reid-royal-society.jpg": "### Situation",
    "tait-reid-nationalgalleries.jpg": "### Consequence",
    "maxwell-katherine-1869.jpg": "<#### Loschmidt's objection and his vessel",
    "boltzmann-fenzl-lithograph-1898.jpg": "### Situation",
    "boltzmann-graz-group-1887.jpg": "### Consequence",
    "kundt-album-1885.jpg": "#### What Kundt and Warburg set out to decide",
    "warburg-album-1885.jpg": "#### From node spacing to a ratio of heats",
    "watson-mactutor-1903.jpg": "<### Work",
    "strutt-1870-letter.jpg": "### Situation",
    "thomson-annan-c1900.jpg": "<### Work",
    "thomson-1874-opening.jpg": "#### Which data have to change",
    "thomson-1874-signature.jpg": "#### How often would a jar look separated?",
    "maxwell-gravity-1873.jpg": "#### Maxwell's permanent state",
    "boltzmann-urn-reprint.jpg": "<#### How to draw the words",
    "boltzmann-permutability-reprint.jpg": "#### Equation (65) and its constant",
    "mercury-apparatus.jpg": "#### A glass tube, two dusts and fifty burners",
    "mercury-table.jpg": "#### The measurements",
    "cambridge-1878-minutes.jpg": "### Situation",
    "maxwell-cambridge-1879.jpg": "#### What one system would have to do",
}

# name: (section, anchor, alternative text, caption)
DRAWN = {
    "timeline.svg": (0, "<### Starting quantities",
        "Vertical timeline of the chapter from 1870 to 1879, from Maxwell’s letter to Strutt to the printing of his Cambridge paper.",
        "Modern reconstruction. The dated acts of this chapter. Entries known only to the year are drawn as bars across that year. Positions are to scale in time; the labels are spread to stay legible."),
    "two-atom-reversal.svg": (2, "<### Consequence",
        "Heights and vertical velocities of two atoms against time. At time 1.5 all velocities are reversed and each height curve retraces itself as a mirror image.",
        "Modern reconstruction of the two-atom run of §28.2: two point centres in a plane with g = 1, m = 1, a contact distance D = 127/1800 and an elastic floor, computed from free fall and one collision, (28.85)–(28.86). Momenta are reversed at t = 1.5. The upper atom is back at rest at height 74/125 at t = 3."),
    "seven-molecules.svg": (4, "<#### How to draw the words",
        "Horizontal bars for the 15 sorted septets: probability under equal weight of words and under the pruned draw. The largest moves from 0001123 to 0000016.",
        "Modern reconstruction. Probabilities of the 15 rows for N = λ = 7. The first bar weights each of the 1716 words equally; the largest is 420/1716. The second follows the pruned draw of the footnote on p. 381 with equal weight for each surviving numeral."),
    "finite-optimum.svg": (5, "<#### From energy steps to a density",
        "Occupation numbers of levels 0 to 7: the winning integer row, the continuous optimum with a cap, and the geometric law without a cap.",
        "Modern reconstruction for n = λ = 7. Integer row 0001123, the continuous optimum (28.245) with cap p = 7 (x = 0.50887), and the law without a cap (x = 1/2)."),
    "mercury-ratios.svg": (7, "<#### A question left open in the hot tube",
        "Sixteen mercury heat ratios scattered about their mean near 1.667, with reference lines at 5/3, 7/5 and 4/3.",
        "Modern reconstruction. Kundt and Warburg’s 16 printed ratios γ(Hg)/γ(air), each multiplied by Röntgen’s value 1.405 for air, the calibration the authors favor. The mean is compared with the classical ratios 5/3, 7/5 and 4/3. The scatter is that of the trials only and is not a total uncertainty."),
    "shell-density.svg": (8, "<#### A bath in place of a fixed energy",
        "Densities of one quadratic coordinate on an energy shell for 3, 5, 10 and 50 coordinates, approaching a Gaussian curve.",
        "Modern reconstruction. Density of one coordinate x, in units of its root mean square, when n quadratic coordinates share a fixed energy (uniform measure on a sphere of radius √n). It is flat for n = 3 and approaches the Gaussian of the canonical ensemble as n grows. The variance is 1 for every n, as (28.423) requires."),
}


def manifest(folder=None):
    records = {}
    path = (folder or CHAPTER) / "img" / "MANIFEST.md"
    for line in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not line.startswith("|") or not (match := NAME.match(cells[0])):
            continue
        name = match[1]
        if not (path.parent / name).is_file():
            continue  # a row without a file is reported by main()
        section = re.search(rf"§\s*{NUMBER}\.([1-8])", cells[1])
        opening = cells[1].startswith("Chapter opening")
        assert section or opening, f"manifest names no section for {name}"  # form: §N.n
        links = tuple((label.replace("*", ""), url) for label, url in LINK.findall(line))
        assert links and name not in records, f"missing source link or duplicate: {name}"
        text = re.sub(rf"^(§\s*{NUMBER}\.\d|Chapter opening(?: or §{NUMBER}\.\d)?)\.\s*", "", cells[1])
        records[name] = (CAPTIONS.get(name, text), links, int(section[1]) if section else 0)
    return records


def placements(folder=None):
    listed = [(section, anchor, (name,)) for name, (section, anchor, _, _) in DRAWN.items()]
    listed += [(section, ANCHORS.get(name), (name,)) for name, (_, _, section) in manifest(folder).items()]
    return sorted(listed, key=lambda item: item[0])


PLACEMENTS = placements()


def inline(text):
    return re.sub(r"\*([^*]+)\*", r"<em>\1</em>", escape(text, quote=False))


def figure(number, name, records, folder):
    if name in records:
        caption, links, _ = records[name]
        path, group = f"img/{name}", "fig gallery"
        alt = re.sub(r"[*$\\{}]", "", caption)
        with Image.open(folder / path) as image:
            width, height = image.size
    else:
        _, _, alt, caption = DRAWN[name]
        path, group, links = f"fig/{name}", "fig drawn", ()
        box = ET.parse(folder / path).getroot().attrib["viewBox"].split()
        width = 600
        height = round(600 * float(box[3]) / float(box[2]))
    sources = " ".join(f'<a href="{escape(url)}">{escape(re.sub(r", n[0-9]+$", "", label))}</a>' for label, url in links)
    return (f'\n<figure id="fig{NUMBER}-{number}" class="{group}">\n'
            f'<a href="{path}"><img src="{path}" alt="{escape(alt)}" width="{width}" height="{height}"></a>\n'
            f'<figcaption><strong>Fig. {NUMBER}.{number}.</strong> {inline(caption)} {sources}</figcaption>\n</figure>\n')


def bounds(text):
    heads = list(re.finditer(r"^## .*$", text, re.M))
    episodes = [m for m in heads if re.match(rf"## {NUMBER}\.[1-8]\b", m[0])]
    assert [m[0].split()[1].rstrip(".") for m in episodes] == [f"{NUMBER}.{i}" for i in range(1, 9)]
    spans = [(0, episodes[0].start())]
    for start in episodes:
        stop = next((m.start() for m in heads if m.start() > start.start()), len(text))
        spans.append((start.start(), stop))
    return spans


def position(section, anchor):
    """Offset of the anchor in the section, or None unless it occurs exactly once."""
    if not anchor:
        return None
    before, key = anchor.startswith("<"), anchor.lstrip("<")
    if key.startswith("@"):
        hits = [m.end() for m in re.finditer(r"\$\$.*?\$\$[^\n]*\n", section, re.S) if f"\\tag{{{key[1:]}}}" in m[0]]
    else:
        hits = [m.start() if before else m.end()
                for m in re.finditer(rf"^{re.escape(key)}[ \t]*\n", section, re.M)]
    return hits[0] if len(hits) == 1 else None


def place(text, folder=None):
    folder = folder or CHAPTER
    records = manifest(folder)
    block = re.compile(rf'\n<figure id="fig{NUMBER}-\d+"[\s\S]*?</figure>\n')
    original = block.sub("", text)
    spans = bounds(original)
    spots, missing = [], []
    for order, (episode, anchor, (name,)) in enumerate(placements(folder)):
        start, stop = spans[episode]
        offset = position(original[start:stop], anchor)
        if offset is None:
            where = f"section {NUMBER}.{episode}" if episode else "the chapter head"
            missing.append(f"{name}: {anchor!r} is not found exactly once in {where}" if anchor
                           else f"{name}: no anchor in ANCHORS ({where})")
        else:
            spots.append((start + offset, order, name))
    if missing:
        raise SystemExit("FAIL figure anchors:\n  " + "\n  ".join(missing))
    spots.sort()
    result = original
    for number in range(len(spots), 0, -1):
        at, _, name = spots[number - 1]
        result = result[:at] + figure(number, name, records, folder) + result[at:]
    assert block.sub("", result) == original
    used = Counter(re.findall(r'<img src="(?:img|fig)/([^"]+)"', result))
    assert used == Counter([*records, *DRAWN]), "each image must appear once"
    return result, len(records)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", nargs="?", type=Path, default=CHAPTER / f"chapter{NUMBER}.md")
    parser.add_argument("--check", action="store_true", help="verify without writing")
    args = parser.parse_args()
    folder = args.manuscript.resolve().parent
    text = args.manuscript.read_text(encoding="utf-8")
    new, images = place(text, folder)
    assert place(new, folder)[0] == new, "placement must be idempotent"
    on_disk = {p.name for p in (folder / "img").glob("*") if p.suffix.lower() in (".jpg", ".jpeg", ".png")}
    listed = set(manifest(folder))
    assert listed <= on_disk, f"manifest names files that img/ lacks: {listed - on_disk}"
    for name in sorted(on_disk - listed):
        print(f"note: img/{name} is not in the manifest yet and is not placed")
    if args.check:
        assert new == text, "figures need placement"
    elif new != text:
        args.manuscript.write_text(new, encoding="utf-8", newline="\n")
    for line in (folder / "img" / "MANIFEST.md").read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if line.startswith("|") and (match := NAME.match(cells[0])) and match[1] not in on_disk:
            print(f"note: manifest row {match[1]} has no file and is not placed")
    for name in manifest(folder):
        if name not in CAPTIONS:
            print(f"note: {name} uses the manifest text as caption")
    print(f"{images} source images, {len(DRAWN)} drawn figures: PASS")


if __name__ == "__main__":
    main()
