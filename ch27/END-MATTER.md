## Symbols used in individual sections

| Section | Symbols | Meaning |
|---|---|---|
| 27.1 | $X,Y,A,W,H,Q,a,g,h,t,\gamma,\theta,\phi,\epsilon$ | Diagram coordinates and area, work and heat, per-mass potentials, Gibbs’s temperature and energy, area factor and Maxwell’s temperature and thermodynamic function. |
| 27.2 | $x,c,H,q,a,i,f$ | Mass fraction, plane intercept, Hessian, quartic residual, specific Helmholtz energy, phase index and finite-mixture energy infimum. |
| 27.3 | $x,y,z,a,b,c,C,L,P,d,g$ | Scaled coordinates and labels in the contact constructions. $C$ labels the critical point, $L$ the liquid, $P$ pressure lines, $d$ the ray direction and $g$ the plane intercept. |
| 27.4 | $x,X,A,B,C,M,i,q,Q,W,\sigma$ | Admissible coordinates, labels of the two portions, heat capacity, molar mass, component index, energy transferred, heat and work, and entropy variable of integration. |
| 27.5 | $J,A,B,C,c,h,p,t,v,M,W,X,\lambda,a,b,k$ | Historical coefficients and heat-unit factors, Massieu’s and Gibbs’s variables, molar mass, total work done by the sample, extensive vector, scale factor, and the functions distinguished in the text. |
| 27.6 | $a,b,c,f,g,h,x,y,z,D,J,M,W,i,q,\alpha,\tau,\pi,\xi$ | Phase parameters, matching equations, local coordinates, dimension, derivative matrix, total mass, constraint row, component and phase indices, mass fraction of water in the compound, temperature and pressure offsets, and mass of compound formed. |
| 27.7 | $H,a,c,C,r,M,t,v,i,y$ | Constituent integration constant, specific gas constant and constant specific heat at fixed volume, historical particle-count proportionality, counts and state coordinates, component index, and exponential argument in the limiting calculation. |
| 27.8 | $q,x_a,P_a,C_x,W_G,W_P$ | Charge delivered, work parameters, generalized forces, heat capacity under fixed parameters and work delivered to the cell by gravity and pressure. |

The symbols $d$, $\delta$ and $\Delta$ mark differentials, virtual variations or path increments, and finite changes as specified in the text.

## Not found

- The exact day on which Gibbs’s private 1873 copies were distributed and the day on which each bound Academy part was released remain unestablished. The author’s later account distinguishes the circulation of sheets from the issue of the parts.
- The date Maxwell sent a cast to Gibbs and the date of receipt remain unresolved. The dated letters about making and examining models, the published plate and the later evidence of sending establish different acts.
- The correction history of individual symbols between Gibbs’s 1876 first print and the 1906 edition remains unresolved. No first-print erratum was found for Massieu’s conflicting descriptions on p. 860, or for the two Gibbs readings discussed in §27.5.
- The original voltage series and instrument calibrations for Helmholtz’s comparison, and the original title leaf of the 1892 German translation, were unavailable.

## Problems

1. A reversible Carnot cell between 300 and 310 K spans an entropy difference of 2 J/K. Find the two signed isothermal heat transfers, the net work and how the net work changes if the temperature interval is halved with the colder temperature fixed.
2. In (27.66), find the mixture’s lowest energy at $(s,v)=(13/4,5/2)$ and calculate the difference between the homogeneous energy and the energy of that mixture.
3. In a three-contact model with translated, scaled coordinates and projected contact points $(0,0),(2,0),(0,4)$, calculate the fractions needed at $(1/2,1)$. Would $(2,2)$ be accessible from the same three contacts?
4. Two parts can exchange heat freely and have temperatures 300 K and 320 K. What are the first-order entropy and energy changes associated with a positive energy transfer of 10 J into the colder part? Which equilibrium criterion does this variation violate if the parts are claimed to be in equilibrium?
5. For a one-component ideal gas at fixed amount, Euler and Gibbs–Duhem give $d\mu=-s_m\,dT+v_m\,dp$, with $s_m$ and $v_m$ molar. At fixed $T$ integrate from $p_1$ to $p_2$. State the required regularity and positive pressure conditions.
6. With two independent components and three coexisting phases, compute the regular local dimension. If two constraint derivatives become proportional, is the regular count justified? Explain what the linearized count does and what can still be decided only from the full equations.
7. Put two distinguishable ideal gases at a common temperature and pressure in volumes of ratio 3:1. Take 3 mol and 1 mol. Calculate the entropy change, the final partial pressure fractions and what the entropy change would be with the same gas in both parts.
8. At 300 K the temperature slope of the electromotive force is $-0.05$ percent per kelvin in a reversible cell. Find the signed heat into the cell per joule of work delivered. If the slope’s displayed last digit was rounded to the nearest 0.01 percentage point, give the corresponding interval for the magnitude of that ratio at fixed temperature.

## Solutions

1. The hot step receives $310\times2=620$ J and the cold step receives $-300\times2=-600$ J. The two adiabatic steps exchange no heat. Net work is 20 J. With a 5 K interval it is 10 J by (27.2).
2. The target point is one quarter of the first contact and three quarters of the second. The plane gives $20(13/4)-10(5/2)+7=47$. The entropy residual vanishes and the homogeneous energy lies above the plane by $(5/2-1)^2(5/2-3)^2=9/16$.
3. Coordinate matching gives fractions $1/4$ at the second contact and $1/4$ at the third, leaving $1/2$ at the first. For $(2,2)$ the second and third fractions would be 1 and $1/2$, forcing a negative first fraction. It lies outside the contact triangle.
4. The first-order entropy change at fixed total energy is $10(1/300-1/320)=1/480$ J/K, with zero total energy change. The positive sign violates the stationary maximum-entropy condition. For an energy comparison at fixed total entropy, that same added entropy of $10/300$ in the colder part requires removing energy $320(10/300)$ from the hotter part. The total energy then falls by $2/3$ J to first order.
5. The ideal-gas volume is $v_m=RT/p$, so $\mu(T,p_2)-\mu(T,p_1)=RT\log(p_2/p_1)$. Both pressures must be positive on the same smooth, homogeneous ideal-gas branch. The result compares the same chemical component reference.
6. With three independent constraints on four intensives the dimension is one. If the rows become dependent the dimension of the linearized nullspace increases. Without the local constant-rank assumptions that dimension need not be the dimension of actual nearby coexistence states, since nonlinear terms can constrain the solution set.
7. The partial pressure fractions are $3/4$ and $1/4$. Equation (27.363) gives $R(1\,\mathrm{mol})[3\log(4/3)+\log4]=R(1\,\mathrm{mol})\log(256/27)\simeq 2.24934\,R(1\,\mathrm{mol})$. With one gas the specific volumes and temperatures are already equal, so the entropy change is zero in that model.
8. The signed ratio in (27.424) is $300(-0.05/100)=-0.15$. The cell releases 0.15 J of heat for every joule of electrical work. Magnitudes of the printed slope between 0.045 and 0.055 percent per kelvin give a rounding interval of $[0.135,0.165]$ at 300 K.
