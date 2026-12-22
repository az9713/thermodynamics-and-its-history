# Task `planck` of chapter 33 (read BRIEF-common.md and BRIEF-paper.md first, in this folder)

Report: `~/Downloads/my_history_book/.ignore/step6/ch33/ch33-planck.md`
Parts: `~/Downloads/my_history_book/.ignore/step6/ch33/parts-planck/`
Scripts: `~/Downloads/my_history_book/code/ch33/step6-checks/planck/`
Scratch: `~/AppData/Local/Temp/claude/s/ch33/planck/`
Ledger prefix: `L33-P` (`### L33-P01`, ...)
Result ids that you own: E:Planck:R3, E:Planck:R4

## Step 5 rows to test (copied word for word; each label is a claim of one agent)

Labels of step 5: [S] seen on the page image; [S-ocr] machine text only; [C] catalogue record; [R] recollection. **Each [R] and [S-ocr] item in these rows is a named job: verify it on the image or write "not found".**

- **E:Planck:R3** (EVIDENCE.md line 2112): R3 | from P5, pp. 479–480, § 26 | Two constants of the radiation entropy: a = 0.4818 × 10⁻¹⁰ sec·°C, b = 6.885 × 10⁻²⁷ erg·sec (b = the later h; a = the later h/k). With c and the gravitation constant f they give "natural units" of length, mass, time, temperature that keep their meaning "for all times and all cultures" | definition or model | Numeric values of the four units (p. 480): 4.13 × 10⁻³³ cm, 5.56 × 10⁻⁵ g, 1.38 × 10⁻⁴³ sec, 3.50 × 10³² °C; with c = 3.00 × 10¹⁰ cm/sec and f = 6.685 × 10⁻⁸ cm³/(g·sec²). b is derived from Wien's law, with Paschen's constant 14455 μm·°C and Kurlbaum's radiation constant | `[S]` pp. 479–480; the use of Kurlbaum's constant (p. 478) `[S-ocr]`
- **E:Planck:R4** (EVIDENCE.md line 2114): R4 | from P5 and P6 | Entropy of a resonator of frequency ν that gives Wien's law; P6: d²S/dU² = −const/U, and the claim that Wien's law is necessary | derivation | Planck withdraws the claim of necessity in P7 (`[S-ocr]`: P7 p. 202–203 refers to "Ann. d. Phys. 1, p. 730") | `[S-ocr]` for the withdrawal; formulas `[R]`

### The publications that the P numbers name

- **E:Planck P5** (EVIDENCE.md line 2090): P5 | 1899 (session of 18 May 1899); journal version 1900 | Über irreversible Strahlungsvorgänge. Fünfte Mittheilung (Schluss). [Parts 1–4: Sitzungsber. 1897 I 57–68; 1897 II 715–717; 1897 II 1122–1145; 1898 II 449–476] | Sitzungsberichte der Königl. Preuss. Akad. der Wiss. zu Berlin, 1899 (1. Halbband), 440–480. § 26 "Natürliche Maasseinheiten" pp. 479–480. Revised version: Ueber irreversible Strahlungsvorgänge, Annalen der Physik (4) 1, 69–122 (1900) | https://archive.org/details/sitzungsberichte1899deutsch | `[S]` for the 1899 text (pp. 440, 479, 480; session of 18 May, issued 1 June 1899); `[C]` BBAW for parts 1–4; `[C]` Crossref 10.1002/andp.19003060105 and `[S-ocr]` ADP-TOC-1 for the 1900 version
- **E:Planck P6** (EVIDENCE.md line 2092): P6 | 1900 | Entropie und Temperatur strahlender Wärme | Annalen der Physik (4) 1, 719–737 | no scan opened | title `[S-ocr]` ADP-TOC-1; pages `[C]` Crossref 10.1002/andp.19003060410

## Persons

Planck, Boltzmann (only the dispute of 1897 to 1898 on radiation), Wien and Paschen as inputs.

## Sources (checked links)

1. **Planck, "Ueber irreversible Strahlungsvorgaenge"**, Sitzungsber. Berlin, five communications (parts 1 to 4 were "not opened" in step 5; they are on archive.org):
   - 1: 1897 first half-year, pp. 57 to 68: `sitzungsberichte1897deutsch`, p. 57 = n74 (p. 58 = n75 IMG).
   - 2: 1897 second half-year, pp. 715 to 717: `sitzungsberichte1897deut`, p. 715 = about n38 (test).
   - 3: same volume, pp. 1122 to 1145: p. 1125 = n456 (IMG).
   - 4: 1898, pp. 449 to 476: `sitzungsberichte1898deut`, p. 449 = n14 (p. 450 = n15 IMG).
   - 5: session of 18 May 1899, pp. 440 to 480: `sitzungsberichte1899deutsch`, p. 440 = about n497; p. 480 = n537 (IMG).
2. **Boltzmann's three notes:** "Ueber irreversible Strahlungsvorgaenge I" (Berl. Ber. 1897, pp. 660 to 662; `sitzungsberichte1897deutsch`, about n689), "II" (1897, pp. 1016 to 1018; `sitzungsberichte1897deut`, about n347), "Ueber vermeintlich irreversible Strahlungsvorgaenge" (1898, pp. 182 to 187; the first half-year of 1898 was not found on archive.org: use Wissenschaftliche Abhandlungen 3 (1909), no. 127, scan `wissenschaftliche-abhandlungen`, step 5 saw no. 125 at leaf 634; label it reprint).
3. **Planck 1900**, "Ueber irreversible Strahlungsvorgaenge", Ann. d. Phys. (4) 1, pp. 69 to 122: `sim_annalen-der-physik_1900_1_1`, p. 69 = n81 (IMG).
4. **Planck 1900**, "Entropie und Temperatur strahlender Wärme", Ann. (4) 1, pp. 719 to 737: `sim_annalen-der-physik_1900_1_4`, p. 719 = n98 (IMG). Its second date and its pp. 730 ff. (the claim that Wien's law is necessary) are yours.

## Questions

1. The resonator: the damped oscillator in the radiation field, the relation between the mean resonator energy U and the radiation density u_nu (derive each step: Planck's route and an exact modern one with assumptions, including the time-average hypotheses). This relation is used by chapters 34 and 36: give it completely.
2. "Natural radiation": the definition, what it assumes, where it is stated first. It is the hypothesis of disorder.
3. The entropy of a resonator that gives Wien's law (R4): the formula as printed, the two constants a and b (R3), the derivation of d2S/dU2 = -const/U and the step that claims necessity. Name the exact gap of the claim.
4. The constants of 18 May 1899 (R3): recompute a = 0.4818e-10, b = 6.885e-27 and the four natural units from Paschen's (or Kurlbaum's) inputs on pp. 478 to 480. Step 5 left the use of Kurlbaum's constant on p. 478 as [S-ocr]: verify it.
5. The dispute: quote each of Boltzmann's three objections and each answer of Planck (step 5 did not see Planck's answers; they should be in communications 2 to 5). What did Planck change? A dispute in print in two directions is a tie only if the answers name Boltzmann.

## Step 5 material for this task (copied; claims of one agent: test each)

(EVIDENCE.md line 2623, word for word)

### Planck – Boltzmann: dispute on irreversible radiation processes
- Event: 1897–98, Berlin Academy. Boltzmann wrote three notes against Planck's conclusions from his resonator theory. Planck answered in his later communications.
- Class check: dispute in print in two directions. **Limit:** I saw Boltzmann's three notes. I did not see Planck's answers (Berlin Sitzungsberichte 1897–98; not found on archive.org).
- Source: L. Boltzmann, "Über irreversible Strahlungsvorgänge I" (Berl. Ber. 1897, S. 660–662); "II" (1897, S. 1016–1018); "Über vermeintlich irreversible Strahlungsvorgänge" (1898, S. 182–187); reprint in *Wissenschaftliche Abhandlungen*, Bd. 3 (1909), nos. 125–127. `[S]` https://archive.org/details/wissenschaftliche-abhandlungen
- Type: D.
- Quote (note I): "Den Konsequenzen aber, welche er daraus für die Erklärung oder schematische Darstellung irreversibler Vorgänge zieht, kann ich nicht beipflichten." Translation by the agent: "But I cannot agree with the consequences that he draws from this for the explanation or the schematic description of irreversible processes."
- Quote status: seen on the page of the source (compared with the page scan: leaf 634, first page of no. 125).
- Competing accounts: none found.

(EVIDENCE.md line 2228, word for word)

2. **Where k is first printed.**
   Usual: "Boltzmann's constant k comes from Boltzmann" or "from Planck 1901".
   Found: first in Planck, Verh. 2, p. 241 (14 December 1900): "a second constant of nature k = 1.346 × 10⁻¹⁶ erg/grad". Planck does not name it after Boltzmann there. `[S]`. That Boltzmann did not write a constant k: `[R]`.

(EVIDENCE.md line 2232, word for word)

3. **Where h is first printed, and the natural units.**
   Usual: "h appears in December 1900; Planck units are from 1900 or 1906."
   Found: the constant is first printed as b = 6.885 × 10⁻²⁷ erg·sec in the fifth communication (session of 18 May 1899, Sitzungsber. 1899, p. 479), with the natural units in § 26 (pp. 479–480). The letter h and the value 6.55 × 10⁻²⁷ are in the paper of 14 December 1900. `[S]`
