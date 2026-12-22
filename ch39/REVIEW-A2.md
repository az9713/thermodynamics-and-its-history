STATUS: COMPLETE
VERDICT: 3 blocking, 14 non-blocking.

# Review A2 of Chapter 39: proofs and numbers, §39.6 to §39.9, problems 39.6 to 39.9, symbol tables

Line numbers: "ep" is the section file, "ch" is chapter39.md. The displays were derived again by hand. The numbers were recomputed with a scratch script.

## Blocking

### B1. The canonical law (39.421) is missing from the premises of theorem 2, of (39.482) and of the table of §39.8
ep398:108, 123, 204–205; ep399:150–155. ch:2316, 2331, 2427–2428, 2604–2609.

Theorem 1 names (39.421). Theorem 2 does not, but its φ and y are the transform of (39.421). P1 to P4 do not give (39.421): part 4 derives it with the atoms far more numerous than the resonators, and the memoir uses a maximum with no bound for the error. So "What stands behind the arrow is proved" is not true from the listed premises.

Replacements:
- ep398:108: "**Theorem 2.** Assume P1 to P5 and (39.421) with a weight independent of the temperature, $\varphi(q)$ finite for every $q>0$, and energy in $u$ counted from zero. If the total density is finite, then $\mu$ has a positive weight at the single point $z=0$."
- ep398:123: "So P1 to P5 with (39.421), energy counted from zero and a finite total contradict one another as long as $W$ is a function."
- ep398:204: "| Planck's law for $Y$ fixes equal quanta (theorem 1) | P1 to P4 and (39.421); the law exact at all temperatures | anything for a law known within errors |"
- ep398:205: "| A finite total needs a point at zero (theorem 2) | P1 to P5 and (39.421); energy counted from zero | equal steps |"
- (39.482), third line: `\text{premises P1 to P4, and (39.421)}\\`
- After "What stands behind the arrow is proved." add: "The canonical law (39.421) is itself derived in §39.8 for atoms that far outnumber the resonators."

### B2. "The canonical law on a ladder" assumes the result
ep397:186, 361, 369. ch:1989, 2194, 2202.

The theorem (36.309) takes a canonical law with a weight independent of T, and concludes that the weight is a ladder. If the ladder (39.371) is the premise, the quanta are assumed. The Consequence says twice that the premise that carries to quanta is the ladder.

Replacements:
- ep397:186: "With one premise the reverse direction is a theorem, and the premise is not the ladder. (36.309) showed that if the law is canonical, with a weight that does not depend on $T$, then the mean energy at all temperatures fixes the weights, and they form the ladder (39.371)." Keep the next sentence, "The canonical form is not part of (39.368)."
- ep397:361: "... one for which no quantum is needed; the premise that carries from the mean energy to quanta is the canonical law with a weight that does not depend on $T$, by (36.309)."
- ep397:369: "The two roads of this section to discontinuity each assume something beyond a mean energy: the canonical law with a fixed weight, or Boltzmann's principle for fluctuations."

### B3. §39.8 part 4: the modern derivation removes the other resonators
ep398:53. ch:2261.

"Single out one resonator and give the others' share to the atoms" changes the system. The other resonators have the weight w, not the constant weight of atoms. The proof that follows covers one resonator only. Also, the bound $e^{-\alpha\eta/2}$ with a finite $\int w\,e^{-\alpha\eta/2}d\eta$ does not dominate the integrand of the mean energy, which has one more factor η.

Replacement for the text from "The following derivation is modern" to "the limit may be taken under the integral.":

"The following derivation is modern. Keep the number $n$ of resonators fixed and let the number $p$ of atoms grow, with $H/p=1/\alpha$ held fixed. Single out one resonator, and let $t$ be the sum of the energies of the other $n-1$. The $p$ atoms hold $H-\eta-t$, and the volume of their energies with sum in a shell of width $dH$ is $(H-\eta-t)^{p-1}dH/(p-1)!$. The density of the single resonator's energy is therefore proportional to $w(\eta)$ times the integral of $(1-(\eta+t)/H)^{p-1}$ over the energies of the others, each with its weight $w$, where $\eta+t<H$. The integrand tends to $e^{-\alpha\eta}e^{-\alpha t}$, and for $p\ge4$ it is at most $e^{-3\alpha(\eta+t)/4}$. Let $\int w\,e^{-\alpha\eta/2}d\eta$ be finite. Then the limit may be taken under the integrals, also with one factor $\eta$ more, since $\eta\,e^{-\alpha\eta/4}$ is bounded. The integral over the others tends to $\Phi(\alpha)^{n-1}$, which does not depend on $\eta$."

## Non-blocking

1. §39.6 part 4 (ep396:129, 170; ch:1612, 1653). $s/\sqrt{13}$ is $4.471/3.606=1.24$, not 1.25 (1.25 comes from the rounded s = 4.5). Write 1.24 in both places; "4.4 times 1.24" is correct (5.46/1.24 = 4.40).
2. §39.6 part 5 (ep396:195; ch:1678). The page (p. 214) says that the volume of the grains does not reach 2/1000. The text says "less than one half of a thousandth". The smaller bound is this book's (n and a give $4.7\cdot10^{-4}$). Replacement: "their volume is, by this book's computation from $n$ and the radius, $4.7\cdot10^{-4}$ of that of the liquid (the report says less than 2/1000)."
3. §39.7 part 2 (ep397:94; ch:1897). "A different value of β would be absorbed" holds only if the factor was fitted to the frequencies from the heats. Add before it: "Suppose that the factor is taken from the frequencies that the heats give."
4. §39.7 part 3 (ep397:121; ch:1924). The proof of (39.367) uses two premises that it does not state. Add: "*Premises of the proof:* $F$ is differentiable, $F(\nu/T)\to0$ as $T\to0$, and the integral may be differentiated under the sign."
5. §39.7 part 7 (ep397:272; ch:2085). The two states can have different θ, and then TΔS is near the thermal energy of the softer state, not of the other. Replacement: "For two such states the heat $T\,\Delta S$ is therefore at most of the order of the larger of the two thermal energies". Also (ep397:280) "(38.504) answers it" points to the statement, not to the proof; write "§38.9 answers it, with (38.505), for oscillators under its premises."
6. §39.7 part 9 (ep397:310; ch:2128). "The same steps prove it" needs a premise for energy that crosses an area. Add: "*Premise:* the energy that crosses behaves as the energy of $Z$ independent modes, each in the canonical law."
7. §39.7 part 9 (ep397:331; ch:2149). The Poisson remark needs independence and both beams. Replacement: "A remark of this book: if instead whole quanta arrive, Poisson in number with the same mean in both beams, and each is reflected with probability $r$ independently of the others, then the reflected and the transmitted numbers are independent Poisson numbers. Their sum in one outgoing beam is again Poisson with the same mean, and the term $h\nu/E$ survives the plate."
8. §39.7 part 10 (ep397:345–354; ch:2173–2182). The pendulum proof does not state its premises or its limit. After "Here is a proof for small swings (this book's)" add: "*Premises:* a point bob on a massless thread of fixed length, no friction, small angles, and a change of $\ell$ in one swing that is small against $\ell$." After (39.384) add: "This is the limit of infinitely slow sliding; at a finite speed the ratio changes by terms of the order of the relative change of $\ell$ in one swing."
9. §39.8 part 2 (ep398:37; ch:2245). "Hence W is a product" does not follow: a constant weight for atoms does not factor the weight of the resonators. Replace "Hence $W$ is a product" with "The memoir takes $W$ to be a product".
10. §39.8 part 3 (ep398:49; ch:2257). "If $w=\eta^m$" needs $m>-1$. Write "If $w=\eta^m$ with $m>-1$".
11. §39.8 part 6 (ep398:125; ch:2333). $e_0$ is an energy and $y$ is a pure number, so "$y\ge e_0$" is wrong in units. Replacement: "If every resonator had a lowest energy $e_0>0$, then by Wien's law $z_0=e_0/h'\nu$ would be one positive number for all frequencies, $y\ge z_0$, and the integral of $q^3y$ would be infinite, if the relation $u_\nu=K\nu^2Y$ counted $e_0$."
12. §39.8 (ep398:41, 173; ch:2249, 2391). (a) P5 is "needed for the second theorem alone" as a premise about $Y$; to get $Y$ from a measured radiation law, theorem 1 needs P5 too, as §39.9 part 9 says. Write "(needed for the second theorem, and to get $Y$ from a measured radiation law)". (b) "P5 fails" for the July model is supported by the February paper. Add the July support: "The paper of July remarks that $u$ proportional to $\beta$ gives the known law (§39.2)".
13. §39.9 part 7 (ep399:126; ch:2580). The observed speeds are two: 337.18 m/s (1816) and 340.889 m/s (the later measurement). The text does not say so. Replace "a gap of 3.174 m/s out of 340.889 remained" with "a gap of 3.174 m/s remained against the later measurement of 340.889 m/s".
14. Symbol tables and solution 39.8 (END-MATTER; ch:2726–2741, 3053). (a) The table "Letters with more than one meaning" lacks letters that change meaning: ξ (§39.5 energy in a half volume, §39.6 root mean square displacement, §39.8 energy of an atom); g (function in §39.7, gravity in (39.383), slope in §39.6, point weight in §39.8); q; μ (measure in §39.8, mean energy in §39.9); α (§39.7, §39.8). The row for u must say that in (39.422) u is the total density. (b) Solution 39.8 allows $-1<m<0$, where ρ is not bounded, and §39.8 states its condition for a bounded density. Write "For $m\ge0$ this agrees with the condition of §39.8".

## Points checked and found correct

- §39.6: the 13 values, mean 65.66, s = 4.47, table on p. 249; (39.301); (39.302)–(39.303) and both proofs; factor 2.1 at ρ = 0.2; 0.30 δ in (39.304); (39.305)–(39.310), with pp. 213–215; the theorem and its uniqueness proof; the factor 8/π = 2.55; N = 176 and mean 73.9; D = 2.3e-11 from the data of the page; 0.06 mm and 2.4 percent; (39.308); (39.311) units; (39.312) and 29 percent; the seven series on p. 206 (ratio 1.45); helium 58.6, 62.4, 60.9; radium 71; black body 64; 1.087.
- What the report's formula assumes: each grain makes the displacement ±ξ, and only those that start within ξ and move toward the wall stay. The page says this, and the text states it.
- §39.7: copper; silver (p. 265, 0.015, 0.017, 0.11); potassium chloride (p. 266); (39.362)–(39.364), melting numbers, ratios 1.31 to 1.50; (39.366)–(39.367); (39.368)–(39.375) with both proofs and the cube symmetry; (39.376)–(39.377) and the numbers 5.4e-8, 13.8, 2.55e8; (39.379)–(39.382); (39.383)–(39.384) to leading order.
- §39.8: theorem 1 (conditions: positive measure, weight independent of T, all temperatures; C > 0; the point at zero is one of the equal points); theorem 2, the modern proof; the memoir's split of the integral; (39.422); both counterexamples, 4.354, 2.656, 6.494; the condition with $z^{-3}$, both directions; the boxes (0.9, 73, 0.7, 110 percent); 0.056, 0.0061, 0.000061; (39.423), 1.004 and 0.921; the four steps of January 1912.
- §39.9: (39.481); (39.482) takes Planck's law for Y as premise, so it does not need P5 (but see B1); (39.483)–(39.485), 485 m/s, 29.9 in, 2.6 and 8 percent; 257 days, 22 days, 31 days, 11 500; 21 of 86 rows (§30.3).
- Problems 39.6 to 39.9: each has the data that its solution uses; the solutions are correct (32.4 in, 1.085, m > 2, 13.8/g).

## Not checked

Quotations and translations; the 1909 column of the table in §39.6 part 2; the count of Curie and Debierne; the pages of Poincaré's note and memoir, of Planck's paper of January 1912 and of Einstein's report; figures and captions; the numbers of §39.9 part 6 and of part 7 on Regnault beyond a search in the older chapters; §39.9 parts 2 to 4, 10 and 11 (history).
