## F. The two inputs of the first 1911 paper (input only: the passage that Einstein uses)

### F.1 Sutherland 1910

- Head: "LXX. The Mechanical Vibration of Atoms. By William Sutherland." Footnote: "Communicated by the Author." Phil. Mag. (6) 20, no. 118, October 1910, pp.657-660. Signed "Melbourne, June 1910."
- Scan: https://archive.org/details/londonedinburg6201910lond ; p.657 = leaf 721 (p = leaf - 64); pages 657-660 read as page images (IMG). The page_numbers.json of this item is wrong.
- p.657, first sentence: "ON account of the electric origin of rigidity and of cohesion, both within and without the atom, there is no real distinction between the mechanical and the electrical vibrations of atoms, but it is convenient to distinguish as mechanical vibrations those which can be calculated without directly considering the electrical properties of an atom."
- Occasion: "recent measurements of wave-lengths by Rubens and Hollnagel for NaCl, KCl, KBr, and KI" (Phil. Mag. (6) 19, May 1910, p.761).
- Method (pp.657-658): each atom is the least circumscribing cube, edge R. The fundamental wavelength inside the atom is 2R. Shear speed (N/rho)^(1/2). Vacuum wavelength lambda = 2cR/(N/rho)^(1/2). N is from his electric theory of rigidity, not from a measured modulus. Result: lambda = 973.6 (M/rho)^(1/3)/(l rho)^(1/2).
- p.659: table for the alkali metals and halogens. For a salt he ADDS the two wavelengths. Calculated 425.3, 505.6, 656.9, 754.9 um against measured 51.7, 63.4, 82.3, 96.4 um.
- p.659, result: "The mean value of the ratio is 8·00. It is rather by chance that this ratio comes so exactly to 8".
- p.659: "we have found the calculated mechanical period of vibration and wave-length to be nearly three octaves below the lowest experimental period and length yet measured in each case."
- Recomputation (inputs1910.py): 7 of 9 table wavelengths reproduce within 0.1 %. Cl and Br do not: 321 um and 487 um from the printed 10^-6 M l^(1/2) (2.1, 2.7). The values used in the sums would need 1.90 and 2.60. Not reproduced; cause not determined. The table prints Cl 351.6 (checked at enlargement); the sums use 354.6 (NaCl and KCl). One of the two is a misprint.

Difference from Einstein's report of it (p.170, "half wavelength = distance of neighbour molecules"; agreement in order of magnitude):
- On pp.657-659 Sutherland's calculated wavelengths are 8 times the measured ones. He reads this as a fixed ratio (three octaves), not as equality.
- Einstein's sentence states "same order of magnitude" for elastic frequencies against infrared frequencies. A factor of 8 is the measured relation in Sutherland's own table. Note for the entry: do not write that Sutherland found agreement.
- p.660 was read; it extends the period argument to compounds and cites his earlier papers. No monatomic solid and no quantum relation is used.

### F.2 Madelung 1910

- Head: "Molekulare Eigenschwingungen. Von E. Madelung." Phys. Z. 11, no. 20 (15 October 1910), pp.898-905, received 7 September 1910 (p.905). Footnote p.898: "Aus den Nachrichten der Kgl. Gesellschaft der Wissenschaften zu Göttingen. Mathematisch-physikalische Klasse. 1910. Vorgelegt von Eduard Riecke in der Sitzung d. Ges. vom 29. Jan. 1910." So this is a reprint. The Göttingen printing was not opened.
- Scan: https://archive.org/details/per_physikalische-zeitschrift_physikalische-zeitschrift_1910-10-15_20 ; leaf = page - 873 (p.898 = leaf 25). Pages 898, 903, 904, 905 read as page images; pp.899-902 only as machine text.
- p.898: "Im folgenden möchte ich auf eine quantitative Beziehung hinweisen, die zwischen der Reststrahlenwellenlänge und den chemischen und mechanischen Konstanten des Materials besteht." (translation by the agent: "In what follows I point out a quantitative relation between the residual-ray wavelength and the chemical and mechanical constants of the material.")
- Scope: cubic two-atom crystals (alkali halides); ions on a cubic lattice with elastic rods.
- p.903, the formula: n = [1,709.10^7 (M1+M2)^(2/3) / (D^(1/6) (M1 M2)^(1/2))] (C/kappa)^(1/2), lambda = 3.10^10/n. D = density, kappa = compressibility, C = 2,24, fitted to NaCl.
- p.903: "Es erscheint hiernach aber aussichtslos, zu versuchen, auf rein theoretischem Wege eine exakte Formel aufzustellen, solange die Anordnung der Atome im Kristall sowie der zwischen ihnen wirkenden Kräfte nicht näher bekannt ist." (translation by the agent: "It seems hopeless to try to set up an exact formula by pure theory while the arrangement of the atoms and the forces between them are not better known.")
- p.904, calculated / observed (um): NaCl (51,2)/51,2 (the fit); KCl 61/61,1; NaBr 62,5/about 50-55; KBr 79,5/82,3; NaJ 73,1/none; KJ 96,2/97,7; CaF2 33,3/31,6 and 24.
- p.905, conclusion 6: "Die hier gefundene Beziehung ist die erste bisher existierende zwischen mechanischen und optischen Eigenschaften eines Stoffes." (translation by the agent: "The relation found here is the first one so far between mechanical and optical properties of a substance.")
- The dependence kappa^(1/2) and density^(1/6) is the same as in Einstein's formula. This is the content of Einstein's note p.590 ("genau entspricht"). Agent's step: with M1 = M2 = M/2, (M1+M2)^(2/3)/(M1 M2)^(1/2) = 2 M^(-1/3), so n is proportional to M^(-1/3) rho^(-1/6) kappa^(-1/2), as in Einstein.
