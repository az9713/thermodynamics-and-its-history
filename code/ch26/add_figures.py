"""Place the verified source images and calculated figures in Chapter 26."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from html import escape
from pathlib import Path
import re

from PIL import Image


CHAPTER = Path(__file__).resolve().parents[2] / "ch26"
MANUSCRIPT = CHAPTER / "chapter26.md"
SOURCE_ROW = re.compile(r"^`([^`]+)` \((\d+) × (\d+)\)$")
LINK = re.compile(r"\[([^\]]+)\]\((https://(?:[^()\s]+|\([^()\s]*\))+)\)")
FIGURE_BLOCK = re.compile(r'\n<figure id="fig26-\d+"[\s\S]*?</figure>\n')
HELIUM_MARKDOWN_IMAGES = re.compile(
    r"^!\[[^\n]+\]\(img/(?:onnes-1908-apparatus|onnes-and-van-der-waals)\.jpg\)\n(?:\n)?",
    re.M,
)

# A heading anchor goes before the heading. An @ goes after the named display,
# and a ! goes after a paragraph's closing note reference.
PLACEMENTS = (
    (1, "### Work", ("andrews-portrait.jpg", "andrews-apparatus.jpg")),
    (1, "#### What changed across the six isotherms", ("andrews-isotherms.jpg",)),
    (1, "#### The other approach, from a liquid", ("andrews-pressure-proxy.png",)),
    (1, "### Consequence", ("mendeleev-1861-p11.jpg",)),
    (2, "#### Internal pairs and external pressure", ("clausius-1870-p128.jpg",)),
    (3, "#### Two directions to read a figure", ("thomson-portrait.jpg", "thomson-models.jpg")),
    (3, "#### The test at a prescribed pressure", ("thomson-reflex-curve.jpg",)),
    (3, "### Consequence", ("mendeleev-1870-p622.jpg",)),
    (4, "### Work", ("leiden-academiegebouw.jpg", "waals-1873-title.jpg", "waals-young.png")),
    (4, "@26.183", ("waals-1873-equation.jpg",)),
    (5, "#### What the constants predict if they are fixed", ("waals-1873-plate.jpg",)),
    (6, "### Work", ("andrews-to-thomson-1874.jpg",)),
    (6, "### Consequence", ("maxwell-1874-p480.jpg", "maxwell-to-andrews-1874.jpg")),
    (7, "#### The cycle on the page", ("maxwell-1875-equal-areas.jpg",)),
    (7, "### Consequence", ("maxwell-coexistence.png",)),
    (8, "!268-5", ("onnes-1908-apparatus.jpg",)),
    (8, "!268-6", ("onnes-and-van-der-waals.jpg",)),
)

CAPTIONS = {
    "andrews-portrait.jpg": "Thomas Andrews, from the frontispiece published in 1889 with a reproduction of his signature. The photographer is unlisted.",
    "andrews-apparatus.jpg": "W. H. Wesley's lithograph from the 1869 Bakerian Lecture. Fig. 6 shows the compound pressure apparatus. Andrews credited the Belfast maker J. Cumine for constructing the first apparatus and for his suggestions. The Notre Dame teaching copy reproduces the period print.",
    "andrews-isotherms.jpg": "Andrews's original comparison, as reprinted in 1889. The reprint turns the diagram sideways compared with the 1869 first print, so the compressed-air comparator scale marked ATM runs up the displayed page. The dashed curves show the perfect-gas comparison.",
    "andrews-pressure-proxy.png": "The 67 readings in Andrews's six main series, plotted in order using the published pressure proxy and volume ordinate. The lines join the tabulated points. The chapter table also reproduces the 16 appendix readings, for which Andrews did not print this ordinate.",
    "mendeleev-1861-p11.jpg": "Mendeleev's 1861 definition of absolute boiling temperature and his Heidelberg dateline. He relates the limiting temperature to vanishing cohesion and latent heat. The next article begins below his signature.",
    "clausius-1870-p128.jpg": "Clausius's 1870 expression for kinetic energy as the sum of the internal virial and the wall contribution. He states the conditions for his molecular sampling argument independently of the mechanical identity.",
    "thomson-portrait.jpg": "James Thomson, the engineer and elder brother of William Thomson, with a reproduced signature. The photographer of this frontispiece is unlisted.",
    "thomson-models.jpg": "James Thomson's two model surfaces as illustrated in the 1912 collected papers. The dates 1862 and 1869 identify the constructions.",
    "thomson-reflex-curve.jpg": "Thomson's reflex continuation in the 1912 reprint. The middle branch represents a hypothetical homogeneous continuation of the measured branches.",
    "mendeleev-1870-p622.jpg": "Mendeleev's 1870 reply to Andrews. The text distinguishes a sealed-tube temperature range from his earlier estimate for silicon chloride.",
    "leiden-academiegebouw.jpg": "Anonymous lithograph of the Academiegebouw on the Rapenburg, Leiden, circa 1865–1875.",
    "waals-1873-title.jpg": "The Leiden thesis title page advertises the defense on 14 June 1873 at 3 p.m. The university's record separately attests the doctorate.",
    "waals-young.png": "A portrait of the younger van der Waals, by an unknown photographer. The catalogue's approximate date and description of his age disagree.",
    "waals-1873-equation.jpg": "Van der Waals's equation (δ) on printed p. 56. The right-hand side contains his coefficient R multiplying the temperature factor (1 + αt).",
    "waals-1873-plate.jpg": "The foldout plate in the 1873 thesis. Fig. 6 gives van der Waals's own construction. Figs. 7 and 8 reproduce figures via Maxwell.",
    "andrews-to-thomson-1874.jpg": "Andrews's letter of 5 February 1874 as printed in Thomson's collected papers. The postscript documents his reading of the Dutch work.",
    "maxwell-1874-p480.jpg": "Maxwell's review of van der Waals, dated 15 October 1874, distinguishes the measured pressure and volume from a correction introduced in a model.",
    "maxwell-to-andrews-1874.jpg": "Maxwell's recollection of the Belfast mixture conversation in a letter to Andrews. The 1889 editors assign the letter to November 1874.",
    "maxwell-1875-equal-areas.jpg": "Maxwell's lettered isotherm diagram in the first printed installment of his 1875 lecture. His equal-area prescription is printed on the next page.",
    "maxwell-coexistence.png": "Reduced van der Waals isotherm at a reduced temperature of 0.9. The coexistence pressure is 0.64699835 on the reduced scale. The signed regions above and below the line have equal magnitude, 0.06175265. The two diamonds mark the spinodals, the turning points of the homogeneous curve.",
    "onnes-1908-apparatus.jpg": "Plate I in Kamerlingh Onnes's 1908 report shows the helium apparatus at Leiden.",
    "onnes-and-van-der-waals.jpg": "Kamerlingh Onnes, seated, and van der Waals beside the helium apparatus. Leiden Lab Archive 095 dates this photograph to 1911, Commons to 1908, and the Linda Hall Library to 1909. Onnes's written report dates the experiment.",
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
            links = LINK.findall(cells[1])
            assert links and name not in records, name
            records[name] = (cells[0], tuple(links), int(width), int(height))
    return records


def validate(records):
    historical = {path.name for path in (CHAPTER / "img").iterdir() if path.name != "MANIFEST.md"}
    drawn = {path.name for path in (CHAPTER / "fig").glob("*.png")}
    assigned = Counter(name for _, _, names in PLACEMENTS for name in names)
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
            path, dimensions = f"fig/{name}", ""
        images.append(f'<a href="{path}"><img src="{path}" alt="{escape(alt)}"{dimensions}></a>')
        sources = " ".join(f'<a href="{escape(url, quote=True)}" style="display:inline">{escape(label)}</a>.'
                           for label, url in links)
        captions.append(f"{escape(CAPTIONS[name])} {sources}".rstrip())
    # Only a scan group needs the inherited side-by-side gallery CSS.
    group = ' class="fig gallery"' if len(names) > 1 or names[0] in records else ' class="fig drawn"'
    return (f'\n<figure id="fig26-{number}"{group}>\n'
            + "\n".join(images)
            + f'\n<figcaption><strong>Fig. 26.{number}.</strong> {" ".join(captions)}</figcaption>\n</figure>\n')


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
    original = HELIUM_MARKDOWN_IMAGES.sub("", FIGURE_BLOCK.sub("", text))
    episodes = list(re.finditer(r"^## 26\.([1-8])\b", original, re.M))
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
            raise ValueError(f"Episode 26.{episode} placement marker is not unique: {anchor}") from error
        insertions[position].append(figure(number, names, records))

    result = original
    for position in sorted(insertions, reverse=True):
        result = result[:position] + "".join(insertions[position]) + result[position:]
    assert FIGURE_BLOCK.sub("", result) == original
    assert Counter(re.findall(r'<img src="img/([^"]+)"', result)) == Counter(records.keys())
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
    print(f"{len(records)} source images, {drawn} calculated figures, {len(PLACEMENTS)} placements: PASS")


if __name__ == "__main__":
    main()
