"""Place the manifest images and the reconstructed helix in chapter 25."""
from collections import Counter, defaultdict
from html import escape
from pathlib import Path
import argparse
import re


CHAPTER = Path(__file__).resolve().parents[2] / "ch25"
IMG = CHAPTER / "img"
FIG = CHAPTER / "fig"
MANUSCRIPT = CHAPTER / "chapter25.md"
DRAWING = "telluric-screw.png"

# An @ anchor places a figure after the equation. A heading anchor places it
# before that heading. Two neighbouring source pages can share a figure.
PLACEMENTS = (
    (1, "### Work", ("chancourtois-1862-p757.jpg",)),
    (1, "@25.3", (DRAWING,)),
    (2, "### Work", ("newlands-1865-p83.jpg", "newlands-1866-p113.jpg")),
    (2, "@25.64", ("meyer-1864-p137.jpg",)),
    (2, "### Consequence", ("odling-1864-p643.jpg",)),
    (3, "### Work", ("mendeleev-repin-1885.jpg",)),
    (3, "#### Two operations on the weights", ("mendeleev-1869-sheet.jpg",)),
    (4, "#### What the abstract counts", ("mendeleev-1869-p405.jpg", "mendeleev-1869-p406.jpg")),
    (4, "#### Meyer makes a second ordinate", ("meyer-hornung-1883.jpg", "meyer-1870-k68-p10.jpg")),
    (4, "### Consequence", ("meyer-1870-k68-p11.jpg",)),
    (5, "#### The grouping and its formulas", ("mendeleev-1871-k68-p45.jpg",)),
    (5, "### Consequence", ("mendeleev-1871-k68-p95.jpg",)),
    (6, "#### Where the line appeared", ("lecoq-1875-p493.jpg",)),
    (6, "#### The small sample", ("mendeleev-1875-p971.jpg", "lecoq-1875-p1105.jpg")),
    (6, "#### The half gram", ("lecoq-1876-p1037.jpg",)),
    (6, "### Consequence", ("lecoq-1876-p613.jpg",)),
    (7, "### Work", ("nilson-1879-p648.jpg",)),
    (7, "#### Nilson’s six weighings", ("nilson-1879-p646.jpg",)),
    (7, "#### Cleve changes both the specimen and the formula", ("cleve-1879-p420.jpg", "cleve-1879-p421.jpg", "cleve-1879-p422.jpg")),
    (7, "### Consequence", ("davy-1882-p329.jpg",)),
    (8, "### Work", ("winkler-1886-p183.jpg",)),
    (8, "#### Which number can be recovered?", ("winkler-1886-p203.jpg",)),
    (8, "#### The temperature of a comparison", ("winkler-1886-p224.jpg",)),
    (8, "### Consequence", ("mendeleev-1889-p648.jpg",)),
)
FIGURE_PATTERN = r'\n<figure id="fig25-\d+"[\s\S]+?</figure>\n'


def manifest():
    records = {}
    for line in (IMG / "MANIFEST.md").read_text(encoding="utf-8").splitlines():
        if ".jpg (" not in line or not line.startswith("|"):
            continue
        file, shows, source, maker, year, rights, caveat = [
            cell.strip() for cell in line.strip("|").split("|")
        ]
        filename, dimensions = file.split(" (")
        width, height = (int(value) for value in dimensions.rstrip(")").split(" × "))
        label, url = re.fullmatch(r"\[(.+)]\((https://[^)]+)\)", source).groups()
        records[filename] = (shows, label, url, maker, year, rights, caveat, width, height)
    return records


def make_images(records):
    from PIL import Image

    FIG.mkdir(exist_ok=True)
    for name, (_, _, _, _, _, _, caveat, width, height) in records.items():
        with Image.open(IMG / name) as original:
            assert original.size == (width, height), name
            if "Rotate clockwise" in caveat:
                rotated = FIG / name
                if not rotated.exists():
                    original.transpose(Image.Transpose.ROTATE_270).save(rotated, quality=93)
                with Image.open(rotated) as image:
                    assert image.size == (height, width)

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    bg = "#0f172a"
    fg = "#e2e8f0"
    curve = "#2dd4bf"
    mark = "#fb923c"
    plt.rcParams.update({
        "figure.facecolor": bg, "axes.facecolor": bg, "axes.labelcolor": fg,
        "xtick.color": fg, "ytick.color": fg, "text.color": fg, "axes.edgecolor": "#64748b",
        "font.size": 10,
    })

    figure = plt.figure(figsize=(8.6, 4.3), layout="constrained")
    cylinder = figure.add_subplot(121, projection="3d")
    sheet = figure.add_subplot(122)
    turns = np.linspace(0, 2, 401)
    angles = 2 * np.pi * turns
    cylinder.plot(np.cos(angles), np.sin(angles), turns, color=curve, lw=2.3)
    for height in (0, 1, 2):
        cylinder.plot(np.cos(angles[:201]), np.sin(angles[:201]),
                      height, color="#64748b", alpha=0.55, lw=0.8)
    cylinder.plot([1, 1], [0, 0], [0, 2], ls="--", color="#94a3b8", lw=1)
    cylinder.plot([-1, -1], [0, 0], [0, 2], ls="--", color="#94a3b8", lw=1)
    cylinder.view_init(elev=15, azim=-65)
    cylinder.set_box_aspect((1, 1, 1.5))
    cylinder.set_axis_off()
    cylinder.set_title("Wound on a cylinder")

    sheet.plot(16 * turns, turns, color=curve, lw=2.3)
    sheet.set(xlabel="Circumferential travel (divisions)", ylabel="Height (pitches)",
              title="Developed plane", xlim=(0, 34), ylim=(0, 2.12))
    sheet.set_xticks(np.arange(0, 33, 8))
    sheet.set_yticks(np.arange(0, 2.01, 0.5))
    sheet.grid(color="#64748b", alpha=0.35)
    for value in (16, 24, 32):
        turn = value / 16
        azimuth = 2 * np.pi * turn
        x = np.cos(azimuth)
        y = np.sin(azimuth)
        cylinder.scatter([x], [y], [turn], color=mark, depthshade=False)
        cylinder.text(x + (0.12 if x > 0 else -0.28), y, turn + 0.06,
                      f"s = {value}", color=fg)
        sheet.scatter(value, turn, color=mark, zorder=3)
        sheet.annotate(f"s = {value}", (value, turn), xytext=(-11, 10), textcoords="offset points",
                       ha="right")
    figure.savefig(FIG / DRAWING, dpi=170, facecolor=bg, metadata={"Software": None})
    plt.close(figure)


def render_figure(number, names, records):
    imgs = []
    captions = []
    for name in names:
        if name == DRAWING:
            description = "The helix wound on a cylinder and developed onto a plane"
            src = f"fig/{name}"
            imgs.append(f'<a href="{src}"><img src="{src}" alt="{description}"></a>')
            captions.append(
                "Reconstruction from equations (25.1)–(25.3). One turn covers 16 divisions. "
                "The points at 16 and 32 share a generator, while 24 is on the opposite side. "
                "The diagram labels height in pitches and uses different axial and transverse drawing scales. "
                "The geometric relation between the true pitch and radius is given in the text."
            )
            continue
        shows, label, url, maker, year, rights, caveat, _, _ = records[name]
        rotated = "Rotate clockwise" in caveat
        src = f"{'fig' if rotated else 'img'}/{name}"
        imgs.append(f'<a href="img/{name}"><img src="{src}" alt="{escape(shows)}"></a>')
        if rotated:
            caveat = caveat.replace("Rotate clockwise for reading.", "Shown rotated clockwise for reading.")
        captions.append(
            f'{escape(shows)}. {escape(maker)}, {escape(year)}. '
            f'{escape(caveat)} Public-domain basis in the image record ({escape(rights)}). '
            f'<a href="{escape(url, quote=True)}">{escape(label)}</a>.'
        )

    group = " gallery" if names != (DRAWING,) else " drawn"
    caption = " ".join(captions)
    return (
        f'\n<figure id="fig25-{number}" class="fig{group}">\n'
        f'{"".join(imgs)}\n<figcaption><strong>Fig. 25.{number}.</strong> {caption}</figcaption>\n'
        '</figure>\n'
    )


def find_position(section, anchor):
    if anchor.startswith("@"):
        tag = re.escape(anchor[1:])
        match = re.search(rf"\\tag\{{{tag}\}}[\s\S]*?\$\$", section)
        assert match, anchor
        return match.end() + (section[match.end():match.end() + 1] == "\n")
    matches = list(re.finditer(rf"^{re.escape(anchor)}[ \t]*$", section, flags=re.M))
    assert len(matches) == 1, (anchor, len(matches))
    return matches[0].start()


def place(text, records):
    original = re.sub(FIGURE_PATTERN, "", text)
    chapters = list(re.finditer(r"^## 25\.([1-8])\b", original, flags=re.M))
    assert [match[1] for match in chapters] == list("12345678")
    locations = defaultdict(list)
    for number, (episode, anchor, files) in enumerate(PLACEMENTS, 1):
        start = chapters[episode - 1].start()
        stop = chapters[episode].start() if episode < len(chapters) else len(original)
        position = find_position(original[start:stop], anchor) + start
        locations[position].append(render_figure(number, files, records))
    result = original
    for position in sorted(locations, reverse=True):
        result = result[:position] + "".join(locations[position]) + result[position:]
    assert re.sub(FIGURE_PATTERN, "", result) == original
    assert Counter(re.findall(r'<a href="img/([^"]+)"', result)) == Counter(records.keys())
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prepare", action="store_true", help="build image derivatives without editing chapter prose")
    args = parser.parse_args()
    records = manifest()
    assert set(records) == {file.name for file in IMG.glob("*.jpg")}
    scanned = [name for _, _, names in PLACEMENTS for name in names if name != DRAWING]
    assert Counter(scanned) == Counter(records.keys())
    make_images(records)
    if not args.prepare:
        chapter = MANUSCRIPT.read_text(encoding="utf-8")
        result = place(chapter, records)
        if result != chapter:
            MANUSCRIPT.write_text(result, encoding="utf-8", newline="\n")
    print(f"{len(records)} manifest images, one reconstruction, {len(PLACEMENTS)} placements: PASS")


if __name__ == "__main__":
    main()
