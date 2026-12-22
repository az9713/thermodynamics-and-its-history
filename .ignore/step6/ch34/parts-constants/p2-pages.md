## 4. Page map and chains

### 4.1 A9 § 11, p. 562 (IMG): first equation for h and k
"Die Werte der beiden Naturconstanten h und k lassen sich mit Hülfe der vorliegenden Messungen ziemlich genau berechnen." Input, cited "F. Kurlbaum, Wied. Ann. 65. p. 759. 1898":
[p562-a] S_100 - S_0 = 0,0731 Watt/cm^2 = 7,31 . 10^5 erg/(cm^2 sec)
[p562-b] 4 . 7,31.10^5 / (3.10^10 . (373^4 - 273^4)) = 7,061 . 10^-15 erg/(cm^3 grad^4)   (u = 4 sigma/c; computed 7.0616e-15)
[p562-c] u = (8 pi h/c^3) Int nu^3 dnu/(e^{h nu/k} - 1) = (8 pi h/c^3) Int nu^3 (e^{-h nu/k} + e^{-2h nu/k} + ...) dnu = (8 pi h/c^3) . 6 (k/h)^4 (1 + 1/2^4 + 1/3^4 + 1/4^4 + ...) = (48 pi k^4/(c^3 h^3)) . 1,0823
(14) k^4/h^3 = 1,1682 . 10^15   (computed 1.16821e15)
Algebra: term-by-term integration is allowed (all terms positive: monotone convergence). Int_0^inf nu^3 e^{-n h nu/k} dnu = 6 (k/(n h))^4. zeta(4) = pi^4/90 = 1.082323; the print uses 1,0823 and writes no closed form.

### 4.2 A9 § 12, p. 563 (IMG): second equation
"O. Lummer und E. Pringsheim haben das Product lambda_m theta ... zu 2940 mu.grad bestimmt. Also in absolutem Maass: lambda_m theta = 0,294 cm.grad." Cited "Verhandl. der Deutschen Physikal. Gesellsch. 2. p. 176. 1900".
[p563-a] (1 - c h/(5 k lambda_m theta)) e^{c h/(k lambda_m theta)} = 1   ("dE/dlambda = 0" from eq. (13))
[p563-b] lambda_m theta = c h/(4,9651 . k)
[p563-c] h/k = 4,9651 . 0,294 / (3.10^10) = 4,866 . 10^-11
(15) h = 6,55 . 10^-27 erg . sec    (16) k = 1,346 . 10^-16 erg/grad
"Das sind dieselben Zahlen, welche ich in meiner früheren Mitteilung angegeben habe."
Algebra: with x = ch/(k lambda theta), E_lambda ~ lambda^-5/(e^x - 1); the derivative is zero when x e^x/(e^x - 1) = 5, that is (1 - x/5) e^x = 1. Modern proof of uniqueness: g(x) = (1 - x/5)e^x has g' = (4 - x)e^x/5, rises from 1 to g(4) and then falls to -inf; exactly one root x > 0 with g = 1, in (4, 5). x = 4.965114.
Then h = X r^4 and k = X r^3 with X = k^4/h^3, r = h/k. Computed: h = 6.54849e-27 (printed 6,55), k = 1.34582e-16 (printed 1,346): both rounding.

### 4.3 P-V pp. 242 (IMG): the December statement
"Die mitgeteilten Zahlenwerte von h und k habe ich aus dieser Formel nach den Messungen von F. Kurlbaum und von O. Lummer und E. Pringsheim berechnet."
Footnotes, p. 242: "F. Kurlbaum, Wied. Ann. 65. p. 759. 1898 (S_100 - S_0 = 0,0731 Watt : cm^2)." "O. Lummer u. E. Pringsheim, Verhandl. d. Deutsch. Physik. Gesellsch. 2. p. 176. 1900 (lambda_m theta = 2940 mu x grad)."
P-V prints h (p. 239) and k (p. 241) before any computation; the computation itself is only in A9.
P-V p. 239: "... der Naturconstanten h = 6,55 . 10^-27 [erg x sec]." p. 241: "k = 1,346 . 10^-16 [erg : grad]" and 1/theta = k dlog Rn_0/dE_0; "Das Product k log Rn_0 ist die Entropie des Systems der Resonatoren".

### 4.4 P-V pp. 244-245 (IMG) and A10 pp. 564-566 (IMG): from k to the atoms
P-V p. 244: "Hr. Boltzmann [fn: Sitzungsber. ... Wien (II) 76. p. 428. 1877] hat gezeigt, dass die Entropie eines im Gleichgewicht befindlichen einatomigen Gases gleich ist omega R log P_0 ..." A10 adds the derivation (p. 564): Int dQ/T = (2/3) Omega = (2/3) log P [Boltzmann, l.c. p. 428; A10 cites the memoir from p. 373]; T = (1/2) omega m c2bar; c2bar = 3 R theta/m; hence Int dQ/theta = omega R log P.
  Check: T = (3/2) omega R theta, so dQ/theta = (3/2) omega R dQ/T, and Int dQ/theta = (3/2) omega R (2/3) log P = omega R log P. Correct.
A10 p. 565: entropy of the resonators = k log Rn [fn: preceding paper, eq. (5); k from eq. (16)]. "Der hier auftretende Zusammenhang zwischen Entropie und Wahrscheinlichkeit hat wohl nur dann einen physikalischen Sinn, wenn er allgemein gilt, nicht nur für die Geschwindigkeiten der Atome und die Schwingungen der Resonatoren einzeln, sondern auch für beide Vorgänge zusammengenommen." (This sentence is in A10 p. 565; P-V p. 244 does not have it.)
Both: velocities are independent of the radiant energy "nach der elektromagnetischen Theorie der Strahlung", so the total number of complexions is the product:
[p244-a] f log(P_0 Rn_0) = f log P_0 + f log Rn_0;  f = omega R = k;  omega = k/R = 1,62 . 10^-24
Assumptions: (A1) one universal factor f in S = f log W for the gas, the resonators and the combination; (A2) independence, so W multiplies; (A3) Boltzmann's gas result; (A4) R and the molecule number: ideal gas. Gap: A1 is a hypothesis (A10 says the link "wohl nur dann einen physikalischen Sinn" when general). Modern proof: canonical ensemble of an ideal gas gives S = N k ln V + (3/2) N k ln T + const with k = R/N_A; equality with the oscillator k follows when both are in one thermal equilibrium (same temperature definition 1/T = dS/dE).

Numbers (all on p. 244-245; A10 pp. 565-566 the same):
| printed | inputs as printed | computed | verdict |
|---|---|---|---|
| omega = 1,62.10^-24 | k/R, R = 8,31.10^7 | 1.61952e-24 | rounding |
| m_H = 1,64.10^-24 g, "da H = 1,01" | 1.01 omega | 1.63571e-24 | rounding (from omega = 1,62: 1.636) |
| 1/omega = 6,175.10^23 | R/k | 6.17469e23 with unrounded k 1.34582e-16; 6.17385e23 with printed 1,346; 6.17284e23 as 1/1,62 | follows from unrounded k; no error |
| "O. E. Meyer ... 640.10^21" | - | = 6.40e23 | |
| N = 1013200/(R.273.omega) = 2,76.10^19 | | 2.7577e19 | rounding |
| alpha = (3/2) omega R = (3/2)k = 2,02.10^-16 | | 2.01873e-16 | rounding |
| e = epsilon omega = 4,69.10^-10 "elektrostatisch" | epsilon NOT printed | with epsilon = 9654 . c = 2.896e14 esu: 4.69044e-10 | epsilon = e/omega = 2.89593e14 esu = 9653.1 emu per mol (our inference) |
Drude's values: N = 2,1.10^19, alpha = 2,65.10^-16 (l.c. p. 578). Richarz 1,29.10^-10; J. J. Thomson "neuerdings" 6,5.10^-10.

### 4.5 Claim of accuracy (P-V p. 245 = A10 p. 566; word for word)
"Alle diese Beziehungen beanspruchen, wenn die Theorie überhaupt richtig ist, nicht annähernde, sondern absolute Gültigkeit. Daher fällt die Genauigkeit der berechneten Zahlen wesentlich mit derjenigen der relativ unsichersten, der Strahlungsconstanten k, zusammen, und übertrifft somit bei weitem alle bisherigen Bestimmungen dieser Grössen. Ihre Prüfung durch directere Methoden wird eine ebenso wichtige wie notwendige Aufgabe der weiteren Forschung sein."
Translation by the agent: If the theory is right at all, all these relations claim not approximate but absolute validity. The accuracy of the computed numbers is therefore essentially that of the relatively most uncertain one, the radiation constant k, and so exceeds by far all earlier determinations of these quantities. Their test by more direct methods will be a task of further research as important as it is necessary.
Note: the print gives no number for the uncertainty of k.
