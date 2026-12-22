"""Place the source images and drawn figures in Chapter 32, with the Chapter 28 placement code."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_spec = spec_from_file_location("figure_engine", _path)
engine = module_from_spec(_spec)
_spec.loader.exec_module(engine)

engine.CHAPTER = _path.parents[2] / "ch32"
engine.NUMBER = 32

# Reader captions for manifest images.
engine.CAPTIONS = {
    "rayleigh-self-portrait-1870.jpg": "J. W. Strutt, later Lord Rayleigh, in 1870. The printed caption says that he took the photograph himself by the wet collodion process. From R. J. Strutt’s life of 1924.",
    "rayleigh-john-james-terling-conservatory-1865.jpg": "The conservatory at Terling Place, about 1865. The printed caption names John James, Lord Rayleigh, who was J. W. Strutt’s father, and Charles Richardson, and says that J. W. Strutt took the photograph by the wet collodion process.",
    "rayleigh-1893-globe-p139.jpg": "Page 139 of the *Proceedings of the Royal Society*, 1893: the working globe in its cooling vessel, joined to the pump and the manometer. The dummy globe is not drawn.",
    "rayleigh-1893-manometer-p136.jpg": "Page 136 of the same paper: the mercury manometer with the iron rod that fixes the pressure of the filling.",
    "rayleigh-burne-jones-1921.jpg": "Lord Rayleigh at a bench with flasks and test tubes. Painting by Philip Burne-Jones, 1921, made after Rayleigh’s death.",
    "nature-1892-p512-rayleigh-letter.jpg": "The letter “Density of Nitrogen” in *Nature*, 29 September 1892, pp. 512–513, dated Terling Place, 24 September. Two columns are joined here.",
    "rayleigh-1894-two-nitrogens-p343.jpg": "From page 343 of the *Proceedings*, 1894: the weights of nitrogen from compounds, near 2·299 g, above the weights of nitrogen from air, near 2·310 g.",
    "ramsay-tilden-1918-frontispiece.jpg": "William Ramsay, the frontispiece of Tilden’s *Sir William Ramsay*, 1918, made from a portrait photographed by permission of the Chemical Society. Tilden’s list of illustrations calls it “Sir William Ramsay when President of the Chemical Society”, an office that the same book dates to 1907–9, so the portrait is later than 1894. The book does not name the photographer. Wikimedia Commons credits what looks like the same photograph to the firm Elliott & Fry.",
    "cavendish-1785-plate.jpg": "Cavendish’s plate of 1785: the bent tube between two glasses of mercury (Fig. 1) and the tubes for filling it (Figs. 2 and 3).",
    "argon-1895-title-p187.jpg": "First page of the argon paper in the *Philosophical Transactions*: received and read on 31 January 1895, with the two sets of weights of nitrogen.",
    "argon-1895-fig1-sparks-p198.jpg": "Fig. 1 of the argon paper: an inverted test tube of gas over alkali, with two wires for the sparks.",
    "argon-1895-fig2-magnesium-p200.jpg": "Fig. 2: the first magnesium apparatus, with furnaces, drying tubes, measuring vessel and gas holder.",
    "argon-1895-fig3-p202.jpg": "Fig. 3: a larger magnesium apparatus between two gas holders.",
    "argon-1895-fig4-p203.jpg": "Fig. 4: the altered apparatus that draws all the gas out of holder A.",
    "argon-1895-fig5-circulator-p212.jpg": "Fig. 5: the circulator, which drives the gas over hot magnesium again and again.",
    "argon-1895-fig6-flask-p216.jpg": "Fig. 6: a large flask with electrodes over a jar of alkali, for sparks in oxygen.",
    "argon-1895-fig7-large-globe-p218.jpg": "Fig. 7: the six-liter globe, inclined, with cooled electrodes and soda solution.",
    "argon-1895-fig8-boiler-p226.jpg": "Fig. 8: a boiler made from an old oil can, to drive the gases out of water.",
    "crookes-1895-argon-spectra-plate3.jpg": "Crookes’s plate of 1895: the “blue” and “red” line spectra of argon side by side on a scale of wavelengths.",
    "argon-1895-sound-p229.jpg": "Page 229 of the argon paper: the sound tube described in words, the formula, and the check on air, carbon dioxide and hydrogen.",
    "nature-1895-p356-discussion.jpg": "*Nature*, 7 February 1895, p. 356: the report of the discussion of 31 January, with the remarks of Armstrong, Rücker, Roberts Austen, Rayleigh and Kelvin.",
    "argon-1895-sound-table-p239.jpg": "From page 239 of the argon paper: the table of the sound runs on argon, with the ratios 1·644, 1·641, 1·629 and 1·659.",
    "kelvin-rayleigh-terling-laboratory-1900.jpg": "Kelvin and Rayleigh in the laboratory at Terling, July 1900. Photograph by A. G. Webster.",
    "ramsay-gases-1896-title.jpg": "Title page of Ramsay’s *The Gases of the Atmosphere*, London, 1896.",
    "ramsay-1895-helium-group-p88.jpg": "Page 88 of the *Proceedings*, 1895: Ramsay places helium with argon in one group and tries the weight 20 for argon; the next page tries 40 and leaves the choice open.",
    "ramsay-1895-helium-p83-apparatus.jpg": "Ramsay’s woodcut of 1895: the flask A with the mineral, the funnel B and the gas holder C.",
    "ramsay-1895-helium-argon-lines-p87.jpg": "Page 87 of the same paper: a table that compares the spectral lines of helium and argon.",
    "nature-1897-p380-ramsay-undiscovered-gas.jpg": "*Nature*, 19 August 1897, p. 380: Ramsay’s address predicts an element of atomic weight 20 and names Travers as a helper.",
    "rayleigh-1905-apparatus-fig1-p354.jpg": "Rayleigh’s apparatus of 1905: two mercury manometers and two large bulbs, to test Boyle’s law between one atmosphere and half an atmosphere.",
    "ramsay-ward-vanity-fair-1908.jpg": "“Chemistry”: Ramsay points at the column of the new gases in a periodic table (the pointer hides the 1 of 128). Caricature by Leslie Ward (“Spy”), *Vanity Fair*, 2 December 1908.",
}

# Where each source image goes, inside the section that the manifest names.
# "### Heading": after that heading line. "<### Heading": before it.
engine.ANCHORS = {
    "rayleigh-self-portrait-1870.jpg": "### Situation",
    "rayleigh-john-james-terling-conservatory-1865.jpg": "<### Work",
    "rayleigh-1893-globe-p139.jpg": "#### 1. A globe and its dummy",
    "rayleigh-1893-manometer-p136.jpg": "#### 2. A fixed temperature and a fixed pressure",
    "rayleigh-burne-jones-1921.jpg": "#### 2. A fixed temperature and a fixed pressure",
    "ramsay-tilden-1918-frontispiece.jpg": "#### 2. London: hot magnesium",
    "nature-1892-p512-rayleigh-letter.jpg": "#### 5. Three explanations in the letter",
    "rayleigh-1894-two-nitrogens-p343.jpg": "#### 3. Chemical sources and atmospheric ways",
    "cavendish-1785-plate.jpg": "#### 3. Terling: the electric spark",
    "argon-1895-title-p187.jpg": "### Situation",
    "argon-1895-fig1-sparks-p198.jpg": "#### 3. Sparks and oxygen",
    "argon-1895-fig2-magnesium-p200.jpg": "#### 2. Hot magnesium, on a larger scale",
    "argon-1895-fig3-p202.jpg": "#### 2. Hot magnesium, on a larger scale",
    "argon-1895-fig4-p203.jpg": "#### 2. Hot magnesium, on a larger scale",
    "argon-1895-fig5-circulator-p212.jpg": "#### 2. Hot magnesium, on a larger scale",
    "argon-1895-fig6-flask-p216.jpg": "#### 3. Sparks and oxygen",
    "argon-1895-fig7-large-globe-p218.jpg": "#### 3. Sparks and oxygen",
    "argon-1895-fig8-boiler-p226.jpg": "#### 5. Controls, water, reagents and the spectrum",
    "crookes-1895-argon-spectra-plate3.jpg": "#### 5. Controls, water, reagents and the spectrum",
    "argon-1895-sound-p229.jpg": "#### 2. The tubes and the controls",
    "nature-1895-p356-discussion.jpg": "#### 7. The discussion of 31 January",
    "argon-1895-sound-table-p239.jpg": "#### 8. February and March",
    "kelvin-rayleigh-terling-laboratory-1900.jpg": "<### Consequence",
    "ramsay-gases-1896-title.jpg": "### Situation",
    "ramsay-1895-helium-group-p88.jpg": "#### 9. What Ramsay said in 1895",
    "ramsay-1895-helium-p83-apparatus.jpg": "#### 1. A mineral and a yellow line",
    "ramsay-1895-helium-argon-lines-p87.jpg": "#### 1. A mineral and a yellow line",
    "nature-1897-p380-ramsay-undiscovered-gas.jpg": "#### 4. A place by differences",
    "rayleigh-1905-apparatus-fig1-p354.jpg": "#### 3. Densities at half an atmosphere",
    "ramsay-ward-vanity-fair-1908.jpg": "#### 8. Lithium, and the later lives",
}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "pressure-limit.svg": (8, "#### 4. The limit",
        "Two panels of apparent molecular weight against pressure. Above, carbon dioxide and nitrous oxide fall from about 44.27 at one atmosphere to 44.01 and 44.00 at zero. Below, nitrogen rises from 28.005 to 28.016 and carbonic oxide from 28.000 to 28.003.",
        "Modern reconstruction of Rayleigh’s reduction of 1905. Each curve is ρRT/p relative to oxygen as 32, taking pv as a straight line in p. Filled marks: the values at one atmosphere. Open marks: the limit at very small pressure, labeled with the values that Rayleigh printed. The coefficients come from measurements between half and one atmosphere; the part below is carried on by the assumption of the line."),
    "globe-dummy.svg": (1, "#### 1. A globe and its dummy",
        "A balance with a working globe and a dummy globe of the same outside volume, drawn twice: exhausted with more added weights, and full of gas with fewer. Arrows show equal lift of the air on both globes.",
        "Modern reconstruction, a schematic, not to scale. The lift of the outside air on the two globes is equal and cancels. The added weights hang on the side of the working globe; the full globe needs fewer. One term stays: the exhausted globe shrinks."),
    "two-nitrogens.svg": (2, "#### 6. What the scatter can say",
        "Dot plot of weights of one globe of nitrogen. All weights from air lie near 2.310 g; all weights from compounds lie between 2.298 and 2.302 g. The two means differ by 11.1 mg.",
        "Modern plot of Rayleigh’s printed weights of 1892 to 1895, in grams for one globe without the correction of 0·0006 g. Circles: nitrogen from air. Squares: nitrogen from compounds. Dashed and dotted lines: the two means. Points that lie close together overlap. The runs with electrified gas are left out."),
    "one-equation.svg": (3, "#### 4. What one part in 120 allows",
        "A falling curve of the share of the unknown gas against its density. Marked points: 24 May, the London bound of 4 August, the Terling residue of 6 August, Cavendish’s bound and the later density 19.9.",
        "Modern reconstruction. The share of 3.4 percent on 24 May is this book’s number; Ramsay estimated 3 percent. One weighing fixes only the product a(D − 1) = 0.0049, where D is the density in units of that of chemical nitrogen. London’s density is a lower bound, so the share is bounded from above. The Terling point takes the whole residue for the unknown gas. Cavendish’s bound rests on the premise that the bubble held all of it."),
    "pipe-enrichment.svg": (4, "#### 1. Tobacco pipes",
        "A falling curve of the excess weight against the fraction of nitrogen left in the pipe, from 9.9 mg at 0.019 to zero at 1. Six measured excesses between 1.4 and 4.9 mg stand at the margin, with means of 2.62 and 3.475 mg as lines.",
        "Modern reconstruction. The curve is this book’s computation for ideal porous walls. The six points are the printed excesses of 1894 (circles: twelve pipes; squares: eight in series). The fraction left was not measured in the runs, so the points stand at the margin and not on the curve."),
    "sound-column.svg": (5, "#### 1. From two lengths to a ratio",
        "Two standing waves in a tube, drawn to scale over 100 mm. In air the nodes are 19.60 mm apart, in argon 18.08 mm.",
        "Modern reconstruction of the standing waves in the narrow tube. Dust gathers at intervals of half a wavelength. Air: 19·60 mm. Argon: 18·08 mm, the mean of five readings. The height of the loops is not data."),
    "gamma-share.svg": (5, "#### 6. Pairs among single atoms",
        "Above, a straight line of the ratio of specific heats against the share of heat in translation, with air low and five argon values near the top. Below, the ratio against the share of rigid pairs, falling from 5/3, with the five argon values from 1.7 to 14 percent.",
        "Modern reconstruction. Above: Clausius’s relation between the ratio and the share of heat in translation; the air value is assumed, not measured here. Below: the share of rigid pairs among single atoms that corresponds to each argon ratio. The points lie on the curve by construction; only the ratios are measured."),
    "argon-window.svg": (6, "#### 5. A share of pairs and the atomic weight",
        "The atomic weight that follows from density 19.900 falls from 39.8 as the share of pairs grows. It lies between chlorine and potassium for shares from 1.8 to 12.1 percent.",
        "Modern reconstruction. If the gas is single atoms with a share of pairs of the same element, the atomic weight is 2 × 19.900 / (1 + share). The weights of chlorine and potassium are those printed in the argon paper; that of calcium, 40·1, is from Ramsay’s table of 1898."),
    "group-places.svg": (7, "#### 9. A group, on a condition",
        "Three rows on a scale of atomic weight: halogens, the five new gases and the alkali metals. Neon, krypton and xenon stand between a halogen and an alkali metal. Argon at 40 stands above potassium at 39, not between chlorine and potassium. The plot shows no halogen lighter than helium.",
        "Modern plot of the printed atomic weights. The five gases are taken as one atom in each molecule. The memoir’s table puts hydrogen in the halogen row, in the place beside helium; the plot shows no halogen lighter than helium. Argon, at 40, stands above potassium, at 39."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
