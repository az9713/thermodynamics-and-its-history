"""Place the verified source images and calculated figure in Chapter 27."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from html import escape
from pathlib import Path
import re

from PIL import Image


CHAPTER = Path(__file__).resolve().parents[2] / "ch27"
MANUSCRIPT = CHAPTER / "chapter27.md"
SOURCE_ROW = re.compile(r"^([a-z0-9.-]+) \((\d+) × (\d+)\)$")
LINK = re.compile(r"\[([^\]]+)\]\((https://(?:[^()\s]+|\([^()\s]*\))+)\)")
FIGURE_BLOCK = re.compile(r'\n<figure id="fig27-\d+"[\s\S]*?</figure>\n')


# A heading anchor goes before the heading. An @ goes after a numbered
# equation, and a ! goes after a paragraph's closing note reference.
PLACEMENTS = (
    (1, "### Work", ("gibbs-portrait.jpg", "gibbs-graphical-1873.jpg")),
    (1, "!271-4", ("gibbs-ts-diagram.jpg",)),
    (1, "!271-7", ("gibbs-surface-fig3.jpg",)),
    (2, "### Consequence", ("supporting-plane.png",)),
    (2, "!272-5", ("gibbs-triple-projection.jpg",)),
    (3, "### Work", ("maxwell-andrews-clay-1874.jpg",)),
    (3, "#### Three contacts and the dimension of the drawing", ("maxwell-surface-legend.jpg", "maxwell-surface-26d.jpg")),
    (3, "!273-10", ("bumstead-cast-account.jpg",)),
    (4, "### Work", ("gibbs-equilibrium-opening.jpg",)),
    (4, "!274-4", ("gibbs-transfer-1876.jpg",)),
    (5, "!275-7", ("massieu-functions-1869.jpg",)),
    (6, "### Work", ("gibbs-phase-rule.jpg",)),
    (7, "!277-3", ("gibbs-mixing.jpg",)),
    (8, "@27.422", ("gibbs-electrical.jpg",)),
    (8, "### Consequence", ("helmholtz-cell-data-1882.jpg",)),
)

CAPTIONS = {
    "gibbs-portrait.jpg": "Josiah Willard Gibbs. Undated portrait with a facsimile signature. The photographer is unidentified. The imprint names Meisenbach Riffarth & Co. and Wilhelm Engelmann. Courtesy of Science History Institute.",
    "gibbs-graphical-1873.jpg": "Gibbs’s first paper of 1873 opens with the distinction between quantities of state and the work and heat of a change.",
    "gibbs-ts-diagram.jpg": "Gibbs’s Figs. 3 and 4 (1873). Entropy increases to the right and absolute temperature upwards on linear, unnumbered scales. In Fig. 3 the circuit ABCD encloses the work of the cycle. The larger area ABFE measures the heat received.",
    "gibbs-surface-fig3.jpg": "Gibbs’s Fig. 3 in his second paper of 1873. Energy increases upwards and entropy to the right, with no numerical graduations. AB measures available energy and AC capacity for entropy. The footnote discusses the meaning Maxwell gave to entropy.",
    "supporting-plane.png": "Mathematical reconstruction from (27.66) in scaled units. Volume increases to the right in both panels. Above, entropy increases upwards. The contours measure energy above the supporting plane. The dashed line joins A and B at (s, v) = (2.5, 1) and (3.5, 3). Below, the energy gap increases upwards along this section. At the midpoint the homogeneous state has energy 48 and the equal mixture 47.",
    "gibbs-triple-projection.jpg": "Gibbs’s Fig. 2 (1873). S, L and V project the solid, liquid and vapour contacts into a triangle. His volume–entropy convention on p. 330 has volume increasing to the right and entropy upwards. The projection is schematic, without numerical graduations.",
    "maxwell-andrews-clay-1874.jpg": "At the top, Maxwell tells Andrews about the clay model and the missing heat data for carbon dioxide. The editors of Andrews’s papers (1889) place this letter in November 1874 on the preceding page. A separate extract from 1876 follows.",
    "maxwell-surface-legend.jpg": "The key to Maxwell’s Fig. 26d distinguishes equal pressures and temperatures, the node-couple branches and the spinodes.",
    "maxwell-surface-26d.jpg": "The imagined substance in the fourth edition of Theory of Heat (1875). From O, volume runs up and right, entropy down and right, and energy vertically down the page. The axes are schematic. C marks the liquid–gas critical point.",
    "bumstead-cast-account.jpg": "Bumstead’s account (1906) places the sending of a cast to Gibbs very shortly before Maxwell’s death. It gives neither a dispatch nor a receipt date.",
    "gibbs-equilibrium-opening.jpg": "The Clausius epigraph opens the first part of Gibbs’s Equilibrium. The two tests follow on p. 109. Gibbs later dated publication of this part to June 1876.",
    "gibbs-transfer-1876.jpg": "Gibbs’s first part (1876). The change from (11) to (12) allows the quantities of the constituents to vary independently. The upper paragraph states the approximation of neglecting the interfaces.",
    "massieu-functions-1869.jpg": "Massieu’s communication of 18 October 1869. Equation (5) defines the differential of the characteristic function of temperature and volume. The factor A converts mechanical work to heat units.",
    "gibbs-phase-rule.jpg": "Gibbs’s count of independent variations in coexistent phases (1876). Each phase contributes one condition on the shared quantities. The count requires independent conditions at a regular intersection.",
    "gibbs-mixing.jpg": "Gibbs’s calculation for different gases initially occupying equal volumes (1876). The result at the foot of the page is proportional to the logarithm of two.",
    "gibbs-electrical.jpg": "Gibbs’s electrical comparison (1878). In (697) the pressure work appears separately. At constant temperature and pressure, with gravity neglected, (699) uses the derivative of ζ, which includes the pressure–volume term.",
    "helmholtz-cell-data-1882.jpg": "Helmholtz’s Berlin paper, read on 2 February 1882. The lower paragraph compares Clark’s value with the results for two zinc salt preparations. The ratio 1 to 4.2 gives the heat released relative to the electrical work for the concentrated case.",
}


def manifest():
    records = {}
    for line in (CHAPTER / "img" / "MANIFEST.md").read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        file, *cells = (cell.strip() for cell in line.strip("|").split("|"))
        if match := SOURCE_ROW.fullmatch(file):
            assert len(cells) == 4, file
            name, width, height = match.groups()
            links = [(label.replace("*", ""), url) for label, url in LINK.findall(cells[1])]
            assert links and name not in records, name
            records[name] = (CAPTIONS[name], tuple(links), int(width), int(height))
    return records


def validate(records):
    historical = {path.name for path in (CHAPTER / "img").iterdir() if path.name != "MANIFEST.md"}
    drawn = {path.name for path in (CHAPTER / "fig").glob("*.png")}
    assigned = Counter(name for _, _, names in PLACEMENTS for name in names)
    assert len(records) == 16 and drawn == {"supporting-plane.png"}
    assert set(records) == historical and not historical.intersection(drawn)
    assert assigned == Counter(historical | drawn)
    assert set(CAPTIONS) == set(assigned)
    for name, (_, _, width, height) in records.items():
        with Image.open(CHAPTER / "img" / name) as image:
            assert image.size == (width, height), name
            image.verify()
    for name in drawn:
        with Image.open(CHAPTER / "fig" / name) as image:
            image.verify()
    return len(drawn)


def figure(number, names, records):
    images, captions = [], []
    for name in names:
        if name in records:
            alt, links, width, height = records[name]
            path = f"img/{name}"
            dimensions = f' width="{width}" height="{height}"'
        else:
            alt, links = CAPTIONS[name], ()
            path = f"fig/{name}"
            with Image.open(CHAPTER / path) as drawn:
                dimensions = f' width="{drawn.width}" height="{drawn.height}"'
        images.append(f'<a href="{path}"><img src="{path}" alt="{escape(alt)}"{dimensions}></a>')
        sources = " ".join(f'<a href="{escape(url, quote=True)}" style="display:inline">{escape(label)}</a>.'
                           for label, url in links)
        captions.append(f"{escape(CAPTIONS[name])} {sources}".rstrip())
    # Only a scan group needs the inherited side-by-side gallery CSS.
    group = ' class="fig gallery"' if len(names) > 1 or names[0] in records else ' class="fig drawn"'
    return (f'\n<figure id="fig27-{number}"{group}>\n'
            + "\n".join(images)
            + f'\n<figcaption><strong>Fig. 27.{number}.</strong> {" ".join(captions)}</figcaption>\n</figure>\n')


def find_position(section, anchor):
    if anchor.startswith("@"):
        pattern = rf"\\tag\{{{re.escape(anchor[1:])}\}}[^$]*\$\$[ \t]*\n"
        matches = list(re.finditer(pattern, section))
        assert len(matches) == 1, (anchor, len(matches))
        return matches[0].end()
    if anchor.startswith("!"):
        pattern = rf"^[^\n]+\[\^{re.escape(anchor[1:])}\][ \t]*\n"
        matches = list(re.finditer(pattern, section, re.M))
        assert len(matches) == 1, (anchor, len(matches))
        return matches[0].end()
    matches = list(re.finditer(rf"^{re.escape(anchor)}[ \t]*$", section, re.M))
    assert len(matches) == 1, (anchor, len(matches))
    return matches[0].start()


def place(text, records):
    # The journal renamed this issue. Both PDFs have identical bytes and page anchors.
    old = "https://acshist.scs.illinois.edu/bulletin_open_access/FullIssues/Vol27-2.pdf#"
    current = old.replace("Vol27-2", "bhc2002v027f2")
    original = FIGURE_BLOCK.sub("", text).replace(old, current)
    episodes = list(re.finditer(r"^## 27\.([1-8])\b", original, re.M))
    assert [match[1] for match in episodes] == list("12345678")
    end = re.search(r"^## Symbols used in individual sections$", original, re.M)
    assert end and end.start() > episodes[-1].start()
    boundaries = [match.start() for match in episodes] + [end.start()]
    insertions = defaultdict(list)
    for number, (episode, anchor, names) in enumerate(PLACEMENTS, 1):
        start, stop = boundaries[episode - 1:episode + 1]
        try:
            position = start + find_position(original[start:stop], anchor)
        except AssertionError as error:
            raise ValueError(f"Episode 27.{episode} placement marker is not unique: {anchor}") from error
        insertions[position].append(figure(number, names, records))

    result = original
    for position in sorted(insertions, reverse=True):
        result = result[:position] + "".join(insertions[position]) + result[position:]
    assert FIGURE_BLOCK.sub("", result) == original
    assert Counter(re.findall(r'<img src="img/([^"]+)"', result)) == Counter(records.keys())
    assert result.count('<img src="fig/supporting-plane.png"') == 1
    return result


def main():
    parser = ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prepare", action="store_true", help="validate images without opening the manuscript")
    mode.add_argument("--check", action="store_true", help="check existing placements without writing")
    mode.add_argument("--preview", type=Path, help="verify insertion in an assembled preview without writing")
    args = parser.parse_args()

    records = manifest()
    drawn = validate(records)
    if not args.prepare:
        target = args.preview or MANUSCRIPT
        text = target.read_text(encoding="utf-8")
        new = place(text, records)
        assert place(new, records) == new, "figure placement must be idempotent"
        if args.check:
            assert new == text, "chapter figures need placement"
        elif not args.preview and new != text:
            target.write_text(new, encoding="utf-8", newline="\n")
    print(f"{len(records)} source images, {drawn} calculated figure, {len(PLACEMENTS)} placements: PASS")


if __name__ == "__main__":
    main()
