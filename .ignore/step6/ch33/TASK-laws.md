# Task `laws` of chapter 33 (read BRIEF-common.md and BRIEF-paper.md first, in this folder)

Report: `~/Downloads/my_history_book/.ignore/step6/ch33/ch33-laws.md`
Parts: `~/Downloads/my_history_book/.ignore/step6/ch33/parts-laws/`
Scripts: `~/Downloads/my_history_book/code/ch33/step6-checks/laws/`
Scratch: `~/AppData/Local/Temp/claude/s/ch33/laws/`
Ledger prefix: `L33-K` (`### L33-K01`, ...)
Result ids that you own: D:Boltzmann:R13

## Step 5 rows to test (copied word for word; each label is a claim of one agent)

Labels of step 5: [S] seen on the page image; [S-ocr] machine text only; [C] catalogue record; [R] recollection. **Each [R] and [S-ocr] item in these rows is a named job: verify it on the image or write "not found".**

- **D:Boltzmann:R13** (EVIDENCE.md line 4146): R13 | from P8 | Radiation in a cavity exerts the pressure f = ψ/3 (ψ = energy in unit volume), from Maxwell's pressure of radiation (Treatise II, Art. 792) for rays in all directions. Second law for a reversible process with the radiation in a cylinder with a piston: ψ(t)·dt + f(t)·dt = t·df(t) (t = absolute temperature; p. 294, page image compared). Result ψ = c·t⁴. | derivation | Boltzmann: the argument has "vielfach provisorischen Charakter". It needs Maxwell's radiation pressure (not measured before 1900 [R]) and that ψ depends on t only (Kirchhoff). It gives no value of c and no spectrum. | [S]

## Persons

Kirchhoff, Stefan, Bartoli, Boltzmann.

## Sources (checked links)

1. **Kirchhoff 1860**, "Ueber das Verhaeltniss zwischen dem Emissionsvermoegen und dem Absorptionsvermoegen der Koerper fuer Waerme und Licht", Annalen der Physik und Chemie 109 (whole series 185), pp. 275 to 301 (REC: DOI 10.1002/andp.18601850205). Scan `sim_annalen-der-physik_1860_109_2`, p. 275 = n82 (IMG). Also find Kirchhoff's note of 1859 in the Monatsberichte of the Berlin Academy and check which date the law has.
2. **Stefan 1879**, "Ueber die Beziehung zwischen der Waermestrahlung und der Temperatur", Sitzungsberichte Wien, math.-naturw. Classe, Abt. II, 79, pp. 391 to 428 (pages from recollection: confirm). Scan: Austrian Academy viewer, record `MN_2Abt_79_1879`; page 394 = canvas 400 (IMG), so test canvas = page + 6. Manifest `https://viewer.acdh.oeaw.ac.at/viewer/api/v1/records/MN_2Abt_79_1879/manifest/`; image URL from the manifest with `!400,400` changed to `!900,900`. Licence CC BY-SA 4.0: reading and quoting only, no figure.
3. **Boltzmann 1884**, "Ableitung des Stefan'schen Gesetzes, betreffend die Abhaengigkeit der Waermestrahlung von der Temperatur aus der electromagnetischen Lichttheorie", Wied. Ann. 22, pp. 291 to 294. Scan `sim_annalen-der-physik_1884_22_6`, p. 291 = n146 (IMG).
4. **Boltzmann 1884 on Bartoli**, "Ueber eine von Hrn. Bartoli entdeckte Beziehung der Waermestrahlung zum zweiten Hauptsatze", Wied. Ann. 22, issue 5. Scan `sim_annalen-der-physik_1884_22_5` (p. 31 = n30, IMG; find the first page of this paper in the issue).
5. **Bartoli**: "Sopra i movimenti prodotti dalla luce e dal calore" (Florence 1876) and "Il calorico raggiante e il secondo principio di termodinamica", Nuovo Cimento (3) 15, pp. 193 to 202 (REC: DOI 10.1007/bf02737234). No scan found on archive.org: search; else SEC or NO.

## Questions

1. What exactly does Kirchhoff prove, with which assumptions (perfectly black body, mirrors, plates), and where are the gaps? Give the chain for the statement that the cavity radiation depends on temperature and wavelength only. A modern proof needs which assumptions?
2. What data does Stefan use, who measured them, and how does he get the fourth power? Recompute his tables. Does he claim the law for a black body?
3. Bartoli's cycle: the thought experiment, what it gives (radiation must press), and what it does not give.
4. Boltzmann: each step from the pressure psi/3 to psi = c t^4. Check the equation on p. 294, the role of Maxwell's pressure, the assumption that psi depends on t only. Give the modern proof route with each assumption. What does he say of the "provisional character"?
5. Ties: Stefan and Boltzmann (teacher, institute; see chapters 23 and 24, `LEDGER.md` grep "Stefan"); Kirchhoff and Boltzmann; any letter Bartoli and Boltzmann. No tie from a citation.
