## I. Planck, January 1912 (IMG, p. 642-656 read in full)

Head: "Über die Begründung des Gesetzes der schwarzen Strahlung; von Max Planck", Annalen der Physik (4) 37, 1912, p. 642-656. "Im Auszug vorgelegt in der Deutschen Physikalischen Gesellschaft, Sitzung vom 12. Januar 1912." Signed "Berlin, Dezember 1911." "Eingegangen 14. Januar 1912." (p. 656). Issue date not seen. First printing. Scan https://archive.org/details/sim_annalen-der-physik_1912_37_4 (leaf = page - 597; p. 642 = leaf 45; p. 656 = leaf 59).

Purpose (p. 642-643): the old derivation uses a continuous U in electrodynamics and a discrete U in statistics. "Der Widerspruch der beiden Betrachtungsweisen ist evident" (p. 643). He aims at a derivation free of inner contradiction, "an der es bisher, streng genommen, fehlte" (p. 643). He says it is probably not the only one or the best one (p. 643).

Symbols: f electric moment; K, L constants of the oscillator (1)-(2); E_z field; nu_0 own frequency (3); A_n, B_n Fourier coefficients, period T-gothic (5); omega, omega_0; tau absorption interval (9); J_nu intensity (17); eta PROBABILITY of emission at U = n epsilon (as July); p proportionality factor (19); P_n (20); tau_1 time to absorb one epsilon (28); e, m electron charge and mass (32).

Assumptions (p. 643-645):
(a) cavity with mirror walls and many resting oscillators of one frequency, too far apart to act on each other directly;
(b) the radiation damping term is DELETED: K f + L f'' = E_z (4). He says this contradicts classical electron theory, only inside or at the surface of the oscillator (p. 644);
(c) emission only at an instant when U = n h nu_0; whether it emits is left to chance; the causes are hidden (p. 644; he compares chemical reactions and radioactive decay);
(d) then the WHOLE U is emitted and U starts again at 0 (p. 644-645);
(e) NEW against July: "Das Verhältnis der Wahrscheinlichkeit, daß keine Emission stattfindet, zu der Wahrscheinlichkeit, daß Emission stattfindet, ist proportional der Intensität der den Oszillator erregenden Schwingung." (p. 645), i.e. (1-eta)/eta = p J (19);
(f) p is fixed by the classical (Rayleigh) law at large intensity (p. 645, 652).
Assumption (e) is the "new physical hypothesis" that the July paper said was needed.

Chain: (1)-(8) solution of (4) from rest; (9)-(16) with estimates of the three integrals: absorbed energy in tau = (J_0/4L) tau; (18) dU/dt = J_0/4L. (20) P_n = (1-eta)^n eta. (21) U-bar = sum P_n (n + 1/2) epsilon = (1/eta - 1/2) epsilon. (22) U-bar = (pJ + 1/2) epsilon. (23) p = 3 c^3/(32 pi^2 h nu^3). (24) 1/eta = 1 + pJ. Entropy S_N = -kN sum P_n ln P_n (cites July, eq. 23). dS/dU = 1/T gives (25) U-bar = (h nu/2)(e^{h nu/kT} + 1)/(e^{h nu/kT} - 1). (26) J = (32 pi^2 h nu^3/3c^3)/(e^{h nu/kT} - 1). (27) J = 4 pi u/3, so u = (8 pi h nu^3/c^3)/(e^{h nu/kT} - 1) (agent's step).
Check by a PhD reader: every step is on the page. The estimates (13)-(16) use large omega_0 tau and replace A_n^2, B_n^2 by their means near omega_0.

Zero-point energy, verbatim p. 653: "Für T = 0 wird J = 0 und u = 0, aber U-bar = h nu/2. Dieser von der Temperatur unabhängige Energierest gehört also zur „latenten“ Energie, welche nicht zur Wärmekapazität, wohl aber zur trägen (und ponderablen) Masse beiträgt und auch die Quelle der radioaktiven Wirkungen bildet." ([U-bar stands for the printed barred U.] He cites his own 1907/1908 work on latent energy.) This says more than February: the residue has inertia and weight and feeds radioactivity.

Numbers (p. 654-655; script planck_second.py): (29) emissions per second N eta/tau_1 = (8 pi^2 nu^2/3 c^3 L) e^{-h nu/kT} N; (30) mean accumulation time (3c^3 L/8 pi^2 nu^2) e^{h nu/kT}. With L = m/e^2, e/m = 1,77 x 10^7 c (Bestelmeyer), e = 4,69 x 10^-10, c = 3 x 10^10, k = 1,35 x 10^-16, h = 6,55 x 10^-27: undisturbed oscillations 1,37 x 10^7 lambda e^{14600/(lambda T)} (33); emissions per second (2,18 x 10^7/lambda^2) e^{-14600/(lambda T)} (34); accumulation time 4,58 x 10^-8 lambda^2 e^{14600/(lambda T)} s (35), lambda in micrometres. Script recomputes all three prefactors and they agree with the print.
Open points he names (p. 655-656): the emitted wavelengths; a link of each emission with an electron given off or taken up; oscillators in matter are neither linear nor independent.

Use of work: Planck (own papers of 3 Feb and 13 July 1911, footnotes p. 652); Rayleigh law; Bestelmeyer's e/m.

## Comparison of the four forms (agent)

| | Feb 1911 | July 1911 | Report (Brussels) | Jan 1912 |
|---|---|---|---|---|
| Absorption | continuous, classical damped oscillator | continuous | continuous | continuous, radiation damping deleted |
| Emission | one quantum, rate eta n dt, any time | whole n epsilon, only at U = n epsilon, probability eta | multiples of h nu; February picture; cites both papers | as July |
| U-bar | h nu/2 + h nu/(e^x - 1) | same | same, stated, not derived | same |
| Link to radiation | from classical limit, eta = 2 sigma nu | missing, needs new hypothesis | u = (8 pi nu^2/c^3)(E-bar - epsilon/2), not derived | (1-eta)/eta = pJ, p from classical limit |
| Entropy | counting W = (N+P)!/(N!P!) | -k sum P ln P | | -k sum P ln P |
x = h nu/kT.
