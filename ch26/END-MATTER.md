## Symbols used in individual sections

| Section | Symbols | Meaning |
|---|---|---|
| 26.1 | $A,C,H,M,h,l,\alpha,\delta,\epsilon,\rho$ | Area, comparison capacity, reference pressure, specimen mass, level difference, graph ordinate, expansion coefficient, compressed-volume ratios and densities. |
| 26.2 | $i,j,m,s,x,y,z,X,Y,Z,P,L,U,A,\omega,C,F,u,M,c$ | Particle indices, mass, time, Cartesian coordinates and force components, period, bounds on position and speed, oscillator amplitude, frequency, energy coefficient, force and pair potential, total mass and mass-weighted speed. $A$ also denotes area and $U$ external potential energy in the force derivation. |
| 26.3 | $p_0,\kappa_T,x,A,B,a^2$ | Applied pressure, compressibility, gas mole fraction, and the intercept, slope parameter and capillary quantity in Mendeleev’s fit. |
| 26.4 | $i,j,m,C,F,u,G,\alpha,\beta,\gamma,\delta,\rho,\varrho,k_{\rm B},N_{\rm A}$ | Pair indices, mass, historical thermal coefficient, Boltzmann-factor difference, pair energy, pair distribution, historical expansion coefficient and equation labels, historical distance, bulk number density, Boltzmann constant and Avogadro constant. |
| 26.5 | $C,x,\alpha$ | Temperature-dependent numerator in the pressure model, repeated root and historical expansion coefficient. |
| 26.6 | $A,B,C,M,P,u,w,i,m,x,\alpha,\eta,\rho,\sigma$ | Constants, molecular weight, mass and amounts in the historical notation, pressure and volume, index, expansion variable and coefficient, packing fraction, density and sphere diameter. |
| 26.7 | $U,S,u,s,W,x,H,J,P$ | Energy and entropy, their molar forms, cycle work, gas mole fraction, primitive of the reduced pressure, signed excess area and trial reduced pressure. |
| 26.8 | $u,s,h,C,Z,\rho$ | Molar energy, entropy, enthalpy, isobaric heat capacity, compression factor and density. |
| Solutions | $x,C,I,K,p,v,\tau$ | Mixture fraction, thermal numerator, moment of inertia, kinetic energy, pressure, volume and averaging time. |

The symbols $\pi$, $\Delta$, $\partial$ and $e$ denote the circle constant, a finite difference, a partial derivative and the base of the natural logarithm. $O$ denotes a bounded-order remainder and $o$ a remainder of smaller order in the stated limit.

## Not found

- Andrews gave a critical temperature from three trials. The original individual results and a modern absolute-pressure calibration of the entire air-comparator series were unavailable.
- The initial journal printing of James Thomson's reflex diagram was unavailable in the copies consulted. Its 1912 reprint and the report of the Edinburgh presentation preserve different parts of the evidence. The date of the Belfast mixture conversation within the 1874 meeting and the exact day of Maxwell’s letter remain unresolved.
- Van der Waals did not supply all the individual corrections used in his fitted table. A few numbers in the thesis disagree at the precision displayed. The separately printed 1874 Russian meeting records and the complete 1875 book of Mendeleev were unavailable for direct comparison.
- The three catalogue datings of the photograph with Kamerlingh Onnes and van der Waals disagree. The identification of liquid helium is based on the printed experiment and its recorded time.

## Problems

1. Andrews measured a height difference of 178 mm of mercury. Convert it to a fraction of a standard atmosphere using a 760 mm reference. What pressure results when this correction is subtracted from an air-comparator estimate of 48.04 atmospheres, and what material hypothesis still enters the use of that result?
2. If the endpoint derivative of the moment of inertia changes by $8\,\mathrm{kg\,m^2/s}$ over a time interval of 2 s, calculate the finite-time correction to the kinetic energy in the virial identity. For what intervals does it vanish exactly in periodic motion?
3. A model has homogeneous volumes 1 and 3 in equilibrium at the same pressure. Find the mole fraction of gas at average volume 1.6. A third stationary volume has a positive slope of pressure with volume. What does this say about its local stability?
4. Double the contact diameter of a hard sphere at the same temperature. Find the factor by which the dilute molar second virial coefficient changes and the ratio of that coefficient to the total hard volume of one mole of the new spheres.
5. Change the fixed model constants from $a,b$ to $2a,b/2$. Use the triple-root formulas to find the ratios of critical volume, pressure, temperature and critical compression factor to their original values.
6. A gas constant is given per kilogram-molecule with pressure in kilograms-force per square metre and volume in cubic metres. What factors convert its energy units to joules and its amount units to moles? Apply them to 845 in those units.
7. At $T_r=0.9$ the signed area is positive at 0.64 and negative at 0.65. Derive its derivative with respect to pressure. Which direction must the equilibrium pressure lie from 0.64? Could there be a second pressure of equal areas in the three-root interval?
8. At critical-scaled temperature 1 and volume 1, calculate the reduced pressure and its first derivative with respect to reduced volume. What assumptions about universality would be tested by extrapolating this reduced equation to helium?

## Solutions

1. The correction is $178/760=89/380$ atmosphere, about 0.23421. Subtracting from 48.04 gives about 47.81 atmospheres. Its use as an estimate of the carbon dioxide pressure still depends on the relation used to infer the air pressure from its compression.
2. The correction is the change in $I'$ divided by $4\tau$, hence $8/(4\times2)=1$ J, with positive sign for the stated rise of $I'$. It vanishes over any integer number of periods, or whenever the two endpoint values of $I'$ coincide.
3. Equation (26.365) gives $x=(1.6-1)/(3-1)=0.3$. With the pressure held fixed the positive slope gives negative curvature of $f+pv$ at the middle stationary volume. A sufficiently small volume change lowers the function there.
4. The excluded volume is proportional to the cube of the diameter, so the coefficient rises by a factor of eight. Both before and after the change it is four times the physical volume of one mole of the model particles.
5. The volume ratio is $1/2$. The pressure ratio is $2/(1/2)^2=8$ and the absolute temperature ratio is $2/(1/2)=4$. The critical compression factor stays at $3/8$, so its ratio to its old value is one.
6. A kilogram-force metre is 9.80665 J, and one kilogram-molecule is 1000 mol. Thus $845\times9.80665/1000\simeq8.287$ J/(mol K). The extra digit in the conversion describes the arithmetic applied to the printed input.
7. Endpoint terms cancel when differentiating (26.367) because both endpoint pressures equal the trial pressure. The derivative is $-(v_{r,g}-v_{r,l})$, strictly negative for distinct endpoints. The pressure is above 0.64 and below 0.65. On the open interval of three distinct roots strict decrease precludes a second zero.
8. At $T_r=v_r=1$, $p_r=8/(3-1)-3=1$. The volume derivative there is $-24/4+6=0$. Predicting helium’s behaviour from the same reduced curve would require a common reduced equation of state with the same dimensionless coefficients. An experimental comparison requires independent critical scales and an account of where the classical model departs from the gas and liquid observations.
