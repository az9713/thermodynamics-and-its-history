"""Place the source images and drawn figures in Chapter 29, with the Chapter 28 placement code."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_spec = spec_from_file_location("figure_engine", _path)
engine = module_from_spec(_spec)
_spec.loader.exec_module(engine)

engine.CHAPTER = _path.parents[2] / "ch29"
engine.NUMBER = 29

# Reader captions for manifest images.
engine.CAPTIONS = {
    "vanthoff-ostwald-1905.jpg": 'Van ’t Hoff with Wilhelm Ostwald, photogravure published in the *Zeitschrift für physikalische Chemie* in 1905.',
    "vanthoff-gentz-1905.jpg": 'Van ’t Hoff, drawing by Ismaël Gentz, April 1905.',
    "amsterdam-groenburgwal-pre1900.jpg": 'The Groenburgwal canal in Amsterdam on a postcard from before 1900. It shows the city, not the laboratory.',
    "vanthoff-portrait-1899.jpg": 'Van ’t Hoff, heliogravure published in the *Zeitschrift für physikalische Chemie* in 1899.',
    "etudes-1884-title.jpg": 'Title page of *Études de dynamique chimique*, Amsterdam, 1884.',
    "etudes-1884-fig-I-p15.jpg": 'Fig. I of the *Études* (p. 15): the apparatus for titrating dibromosuccinic acid at 100 °C.',
    "etudes-1884-fig-XVIII-p89.jpg": 'Fig. XVIII of the *Études* (p. 89): the dilution apparatus for Reicher’s experiment.',
    "etudes-1884-p115-equation.jpg": 'Page 115 of the *Études*, with the relation between the two rate constants and temperature.',
    "deville-truchelut-1885.jpg": 'Henri Sainte-Claire Deville, engraving of 1885 after a portrait by Jean-Nicolas Truchelut. Van ’t Hoff uses the densities of Deville and Troost.',
    "thomsen-1884.jpg": 'Julius Thomsen, wood engraving by Hans Peter Hansen, 1884.',
    "berthelot-portrait.jpg": 'Marcellin Berthelot. Photographer and exact date unknown.',
    "etudes-1884-fig-XXVII-p197.jpg": 'Fig. XXVII of the *Études* (p. 197): the work of affinity against temperature, with the transition temperature P.',
    "pfeffer-hornung-1880s.jpg": "Carte de visite from the studio of W. Hornung, Tübingen. Wikimedia Commons identifies the sitter as Wilhelm Pfeffer.",
    "pfeffer-1877-title.jpg": 'Title page of Pfeffer’s *Osmotische Untersuchungen*, Leipzig, 1877.',
    "pfeffer-1877-fig1-p5.jpg": "Fig. 1 of Pfeffer’s book of 1877 (p. 5), about half natural size: the clay cell (z), the glass pieces (v and t) and the manometer (m).",
    "pfeffer-1877-fig5-p22.jpg": "Fig. 5 of Pfeffer’s book of 1877 (p. 22): the constant-temperature water bath with three manometers and the closed cell.",
    "svenska-1886-memoir-title.jpg": 'Title leaf of van ’t Hoff’s Stockholm memoir, printed in 1886.',
    "zpc-1887-p489-two-cylinders.jpg": 'Page 489 of the paper of 1887, with Fig. 4: the reversible cycle with two cylinders and a semipermeable wall.',
    "pfeffer-1877-sugar-table-tab12.jpg": 'Pfeffer’s Table 12 (p. 85), trials with a 1 per cent cane sugar solution. The pencil notes are a later reader’s.',
    "devries-schwartze-portrait.jpg": 'Hugo de Vries, oil painting by Thérèse Schwartze.',
    "raoult-zpc-1898.jpg": 'François-Marie Raoult, heliogravure published in the *Zeitschrift für physikalische Chemie* in 1898.',
    "arrhenius-1909.jpg": 'Svante Arrhenius, photogravure published in the *Zeitschrift für physikalische Chemie* in 1909.',
    "zpc-1887-p501-arrhenius.jpg": 'Page 501 of the paper of 1887, where van ’t Hoff reports Arrhenius’s letter on the splitting of molecules into ions.',
}

# Where each source image goes, inside the section that the manifest names.
# "### Heading": after that heading line. "<### Heading": before it. "@29.86": after that display equation.
# Every image needs an entry: the run fails without one.
engine.ANCHORS = {
    "vanthoff-ostwald-1905.jpg": '<### Starting quantities',
    "vanthoff-gentz-1905.jpg": '<### Starting quantities',
    "amsterdam-groenburgwal-pre1900.jpg": '<### Starting quantities',
    "vanthoff-portrait-1899.jpg": "<### Starting quantities",
    "etudes-1884-title.jpg": '<### Work',
    "etudes-1884-fig-I-p15.jpg": '#### A titration that counts molecules',
    "etudes-1884-fig-XVIII-p89.jpg": '#### Changing the volume: Reicher and bromine',
    "etudes-1884-p115-equation.jpg": '### Situation',
    "deville-truchelut-1885.jpg": '#### From a density to a fraction',
    "thomsen-1884.jpg": '### Situation',
    "berthelot-portrait.jpg": '### Situation',
    "etudes-1884-fig-XXVII-p197.jpg": "#### 10. The line and the point at 60 degrees",
    "pfeffer-hornung-1880s.jpg": '### Situation',
    "pfeffer-1877-title.jpg": '<### Work',
    "pfeffer-1877-fig1-p5.jpg": "#### 2. The wall and the reversible change",
    "pfeffer-1877-fig5-p22.jpg": "#### 5. The test against Pfeffer's temperatures",
    "svenska-1886-memoir-title.jpg": '#### 1. Two theorems about reversible cycles',
    "zpc-1887-p489-two-cylinders.jpg": '#### 8. The 1887 version: six strokes',
    "pfeffer-1877-sugar-table-tab12.jpg": '#### 2. What Pfeffer measured',
    "devries-schwartze-portrait.jpg": '#### 5. From sugar to other substances',
    "raoult-zpc-1898.jpg": '#### 8. What Raoult measured for vapour',
    "arrhenius-1909.jpg": '### Situation',
    "zpc-1887-p501-arrhenius.jpg": '### Work',
}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "timeline.svg": (0, "<### Starting quantities",
        "Vertical timeline from Pfeffer’s book of 1877 to Arrhenius’s paper of 1889.",
        "Modern reconstruction. The dated works and acts of this chapter. Entries known only to the year stand beside the middle of that year. Positions are to scale in time; the labels are spread to stay legible."),
    "two-rates.svg": (3, "<#### When no heat passes",
        "Two pairs of rate curves against temperature, one pair for each choice of a common factor h(T). The logarithm of their ratio is the same curve for both choices.",
        "Modern reconstruction with illustrative functions, not data. Two different common factors h(T) give different forward and backward rate constants and the same ratio K(T), here the N₂O₄ curve with q = 12,900 calories."),
    "n2o4.svg": (3, "#### The comparison",
        "ln K against 1000/T for dinitrogen tetroxide: two points from vapour densities, the line through them, and a slightly flatter line from calorimetry.",
        "Modern reconstruction. ln K (mol/L) from Deville and Troost’s densities 2.65 at 26.7 °C and 1.65 at 111.3 °C, with the slope −q/R and R = 2 cal/(mol K) as in the print. The line through both points gives q near 12,900 calories; Berthelot and Ogier’s heats give near 12,500. No uncertainties are known for either."),
    "hydrate-work.svg": (5, "<#### 11. Sulphur and pressure",
        "Work of the hydrate exchange against temperature, crossing zero at 50.4 degrees Celsius, from vapour tensions and from the straight-line formula.",
        "Modern reconstruction of van ’t Hoff’s numbers. Work 2T ln(S″/S′) from the tensions at 40.2, 50.4 and 60 °C, and the line q(1 − T/P) with q = 2860 and P = 323.4 K. The two agree in sign; at 60 °C they differ by about 39 calories."),
    "two-cylinders.svg": (6, "<#### 9. The modern derivation from the solvent",
        "Scheme of the reversible cycle with two cylinders, and a pressure–volume plot in which the gas work and the solution work are two equal areas.",
        "Modern reconstruction of the two-cylinder cycle. Gas and solution at two concentrations in Henry’s ratio. Releasing and redissolving at fixed concentration cancel; the gas expansion and the removal of water must then give equal work, so pressure times volume is the same for the gas and for the dissolved gas, and both lie on one curve. Illustrative values: expansion factor 2, solution volume 2.5 times the gas volume."),
    "pfeffer-sugar.svg": (7, "<#### 4. The table of $i$ in the French texts",
        "Pfeffer’s seven osmotic pressures of 1 per cent cane sugar solution against temperature, beside the gas-law line.",
        "Modern reconstruction. Pfeffer’s seven readings (cm of mercury divided by 76) and the gas-law line for the same number of molecules, computed from 1 g sugar in 100.6 cm³ and hydrogen at 0.08956 g per litre. No uncertainties are known."),
    "seven-comparisons.svg": (8, "<### Consequence",
        "Coefficients computed from the i values for six of the seven comparisons, beside the coefficients found or, in cases 1 and 3, the coefficient of Guldberg and Waage’s formula, and the near-constant quantities of Ostwald’s zinc sulphide runs.",
        "Modern reconstruction of the seven comparisons of 1887 (pp. 505–508). Above: coefficient computed from the i values beside the one found. Cases 1 and 3 compare with the coefficient of Guldberg and Waage’s formula, not with a measurement. Below: case 4, where the test is that a quantity stays constant on dilution."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
