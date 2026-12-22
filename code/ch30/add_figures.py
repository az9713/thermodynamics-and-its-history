"""Place the source images and drawn figures in Chapter 30, with the Chapter 28 placement code."""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

_path = Path(__file__).resolve().parents[1] / "ch28" / "add_figures.py"
_spec = spec_from_file_location("figure_engine", _path)
engine = module_from_spec(_spec)
_spec.loader.exec_module(engine)

engine.CHAPTER = _path.parents[2] / "ch30"
engine.NUMBER = 30

# Manifest rows that write "same item, leaf n" or a bare item name carry no link: supply the item.
_ITEMS = {
    "arrhenius-1884-plate.jpg": "recherchessurla00arrhgoog",
    "zpc-1887-p634-table.jpg": "sim_zeitschrift_physikalische_chemie_1887_1",
    "zpc-1887-p577-planck.jpg": "sim_zeitschrift_physikalische_chemie_1887_1",
    "zpc-1888-p278-ostwald-table.jpg": "sim_zeitschrift_physikalische_chemie_1888_2",
    "zpc-1888-p627-nernst-table3.jpg": "sim_zeitschrift_physikalische_chemie_1888_2",
    "nernst-dissertation-1887-figures.jpg": "IA41549819_0210",
    "zpc-1889-p157-nernst-cell.jpg": "sim_zeitschrift_physikalische_chemie_1889_4",
    "zpc-1889-p227-arrhenius-hood.jpg": "sim_zeitschrift_physikalische_chemie_1889_4",
    "zpc-1892-p636-planck.jpg": "sim_zeitschrift_physikalische_chemie_1892_9",
}


class _Links:
    pattern = engine.LINK

    def findall(self, line):
        found = self.pattern.findall(line)
        item = _ITEMS.get(line.strip("| ").split(" ")[0])
        return found or ([("Internet Archive, " + item, "https://archive.org/details/" + item)] if item else [])


engine.LINK = _Links()

# Reader captions for manifest images.
engine.CAPTIONS = {
    "arrhenius-dahllof-1895.jpg": 'Seated man with a paper on the knee, photograph by the Dahllöf studio, Stockholm, about 1895. The library that holds it names the sitter “Svante Arctenius”. Wikimedia Commons files the picture under Svante Arrhenius, and this book has no other ground for the name.',
    "arrhenius-1884-memoir-title.jpg": 'Title of the first part of Arrhenius’s memoir, presented on 6 June 1883 and printed in Stockholm in 1884.',
    "arrhenius-1884-plate.jpg": 'Plate of the first part of the memoir: the circuit of the measurement (Fig. 2), a contact piece (Fig. 3), the resistance cell in its tube (Fig. 4) and small diagrams of circular currents (Fig. 5). Fig. 1 is missing from this scan; its space is blank.',
    "cleve-wilhelmson-1905.jpg": 'P. T. Cleve, painting by Carl Wilhelmson, 1905.',
    "kohlrausch-patzig-1875.jpg": 'Friedrich Kohlrausch, photograph by Otto Patzig, Würzburg, about 1875.',
    "zpc-1887-p633-i-formula.jpg": 'Page 633 of the paper of 1887, with the coefficient of activity and the formula that gives $i$ from it.',
    "wurzburg-kohlrausch-group-1887.jpg": 'Seven men around an instrument, February 1887, Würzburg; the photographer is unknown. Wikimedia Commons describes them as Friedrich Kohlrausch with doctoral students and co-workers, and names Arrhenius third and Nernst fourth among the four standing, counted from the left. The names rest on that description; the picture itself has none.',
    "zpc-1887-p634-table.jpg": 'Page 634, the first page of the table: non-conductors, bases and acids, with the split fraction and both values of $i$.',
    "planck-duhrkoop-1910.jpg": 'Max Planck, photograph by Rudolf Dührkoop, about 1910.',
    "annalen-1887-p503-planck-footnote3.jpg": 'Page 503 of the *Annalen* of 1887: the end of Planck’s paper, dated Kiel, July 1887, with footnote 3, which cites Arrhenius.',
    "zpc-1887-p577-planck.jpg": 'Page 577, the opening of Planck’s paper on the molecular constitution of dilute solutions, 1887.',
    "zpc-1888-p271-siphon.jpg": 'Page 271 of Ostwald’s paper of 1888: two vessels joined by a siphon, in a thought experiment.',
    "zpc-1888-p278-ostwald-table.jpg": 'Page 278 of Ostwald’s paper of 1888: the dilution law and the table for acetic acid.',
    "leipzig-agricultural-institute-1880.jpg": 'The agricultural institute in Leipzig, Brüderstrasse 34, wood engraving in *Die Gartenlaube*, 1880. Physical chemistry was housed there from 1887, after the date of the engraving.',
    "leipzig-institute-floor-plans-1892.jpg": 'Ground floor and upper floor of the same building, from *Leipzig und seine Bauten*, 1892. That work, p. 191, assigns the ground-floor rooms to physical chemistry.',
    "nernst-perscheid-1906.jpg": 'Walther Nernst, photograph by Nicola Perscheid, 1906.',
    "nernst-dissertation-1887-title.jpg": 'Title page of Nernst’s Würzburg doctoral dissertation, printed in Leipzig in 1887.',
    "nernst-dissertation-1887-figures.jpg": 'Plate of the dissertation, Figs. 1 to 3: the circuit, the magnet poles and the metal plate.',
    "zpc-1888-p627-nernst-table3.jpg": 'Page 627 of Nernst’s paper of 1888: the first part of Table 3, observed and theoretical diffusion coefficients.',
    "sitzungsberichte-1889-p83-nernst.jpg": 'Page 83 of the Berlin Academy’s *Sitzungsberichte*, 1889: the opening of Nernst’s paper, presented by Helmholtz on 17 January.',
    "zpc-1889-p157-nernst-cell.jpg": 'Page 157 of Nernst’s paper of 1889, woodcut Fig. 2: two pairs of tubes joined by capillary siphons, with the vessels A and B of the concentration cell.',
    "zpc-1889-p161-tab5.jpg": 'Page 161 of Nernst’s paper of 1889, Tab. V: observed and calculated electromotive forces.',
    "philmag-1885-p326-hood-curves.jpg": 'Page 326 of the *Philosophical Magazine*, 1885: John J. Hood’s curves for the oxidation of ferrous sulfate at different temperatures, and Table I.',
    "zpc-1889-p227-arrhenius-hood.jpg": 'Page 227 of Arrhenius’s paper of 1889: formula (1), with Hood’s measurements compared with it.',
    "zpc-1892-p330-arrhenius.jpg": 'Page 330 of the *Zeitschrift* of 1892: Arrhenius’s objection to Planck’s proof.',
    "zpc-1892-p636-planck.jpg": 'Page 636 of the same volume: Planck’s reply.',
    "arrhenius-bergh-1911.jpg": 'Svante Arrhenius, painting by Richard Bergh, 1911.',
}

# Where each source image goes, inside the section that the manifest names.
# "### Heading": after that heading line. "<### Heading": before it.
# Every image needs an entry: the run fails without one.
engine.ANCHORS = {
    "arrhenius-dahllof-1895.jpg": "### Situation",
    "cleve-wilhelmson-1905.jpg": "<### Work",
    "arrhenius-1884-memoir-title.jpg": "#### 3. A method for very dilute solutions",
    "arrhenius-1884-plate.jpg": "#### 4. The conclusion of Part 1: complexes that break",
    "kohlrausch-patzig-1875.jpg": "#### 7. The hypothesis of Williamson and Clausius",
    "wurzburg-kohlrausch-group-1887.jpg": "### Situation",
    "zpc-1887-p633-i-formula.jpg": "#### 3. A fraction and a formula",
    "zpc-1887-p634-table.jpg": "#### 2. The table",
    "zpc-1887-p577-planck.jpg": "#### 6. The paper of October: numbers",
    "planck-duhrkoop-1910.jpg": "### Situation",
    "annalen-1887-p503-planck-footnote3.jpg": "#### 5. Planck's freezing point, and the count",
    "leipzig-agricultural-institute-1880.jpg": "### Situation",
    "leipzig-institute-floor-plans-1892.jpg": "<### Work",
    "zpc-1888-p278-ostwald-table.jpg": "#### 5. The tables of April",
    "zpc-1888-p271-siphon.jpg": "#### 10. April: the potassium atoms and the siphon",
    "nernst-perscheid-1906.jpg": "### Situation",
    "nernst-dissertation-1887-title.jpg": "<### Work",
    "nernst-dissertation-1887-figures.jpg": "#### 1. A force on a dissolved substance",
    "zpc-1888-p627-nernst-table3.jpg": "#### 6. Twenty salts",
    "sitzungsberichte-1889-p83-nernst.jpg": "### Situation",
    "zpc-1889-p157-nernst-cell.jpg": "#### 1. The cell, and what is assumed",
    "zpc-1889-p161-tab5.jpg": "#### 6. The measurements",
    "philmag-1885-p326-hood-curves.jpg": "#### Nineteen temperatures",
    "zpc-1889-p227-arrhenius-hood.jpg": "#### One formula for eight tables",
    "zpc-1892-p330-arrhenius.jpg": "#### Stockholm and Berlin, 1892",
    "zpc-1892-p636-planck.jpg": "<#### What each kind of evidence supports",
    "arrhenius-bergh-1911.jpg": "#### What each kind of evidence supports",
}

# name: (section, anchor, alternative text, caption)
engine.DRAWN = {
    "transport-cell.svg": (1, "#### 2. What Hittorf's experiment measures",
        "A vessel in three parts with silver electrodes. Silver ions cross each boundary toward the cathode and nitrate ions toward the anode. The salt falls at the cathode, is unchanged in the middle and rises at the anode.",
        "Modern reconstruction. Transport of ions in silver nitrate between silver electrodes, for one mole of charge. The shares 0.474 for silver and 0.526 for nitrate are this book’s mean of five values that Hittorf measured in 1853 on dilute solutions, subtracted from 1 for nitrate. No uncertainty is printed."),
    "two-columns.svg": (3, "#### 3. How close the columns come",
        "Scatter plot of i from freezing points against i from conductivity for 86 substances, with the line on which the two values are equal. Most points lie near the line; phosphoric acid and hydrofluosilicic acid lie far above it.",
        "Modern reconstruction. The two columns of 1887 for the 86 substances that have both values, out of 90 listed. On the line the two methods agree. No uncertainties are printed."),
    "dilution-law.svg": (5, "#### 3. One split fraction for each concentration",
        "Three curves of the split fraction against concentration on a logarithmic scale, with measured points on each. The fraction rises on dilution, and the curve with the larger constant lies higher.",
        "Modern reconstruction. The dilution law for three acids, each with the mean of Ostwald’s printed constants of 1888, converted to mol/L. Points are the fractions that Ostwald prints. The lines are not an independent test: each constant comes from the same readings."),
    "two-ions.svg": (6, "#### 4. Two ions, one speed",
        "Arrows for the speeds of hydrogen and chloride ions. Alone, under the same force, hydrogen is five times as fast. Together, without current, both move at one speed between the two.",
        "Modern reconstruction for hydrochloric acid, with the mobilities 315 and 63 of 1888 in the unit of that paper. The arrows are to scale. The electric field that the difference of speeds builds up gives both ions the speed 2·315·63/(315 + 63) = 105."),
    "cell-voltages.svg": (7, "#### 4. Adding the three voltages",
        "Scheme of a cell with two equal electrodes and two solutions, marked with three voltages, and bars of the electrode part, the junction and their sum for a silver cell and a calomel cell.",
        "Modern reconstruction. Computed voltages at 18 °C: a silver cell with silver nitrate 0.1 and 0.01 mol/L and a nitrate transport number 0.527, and a calomel cell with hydrochloric acid in the ratio 10 to 1 and the mobilities of 1889. The two electrode voltages are shown only as their sum, which does not contain the unknown solution tension. The junction has the sign of the electrode part in both cells and adds 3.1 and 38.6 mV to it."),
    "rate-temperature.svg": (8, "#### How much the fits test",
        "Three graphs against 1000 over T. Hood's nineteen rate values lie near a straight line. A second set, sodium chloroacetate, lies near a straight line too, but its distances from the line are positive at both ends and negative in the middle.",
        "Modern reconstruction. Above: Hood’s 19 values of 1885, the formula of 1889 with A = 7695 K, and Hood’s own rule of a factor 1.093 per degree. Middle and below: the sodium chloroacetate set from the paper of 1889 with its least-squares straight line, and the distance of each point from the line. The points lie above the line at both ends and below it between them. The observers print no uncertainties."),
}

engine.PLACEMENTS = engine.placements()
globals().update({name: value for name, value in vars(engine).items() if not name.startswith("__")})

if __name__ == "__main__":
    engine.main()
