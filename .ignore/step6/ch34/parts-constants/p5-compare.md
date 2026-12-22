## Q3. The comparison values: what each cited page says

### O. E. Meyer (Planck: "640 . 10^21"): PLANCK MISREAD IT BY A FACTOR 2
Opened: the English translation, "The Kinetic Theory of Gases", translated from the second revised edition (R. E. Baynes, 1899), § 121, p. 335, https://archive.org/details/kinetictheoryofg00meyeuoft (n356, IMG). The German p. 337 that Planck cites was NOT opened.
Quote: "Hydrogen is about fourteen times lighter than air, and there are therefore about 640 trillions of hydrogen molecules in 1 milligram". "Trillion" is 10^18 (same page: 770 x 60 = 46,000 trillion).
Method: N per cm^3 = summed molecular cross-section (18400 cm^2) / cross-section of one molecule (3 x 10^-16 cm^2) = 61 x 10^18 (§ 120, p. 333, OCR); then mass of gas per cm^3 divided by N.
So 640.10^18 per mg = 6,40.10^23 per GRAM of hydrogen. A g-molecule of H2 is 2,016 g: Meyer's number per g-molecule is 1,29.10^24, 2.09 times Planck's 6,175.10^23 and 2.14 times the modern value. Planck's "also nahe übereinstimmend" does not hold. (From p. 333: 61e18 x 22414 = 1.37e24 per mol, our computation.)
Prior print of this finding: H. Kangro (ed.), Planck's Original Papers in Quantum Physics (1972), note 45: "Planck interpreted Meyer's results incorrectly. For Meyer spoke of '640 trillion molecules per mg' of hydrogen." Access SEC (search extract, https://informationphilosopher.com/solutions/scientists/planck/Planck_Kangro.pdf). Type H.

### P. Drude, Ann. Phys. 1 (1900), pp. 577-578 (IMG, sim_annalen-der-physik_1900_1_3, n138-n139)
Method: electron theory of metals gives k/sigma = (4/3)(alpha/e)^2 T (20) (here k = heat conductivity, sigma = electric conductivity); silver at 18 C (Jaeger and Diesselhorst) gives alpha/e = 4,42.10^-7 (22). Then e from J. J. Thomson (p. 577: "e = 6.10^-10", which p. 578 calls nearly in agreement with electrolysis data [Richarz]) gives (23) alpha = 26,5.10^-17 and by the gas law (24) N = 0,21.10^20.
So Drude's two numbers are not independent of the value of e. Drude: "Der Grössenordnung nach".
Test (our computation): Planck's alpha/e = 2,02e-16/4,69e-10 = 4,31.10^-7, against Drude's measured 4,42.10^-7 (2.6 per cent) and modern 4,312.10^-7. Planck does not print this comparison.

### F. Richarz, Wied. Ann. 52 (1894), p. 397 (IMG, sim_annalen-der-physik_1894_52_6, n192)
Method: total charge of one sign in 1 ccm of hydrogen (from electrolysis) divided by the number of molecules, taken as N ~ 10^20: "epsilon = E/N ~ 129 . 10^-12 cm^(3/2) g^(1/2) sec^-1" (the "Helmholtz'sche Elementarquantum"). He marks the uncertainty with the sign ~ and says the extreme values of N in his table (p. 395, not read) would change it by up to 30 times and down to one twelfth. Planck quotes 1,29.10^-10 without the "~".
Our computation: E = 1,29e10 esu; divided by Planck's N = 2,76e19 it gives 4,67.10^-10. The difference from Planck is in the assumed N, not in the electrolysis.

### J. J. Thomson, Phil. Mag. (5) 46 (1898), pp. 528-545 (IMG pp. 528, 531, 543, 545; scan londonedinburgh5461898lon; p. 528 = n565)
Method: the current through a gas ionised by Röntgen rays gives n e v; the number n of ions is counted from a cloud made by sudden expansion (C. T. R. Wilson), drop size from the rate of fall.
Result p. 543: air, "8/9 x 7·3 x 10^-10 = 6·5 x 10^-10" (8/9 = correction for conduction along the wet glass walls); hydrogen, mean of four 6·7 x 10^-10, not corrected for nuclei. No uncertainty printed; the hydrogen values run from 5·5 to 8·0.

### Comparison with modern values (modern, SI 2019 exact; not from the sources)
| | Planck 1900 | modern | difference |
| h (erg s) | 6,55e-27 | 6.62607e-27 | -1.15 % |
| k (erg/K) | 1,346e-16 | 1.380649e-16 | -2.51 % |
| per mol | 6,175e23 | 6.02214e23 | +2.54 % |
| e (esu) | 4,69e-10 | 4.8032e-10 | -2.36 % |
| n per cm^3 | 2,76e19 | 2.6868e19 | +2.7 % |
| lambda_m theta (cm K) | 0,294 | 0.289777 | +1.46 % |
| sigma (cgs) | 5,296e-5 (from 0,0731) | 5.6704e-5 | -6.6 % |
Others: Meyer (as misread 6,40e23) +6.3 %; Meyer true 1,29e24 +114 %; Drude n -22 %; Richarz e -73 %; Thomson e +35 %.

## Q4. From k to the count of molecules, and the bound
Chain: k (radiation) -> omega = k/R -> 1/omega -> m_H = 1,01 omega; n = p/(R . 273 . omega); alpha = (3/2)k; e = epsilon omega.
Inputs not from radiation: R = 8,31.10^7 "für O = 16" (called "die bekannte Gasconstante"; NO source printed in either paper); H = 1,01 (no source); 1013200 dyn/cm^2 and 273 (no source); epsilon, "die bekannte Ladung eines einwertigen g-Ions" (NO value, NO source, no electrochemical equivalent printed). The task's question "which electrochemical equivalent, from whom": not printed. e/omega = 2.8959e14 esu = 9653 emu per g-ion (our inference, with c = 3e10).
Propagation: relative errors of 1/omega, e and alpha equal that of k (R and epsilon are known far better); h/k goes as lambda_m theta; k as sigma . (lambda_m theta)^3; h as sigma . (lambda_m theta)^4.
Bound from the inputs (Planck prints none): Kurlbaum's own words allow "einige Procente" from the blackness of the bolometer (1912: +2,5 %); L&P print no uncertainty; the eight A of Table I have standard error 0.65 % (scatter -4.3 to +1.4 %). Then k: about 3 % (sigma) + 3 x 0.65 % = 5 % (modern estimate, not a print value).
Actual error against modern: k = 0.934 (sigma) x 1.044 (lambda^3) = 0.975; h = 0.934 x 1.060 (lambda^4) = 0.990. The two input errors partly cancel.

## Later correction of Kurlbaum's constant (found in print)
F. Kurlbaum, "Über die Konstante des Stefan-Boltzmannschen Gesetzes", Verh. D. Phys. Ges. 14 (1912), pp. 576-580 ("Eingegangen am 3. Juni 1912"); p. 580 IMG (https://archive.org/details/verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-14, n601), pp. 576-579 OCR.
p. 580: "Diese Umstände, sowie eine Untersuchung von Th. Royds über das Reflexionsvermögen schwarzer Flächen ergeben für die von mir gemessene Konstante sigma wegen mangelnder Schwärze des Bolometers eine Korrektion von 2 bis 3 Proz., wie ich auf diesbezügliche Anfragen stets angegeben habe. Deshalb halte ich nach meinen Messungen den Wert von 5,32.10^-12 Watt + 2,5 Proz. = 5,45.10^-12 Watt für wahrscheinlich."
The same page cites his work of 1899 (Wied. Ann. 67, 846) on the emissivity of platinum black. The 0,0731 is not mentioned (pp. 576-580, machine text searched).
Our computation (in no print read): with 5,45.10^-12 and the same lambda_m theta, k = 1,385e-16 (modern +0.3 %), h = 6,740e-27 (+1.7 %), 6,001e23 per mol (-0.4 %), e = 4,826e-10 (+0.5 %).
