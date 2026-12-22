## Q4 / R3: the constants of 18 May 1899 (IMG: pp. 478, 479, 480 = sitzungsberichte1899deutsch n535-n537)

Page to image rule of this volume: K = printed page + 57 (tested on pp. 478-480).

p. 478, § 25 "Zahlenwerthe": "Die Werthe der universellen Constanten a und b lassen sich mit Hülfe der vorliegenden Messungen mit ziemlicher Annäherung berechnen."
Input 1: "Hr. F. KURLBAUM hat gefunden, dass, wenn man mit S_t die gesammte Energie bezeichnet, die von 1^qcm eines auf t° Cels. befindlichen schwarzen Körpers in 1 Secunde in die Luft gestrahlt wird: S_100 - S_0 = 0.01763 gr. cal." Footnote 2: "WIED. Ann. 65, S. 754, 1898."
Printed theory line (from eq. (52)): $\int K\cos\vartheta\,d\Omega = \pi K = 12\pi b\vartheta^4/(c^2a^4)$, with vartheta the temperature.
Mechanical equivalent "419·10^5" (erg per gr. cal); c = 3·10^10. Equation: 12 pi b (373^4 - 273^4)/(c^2 a^4) = 0.01763·419·10^5, and eq. (57): b/a^4 = 1.278·10^15.
p. 479, input 2: "von Hrn. F. PASCHEN als Mittel aus seinen besten Beobachtungen der Werth der Constanten im Exponenten der WIEN'schen Formel (55) zu 14455 [u x Celsiusgrad]". Footnote 1: "Diese Berichte, Sitzung vom 27. April 1899." Then: ac = 1.4455; a = 0.4818·10^-10 [sec x Celsiusgrad]; "und daraus nach (57): b = 6.885·10^-27 [erg x sec]."

Recomputation (script constants.py, PASS):
| quantity | from printed inputs | printed | note |
| a | 4.81833e-11 | 0.4818e-10 | rounding |
| b/a^4 | 1.27769e15 | 1.278e15 | rounding |
| b | 6.8867e-27 | 6.885e-27 | 2.5e-4 low in print; no printed input gives 6.885 exactly (rounded inputs give 6.8865 to 6.8884): a rounding in the arithmetic, not a physics error |
| length sqrt(bf/c^3) | 4.1288e-33 cm | 4.13e-33 | |
| mass sqrt(bc/f) | 5.5586e-5 g | 5.56e-5 | |
| time sqrt(bf/c^5) | 1.3763e-43 s | 1.38e-43 | 0.3 % (computed value rounds to 1.376, i.e. 1.38) |
| temperature a sqrt(c^5/(bf)) | 3.5008e32 | 3.50e32 °Cels. | |

p. 480 inputs: f = 6.685·10^-8 cm^3/(gr sec^2), footnote 1 "F. RICHARZ und O. KRIGAR-MENZEL, Anhang zu den Abhandlungen dieser Akademie vom Jahre 1898 S.110, im Auszug: Wied. Ann. 66, S.190, 1898."
p. 480: "Diese Grössen behalten ihre natürliche Bedeutung so lange bei, als die Gesetze der Gravitation, der Lichtfortpflanzung im Vacuum und die beiden Hauptsätze der Wärmetheorie in Gültigkeit bleiben". Foot: "Ausgegeben am 1. Juni." Session: "Gesammtsitzung vom 18. Mai."
p. 479 § 26: the units are "unabhängig von speciellen Körpern oder Substanzen, ihre Bedeutung für alle Zeiten und für alle, auch ausserirdische und [p. 480] aussermenschliche Culturen nothwendig behalten und welche daher als »natürliche Maasseinheiten« bezeichnet werden können."

Modern comparison (modern, not from the source; CODATA h, k): b/h = 1.039; a/(h/k) = 1.004. Kurlbaum's datum gives sigma = 5.35e-5 erg cm^-2 s^-1 K^-4, 5.6 % below the modern 5.6704e-5.

Step 5 row R3: confirmed (values, pages); the [S-ocr] use of Kurlbaum on p. 478 is now IMG: confirmed. Correction: the row's "b is derived from Wien's law, with Paschen's constant ... and Kurlbaum's radiation constant" is right; the unit of b on p. 480 is printed cm^2 gr/sec (dimensionally erg·sec requires cm^2 gr/sec: consistent).
"Natural units" quote of the row "for all times and all cultures": the print says "für alle Zeiten und für alle, auch ausserirdische und aussermenschliche Culturen".
