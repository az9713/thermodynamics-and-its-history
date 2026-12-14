"""Tables of the specific-heat pages of Cannizzaro's Sunto, as printed (Il Nuovo Cimento vol. 7, 1858, Italian pp. 339 to 346),
typed by the agent from the page images of the Google scan VQOrAAAAIAAJ (w=1400) and compared with the OCR of the translation of 1910
(`b21687158`). Every value is a string exactly as printed (decimal point for the print's decimal comma).
Rows: (label, p, c, pc, n, per_atom) with None where the print has no cell. 'p_print' keeps a printed weight that is wrong.
Table ids: H1 (p. 339), H2 (p. 339), H3b (p. 343), H4 (p. 344), H5 (p. 344), H6 (p. 346), H7 (p. 346)."""

# (label, p printed, c printed, p x c printed, n, per atom printed)
H1 = [  # p. 339, elements (the product is "calorici consumati dagli atomi per scaldarsi di 1 grado")
    ("Br solid", "80", "0.08432", "6.74560", None, None),
    ("I", "127", "0.05412", "6.87324", None, None),
    ("Hg solid", "200", "0.03241", "6.48200", None, None),
]
H2 = [  # p. 339, four compounds of mercury
    ("HgCl", "235.5", "0.05205", "12.257745", 2, "6.128872"),
    ("HgI", "327", "0.03949", "12.91323", 2, "6.45661"),
    ("HgCl2", "271", "0.06889", "18.66919", 3, "6.22306"),
    ("HgI2", "454", "0.04197", "19.05438", 3, "6.35146"),
]
H3B = [  # p. 343, two compounds of copper
    ("CuCl", "98.5", "0.13827", "13.619595", 2, "6.809797"),
    ("CuI", "190", "0.06869", "14.0511", 2, "7.0255"),
]
H4 = [  # p. 344, elements (the copper product is printed as the integer 6)
    ("Br solid", "80", "0.08432", "6.74560", None, None),
    ("I", "127", "0.05412", "6.87324", None, None),
    ("Hg solid", "200", "0.03241", "6.48200", None, None),
    ("Cu", "63", "0.09515", "6", None, None),
    ("K", "39", "0.169556", "6.612684", None, None),
    ("Na", "23", "0.2934", "6.7482", None, None),
    ("Ag", "108", "0.05701", "6.15708", None, None),
]
H5 = [  # p. 344, halides of K, Na, Ag; NaBr: the print has "10" for the weight (103 by the sum and the product)
    ("KCl", "74.5", "0.17295", "12.884775", 2, "6.442387"),
    ("NaCl", "58.5", "0.21401", "12.519585", 2, "6.259792"),
    ("AgCl", "143.5", "0.09109", "13.071415", 2, "6.535707"),
    ("KBr", "119", "0.11321", "13.47318", 2, "6.73659"),
    ("NaBr", "10", "0.13842", "14.25726", 2, "7.12863"),
    ("AgBr", "188", "0.07391", "13.89508", 2, "6.94754"),
    ("KI", "166", "0.08191", "13.59706", 2, "6.79853"),
    ("NaI", "150", "0.08684", "13.0260", 2, "6.5130"),
    ("AgI", "235", "0.06159", "14.47365", 2, "7.23682"),
]
H6 = [  # p. 346, elements; Ca, Mg, Ba: the weight only, no specific heat printed
    ("I", "127", "0.05412", "6.87324", None, None),
    ("Hg solid", "200", "0.03241", "6.48200", None, None),
    ("Cu", "63", "0.09515", "6", None, None),
    ("Zn", "66", "0.09555", "6.30630", None, None),
    ("Pb", "207", "0.0314", "6.4998", None, None),
    ("Fe", "56", "0.11379", "6.37224", None, None),
    ("Mn", "55", "0.1181", "6.4955", None, None),
    ("Sn", "117.6", "0.05623", "6.612648", None, None),
    ("Pt", "197", "0.03243", "6.38871", None, None),
    ("Ca", "40", None, None, None, None),
    ("Mg", "24", None, None, None, None),
    ("Ba", "137", None, None, None, None),
]
H7 = [  # p. 346, chlorides MCl2 and iodides; ZnCl2: the print has 134 for the weight (137 by the sum and the product)
    ("HgCl2", "271", "0.06889", "18.66919", 3, "6.22306"),
    ("ZnCl2", "134", "0.13618", "18.65666", 3, "6.21888"),
    ("SnCl2", "188.6", "0.10161", "19.163646", 3, "6.387882"),
    ("MnCl2", "126", "0.14255", "17.96130", 3, "5.98710"),
    ("PbCl2", "278", "0.06641", "18.46198", 3, "6.15399"),
    ("MgCl2", "95", "0.1946", "18.4870", 3, "6.1623"),
    ("CaCl2", "111", "0.1642", "18.2262", 3, "6.0754"),
    ("BaCl2", "208", "0.08957", "18.63056", 3, "6.21018"),
    ("HgI2", "454", "0.04197", "19.05438", 3, "6.35146"),
    ("PbI2", "461", "0.04267", "19.67087", 3, "6.55695"),
]
# p. 345: gold, "196,32 x 0,03244 = 6,3696208"
GOLD = ("Au", "196.32", "0.03244", "6.3696208")
# p. 342: the copper chlorides, composition by 100 and ratio of atomic weights (Cl 35.5 : Cu 63 and Cl2 71 : Cu 63)
H3A = [
    ("protocloruro di rame CuCl", "36.04", "63.96", "35.5", "63"),
    ("deutocloruro di rame CuCl2", "52.98", "47.02", "71", "63"),
]
# p. 341: weights of the molecules (the column "Num. esprimenti i pesi corrispond.")
P341 = {"H": "1", "H2": "2", "Cl": "35.5", "Cl2": "71", "Br": "80", "Br2": "160", "I": "127", "I2": "254",
        "Hg": "200", "HCl": "36.5", "HBr": "81", "HI": "128", "HgCl": "235.5", "HgBr": "280", "HgI": "327",
        "HgCl2": "271", "HgBr2": "360", "HgI2": "454"}
