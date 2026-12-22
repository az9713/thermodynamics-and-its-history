# Task `gibbs` of chapter 35 (read BRIEF-common.md and BRIEF-paper.md first, in this folder)

Report: `~/Downloads/my_history_book/.ignore/step6/ch35/ch35-gibbs.md`
Parts: `~/Downloads/my_history_book/.ignore/step6/ch35/parts-gibbs/`
Scripts: `~/Downloads/my_history_book/code/ch35/step6-checks/gibbs/`
Scratch: `~/AppData/Local/Temp/claude/s/ch35/gibbs/`
Ledger prefix: `L35-G` (`### L35-G01`, ...)
Result ids that you own: D:Gibbs:R9, D:Gibbs:R10, D:Gibbs:R11, D:Gibbs:R12, D:Gibbs:R13, D:Gibbs:R14

## Step 5 rows to test (copied word for word; each label is a claim of one agent)

Labels of step 5: [S] seen on the page image; [S-ocr] machine text only; [C] catalogue record; [R] recollection. **Each [R] and [S-ocr] item in these rows is a named job: verify it on the image or write "not found".**

- **D:Gibbs:R9** (EVIDENCE.md line 4190): R9 | from P4, Chapter I | Conservation of density-in-phase and of extension-in-phase for an ensemble of systems that obey Hamilton's equations: dD/dt = 0 along the motion (D = density-in-phase). The coefficient of probability of phase P = D/N obeys the same law. | derivation | none known. The formula form is [R]; the terms and the theorem are [S]. Liouville's name for the theorem is later usage [R]. | [S]
- **D:Gibbs:R10** (EVIDENCE.md line 4191): R10 | from P4, Chapter IV, p. 33–34, eq. (92) region | Canonical distribution: index of probability η = (ψ − ε)/Θ, thus P = e^((ψ−ε)/Θ) (ε = energy of the system, Θ = modulus, ψ = constant fixed by ∫P = 1). Θ has the properties of temperature; −(mean of η) has the properties of entropy (Chapter XIV, thermodynamic analogies). | definition or model | The distribution is postulated ("canonical"), not derived from the dynamics. Formula form [R]; "index of probability", "modulus" and "linear function of the energy" are [S]. | [S] with [R] for the formula form
- **D:Gibbs:R11** (EVIDENCE.md line 4192): R11 | from P4, Chapter X, p. 115–116 | Microcanonical ensemble: all systems have the same energy; the density is uniform in the shell between two energy values. | definition or model | none known | [S]
- **D:Gibbs:R12** (EVIDENCE.md line 4193): R12 | from P4, Chapter XII, p. 139–151 | Motion of systems and ensembles through long periods of time: a system returns near its first phase; an ensemble that is stirred goes to statistical equilibrium when the density is taken over small finite elements of extension. | derivation | The result holds for a coarse density only; the fine density is constant by R9. P. and T. Ehrenfest (1911) criticise the argument [R]. | [S] for the chapter and its subject, [R] for the gap
- **D:Gibbs:R13** (EVIDENCE.md line 4194): R13 | from P4, Chapter XV, p. 187–193 | Generic and specific phases: two phases that differ only by the exchange of like particles are one generic phase. Grand ensembles (number of particles not fixed) and petit ensembles. With generic phases the entropy of mixing of like gases is zero. | definition or model | The division by the number of permutations is a choice made to agree with thermodynamics; Gibbs gives no dynamical reason. | [S] for terms and pages, [R] for the last sentence
- **D:Gibbs:R14** (EVIDENCE.md line 4195): R14 | from P4, preface, p. x | The theory gives six degrees of freedom to a diatomic gas; the experiments on specific heat account for no more than five. Gibbs: one is "building on an insecure foundation" who rests his work on hypotheses about the constitution of matter. He makes no statement about real molecules. | regularity with no derivation | The gap is the stated result: equipartition disagrees with the specific heats. | [S]

### The publications that the P numbers name

- **D:Gibbs P4** (EVIDENCE.md line 4189): P4 | 1902 (preface dated New Haven, December 1901) | Elementary Principles in Statistical Mechanics, developed with especial reference to the rational foundation of thermodynamics | New York: Charles Scribner's Sons; London: Edward Arnold, 1902 (Yale Bicentennial Publications). Chapters I, IV, X, XII, XIV, XV | https://archive.org/details/elementaryprinci00gibbrich | [S] OCR

## Persons

Gibbs; the authors Gibbs names (Maxwell, Boltzmann, Clausius, Liouville if named).

## Sources (checked links)

1. **J. Willard Gibbs, Elementary Principles in Statistical Mechanics** (New York: Scribner's; London: Arnold, 1902): `elementaryprinci00gibbrich`. p. 116 = n139 and p. 188 = n211 (IMG); so n = leafNum - 1 and p. 115 = about n138, p. 187 = about n210. **Read the whole book** (preface and all 15 chapters), not only the pages of the rows.
2. Gibbs, "On the fundamental formula of statistical mechanics", Proc. AAAS 33 (1884), pp. 57 to 58 (abstract; [R] in step 5): search; else REC.

## Questions

1. R9: prove the conservation of density-in-phase and of extension-in-phase as Gibbs does, then as an exact theorem (Hamiltonian flow, Liouville) with conditions.
2. R10, R11: canonical and microcanonical ensembles: what is postulated and what is derived; the thermodynamic analogies of chapter XIV step by step (which averages play temperature and entropy; the conditions, for example large number of degrees of freedom); the dispersion (fluctuation) of the energy as printed (chapter VII): give it, since chapter 35 compares it with Einstein 1904.
3. R12: chapter XII, the argument for the approach to equilibrium by stirring; name the gap (coarse against fine density); quote.
4. R13: generic and specific phases, grand ensembles, entropy of mixing of like gases. Derive with the factor n!.
5. R14: quote the preface on the specific heats word for word with its page ("insecure foundation"), with the numbers (six degrees of freedom against five).
6. Credits: who does Gibbs name in the preface and where (Boltzmann 1871, Maxwell)? Class of each.
