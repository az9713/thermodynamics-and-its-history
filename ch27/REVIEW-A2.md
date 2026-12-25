> **Rewrite review before repairs.** The last chapter version committed before this file appeared was [`77999f0`](https://github.com/az9713/thermodynamics-and-its-history/blob/77999f0/ch27/chapter27.md). See the [repaired rewrite at `ea784ca`](https://github.com/az9713/thermodynamics-and-its-history/blob/ea784ca/ch27/chapter27.md) before acting on these findings.

STATUS: COMPLETE
Verdict: 2 blocking, 12 non-blocking. No fault in the eight frozen displays. No missing step in §27.7.

# Chapter 27, review A2 (proof and numbers), §§27.5 to 27.8

Line numbers: "ep" is the section file, "ch" is `ch27/chapter27.md`.

## Blocking

### 1. §27.5, heading 5: the ratio is inverted
ep275:192, ch:1666.
Wrong: "An increase in the potential of one component goes with a decrease in that of the other, in the ratio of the masses."
Evidence: $(1-z)\,d\mu_1+z\,d\mu_2=0$ gives $d\mu_1/d\mu_2=-z/(1-z)=-m_2/m_1$. The changes are in the inverse ratio of the masses.
Replace with: "An increase in the potential of one component goes with a decrease in that of the other. The two changes are in the inverse ratio of the masses, $d\mu_1/d\mu_2=-m_2/m_1$."

### 2. §27.6, heading 3: the second proof does not show that the equalities are independent
ep276:84 to 91, ch:1895 to 1900, display (27.309).
Wrong: the proof subtracts the number of equalities from the number of unknowns. That difference is $D$ only if the equalities are independent. Heading 2 proves their independence only when each phase contains all $n$ components.
Replace the paragraph before (27.309) with: "*Second proof.* Count as in heading 2. Each phase has $n_\alpha-1$ composition variables, so the unknowns number $2+\sum_\alpha(n_\alpha-1)$. A component present in $k_i$ phases gives $k_i-1$ equalities, and $\sum_i(k_i-1)=\sum_\alpha n_\alpha-n$. A change solves the linearized equalities exactly when all phases that hold component $i$ show the same $d\mu_i$. Each component is held somewhere, so these solutions correspond one to one to the columns $dy$ with $W\,dy=0$, as in heading 2. There are $n+2-r$ independent ones when the rows of $W$ are independent. That number is the number of unknowns less the number of equalities, so the equalities are independent. Hence"

## Non-blocking

### 3. §27.5, heading 3: two symbols for one heat capacity
ep275:139, ch:1613. "a constant heat capacity $C$, so $U=C_V(T-T_0)$". $C$ is also $\sum_i\mu_im_i$ in this section.
Replace with: "Take $n$ moles with a constant heat capacity $C_V$ at fixed volume, so $U=C_V(T-T_0)$ for a chosen zero at $T_0$."

### 4. §27.5, heading 3: the range of the formula for $F(T,v)$, and more than the unstable branch is removed
(a) ep275:122, ch:1596. (27.77) has $|y|\le1$, so the formula holds only for $18\le T\le22$. After the display add: "for $18\le T\le22$, the temperatures of the surface."
The drawing `tangent-intercept.svg` (ch:1732) draws $S$ from 0 to 4.6 and $T$ from 14 to 26 at $v=2$, beyond $2\le S\le4$. Add to its caption: "The polynomial is drawn beyond the range $|y|\le1$ of (27.77)."
(b) ep275:124, ch:1598. The segment from $v=1$ to $v=3$ also replaces states with $q''>0$ (metastable). Replace "The unstable branch, with its $-12$ at $v=2$, is gone." with "The whole hump, its unstable middle with $-12$ at $v=2$ and its two metastable sides, is gone."

### 5. §27.5, heading 5: scope of the second proof
ep275:186, ch:1660. It proves (27.246) only at fixed $T$ and $p$.
Replace "**A second proof.** It shows where the relation comes from." with "**A second proof, for fixed $T$ and $p$.** It shows where the term in the masses comes from."

### 6. §27.5, heading 7: premise too weak
ep275:274, ch:1753. $dF$ needs $S(T,X)$ differentiable in $X$. "differentiable ... and twice differentiable in $S$" does not give that.
Replace with: "Let $U(S,X)$ be twice continuously differentiable, with $X$ the variables of arrangement, and $U_{SS}>0$."

### 7. §27.6, heading 4: premise of the reduced theorem
ep276:105, ch:1916. The reduced rows give a dimension by heading 1 only if the premises of heading 1 hold for the phases described by the $n$ components.
Replace "when these reduced rows are independent." with "when these reduced rows are independent and the premises of heading 1 hold for the phases described by these $n$ components."

### 8. §27.6, heading 5: the count does not give the existence of the triple point
ep276:160, ch:1971. The theorem says that it does not show that a common state exists.
Replace "The count of 1876 gives the point under stated premises: one kind of ice, three independent rows. It cannot show that the premises hold." with "The count of 1876 says that, if the three states coexist, with one kind of ice and three independent rows, they do so at an isolated point. It does not show that such a state exists."

### 9. §27.8, heading 6: "give the reversible heat"
ep278:160, ch:2536. Two readings of a voltage give the heat per unit charge, as a finite difference.
Replace "two readings of a voltage at two temperatures give the reversible heat." with "two readings of a voltage at two temperatures give an estimate of the reversible heat for each unit of charge."

### 10. Head, table of results, row of §27.5
ch:36. "Exact where the derivatives exist." Euler's equation also needs a bulk phase (no surface energy).
Replace the status with: "Exact for homogeneous bulk phases where the derivatives exist."

### 11. Drawing `two-walls.svg`, first panel
`code/ch27/figures.py:337`. The title is "B inside A: the mixture", but B is drawn around A.
Replace with: "A and B coincide: the mixture".

## Told twice (question 5)

### 12. Water, hydrogen and oxygen (§27.4 and §27.6)
§27.4 has both quotations (ep274:200 and 363; ch:1072 and 1240) and the relation $9\mu_{\rm w}=\mu_{\rm H}+8\mu_{\rm O}$ (ep274:312; ch:1189). Keep the full version there.
In §27.6 (ep276:95, ch:1906) replace the paragraph with: "What counts as a component? Gibbs chooses them by what can vary, and theories of molecules play no part. His vessel of water, free hydrogen and oxygen in §27.4 has three components in the gas. Water could be made from the other two on paper, and at ordinary temperature the mixture stays as it is.[^276-4]"
At ep276:119 (ch:1930) replace the text from "It may be written only if" to "the potentials for hydrogen and oxygen.”" with: "It may be written only if the reaction can proceed. At ordinary temperatures it does not, and §27.4 gives the words of Gibbs that water is then an independent substance." Keep the display (27.314) and the rest of the paragraph. In note [^276-5] replace "equation between units of water, hydrogen and oxygen and the quoted words" with "the equation between units of water, hydrogen and oxygen and its limit".

### 13. The gas cell of Gibbs p. 510 (§27.7 Consequence and §27.8, heading 3)
Keep the full version in §27.8, where it is the first argument against the energy rule.
In §27.7 (ep277:199, ch:2365) replace the paragraph with: "In the second part of the memoir, issued in July 1878 by Gibbs's later account, the number appears again. A gas cell charged with hydrogen and nitrogen gives a current at constant energy, and its work is the work of mixing, or a part of it (§27.8).[^277-18] An electric current can be measured. What can the measurement of a reversible cell tell about the energy, the heat and the entropy of the change inside it?"

### 14. Solution 27.6: which two equations
END-MATTER.md:171, ch:2793. "the two added equations" has no clear referent. The text adds one equation to the count in (a).
Replace the last sentence with: "The argument assumes that the reaction condition and the equality of the two mole fractions are independent of the conditions already counted."

## The other special questions

- (1) Transforms, Euler, Gibbs–Duhem, Gibbs–Helmholtz, tests with $F$ and $G$: rederived. The inverse transform proof on an open interval with convex $U$ is complete. Findings are items 1 and 3 to 6.
- (2) Phase rule: (27.303) to (27.307), (27.309), the reaction count, (27.322) to (27.324), both examples after (27.324) (including $-\delta^3/128$), the models (27.315) and (27.325) to (27.331) recomputed. Water and salt: $D=4-r$ and the cases of Tables 27.6a and b are consistent. Findings are items 2, 7 and 8.
- (3) §27.7: no step is missing. The items of the plan's list of gaps are present: Gibbs's argument and its gap, the two walls, (27.362) to (27.362b), the bounds and the small amount, the reversible comparison, the least work, one gas, the two lists of state variables. The section is about 4,100 words before the notes against 5,500 planned. I propose no added text. The force balance, the bound $Rn\log k$, the equality $W=T\Delta S$ and the numbers are correct.
- (4) §27.8: the signs of $E$, $W_P$, $Q$ and of Gibbs's $E=V'-V''$ are consistent. (27.421) to (27.427), the six rows of Favre's table, the 1.055 V, the 8.90 mV, the 0.900 and Helmholtz's intervals recompute.
- Drawings of these sections (six, looked at as rendered pictures): the data agree with the text. Items 4(a) and 11.
- Problems 27.5 to 27.8: data sufficient, numbers correct. Item 14.

## Not checked

Quotations, page numbers, translations and source images (reviewer B). The values of Tables 27.6a and b and of the Gibbs and Helmholtz prints against the sources. Guthrie's range "0.6 to 1.5 degrees" against his full table. The misprint on Helmholtz's p. 35. The content of the sections of other chapters that are cited, beyond their headings. The chapter's scripts were not run or imported.
