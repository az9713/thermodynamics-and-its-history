# Task `element` of chapter 34 (read BRIEF-common.md and BRIEF-paper.md first, in this folder)

Report: `~/Downloads/my_history_book/.ignore/step6/ch34/ch34-element.md`
Parts: `~/Downloads/my_history_book/.ignore/step6/ch34/parts-element/`
Scripts: `~/Downloads/my_history_book/code/ch34/step6-checks/element/`
Scratch: `~/AppData/Local/Temp/claude/s/ch34/element/`
Ledger prefix: `L34-E` (`### L34-E01`, ...)
Result ids that you own: E:Planck:R6, E:Planck:R8, E:Planck:R9

## Step 5 rows to test (copied word for word; each label is a claim of one agent)

Labels of step 5: [S] seen on the page image; [S-ocr] machine text only; [C] catalogue record; [R] recollection. **Each [R] and [S-ocr] item in these rows is a named job: verify it on the image or write "not found".**

- **E:Planck:R6** (EVIDENCE.md line 2118): R6 | from P8, pp. 239–242 | The energy E of N resonators of frequency ν is "composed of a definite number of finite equal parts"; the energy element ε = h·ν with h = 6.55 × 10⁻²⁷ erg·sec (pp. 239–240). The entropy is proportional to the logarithm of the number of "complexions"; temperature from "a second constant of nature k = 1.346 × 10⁻¹⁶ erg/grad" (p. 241). Result (p. 242): u_ν dν = (8πhν³/c³)·dν/(e^{hν/kθ} − 1) | derivation (outline only) | (1) The calculation is not printed: "a quite easy calculation" gives the law. (2) If E/ε is not a whole number, "take a whole number near it". (3) The count of complexions is given without proof. (4) Equal probability of the complexions is assumed. (5) A transcription project (onepagepapers.com, search extract) reports that the printed formula on p. 242 has 8 for the exponent 3 of ν and of c. On the page image (2400 pixels wide) the two small exponents look like "8"; the small index 2 of "c₂" on the same page is deformed in the same way. Thus this scan does not show if the print has 3 or 8. Not compared with the page image: p. 243. (6) The link between the radiation density and the resonator energy comes from continuous electrodynamics (Einstein's objection, 1906, Einstein P8) | `[S]`
- **E:Planck:R8** (EVIDENCE.md line 2122): R8 | from P9, §§ 2–10 | Full derivation: S_N = k·log W + const; W = number of ways to put P energy elements on N resonators; Wien's displacement law in the form S = f(U/ν) gives ε = hν; S = k[(1 + U/hν) log(1 + U/hν) − (U/hν) log(U/hν)]; U = hν/(e^{hν/kθ} − 1); eq. (12) u = (8πhν³/c³)/(e^{hν/kθ} − 1) | derivation | Same open points (3), (4), (6) as R6 | `[S]` title page 553 and p. 563 (h = 6.55 × 10⁻²⁷ erg·sec, k = 1.346 × 10⁻¹⁶ erg/grad, h/k = 4.866 × 10⁻¹¹; received 7 January 1901); the steps of §§ 2–10 `[S-ocr]`
- **E:Planck:R9** (EVIDENCE.md line 2124): R9 | from P11 | Book form of the theory: "f(W) = k log W + const"; the name "elementares Wirkungsquantum" for h | derivation | Section numbers not recorded | `[S-ocr]`

### The publications that the P numbers name

- **E:Planck P8** (EVIDENCE.md line 2096): P8 | 1900 (read 14 December 1900) | Zur Theorie des Gesetzes der Energieverteilung im Normalspectrum | Verhandlungen der Deutschen Physikalischen Gesellschaft 2 (Nr. 17), 237–245 | https://archive.org/details/verhandlungende01goog | `[S]`; `[C]` BBAW
- **E:Planck P9** (EVIDENCE.md line 2098): P9 | 1901 (received 7 January 1901) | Ueber das Gesetz der Energieverteilung im Normalspectrum | Annalen der Physik (4) 4, 553–563 | https://archive.org/details/sim_annalen-der-physik_1901_4_3 ; transcription with page scans: https://de.wikisource.org/wiki/Ueber_das_Gesetz_der_Energieverteilung_im_Normalspectrum | `[S]`; `[C]` Crossref 10.1002/andp.19013090310
- **E:Planck P11** (EVIDENCE.md line 2102): P11 | 1906 | Vorlesungen über die Theorie der Wärmestrahlung | Leipzig: Johann Ambrosius Barth, 1906, VIII + 222 pp. | https://archive.org/details/vorlesungenberd00plangoog | `[S-ocr]` title page; `[C]` BBAW for the page count

## Persons

Planck; Boltzmann and Natanson as inputs or later comment only.

## Sources (checked links)

1. **Planck, "Zur Theorie des Gesetzes der Energieverteilung im Normalspectrum"**, Verh. DPG 2, pp. 237 to 245, read 14 December 1900: `verhandlungende01goog`, p. 237 = n247 (IMG; n = page + 10). Read all nine pages on the images. For the doubtful exponent on p. 242 find a second scan of the same page (other library copies; the facsimile in Physikalische Blätter 4, 1948, is in copyright) or decide by the algebra and say that the image does not decide.
2. **Planck, "Ueber das Gesetz der Energieverteilung im Normalspectrum"**, Ann. d. Phys. (4) 4, pp. 553 to 563 (received 7 January 1901): `sim_annalen-der-physik_1901_4_3`, p. 553 = n130 (IMG). Step 5 read sections 2 to 10 as OCR only: read each page.
3. **Planck, Vorlesungen über die Theorie der Wärmestrahlung** (Leipzig 1906): `vorlesungenberd00plangoog`: only the sections on the count, on S = k log W, the name of h, and on the reason for the energy element.

## Questions

1. The full chain: entropy of N resonators, the count, Stirling, the use of the displacement law to get epsilon = h nu, U(nu, T), u_nu. Each step with page and equation; each gap (equal probability; why the elements are not sent to zero; P not a whole number; electrodynamics continuous and the count discrete). Then the exact modern derivation with its assumptions (as a separate part).
2. Compare 14 December with 1901: what is printed in one and not in the other? Which calculation is "quite easy" and not printed?
3. Which references to Boltzmann does Planck print, with page? Compare his count with Boltzmann's count of 1877 (complexions with a fixed total; Planck maximises or not?). State the difference with formulas. Claim an influence only with a quote of Planck.
4. R9: the book of 1906: what changes (the elementary region of the state plane)? Quote the reason.
5. Planck's later statements on the "act of desperation" are letters and recollections (for example the letter to R. W. Wood of 1931, in copyright): record as type R with the access label; do not put them in the chain.

## Step 5 material for this task (copied; claims of one agent: test each)

(EVIDENCE.md line 2224, word for word)

1. **Planck's two papers of 1900.**
   Usual: "Planck gave his law in October 1900 and the quantum derivation in December 1900."
   Found: correct, with limits. 19 October (Verh. 2, 202–204): the formula only, from an entropy expression that Planck calls "built quite arbitrarily"; no h, no k, no energy element. 14 December (Verh. 2, 237–245): energy elements ε = hν, h and k with numbers, the count of complexions, the law; the calculation itself is not printed. The full derivation is in Ann. Phys. 4, 553–563 (received 7 January 1901). `[S]`; not compared with the page image (`[S-ocr]`): the lower halves of pp. 202 and 237, pp. 238 and 243, and pp. 554–562.

(EVIDENCE.md line 2228, word for word)

2. **Where k is first printed.**
   Usual: "Boltzmann's constant k comes from Boltzmann" or "from Planck 1901".
   Found: first in Planck, Verh. 2, p. 241 (14 December 1900): "a second constant of nature k = 1.346 × 10⁻¹⁶ erg/grad". Planck does not name it after Boltzmann there. `[S]`. That Boltzmann did not write a constant k: `[R]`.
