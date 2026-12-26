"""Chapter 27. Gibbs surfaces and chemical equilibrium."""
import sympy as s
from phase9_steps import R,rounded


def ch27(case,given):
    def test(refs,note,*checks):
        case(27,refs,note,*checks)
    def printed(refs,note,*checks):
        case(27,refs,note,*checks,kind='historical')
    a,b,c,d,e,f,g,h,i,j,k,l,m,n,p,q,r,t,u,v,w,x,y,z=s.symbols(
        'a b c d e f g h i j k l m n p q r t u v w x y z',positive=True)
    pi,ln,exp,sqrt=s.pi,s.log,s.exp,s.sqrt
    def checkseq(seq,targets):
        return [rounded(s.N(Z,32),D) for Z,D in zip(seq,targets.split(),strict=True)]
    test('3 60 60.2 60.3 77 78 80 83 84 85 90 91 92 95 95.2 95.3 95.4 95.5 99 109 109.2','With work positive out, subtract pressure work from reversible heat. On an ideal free expansion constant energy fixes temperature, so the entropy integral uses a/v. The two isotherms of a rectangular entropy cycle give the net heat.',
         (t*x-p*y)+p*y-t*x,s.integrate(a/v,(v,u,2*u))-a*ln(2),rounded(ln(2),'.693'),
         t*(x-y)+u*(y-x)-(t-u)*(x-y))
    P=s.Function('P')(x,y)
    V=s.Function('V')(x,y)
    jac=lambda A,B:A.diff(x)*B.diff(y)-A.diff(y)*B.diff(x)
    test('117 117.2 119 120 120.2 129 133 134 134.2 135 136 140 141 141.2 142 144 144.2 144.3 145 146','For clockwise orientation differentiate the coefficients of p dV. Mixed derivatives of V cancel. Reversible cycle heat has the same integral on each small patch, hence the same continuous area density.',
         (P*V.diff(x)).diff(y)-(P*V.diff(y)).diff(x)-jac(V,P),
         jac(x,y)-1,jac(V,P)+jac(P,V))
    test('151 152 154 155 159 159.2 160 161 163 169 171 172 176 177 178 180 180.2 180.3 180.4 180.5 180.6 182 183 184 185 186','Invert the pressure square on the positive branch. Integrate both rectangles in physical pressure. Reflection changes orientation. A shear in pressure leaves the determinant unchanged.',
         jac(x,sqrt(y))-1/(2*sqrt(y)),s.integrate(2*jac(x,sqrt(y)),(y,4,9))-2,
         s.integrate(2*jac(x,sqrt(y)),(y,16,21))-2*(sqrt(21)-4),
         jac(-x,y)+1,jac(x,y-s.Function('f')(x))-1)
    ideal=v**(-a/c)*exp(z/c)
    test('190 190.2 192 193 193.2 193.3 194 195 196','Use T=U_s and p=−U_v for the exponential energy. Differentiating p in entropy gives the area multiplier p/c.',
         ideal.diff(v)+a*ideal/(c*v),ideal.diff(z)-ideal/c,
         ideal.diff(v,z)-ideal.diff(v)/c,ideal.diff(v,z).subs({a:1,c:R(3,2)})+R(4,9)*ideal.subs({a:1,c:R(3,2)})/v)
    test('204 204.2 204.3 216 216.2 216.3 216.4 216.5 216.6 216.7 216.8 217 218 219 220 221 222 228 231 231.2 231.3 231.4 231.5 231.6 231.7 231.8 231.9 231.10 231.11 231.12','Legendre transforms cancel each exchanged differential. Check all four coordinate pairs with arbitrary twice differentiable generating functions and the same determinant order.',
         t*x-p*y+p*y+v*b-(t*x+v*b),t*x-p*y-t*x-z*a-(-p*y-z*a),
         t*x-p*y-t*x-z*a+p*y+v*b-(-z*a+v*b),
         jac(x,P.diff(x))-jac(y,-P.diff(y)),
         jac(x,P.diff(x))-jac(P.diff(y),y),
         jac(-P.diff(x),x)-jac(y,-P.diff(y)),
         jac(-P.diff(x),x)-jac(P.diff(y),y))
    test('298 298.2 298.3 298.4','For a unit-area Jacobian the image of two basis vectors has determinant one. Resolve the second vector perpendicular to the first. The four choices of base and corresponding altitude preserve this product.',
         *(s.det(s.Matrix([[q,d],[0,1/q]]))-1 for q in (a,b,c,e)))
    L=(1-x)*(u-t*a+p*b)+x*(v-t*c+p*d)+t*z-p*y
    test('337 340 341 342 347 348 348.2 349 349.2 349.3 357 362 362.2 365 365.2 367','Differentiate the constrained weighted energy in both multipliers, both phase coordinates and the fraction. Positive interior fractions force common slopes. The fraction equation equates intercepts.',
         L.diff(t)-z+(1-x)*a+x*c,L.diff(p)+y-(1-x)*b-x*d,
         L.diff(x)-(v-t*c+p*d)+(u-t*a+p*b),
         L.diff(a)+t*(1-x),L.diff(c)+t*x,L.diff(b)-p*(1-x),L.diff(d)-p*x)
    test('369 369.2 372 373 374 375 376 377 382 382.2 387 392 1002','Differentiate the common tangent intercept along coexistence. Cancel the phase coordinate changes. Latent heat is TΔs and the common intercept gives Δu=TΔs−pΔv. Affine bounds commute with mixtures.',
         t*x-p*y-t*x-z*a+p*y+v*b+z*a-v*b,
         (d-b)*(c-a)/(d-b)-(c-a),(t*c-p*d+u)-(t*a-p*b+u)-t*(c-a)+p*(d-b),
         (1-x)*(a+b*y)+x*(a+b*z)-a-b*((1-x)*y+x*z))
    test('433 435 437 438 439 445 447 458 464','Both local derivatives can be positive while the higher-entropy branch starts below the first. With global strict increase the generalized inverse at f(S,V) equals S because every larger S is excluded.',
         (10+x).diff(x)-1,(x-2).diff(x)-1,(10+x).subs(x,0)-10,(x-2).subs(x,2))
    gap=(v-1)*(v-2)**2*(v-3)**2
    lam=1/(2*(1-e))
    test('472 472.2 493 497 499 500 503 504 505 506 508 510 513 515 516','A dependence among augmented coordinates preserves both mass and barycenter. For the nonclosed sheet mix volumes 1+ε and 2. The excess tends to zero without a minimizing mixture at 3/2 since exact contacts have volumes at least two.',
         (y-z)+(z-x)+(x-y),x*(y-z)+y*(z-x)+z*(x-y),
         gap.subs(v,2),gap.subs(v,3),lam*(1+e)+(1-lam)*2-R(3,2),
         s.limit(lam*gap.subs(v,1+e),e,0),2+R(3,4)-R(11,4))
    test('518 527 538 542 550 551 568 571 573 577 579 582 582.2 586 587 588','Recover the central point by convex interpolation. For a supporting normal, vertical upward motion forces a nonnegative last coordinate. Zero would force the whole normal to vanish by opposite interior displacements. Normalize and average the nonnegative contact gaps. Each active interior gap has zero gradient.',
         ((x+t*h)+t*(x-h))/(1+t)-x,(-a/g)*g+a,
         (1-x)*(u-a-b*y)+x*(v-a-b*z)-((1-x)*u+x*v-a-b*((1-x)*y+x*z)))
    det=a*c-b*b
    test('606 610 611 612 612.2 618 620 621 623 624 632 641 642 642.2 643 645 645.2 646 646.2 646.3 647 649 650 651 654 654.2 655 655.2 655.3','Complete the Hessian square. Use the pressure constraint to eliminate volume for cp and temperature constraint to eliminate entropy for isothermal curvature. A zero eigenvalue leaves higher powers undecided.',
         a*(x+b*y/a)**2+det*y*y/a-a*x*x-2*b*x*y-c*y*y,
         a-b*b/c-det/c,c-b*b/a-det/a,t*c/det-t/a-t*b*b/(a*det),
         *((x*x+term).diff(y,2).subs(y,0) for term in (y**4,-y**4,y**3)))
    off=z-2-v/2
    well=(v-1)**2*(v-3)**2
    plane=20*z-10*v+7
    energy=plane+off**2+well
    pressure=-energy.diff(v)
    iso=pressure.subs(z,2+v/2)
    test('657 658 659 660 664 669 669.2 670 679 680 681 683 683.2 683.3 683.4 691 692 693 694 695 696 697 698 699 702 703 704 705 706 708 709','Shear to y=s−2−v/2. The nonnegative double well has contacts at 1 and 3 and positive curvature outside. Their chord replaces the interior well. Differentiate before evaluating the two example points.',
         energy.diff(z)-20-2*off,well.diff(v,2)-12*(v-2)**2+4,
         *(well.diff(v).subs(v,val) for val in (1,3)),pressure-10-off+well.diff(v),
         energy.subs({z:3,v:2})-48,plane.subs({z:3,v:2})-47,
         energy.diff(z,2)-2,energy.diff(v,z)+1,s.hessian(energy,(z,v)).det()-2*well.diff(v,2),
         off.subs({z:R(21,8),v:R(5,4)}),well.subs(v,R(5,4))-R(49,256),well.diff(v,2).subs(v,R(5,4))-R(11,4))
    test('714 715 715.2 717 718 719 720 721 722 723 916 917 919 921 922 926 926.2 926.3 932 933 934 935 935.2 935.3 941 942 946 947 948 951 952 953 954','At T=20 eliminate entropy. The pressure excess integrates to zero across the two outer roots. Root motion contributes no boundary term, so the equal-area residual decreases with trial pressure. Spinodal roots have nonzero second derivatives here.',
         (energy-20*z).subs(z,2+v/2)+10*v-7-well,iso-10+well.diff(v),
         *(iso.subs(v,i)-10 for i in (1,2,3)),s.integrate(iso-10,(v,1,3)),
         (iso-p).diff(p)+1,*(iso.diff(v).subs(v,2+i/sqrt(3)) for i in (-1,1)),
         iso.diff(v,2).subs(v,2+1/sqrt(3))+24/sqrt(3))
    test('735 735.2 736 737 740 743 745 746 747 749 755 759 762','Subtract the endpoint gradients and divide the integrated Hessian by chord length. Continuity gives the limiting null vector. Double contact at both ends yields a third derivative zero by repeated Rolle. An affine tangent contributes no third derivative.',
         (a+b*x).diff(x,3),s.det(s.Matrix([[a,b],[b,b*b/a]])),
         *(s.Matrix([[a,b],[b,b*b/a]])*s.Matrix([-b/a,1])))
    slope=-b/a
    curve=-(d*slope*slope+2*e*slope+f)/a
    test('765 766 767 767.2 768 771 772 775 775.2 779 783 787','Differentiate the isothermal entropy constraint twice. Substitute its first and second derivatives into the third derivative of the transformed potential. These give the two vanishing pressure derivatives along the limiting chord.',
         a*slope+b,a*curve+d*slope**2+2*e*slope+f,
         g+2*f*slope+e*slope**2+b*curve-(g+3*f*slope+3*e*slope**2+d*slope**3),
         c+b*slope-det/a)
    vdw=R(3,2)*exp((z-R(8,3)*ln(3*v-1))*R(2,3))-3/v
    Hess=s.hessian(vdw,(z,v)).subs({z:R(8,3)*ln(2),v:1})
    test('788 790 791 792 793 794','At reduced volume and temperature one, entropy is 8 ln 2/3. Evaluate the Hessian and annihilate the proposed direction.',
         Hess[0,0]-R(2,3),Hess[0,1]+R(8,3),*(Hess*s.Matrix([4,1])))
    shift=sqrt(101)-10
    test('802 811 813 815 817 825 828 830 831 832 833 837 839','Energy extracted at constant entropy is bounded by the equilibrium vertical gap. At fixed energy solve the entropy quadratic using its increasing branch. For a reservoir insert its opposite volume and entropy changes.',
         47+20*shift+shift**2-48,rounded(shift,'.04988'),rounded(20+2*shift,'20.10'),
         -x-(t*(-y)-p*(-z))-(-x+t*y-p*z))
    test('851 856 857 861 868 870 870.2 873 876 883 885 886 888 888.2 888.3 888.4 902 902.2 908 909 909.2 910 911 912 913 914','Negating energy changes the vertical orientation. Take the normal dot product with the tangent displacement and rescale both axes before computing angles. Substitute reversible heat into dU to obtain the volume term.',
         -p*x+t*y+(p*x-t*y),t*(c*x/t+b*y)-p*y-c*x-(t*b-p)*y,
         rounded(180*s.atan(R(1,2))/pi,'26.57'),180*s.atan(1)/pi-45,pressure-10-off+4*(v-1)*(v-2)*(v-3))
    mat=s.Matrix([[1,1,1],[R(5,2),R(7,2),R(9,2)],[1,3,1]])
    test('958 959 961 961.3 962 964 965 969 973 973.2 973.3 976 977 984 987','Use Cramer’s rule for the normalized contact matrix. Affinely dependent columns permit a zero-sum perturbation. Solve the sample interior, boundary and exterior points and recover energy from the tangent plane.',
         mat.det()+4,*(mat.inv()*s.Matrix([1,R(23,6),R(5,3)])-s.Matrix([R(1,6),R(1,3),R(1,2)])),
         *(mat.inv()*s.Matrix([1,3,2])-s.Matrix([R(1,2),R(1,2),0])),
         *(mat.inv()*s.Matrix([1,R(5,2),2])-s.Matrix([R(3,4),R(1,2),-R(1,4)])),
         plane.subs({z:R(23,6),v:R(5,3)})-67,(1-x)*u+x*w-((1-x)*u+x*w))
    test('1015 1026 1040 1040.2 1040.3 1040.4 1042 1046 1047 1053 1054 1056 1059 1060 1061 1061.2 1061.3 1064 1065 1067 1067.2 1068 1069 1070 1071 1072 1073','At positive temperature adjust energy by q to cancel the entropy change. Integrating 1/T preserves strict order on a connected feasible branch. The second square-root branch starts at 2, excluding the first branch’s entropy 1.',
         (x+q/t).subs(q,-t*x),s.integrate(1/t,(q,u,u+w))-w/t,sqrt(1)-1,2+sqrt(1)-3,2+sqrt(0)-2)
    flow=x/(1-3*x*t)
    test('1085 1107 1108 1108.2 1108.3 1109','A strict entropy maximum bounds an invariant neighborhood by its boundary entropy. Mere monotonicity is insufficient. Differentiate the cubic along the proposed solution, whose pole is at positive time for positive initial x.',
         flow.diff(t)-3*flow**2,(flow**3).diff(t)-9*flow**4,(1/flow).subs(t,1/(3*x)))
    du=t*x-p*y+m*z
    test('1114 1119 1119.3 1125 1127 1131 1134 1137 1137.2 1137.3 1137.4 1138 1138.2 1138.3 1138.4 1138.5 1138.6 1138.7 1138.8 1138.9 1138.10 1144 1155 1172 1180 1181 1181.2 1190 1190.2 1191 1193 1196','Transfer entropy, volume and mass with opposite increments. Two-sided freedom kills each independent coefficient. For an absent species the excess potential multiplies a nonnegative increment. A selective membrane tests only its allowed transfer vector.',
         du-u*x+q*y-n*z-((t-u)*x-(p-q)*y+(m-n)*z),
         (du+p*y-m*z)/t-x,m*z+n*w-m*(z+w)-(n-m)*w,
         (m*a+n*b)*x-m*a*x-n*b*x,(m*k*x).diff(x)-k*m)
    nu=s.Matrix([[-a,-b,a+b]])
    K=s.Matrix([[1,0],[0,1],[a/(a+b),b/(a+b)]])
    test('1200 1201 1202 1205 1206 1207 1208 1209 1210 1213 1214 1214.2 1214.3 1220 1221 1226 1229 1236 1239 1239.2 1488 1968 1974 1976','Substitute the extent variation in chemical work. Independent reaction columns annihilate the elemental amounts, so potentials orthogonal to all reactions are combinations of conservation rows by rank-nullity. Check both balances in mass units and the 1 to 8 example.',
         *(nu*K),sum(nu),(nu*s.Matrix([x,y,z]))[0].subs({a:1,b:8})+x+8*y-9*z,
         (x*m*q+y*n*q).diff(q)-x*m-y*n)
    test('1244 1245 1246 1249 1257 1258 1273 1280 1281 1282','Subtract the tangent cost for material removed. Extensive daughter phases contribute their excess times amount. The interface term scales as length squared and reverses the sign below the cubic threshold.',
         (l*u-l*du).diff(l)-u+du,(-2*l+l**R(2,3)).subs(l,R(1,8)),(-2*x**3+x**2)-x**2*(1-2*x))
    test('1299 1306 1313 1324 1325 1325.2 1326 1332 1339 1350 1352','Minimize squared distance along both scalings of the nearest cone point. Orthogonality makes the normal product with P strictly negative, hence c positive. Divide by c. In the nonclosed example each generator imposes a bound tending to minus infinity.',
         ((l*x)**2+(l*y+1)**2).diff(l).subs(l,1)-2*(x*x+y*(y+1)),
         x*x+(y+1)*y-(x*x+(y+1)**2)+y+1,(-d*x+c*y)/c-(y-d*x/c),k*(-1-l/k)+k+l)
    dens=s.Function('e')(z,v)
    test('1360 1361 1362 1368 1368.2 1382 1384 1387 1387.2 1391 1392','Differentiating V e(S/V,m/V) along a scaling leaves the intensive gradient unchanged. Opposite displacements cancel the linear variation. Opposite quartics have identical vanishing curvature at zero.',
         ((dens.subs({z:z/l,v:v/l})*l).diff(l).subs(l,1)-dens+z*dens.diff(z)+v*dens.diff(v)),
         ((x+y)**2+(x-y)**2)/2-x*x-y*y,(x**4).diff(x,2).subs(x,0),(-x**4).diff(x,2).subs(x,0))
    mat=s.Matrix([[1,0,0],[0,1,2],[0,2,1]])
    block=s.Matrix([[a,b],[b,c]])
    test('1398 1415 1415.2 1415.3 1415.4 1416 1422 1423 1423.2 1424 1425 1426 1426.2 1430 1430.2 1430.3 1430.4','Eliminate the first block by a unit triangular shear. Holding its conjugates fixed gives the same Schur complement. Invert the heat capacity relation. Compute successive leading determinants.',
         a*(x+b*y/a)**2+(c-b*b/a)*y*y-(a*x*x+2*b*x*y+c*y*y),
         block.det()-a*(c-b*b/a),b*(-b/a)+c-(c-b*b/a),t*v/(t*v/a)-a,
         *(mat[:j,:j].det()-val for j,val in enumerate([1,1,-3],1)))
    test('1448 1455 1455.2 1461 1461.2 1470 1474 1476','Every adjugate column lies in the kernel at singularity. A nonzero cofactor fixes rank one below full and symmetry gives a null-vector outer product. A vanishing principal cofactor precludes that pivot.',
         *(block*block.adjugate()-block.det()*s.eye(2)),
         *(block.subs(c,b*b/a).adjugate()-s.Matrix([-b,a])*s.Matrix([[-b,a]])/a),
         s.hessian(x*x/2,(x,y)).adjugate()[0,0])
    heat=a*ln(1+q/(a*t))+b*ln(1-q/(b*t))
    quad=heat.diff(q,2).subs(q,0)*q**2/2
    test('1480 1481 1482 1483 1484','Differentiate each body’s entropy logarithm twice and retain the leading nonzero coefficient. The quoted number is the quadratic estimate.',
         heat.diff(q).subs(q,0),quad+q*q*(1/a+1/b)/(2*t*t),quad.subs({a:200,b:300,t:300,q:10})+R(1,216000))
    ext=m*s.Function('u')(z/m,v/m)
    test('4 1513 1518 1519 1522 1530 1530.2 1530.3 1532 1533 1534','Scale all extensive coordinates by the same factor. Differentiate in the scale and then each coordinate to recover Euler and the scale-invariant gradient.',
         ext.subs({z:l*z,v:l*v,m:l*m})-l*ext,sum(X*ext.diff(X) for X in (z,v,m))-ext,
         *(ext.diff(X).subs({z:l*z,v:l*v,m:l*m})-ext.diff(X) for X in (z,v,m)))
    test('1537 1538 1539 1547 1548 1560 1569 1571 1575 1587 1589 1602 1605 1606 1608 1609 1610 1610.2 1612 1619 1623 1626 1626.2 1627 1627.2 1627.3 1627.4 1627.5 1627.6 1628 1629 1630 1631','Subtract the full differential of TS and add that of pV as appropriate. The supporting line touches at the optimum, giving the inverse supremum. Differentiate U_S=T at fixed volume to obtain the inverse curvature. Check the determinant with p=−U_V.',
         du-t*x-z*a+p*y+v*b-(-z*a+v*b+m*z),
         (u-t*z+p*v)-t*(-z)-p*v-u,
         (a*z*z/2-t*z)+t*t/(2*a)-a*(z-t/a)**2/2,
         (-t*t/(2*a)).diff(t,2)+1/a,s.Matrix([[a,b],[-b,-c]]).det()-b*b+a*c)
    free=(energy-t*z).subs(z,2+v/2+(t-20)/2)
    test('1637 1638 1641 1643 1644 1646 1649 1651 1653 1654 1655 1657 1658 1662 1665 1666 1670 1674 1676 1676.2 1679 1680 1680.2','Complete the entropy square. At T=20 and p=10 both outer wells are minima, with the middle point higher. Minimizing the weighted phases selects the lower branch. Its pressure and temperature slopes are volume and negative entropy.',
         energy-t*z-free-(off-(t-20)/2)**2,free-(20-t)*(2+v/2)+(t-20)**2/4+10*v-7-well,
         *((free.subs(t,20)+10*v).subs(v,j)-val for j,val in enumerate([7,8,7],1)),
         free.diff(t)+2+v/2+(t-20)/2,(free+p*v).diff(p)-v,(x*u+(m-x)*u)-m*u)
    F=s.Function('F')(t,v)
    test('1698 1698.2 1698.3 1702 1703 1709 1711 1712 1714 1715 1718','The quotient derivative reconstructs U. Adding a temperature-linear gauge shifts pressure by T times its volume derivative. Differentiate both logarithmic examples.',
         -t*t*(F/t).diff(t)-F+t*F.diff(t),(-t*g)-t*(-t*g).diff(t),
         t*(n*r*ln(v/u)).diff(v)-n*r*t/v,t*(n*r*ln((v-b)/u)).diff(v)-n*r*t/(v-b))
    G=(m+n)*s.Function('g')(t,p,n/(m+n))
    mu=G.diff(m)
    test('1724 1724.2 1724.3 1724.4 1734 1735 1735.2 1744 1744.2 1744.3 1744.4 1744.5 1744.6 1751 1752 1752.2 1752.3 1754 1754.2 1756 1757 1758 1759 1768 1769 1770 1772 1773 1775 1779 1781 1786 1788 1790 1791 1792 1797 1798 1800 1800.2 1800.3','Use a general binary extensive G. Commute its mixed derivatives and differentiate its Euler sum. Weighting the degree-zero potential derivatives by masses gives zero. Divide the Gibbs–Duhem differential by V to recover pressure derivatives.',
         mu.diff(p)-G.diff(p,m),-mu.diff(t)+G.diff(t,m),mu.diff(n)-G.diff(n,m),
         m*mu.diff(m)+n*mu.diff(n),m*mu.diff(n)+n*G.diff(n,2),
         m*mu+n*G.diff(n)-G,(1-n/(m+n))*(-n/m)+n/(m+n),
         t*z/v-p+m*x/v-(t*z-p*v+m*x)/v)
    mass=F-t*F.diff(t)
    test('1497 1498 1807 1810 1811 1812 1818 1819 1821 1823 1824 1824.2 1825 1827 1828 1829 1832 1833 1834 1834.2 1835 1836 1837 1838 1838.2 1843 1844 1847 1848 1851','With dT=dt, substitute dU=T dS−Ap dv and dU′=T dS+Av dp. Differentiating the negative potential divided by T gives the energy divided by T squared, also valid for differences.',
         t*x+z*y-(t*x-a*p*q)-z*y-a*p*q,(273+t).diff(t)-1,
         x-(t*x-a*p*q)/t+u*y/t**2-(a*p*q/t+u*y/t**2),
         x-(t*x+a*v*q)/t+a*v*q/t,t**2*(-F/t).diff(t)-mass,
         (-F/t).diff(t,v)-(mass/t**2).diff(v))
    ent=k*ln(v/w)+c*ln(t*w/(u*v))
    psi=ent-c*(t-u)/t
    test('1855 1855.2 1858 1861 1861.2 1862 1868 1869 1869.2','Add the two path logarithms and subtract U/T. The two derivatives recover energy and converted pressure. The pressure-volume correction divided by T equals the heat-capacity difference.',
         ent-c*ln(t/u)-(k-c)*ln(v/w),psi.subs({v:w,t:u}),t*t*psi.diff(t)-c*(t-u),v*psi.diff(v)-k+c)
    cold=R('263.15')
    ds=-334000/R('273.15')
    bath=334000/cold
    test('1881 1882 1883 1884 1894 1898 1911 1920 1927 1928 1930 1930.2 1935 1937 1938 1939 1940 1944 1947 1949 1949.2 1957 1962 1963 1964 1988 1988.2','Subtract the bath entropy loss from the system change and multiply by −T. Holding volume fixed removes pressure work. Check the linear bath slopes and the two-component Euler sum when both species share their respective pure-phase potentials.',
         t*x-u+(u-t*x),-t*(x-(u+p*y)/t)-(u+p*y-t*x),
         (t*z-p*v).diff(z)-t,(t*z-p*v).diff(v)+p,
         (a+b)*(a*x/(a+b)+b*y/(a+b))-a*x-b*y,
         *checkseq([ds,bath,ds+bath,-cold*(ds+bath)/1000],'-1222.8 1269.2 46.5 -12.2'))
    g0=s.Function('g')(t,p,x)
    gtot=(m+n)*g0.subs(x,m/(m+n))
    test('2002 2010 2010.2 2020 2022 2024 2025 2026 2028 2030 2032 2032.2 2032.3 2042 2047 2047.2 2260 2261 2261.2','Differentiate total G at normalized composition. In the Legendre differential the slope term cancels. The reference potential has coefficient one minus the sum of independent fractions. The dimension follows from row rank in n+2 variables.',
         gtot.diff(m)-(g0+(1-x)*g0.diff(x)).subs(x,m/(m+n)),
         gtot.diff(n)-(g0-x*g0.diff(x)).subs(x,m/(m+n)),
         (g0-x*g0.diff(x)).diff(x)+x*g0.diff(x,2),1-m/(m+n)-n/(m+n))
    test('2057 2057.2 2057.3 2062 2064 2065 2067 2074 2075 2077 2080 2080.2 2086 2088 2091 2092 2093 2097 2100 2103 2104 2112 2114 2120 2121 2125 2126 2126.2','On each active face invert the composition Hessian for changes in chemical-potential differences. The weighted Gibbs–Duhem row fixes the reference change. The two kernels therefore have equal dimension. Count independent matches by summing incidences minus one per species.',
         2+r*(n-1)-(n+2-k)-(n*(r-1)-r+k),2+r*(n-1)-n*(r-1)-(n+2-r),
         2+x-r-(x-n)-(n+2-r),4-3-1,4-4)
    test('2135 2136 2137 2137.2 2139 2145.2 2158.2 2159 2160 2161 2163 2165 2166 2168 2904 3069','Project the Gibbs rows onto the reaction null space. Each independent reaction removes one species coordinate. Extra frozen coordinates cancel their extra constraints. Check the mass-conserving water balance.',
         *(nu*K),n+h+2-h-r-(n+2-r),3-s.Matrix([[1,8,-9]]).rank()-2,1+8-9,1+2-r-(3-r))
    aa=-x+y
    bb=-2*x+3*y
    cc=-4*x+4*y
    test('2171 2172 2175 2175.2 2175.3 2175.4 2176 2177 2178 2178.2 2179 2180 2181 2185 2186 2191 2321 2322 2322.2 2324','Subtract the affine chemical potentials, solve the first pair on its coexistence line and evaluate the third. The nonsingular two-row matrix isolates the triple point. The fourth phase also agrees at the origin without increasing rank.',
         aa-bb-x+2*y,aa-cc-3*x+3*y,(aa-bb).subs(y,x/2),(cc-aa).subs(y,x/2)+3*x/2,
         s.Matrix([aa-bb,aa-cc]).jacobian([x,y]).det()-3,(-3*x+5*y-aa).subs({x:0,y:0}))
    test('2197 2202 2204 2204.2 2207 2212 2213 2213.2 2213.3 2214 2215 2217 2219 2220 2221 2222 3040 3041 3042 3043','Take determinants against the composition columns. Potential terms repeat a column. For one component the result is Clapeyron with L=TΔs. Neglect condensed volumes in the slope ratio. A binary system loses one freedom per independent phase or extra constraint.',
         s.Matrix([[x+y*z,y],[u+v*z,v]]).det()-x*v+u*y,(x/t)/v-x/(t*v),
         ((x+y)/(t*v))/(x/(t*v))-(x+y)/x,*(4-j-val for j,val in enumerate([3,2,1,0],1)),4-2-1-1)
    leg=lambda fn,X:fn.subs(x,X)-d*X
    xx=d/4-3*d**2/64
    test('2224 2226 2227 2229 2231 2234 2236 2237 2237.2 2240 2241 2242 2243 2245 2247 2251 2252','At equal composition the composition term vanishes. Differentiate the fixed-temperature slope using dz″/dz′=a/b. Equate tangent intercepts for both parabolas and invert the cubic slope through second order to obtain its leading pressure shift.',
         a*(a/b-1)/v-a*(a-b)/(v*b),
         leg(2*x*x,d/4)-leg(x*x,d/2)-2*(d/4)**2,
         s.series(4*xx+3*xx**2-d,d,0,3).removeO(),
         s.series((leg(2*x*x,d/4)-leg(2*x*x+x**3,xx))/2,d,0,4).removeO()+d**3/128)
    A=aa+2*(z-R(1,4))**2
    B=bb+2*(w-R(3,4))**2
    J=s.Matrix([A-B+(j-z)*A.diff(z)-(j-w)*B.diff(w) for j in (1,0)]).jacobian([x,y,z,w]).subs({z:R(1,4),w:R(3,4)})
    test('2258 2258.2 2258.3 2262 2262.2 2264 2265 2268 2269 2271 2274 2274.2','At the two minima both slopes vanish. Differentiate both chemical-potential matches and substitute their common composition increment.',
         s.Matrix([[1,3],[3,1]]).det()/16+R(1,2),*(J-s.Matrix([[1,-2,3,-1],[1,-2,-1,3]])),
         *(J*s.Matrix([x,y,y-x/2,y-x/2])))
    reg=x*ln(x)+(1-x)*ln(1-x)+w*x*(1-x)
    slope=reg.diff(x).subs(w,R(5,2))
    test('2275 2281 2284 2285 2287 2288 2291 2298 2298.2 2301 2306.2 2307 2308 2309 2310 2311 2315','Differentiate the regular solution four times. Solve the spinodal quadratic. Symmetry makes the binodal tangent horizontal, so solve the slope equation on the left stable branch. Criticality fixes two coordinates by vanishing quadratic and cubic terms.',
         reg.diff(x,2)-1/(x*(1-x))+2*w,reg.subs(x,1-x)-reg,
         rounded((1-sqrt(R(1,5)))/2,'.276393'),rounded(s.nsolve(slope,x,(.12,.17)),'.144794'),
         *(reg.diff(x,j).subs({x:R(1,2),w:2})-val for j,val in enumerate([0,0,32],2)),3-2-1)
    S=m*(h+c*ln(t)+a*ln(v/m))
    U=m*(c*t+e)
    F=U-t*S
    chem=e+t*(c+a-h-c*ln(t)-a*ln(v/m))
    press=a*t**((c+a)/a)*exp((h-c-a)/a+(u-e)/(a*t))
    test('2334 2339 2340 2342 2345 2352 2353 2354 2355 2357 2362 2367 2368 2369 2372 2374 2772 2773','Integrate the constant heat-capacity and ideal-pressure entropy differential, using specific volume. Differentiate F in mass and invert for pressure. Check both pressure derivatives at the recovered potential.',
         U.diff(t)-t*S.diff(t),t*S.diff(v)-m*a*t/v,F.diff(m)-chem,
         press.subs(u,chem)-m*a*t/v,press.diff(u).subs(u,chem)-m/v,press.diff(t).subs(u,chem)-S/v)
    F2=s.Function('F2')(t,v)
    test('2379 2381 2381.2 2382 2383 2398 2399 2414 2422 2422.2 2423 2424 2425 2425.2','Independent partial pressures add. The selective piston sees the remaining partial pressure. Euler then gives additive free energy, and differentiating the sum gives additive entropy and internal energy.',
         -m*a*t+m*chem-F,-(F+F2).diff(v)+F2.diff(v)-m*a*t/v,
         F+F2-t*(F+F2).diff(t)-U-F2+t*F2.diff(t))
    gasR=R('8.314462618')
    test('11 2430 2434 2434.2 2437 2437.2 2438 2440 2440.2 2443 2447 2447.2 2450 2452 2453 2454 2454.2 2458 2460 2461 2462 2479 2480 2485 2485.2 2488 2488.2 2928','Energy conservation with positive total heat capacity fixes T. Sum ideal volumes at common pressure. Substitute mole fractions in each specific-volume logarithm and expand the common normalization. Check the zero-fraction limit and both examples.',
         (t*r*(m+n))/(m*r*t/p+n*r*t/p)-p,(m*r*t/p)/(r*t*(m+n)/p)-m/(m+n),
         m*ln((m+n)/m)+n*ln((m+n)/n)-(m+n)*ln(m+n)+m*ln(m)+n*ln(n),
         -exp(-y)*ln(exp(-y))-y*exp(-y),s.limit(y*exp(-y),y,s.oo),
         rounded(2*gasR*ln(2),'11.526'),ln(3)+2*ln(R(3,2))-ln(R(27,4)),rounded(ln(R(27,4)),'1.90954'))
    test('2493 2494 2495 2496 2504 2505 2513 2513.2 2520 2521 2522 2527 2527.2 2533 2533.3 2534 2538','At equal p,T the total pV and U stay fixed. Integrate each component pressure for the work of reversible mixing. Reversal costs at least this free energy. Identical gases preserve specific volume and entropy per mass.',
         s.integrate(n*r*t/x,(x,v,w))-n*r*t*ln(w/v),
         p*(x*ln((x+y)/x)+y*ln((x+y)/y))-p*((x+y)*ln(x+y)-x*ln(x)-y*ln(y)),
         (m+n)*ln((m*v+n*v)/(m+n))-m*ln(v)-n*ln(v),2*n*r*ln(2)-(p*(2*n*r*t/p)/t)*ln(2))
    test('12 2543 2551 2553 2555 2558 2559 2560 2560.2 2576 2579 2584 2588','For positive output charge the electrical term enters U with a minus sign. Subtract T dS and cancel pressure work at fixed pressure. At fixed volume that work vanishes. Replacing reversible heat by its upper bound gives the actual work inequality.',
         (t*x-e*q-p*y)-t*x+p*y+e*q,(x-e*q-p*y)+p*y-x+e*q,-(-e*q)/q-e)
    test('2597 2598 2603 2604 2605 2606 2607 2608 2609 2610 2612 2614','Integrate RT/V with volume ratio p₁/p₂ and divide by two Faradays. Convert volts to millivolts. For the thermal comparison evaluate the Carnot ratio and rejected heat.',
         s.integrate(gasR*t/x,(x,gasR*t/p,gasR*t/q))-gasR*t*ln(p/q),
         rounded(1000*gasR*R('298.15')*ln(2)/(2*R('96485.33')),'8.90'),
         rounded(1-R(277,2773),'.900'),rounded(340*R(277,2773),'34'))
    delta=e*(1-t/u)/q
    test('2623 2624 2624.2 2638 2656','At melting the phase Gibbs energies agree and the entropy jump is L/Tm. Differentiate their difference per charge at the crossing. Rearrange the cell energy balance and sum the electrolysis terms in calories.',
         delta.subs(t,u),delta.diff(t)+e/(u*q),(-x+y+z)+x-y-z,34825+2113-36938,1051+674-1725)
    ff=s.Function('f')(t,q)
    test('2665 2668 2669 2673 2674 2677 2678 2679 2685 2693 2695 2695.2 2698 2699 2701 2702','Use the exact differential J dS for reversible heat divided by temperature. Subtract d(JTS) to isolate generalized forces. Include the extra volume term along an isobar. Differentiate U=F−TF_T at fixed coordinate.',
         (j*t*x-p*y)-j*t*x-j*z*b+j*z*b+p*y,
         (ff-t*ff.diff(t)).diff(t)+t*ff.diff(t,2),(-z-p*y)+p*y+z)
    printed('2716 2717 2718','With dσ=S dϑ, the general work formula gives −d𝔉−J dσ. The printed plus sign differs by twice the free-energy increment as flagged in the text.',
            (x-j*z*y)-(-x-j*z*y)-2*x,(-p*q-j*z*y)+p*q+j*z*y)
    test('2719 2721 2723 2730 2735 2736 2737 2740 2742 2743 2743.2 2744 2745 2746 2747','Use commuting mixed partials of F for the entropy derivative per charge. Differentiate Gibbs’s opposite-sign potential difference at fixed p. The finite-difference quotient tends to the derivative for nonzero EMF.',
         -ff.diff(t,q)+ff.diff(q,t),(ff-t*ff.diff(t)).diff(q)-ff.diff(q)+t*ff.diff(q,t),
         (t*x-p*y)-t*x-z*b+p*y+z*b,t*(x/q)/(e/q)-t*x/e,
         ((e+x*h+y*h*h-e)/(e*h)-x/e).simplify().subs(h,0))
    test('2751 2754.2 2763 2766','Convert the percentage to a fractional slope. Check its reciprocal and the single-temperature limit of the reversible return by subtracting the heat rejected at the lower temperature.',
         298*R('.08')/100-R('.2384'),rounded(1/R('.2384'),'4.2'),x-y*x/t-x*(t-y)/t)
    test('2868 2869 2874 2878','In the notation list the chemical contribution to dC holds potentials fixed. Massieu’s H changes sign relative to F. The conversion A maps 424 work units to one heat unit.',
         (m*x+n*y).diff(m)-x,(t*z-u)+(u-t*z),424*R(1,424)-1)
    test('2947 2948 2950 2951 2976 2977 2978 2979 2980 2981 2982 2983 2984 2985 2986 2987 2988 2989 2989.2','Invert both coordinate systems. Differentiate the exponentials and evaluate V_x p_y−V_y p_x including the orientation reversal.',
         jac(exp(x),y*exp(-x))-1,jac(exp(y),exp(x))+exp(x+y),exp(x)*y*exp(-x)-y)
    endpoints=[{v:1,z:R(11,4)},{v:3,z:R(15,4)}]
    test('2806 2952 2990.2 2992 2996 3003 3004 3005 3006 3006.2 3007 3007.2 3008 3009','Use the common offset 1/4 and the two zero-cost contacts. Recover both extensive means with weights 3/4 and 1/4. Differentiate energy at both contacts and evaluate the excess at the target.',
         off.subs({z:3,v:R(3,2)})-R(1,4),well.subs(v,R(3,2))-R(9,16),
         *(expr.subs(point) for point in endpoints for expr in (well,well.diff(v),off-R(1,4),energy.diff(z)-R(41,2),pressure-R(41,4))),
         *(R(3,4)*endpoints[0][X]+R(1,4)*endpoints[1][X]-val for X,val in [(v,R(3,2)),(z,3)]))
    test('2954 2954.2 2955 2956 2957 3011 3011.2 3012 3015 3015.2 3016','Rescale both slopes by one tenth. Convert inverse tangents to degrees and subtract the solar elevation.',
         R(1,10)*10-1,R(1,10)*20-2,180*s.atan(1)/pi-45,rounded(180*s.atan(2)/pi,'63.43'),
         rounded(180*s.atan(2)/pi-30,'33.43'))
    total=2*ln(x)+3*ln(500-x)
    test('2958 2959 2960 2961 3019 3020 3023 3024 3024.2 3025 3026','Substitute the energy constraint into both logarithms. Differentiate twice at the stationary split and compare inverse temperatures.',
         total.diff(x)-2/x+3/(500-x),total.diff(x).subs(x,200),total.diff(x,2).subs(x,200)+R(1,12000),
         R(2,200)-R(1,100),R(3,300)-R(1,100))
    m2=a*ln(z)+b*(1-z)**2
    m1=a*ln(1-z)+b*z*z
    test('2964 3030 3031 3032 3032.2 3033','Differentiate the supplied second potential. Verify the proposed primitive for the first by the weighted differential and its pure limit.',
         m2.diff(z)-a/z+2*b*(1-z),(1-z)*m1.diff(z)+z*m2.diff(z),m1.subs(z,0))
    mix=gasR*(ln(4)+3*ln(R(4,3)))
    test('3046 3046.2 3047 3051 3051.2 3052','Use mole fractions 1/4 and 3/4 in the extensive entropy difference. Multiply by 300 before rounding. A single indistinguishable species has fraction one.',
         rounded(mix,'18.702'),rounded(300*mix,'5611'),ln(1))
    work=R(96485,1000)
    heat=298*R(-5,10000)*work
    test('2972 2973 2974 3053 3053.2 3054 3055 3056 3058 3058.2','Convert millivolts to volts and joules to kilojoules. The negative slope gives heat rejection. Subtract work from unrounded heat before rounding the final energy.',
         work-R('96.485'),heat/work+R('.149'),heat+R('14.376265'),rounded(heat-work,'-110.86'))
