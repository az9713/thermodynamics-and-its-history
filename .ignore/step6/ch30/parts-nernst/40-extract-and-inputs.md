## C. The earliest printing found of the cell theory: the Berlin Academy extract (January–February 1889)

Step 5 does not have this item. It is the earlier print of the e.m.f. theory.

- W. Nernst, "Zur Theorie umkehrbarer galvanischer Elemente", Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin 1889, pp. 83–95. "(Vorgelegt von Hrn. von Helmholtz am 17. Januar [s. oben S. 13].)" (p. 83, IMG, leaf 105). The issue with the Gesammtsitzung of 7 February ends on p. 95 "Ausgegeben am 14. Februar." (IMG, leaf 117).
- The minute (p. 13, IMG, leaf 33): 17 January, Gesammtsitzung, item 2: "Hr. von Helmholtz legte vor eine Abhandlung von Hrn. Dr. Nernst in Leipzig zur Theorie umkehrbarer galvanischer Elemente."
- Scan: https://archive.org/details/sitzungsberichte1889deut (leaf = page + 22 at pp. 83–95; p. 13 = leaf 33). Access: pp. 13, 83, 89, 95 IMG; other pages OCR.
- Content (page numbers from the OCR running heads): junction potential by reversible work, eqs. (1)–(3), pp. 84–85; thermocell, eq. (4), pp. 85–86; "Lösungstension" and earliest printing found of "elektrolytische Lösungstension", pp. 86–88; electrode force eq. (5), p. 88; concentration cell eq. (6), p. 89; silver test against Miesler, p. 90; comparison with Helmholtz and the vapour-pressure law with factor 2, pp. 90–92; calomel chains, eq. (11), p. 93; first table of measured against computed (HCl, HBr, LiCl, KCl), p. 94; split into parts, p. 95.
- p. 83 (quote, IMG): "Gelegentlich von Betrachtungen, welche ich kürzlich, anknüpfend an die in neuester Zeit vornehmlich von Hrn. van 't Hoff und Hrn. Arrhenius ausgearbeitete Theorie der Lösungen, angestellt habe, um einen Einblick in die Mechanik der Hydrodiffusion zu gewinnen, scheint sich in einfacher Weise eine Anschauung dafür ergeben zu haben, wie eine Gattung elektromotorischer Kräfte in Wirksamkeit tritt."
- p. 89 (quote, IMG), on a value of P: "Wie ich mir von Hrn. Ostwald gütigst mitgetheilten, noch nicht publicirten Beobachtungen entnehme, ladet sich Zink in seinen Salzen (ZnSO₄, ZnCl₂, ZnBr₂) bei den Concentrationen 1/2, 1/20 und 1/200 normal negativ; daraus wäre zu schliessen, dass die elektrolytische Lösungstension des Zinks in Wasser noch erheblich grösser, als der osmotische Druck dieses Metalls in einer 1/2 normalen Zinksalzlösung, etwa 2—3 Atmosphaeren anzunehmen ist." Label: a lower bound only, from unpublished data of Ostwald. The ZPC memoir does not repeat this passage.
- p. 90: the formula is derived for very high dilution and binary univalent electrolytes; for ZnSO₄ the factor is halved.
- p. 95 (IMG): LiCl junction/electrode ratio "0.39fache" (recomputed 30/78 = 0.385).
- The four cells of p. 94 are rows of Tab. V of May (HCl 0.0710/0.0717; HBr 0.0932/0.0917; LiCl 0.0354/0.0336; KCl 0.0532/0.0542).

## D. Inputs from other persons

### D.1 Kohlrausch 1885 (opened)

F. Kohlrausch, "Ueber das Leitungsvermögen einiger Electrolyte in äusserst verdünnter wässeriger Lösung", Ann. Phys. Chem. (Wiedemann) 26 (1885) 161 ff. Scan https://archive.org/details/sim_annalen-der-physik_1885_26_10 (leaf = page − 161 on pp. 195–197 and 214).

- p. 214 (IMG, leaf 53): "Ich setze die Beweglichkeiten der Ionen" K 52, NH₄ 50, Na 32, Li 24, Ag 42, H 272, ½Ba 30, ½Mg 26, ½Zn 24; Cl 54, J 55, NO₃ 48, **ClO₃ 42**, C₂H₃O₂ 26, OH 143. The page gives them for the concentration m = 0,1, the largest dilution with known transport numbers: they are **not** limiting mobilities.
- Nernst p. 133 prints ClO₃ = **43** (checked on an enlarged crop) and then uses 42/(42+42) = 0.50. So 43 is a copying error of the 1889 print. Nernst's list adds Br 55, which p. 214 does not give.
- pp. 195–197 (IMG, leaves 34–36), Tab. IV, 10⁸ k/m, mercury units, at m = 0,01 and 0,1: KCl 1147, 1047; NH₄Cl 1142, 1035; NaCl 962, 865; LiCl 875, 775; AgNO₃ 1017, 886; HCl 3416, 3244; KOH 2124, 1986; NaOH 1870, 1700; KC₂H₃O₂ 879, 784.

Result (agent): with these values, linear interpolation in log m, and eq. (11), column V of Tab. V recomputes within 0.0003 V for 11 of 12 rows (script `numbers_1889.py`). The exception is NH₄OH (0.0161 against 0.0188; conductivity of ammonia changes steeply with m; bracketed row). The two conductivity ratios printed on pp. 144 and 156 (10·47/1·147; 8·86/1·017) are m·(k/m) from p. 195 exactly.
