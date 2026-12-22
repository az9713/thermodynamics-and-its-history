# Task `constants` of chapter 34 (read BRIEF-common.md and BRIEF-paper.md first, in this folder)

Report: `~/Downloads/my_history_book/.ignore/step6/ch34/ch34-constants.md`
Parts: `~/Downloads/my_history_book/.ignore/step6/ch34/parts-constants/`
Scripts: `~/Downloads/my_history_book/code/ch34/step6-checks/constants/`
Scratch: `~/AppData/Local/Temp/claude/s/ch34/constants/`
Ledger prefix: `L34-N` (`### L34-N01`, ...)
Result ids that you own: E:Planck:R7

## Step 5 rows to test (copied word for word; each label is a claim of one agent)

Labels of step 5: [S] seen on the page image; [S-ocr] machine text only; [C] catalogue record; [R] recollection. **Each [R] and [S-ocr] item in these rows is a named job: verify it on the image or write "not found".**

- **E:Planck:R7** (EVIDENCE.md line 2120): R7 | from P8, pp. 244–245; again P10 | From h and k: ratio (real molecule)/(gram-molecule) ω = 1.62 × 10⁻²⁴; 1/ω = 6.175 × 10²³ molecules in one gram-molecule; mass of the H atom 1.64 × 10⁻²⁴ g; number of gas molecules in 1 cm³ at 0 °C and 1 atm = 2.76 × 10¹⁹ (Planck names it "Loschmidt's constant"); mean kinetic energy of an atom per degree 2.02 × 10⁻¹⁶ erg; elementary charge e = 4.69 × 10⁻¹⁰ electrostatic units. Compared with O. E. Meyer (6.40 × 10²³), Drude, Richarz (1.29 × 10⁻¹⁰), J. J. Thomson (6.5 × 10⁻¹⁰) | derivation from measured constants (Kurlbaum's total radiation; Lummer and Pringsheim's λ_max·T = 2940 μm·grad) | Planck gives no uncertainty; he says the accuracy "exceeds by far all earlier determinations". Modern values: 6.022 × 10²³ and 4.803 × 10⁻¹⁰ esu (`[R]`) | `[S]`

### The publications that the P numbers name

- **E:Planck P8** (EVIDENCE.md line 2096): P8 | 1900 (read 14 December 1900) | Zur Theorie des Gesetzes der Energieverteilung im Normalspectrum | Verhandlungen der Deutschen Physikalischen Gesellschaft 2 (Nr. 17), 237–245 | https://archive.org/details/verhandlungende01goog | `[S]`; `[C]` BBAW
- **E:Planck P10** (EVIDENCE.md line 2100): P10 | 1901 (received 9 January 1901) | Ueber die Elementarquanta der Materie und der Elektricität | Annalen der Physik (4) 4, 564–566 | https://archive.org/details/sim_annalen-der-physik_1901_4_3 | `[S]`; `[C]` Crossref 10.1002/andp.19013090311

## Persons

Planck; the authors of the data (Kurlbaum, Lummer, Pringsheim) and of the values compared (O. E. Meyer, Drude, Richarz, J. J. Thomson).

## Sources (checked links)

1. **Verh. DPG 2, pp. 237 to 245** (14 December 1900), pp. 244 to 245: `verhandlungende01goog`, p. 237 = n247 (n = page + 10).
2. **Planck, "Ueber die Elementarquanta der Materie und der Elektricität"**, Ann. d. Phys. (4) 4, pp. 564 to 566 (received 9 January 1901): `sim_annalen-der-physik_1901_4_3`, p. 564 = n141 (from the leaf map; not looked at).
3. **Kurlbaum 1898**, "Ueber eine Methode zur Bestimmung der Strahlung in absolutem Maass und die Strahlung des schwarzen Körpers zwischen 0 und 100 Grad", Wied. Ann. 65, from p. 746: `sim_annalen-der-physik_1898_65_4`, p. 746 = n77 (IMG). Read all of it.
4. **Lummer and Pringsheim 1900** (the value lambda_m T = 2940): as cited by Planck.

## Questions

1. Derive h and k from the two measured numbers: Stefan's constant and lambda_m T; solve the transcendental equation; recompute each printed value of h, k, omega, N, m_H, the number per cm^3, the energy per degree, e. Say which printed value differs from your value and why (rounding, input, error).
2. Kurlbaum's measurement as a measured finding with four items (bolometer, electrical substitution, his value and its stated uncertainty; later correction of this constant: find a print, else do not claim it).
3. Where does each comparison value come from (the four authors): open the page Planck cites when you can; method of each in two lines.
4. The logic from k to the count of molecules: k = R/N needs which values of R and of the electrochemical equivalent? From whom? Give the propagation of the uncertainty (no uncertainty printed: give a bound from the inputs).
5. Planck's claim of accuracy: quote.

## Step 5 material for this task (copied; claims of one agent: test each)

(EVIDENCE.md line 2236, word for word)

4. **Planck's count of molecules.**
   Usual: "Planck computed Avogadro's number and e from the radiation constants."
   Found: correct; already in the December 1900 paper (pp. 244–245: 6.175 × 10²³ per gram-molecule; e = 4.69 × 10⁻¹⁰ esu), and again in Ann. Phys. 4, 564–566 (1901). Planck names the number per cm³ "Loschmidt's constant"; the number per gram-molecule has no name there. `[S]`
