### 5.1 Chain of each main result

**R6 (14 December 1900: the count and the law).** Kind of result: derivation of the time, calculation not printed.

| step | page, equation | follows? | gap |
|---|---|---|---|
| N, N', ... resonators; E_0 < E_t for them | 239, [p239-a] | premise | - |
| E made of equal finite parts, epsilon = h nu, h given | 239-240, [p240-a] | posited | reason only named on p. 242 |
| P = E/epsilon | 240 | - | P not whole: take a near whole number |
| number of complexions | 240, [p240-b] | yes | no proof ("Combinationslehre") |
| Stirling form | 240, [p240-c] | yes, for large N, P | "mit genügender Annäherung", not shown |
| product over classes, maximum at fixed E_0 | 241 | - | existence and uniqueness stated |
| 1/theta = k d ln R_0/dE_0 | 241, [p241-b] | = dS/dE = 1/T | S = k ln R set, not derived |
| u_nu = (8 pi nu²/c³) U_nu | 241, [p241-a] | taken from electrodynamics | continuous theory |
| the law | 242, [p242-a] | yes (this report's calculation, section C) | maximisation not printed |
| h, k from two measurements | 242, footnotes | yes, by the steps of Ann. §§ 11-12 | reduction not printed |

A reader with a PhD in physics can check the chain only with the unprinted maximisation and the count proof supplied.

**R8 (paper received 7 January 1901).** Kind of result: derivation of the time (premises: W by definition, equal probability by hypothesis, discrete elements).

| step | page | gap |
|---|---|---|
| (1) U_N = NU, (2) S_N = NS | 556 | (2) holds for independent resonators |
| (3) S_N = k ln W + const | 556 | a definition of W, in Planck's words |
| (4) U_N = P epsilon; R; Stirling | 556-557 | N! = N^N as first approximation |
| W proportional to R | 557-558, § 4 | hypothesis; factor goes into the constant |
| (5), (6) | 558 | follows exactly from the Stirling form |
| (7), (8), (10): S = f(U/nu) | 559-561 | uses Kirchhoff-Clausius and (34) of Ann. 1; (8) comes from continuous electrodynamics while U is counted in elements; a nu-dependent constant of integration is not discussed |
| epsilon = h nu | 561 | follows: (6) depends on U/epsilon only, (10) on U/nu only |
| (11), (12), (13) | 561 | follows (checked) |
| (14)-(16) | 562-563 | numbers follow (checked) |

A reader with a PhD can check this chain from the print, with eq. (34) of Ann. 1 taken as given (chapter 33 derives it).

**R9 (book 1906).** S = k ln W from additivity (pp. 136-137; needs a twice differentiable f and W = W_1 W_2 for independent systems). epsilon = h nu a second time from rings of equal area U/nu in the plane (f, g) (pp. 154-156): needs that equal areas of this plane are equally probable (taken from statistical mechanics, footnote to Boltzmann and Gibbs) and that the finite area is the same h for all resonators (put in).

**The four gaps that the task names, from the print.**

1. Equal probability. Assumed. Verh. p. 243 (proposition 2; "sein Beweis kann in letzter Linie nur durch die Erfahrung geliefert werden"); Ann. pp. 557-558 (§ 4, "Hypothese").
2. Why the elements are not sent to zero. 1900, p. 239: with E divisible without limit the distribution "ist ... auf unendlich viele Arten möglich". 1901, p. 556: "Hierzu ist es notwendig", that is, to define the count. Neither paper discusses the limit epsilon to 0 (on the pages read). 1906 does: p. 156 (infinitely small h gives Rayleigh's law) and p. 178 (the elementary regions must not be taken arbitrarily small).
3. P not a whole number. Verh. p. 240: take a near whole number. Ann. p. 557: P is "eine ganze, im allgemeinen grosse Zahl" by the premise (4).
4. Continuous electrodynamics against the discrete count. u = 8 pi nu² U/c³ is taken from electrodynamics (Verh. pp. 241-242; Ann. p. 560, eq. (8)). No sentence on the pages read discusses the conflict.

**Quantum words.** "Energieelement": Verh. p. 240; Ann. p. 556. "Elementarquantum": Verh. p. 245, for electricity ("Das Elementarquantum der Elektricität e"); Ann. p. 564 in the title of the next paper. "Wirkungsquantum": not on Verh. pp. 237-245 or Ann. pp. 553-564; book 1906, p. 154. The word "Quantum" at p. 48 of the book (machine text) means a portion of a gas or vapour, not a physical quantum.

**Numbers (scripts `count_and_law.py`, `boltzmann_modern.py`, both end with PASS).** u at theta = 1: 7.0616e-15 (print 7,061e-15); sum 1/n^4 = 1.08232 (print 1,0823); k^4/h^3 = 1.16813e15 (print 1,1682e15: difference 0.006 %, rounding); root 4.96511 (print 4,9651); h/k = 4.8658e-11 (print 4,866e-11); h = 6.5495e-27 (print 6,55e-27); k = 1.34596e-16 (print 1,346e-16). Against the modern defined values (SI 2019, not from the source): h is 1.15 % low, k is 2.51 % low. For N = 10, P = 100 the short form (N+P)^{N+P}/(N^N P^P) is 83.8 times the exact count; the relative error of its logarithm is 0.25 % at N = 1000 (P = 3N). No misprint and no author's error found in the numbers; one doubtful glyph pair (p. 242).

### 5.2 Exact modern derivation (this report's text, not from the sources)

**Assumptions.** A1: N independent oscillators of frequency nu; each has the energy n h nu, n = 0, 1, 2, ... (the zero-point energy h nu/2 shifts U and does not change S as a function of the energy above it). A2: the total energy P h nu is fixed and all states with this total are equally probable. A3: S_N = k ln Omega, Omega the number of those states. A4: the radiation field in a box is a set of independent modes, 8 pi nu²/c³ per unit volume and unit frequency, each an oscillator of A1. A1 is stronger than anything printed on the pages read: Planck counts units of energy and does not say what energies one resonator may have.

1. Omega is the number of rows of P equal marks and N-1 separators: Omega = binom(N+P-1, P).
2. ln n! = n ln n - n + O(ln n). With x = P/N = U/(h nu) fixed and N to infinity: S = lim S_N/N = k[(1+x) ln(1+x) - x ln x].
3. 1/T = dS/dU = (k/(h nu)) ln(1 + 1/x), so U = h nu/(e^{h nu/kT} - 1).
4. Check without the count: Z = Sum_n e^{-n h nu/kT} = 1/(1 - e^{-h nu/kT}); U = -d ln Z/d(1/kT) gives the same U.
5. One resonator in the set of A2 has Prob(n) -> x^n/(1+x)^{n+1} (ratio x/(1+x), mean x). This is Boltzmann's geometric distribution w_j = w_0 x^j, obtained from Planck's count.
6. u_nu = (8 pi nu²/c³) U = (8 pi h nu³/c³)/(e^{h nu/kT} - 1). Here the factor comes from mode counting (A4), not from a resonator with continuous motion: this removes the inconsistency of the 1900 chain.
7. Why epsilon is not sent to zero: at fixed U, x to infinity gives S = k(1 + ln x + O(1/x)), U = kT, u = 8 pi nu² kT/c³ (Rayleigh's form); its integral over nu diverges. The displacement law S = f(U/nu) together with a finite element needs epsilon = h nu with h > 0.
8. P not a whole number: rounding changes x by at most 1/N, so it has no effect in the limit.
9. Equal probability (A2) is a postulate. It is not derived here either.
10. The maximum of 14 December is the statement that the classes have one temperature; section C proves existence and uniqueness from concavity.
