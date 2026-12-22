## From osmotic pressure to vapour pressure and freezing point

**Modern reconstruction.** It starts from the equilibrium condition of the osmotic report ($RT\ln a_1+\int_0^\Pi\bar V_1\,du=0$, Chapter 27 potentials) and does not re-derive the historical cycles. $a_1$ is the solvent activity at $(T,p_0)$, $\bar V_1$ its partial molar volume, $n_2/n_1$ the mole ratio of solute to solvent.

### Vapour pressure

1. Assume the solute does not evaporate. Equilibrium of solvent: $\mu_1^{\rm sol}(T,p_v)=\mu^{\rm vap}(T,p_v)$, and for pure solvent $\mu_1^*(T,p^*)=\mu^{\rm vap}(T,p^*)$.
2. Assume an ideal vapour: $\mu^{\rm vap}(p_v)-\mu^{\rm vap}(p^*)=RT\ln(p_v/p^*)$.
3. Exactly, $\mu_1^{\rm sol}(p_v)=\mu_1^*(p_0)+RT\ln a_1+\int_{p_0}^{p_v}\bar V_1\,dp$ and $\mu_1^*(p^*)=\mu_1^*(p_0)+\int_{p_0}^{p^*}V_1^*dp$.
4. Subtract, with $p_0$ set to $p^*$: $RT\ln(p_v/p^*)=RT\ln a_1-\int_{p_v}^{p^*}\bar V_1\,dp$.
5. Neglect the last (Poynting) term: it is smaller than $\ln a_1$ by about $p^*V_1/RT$, liquid molar volume over vapour molar volume. Then $p_v/p^*=a_1$.
6. So $-\ln(p_v/p^*)=\frac1{RT}\int_0^\Pi\bar V_1du\simeq\Pi V_1/RT$, taking $\bar V_1$ constant at the pure value $V_1$.
7. Dilute: $\Pi V=n_2RT$ with $V\simeq n_1V_1$, so $-\ln(1-\Delta)=n_2/n_1$, $\Delta=(p^*-p_v)/p^*$.
8. Linearize: $\Delta\simeq n_2/n_1$. (An ideal mixture gives $\Delta=n_2/(n_1+n_2)$ exactly.) Error of $-\ln(1-\Delta)\to\Delta$ at $\Delta=0.043$: 2.2 %.
9. Units: $P$ g solute per 100 g solvent gives $n_2/n_1=(P/M)/(100/M')$. Hence $K=\Delta M/P=M'/100$. This is Z p. 495, $100K=M'$, and needs the solvent's molecular weight **in the vapour**.

### Freezing point

1. Assume pure solid solvent separates. At $T<T_f$: $\mu_1^{\rm s}(T)=\mu_1^*(T)+RT\ln a_1$.
2. With $\Delta_{\rm fus}G=\mu_1^*-\mu_1^{\rm s}$: $\ln a_1=-\Delta_{\rm fus}G(T)/RT$.
3. $\Delta_{\rm fus}G(T_f)=0$ and Gibbs-Helmholtz, $d(\Delta G/T)/dT=-\Delta H/T^2$, give $\ln a_1=-\int_T^{T_f}\Delta_{\rm fus}H(T')\,dT'/RT'^2$.
4. Approximation 1: $\Delta_{\rm fus}H$ constant (heat capacities of solid and liquid taken equal). Then $\ln a_1=-\Delta H\,\theta/(RTT_f)$, $\theta=T_f-T$. The leading correction for unequal capacities is of order $\Delta C_p\theta^2/(2RT_f^2)$.
5. Approximation 2: $T\simeq T_f$ in the denominator (0.7 % at 2 K below 273).
6. Approximation 3: dilute and linear, $-\ln a_1=n_2/n_1$, neglecting the change of $a_1$ between $T_f$ and $T$. So $\theta=(RT_f^2/\Delta H)(n_2/n_1)$.
7. Link with pressure: at $T_f$, $\Pi V_1=-RT_f\ln a_1=\Delta H\,\theta/T_f$. This is S p. 47 eq. (1), latent heat times $\Delta/T$.
8. Units: $\Delta H=M'W$ per kilogram-molecule, $W$ the heat of fusion per kg (numerically cal per g), $R\simeq2$. Then $\theta=2T_f^2\,(PM'/100M)/(M'W)$, so $t=M\theta/P=0.02\,T_f^2/W$. $M'$ cancels: freezing needs the heat per gram and no molecular weight of the solvent liquid.

### Concentration units and ratios

- Molality (mol per kg solvent) is $m=10P/M$, so Raoult's $t$ is 10 times the modern constant $K_f$ in $\theta=K_fm$. 18.5 corresponds to 1.85 K kg/mol.
- $t/K=2T_f^2/(M'W)$, using $R=2$. For water the theoretical values are $t=18.87$, $K=0.180$ (ratio 105); Raoult's measured 18.5 and 0.185 give 100, which R87 p. 1432 states as the ratio "égal à 100" (benzene 60).
- Van 't Hoff's concentrations are by solvent mass; his osmotic law is by solution volume. They agree only in the dilute limit.

### Why the fusion heat matters

$\Pi$ measures the work of removing solvent. Freezing removes the same solvent as ice. $\Delta_{\rm fus}H/T_f$ is the entropy of fusion, the rate at which the free energy of ice separates from that of water per degree. A large heat per gram gives a small lowering: water (79) 18.5, nitrobenzene (22.3) 70.7.
