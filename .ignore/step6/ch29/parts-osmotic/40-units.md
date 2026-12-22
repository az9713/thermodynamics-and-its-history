## R6. Calibration, heat units and work

[A p. 256](https://archive.org/details/archivesneerland2018baum/page/n289/mode/1up), [S1 p. 13](https://archive.org/details/svenskavetenskap21kung2/page/n544/mode/1up) and [Z §V pp. 491–492](https://archive.org/details/sim_zeitschrift_physikalische_chemie_1887_1/page/n496/mode/1up) choose a molecular quantity measured in kilograms, citing Horstmann. Thus the historical hydrogen example uses **2 kg** as one kilogram-molecule. Z also gives 44 kg carbon dioxide. A pressure in kilograms per square metre here counts the *weight* of the kilograms. Multiplication by cubic metres gives kilogram-force metres. For density $\rho$ in kg m⁻³, $p=10333$ kgf m⁻² at one atmosphere, $T=273$ at 0 °C, $V=2/\rho$, so $R=p(2/\rho)/273$ for that unit amount.

| Printed input | Recomputed V, m³ | Recomputed R, kgf m per kilogram-molecule per degree | Printed result |
|---|---:|---:|---|
| A p. 256 and S1 p. 13, 0.08958 | 22.326412 | 845.050611 | 845.05 |
| Z p. 491, 0.08956 | 22.331398 | 845.239322 | 845.05 |

The earlier reading accounts for all quoted digits of 845.05. Both calculations round to the integer 845 in $PV=845T$. S2 pp. 43–44 and Z p. 493 themselves use 0.08956 for the separate sugar comparison. There is no basis to change every occurrence. In conventional modern units [NIST SP 811, Appendix B.9](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9) gives $1\,\mathrm{kgf}=9.80665\,\mathrm N$. The *historical* 845.05 therefore converts to $845.05(9.80665)/1000=8.2871096$ J mol⁻¹ K⁻¹ on the kilogram-molecule scale. This conversion preserves his numerical calibration.

Heat-equivalent $A$ changes between editions. A [p. 242](https://archive.org/details/archivesneerland2018baum/page/n275/mode/1up) and [p. 267](https://archive.org/details/archivesneerland2018baum/page/n300/mode/1up), [S1 p. 20](https://archive.org/details/svenskavetenskap21kung2/page/n551/mode/1up) use $1/423.55$ heat units per kgf m, hence $AR=1.995160$. [S3 p. 53](https://archive.org/details/svenskavetenskap21kung2/page/n584/mode/1up) and [B p. 79](https://archive.org/details/diegesetzedesch00bredgoog/page/n88/mode/1up) actually print $846.05/423.55=1.995$. The quotient is 1.997521, whereas 845.05 recovers their 1.995. Z uses $1/423$, hence $AR=1.997754$ (about 0.112% below 2). The thermal scale is kilogram-calories per kilogram-molecule per degree, numerically the same as calories per mole per degree. Do not apply a second modern calorie conversion to an already converted mechanical value.

Z p. 492 uses this approximation in **two distinct operations**. Express the delivered work below in his thermal units, for $i=1$.

- Add the volume occupied by one molecular quantity at fixed pressure and temperature, e.g. into a very large reservoir or in a saturated phase change. The constant-pressure product is $APV=ART\simeq2T$. Here one molecular quantity describes the increment in volume at the stated density.
- Expand a **fixed** molecular quantity reversibly and isothermally. With $\delta=(V_2-V_1)/V_1$ and $\epsilon=(P_1-P_2)/P_1$, Boyle’s law gives $1+\delta=1/(1-\epsilon)$. Exact work in this model is $ART\ln(1+\delta)=-ART\ln(1-\epsilon)$. To first order $ART\delta\simeq2\delta T$. Z’s printed $2\Delta T$ means twice the small fraction times absolute temperature. Temperature stays fixed. At doubling, the fixed-amount work is $ART\ln 2$.

## A modern derivation from the solvent’s chemical potential

This reconstruction uses Chapter 27. Fix temperature $T$, pure solvent pressure $p_0$, and a uniform binary solution of solvent 1 and one stable neutral solute 2 with $x=n_2/(n_1+n_2)$. Assume no gravity head, electric potential difference, chemical reactions or solute leakage. Transfer of a small $dn_1$ from bath to solution changes the Gibbs energy of the two parts under their imposed pressures by $(\mu_1^{\rm sol}-\mu_1^*)dn_1$. Equilibrium for either sign gives equality. Use the pure liquid at $(T,p_0)$ for the solvent standard state and the dimensionless solvent activity $a_1$ at **that same pressure**. Since $(\partial\mu_1/\partial p)_{T,x}=\bar V_1$ by differentiating $G$ first in $p$ and then in $n_1$, comparison with the compressed solution gives exactly
$$
0=\mu_1(T,p_0+\Pi,x)-\mu_1^*(T,p_0)
 = RT\ln a_1(T,p_0,x)+\int_0^\Pi\bar V_1(T,p_0+u,x)\,du .
$$
The integration at fixed composition compares equilibrium states. It need not describe the path of the osmosis experiment. Positive $\bar V_1$ and $a_1<1$ give a unique positive balancing pressure locally near pure solvent.

An ideal mixture gives $a_1=1-x$ directly. The leading term needs less. At fixed $T,p_0$, extensivity gives $G=n_1\mu_1+n_2\mu_2$. Differentiating and subtracting $dG=\mu_1dn_1+\mu_2dn_2$ yields $(1-x)d\ln a_1+x\,d\ln a_2=0$. Assume a regular dilute solute activity on a fixed standard state, $a_2=K_*x\exp f(x)$ with $0<K_*<\infty$, $f(0)=0$ and bounded $f'$ near zero. This is an independent dilute mixing premise. Thus
$$
\frac{d\ln a_1}{dx}=-\frac{1+x f'(x)}{1-x},
\qquad
\ln a_1(x)=\ln(1-x)-\int_0^x\frac{y f'(y)}{1-y}\,dy=-x+O(x^2),
$$
using $a_1(0)=1$. Smooth volumes give $\bar V_1=V_1^*+O(x)+O(u)$ with $V_1^*>0$ the pure solvent molar volume at $(T,p_0)$. Boundedness away from zero first implies $\Pi=O(x)$, then the integral is $V_1^*\Pi+O(x^2)$. Hence $\Pi=RTx/V_1^*+O(x^2)$. As the actual solution molar volume $V/(n_1+n_2)=V_1^*+O(x)$ at the balancing pressure, $c_2=n_2/V=x/V_1^*+O(x^2)$. Consequently
$$
\lim_{x\to0}\frac{\Pi}{c_2 RT}=1,\qquad
\Pi V=n_2RT[1+O(x)] .
$$
All big-O coefficients here are at fixed $T,p_0$. Even for exact ideal mixing and constant $\bar V_1$, the pressure is $-RT\ln(1-x)/\bar V_1$. Linear concentration dependence remains a leading approximation. The assumptions exclude concentration-dependent changes in particle number and do not supply a universal correction for aqueous salts.
