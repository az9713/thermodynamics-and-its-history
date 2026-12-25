"""Transcribed calculations, independent of the book's chapter validators."""
import csv
from functools import partial
import sympy as s
from phase9 import ROOT
from phase9_steps import test as verify, rounded, R, ln, exp, pi

work={}
test=partial(verify,results=work)
x,y,a,b,c,d,g,h,k,m,n,p,r,t,u,v,w,z=s.symbols('x y a b c d g h k m n p r t u v w z',positive=True)
D=s.diff
F=s.Function('F')
q=s.solve(x*(u-v)-h*v+b*u,x)[0]
test(1,'268 268.2 268.3 268.4','Solve span 257 for q. Treat the two heights as independent readings and take the four partials for V₀ > V.',
     D(q,h)-v/(u-v),D(q,v)-u*(h-b)/(u-v)**2,D(q,u)+v*(h-b)/(u-v)**2,D(q,b)+u/(u-v))
# x=(1+y²)/3 removes the singular lower endpoint.
area=2/(3*s.sqrt(3))*s.integrate(s.sqrt(1+y**2),(y,0,1))
test(2,'822.2 822.3 822.4','Put x = V/V₀ and then y = √(3x−1). Integrate 2√(1+y²)/(3√3) from zero to one. Use the two unrounded areas in spans 817–818.',
     8*s.sqrt(32)-32*s.sqrt(2),area-(s.sqrt(6)+s.sqrt(3)*ln(1+s.sqrt(2)))/9,
     rounded(area*3*R(23,24)**2*36/(32*s.sqrt(2)),'0.968'))
test(3,'667','Natural logarithm gives 3,942,394.291 to three decimals. Round to a whole unit.',rounded(2240*(360*ln(360)-359),'3942394'))
heat=t+m*(t-c)/w
test(4,'686 686.2 686.3 687','Differentiate the steam heat tₘ + M꜀(tₘ−t꜀)/w with each other reading fixed.',
     D(heat,t)-(w+m)/w,D(heat,c)+m/w,D(heat,w)+(heat-t)/w,D(heat,m)-(t-c)/w)


def grains(once,gros,parts):
    return (once*8+gros)*72+R(parts)


for span,inputs,total in [
    (407,[(13,1,'68.75'),(13,1,69)],(26,3,'65.75')),
    (408,[(7,6,'37.50'),(7,6,'37.25')],(15,5,'2.75')),
    (409,[(20,6,'61.50'),(20,6,'62.12')],(41,5,'51.62')),
    (432,[(5,2,'2.50'),(7,6,'37.37'),(0,1,'37.75')],(13,2,'5.62'))]:
    test(5,str(span),f'Convert each weight at 8 gros per once and 72 grains per gros. Both sides give {float(grains(*total)):.2f} grains.',
         sum(grains(*triple) for triple in inputs)-grains(*total))
test(5,'418 410.3 410.5','Carry 72 grains per gros and 8 gros per once. A livre of 16 onces is 9,216 grains.',
     grains(13,2,'2.50')-grains(13,1,'68.87')-R('5.63'),grains(1,0,0)-576,grains(16,0,0)-9216)
test(7,'99','Differentiate span 97 with constant specific heat.',D(c*F(t),t)-c*D(F(t),t))
test(8,'555','Subtract common logs by taking the common log of 379/361.',rounded(ln(R(379,361))/ln(10),'0.0211320'))
test(9,'323 324','Subtract 32 from 212 and 55, then solve the resulting affine equation for Z, with r ≠ 1.',
     212-32-180,55-32-23,s.solve(180+z-r*(23+z),z)[0]-157/(r-1)+23)
test(10,'23.2','With the correction in span 23, the quotient is 199.899598… to six decimals. It rounds to 199.90.',rounded(R('199.1')/(1-R('.004')),'199.90'))
test(10,'231','For equal particle counts and volumes divide the mass densities. The shared count per volume cancels.',
     (n*x/v)/(n*y/v)-x/y)
test(12,'115 115.2','Differentiate span 104 at fixed stem readings. For a separation of 0.0098 m the sensitivity is 10,204.08 per metre.',
     D(100*(r-a)/(a-b),r)-100/(a-b),rounded(100/R('0.0098'),'10204'))
test(15,'262.2','Combine the fractions with k ≠ 0, 1.',1/k-1/(k-1)+1/(k*(k-1)))
with (ROOT/'phase9-account.csv').open() as stream:
    totals=[R(0)]
    for row in csv.DictReader(stream):
        totals.append(totals[-1]+R(row['increment']))
test(16,'114','Sum the first 100 increments of Table I.',totals[100]-R('435.695'))
for i,(row,value) in enumerate([(50,'53.291'),(150,'141.875'),(200,'180.442'),(230,'202.405')],116):
    test(16,str(i),f'Sum Table I through row {row} and normalize by the independently summed first 100 terms.',
         rounded(100*totals[row]/totals[100],value))
test(17,'455.2 455.3','Read raised dots as decimals. Convert the common logarithms by dividing natural logs by ln 10.',
     rounded(R('8.276025')-ln(144)/ln(10),'6.117663'),rounded(R('7.831247')-ln(760/R('14.7'))/ln(10),'6.117751'))
test(18,'725','Divide 0.3 by the base-ten logarithm of 1.9.',rounded(R('.3')*ln(10)/ln(R('1.9')),'1.076'))
height=14831712/R('36.927')
gravity=32+R(1,6)
test(20,'1205 1206 1207 1217 1217.2 1217.3','Balance column weight against pressure. The ratio is 401,649.524737… ft. The unrounded height and the whole-foot height both give 6,225.69 ft/s at factor three.',
     s.solve(w*h-p,h)[0]-p/w,rounded(height,'401650'),rounded(s.sqrt(3*gravity*height),'6225.69'),
     rounded(s.sqrt(3*gravity*401650),'6225.69'))
test(20,'1213 1217.4','Use the full height with 32⅙ ft/s². The factor-six estimate 8,804.451049… rounds up to 8,804.5.',
     rounded(s.sqrt(6*gravity*height),'8804.5'))
test(20,'3019 3021','Convert the complement of exponential survival to percent at two and three mean paths.',
     rounded(100*(1-exp(-2)),'86.5'),rounded(100*(1-exp(-3)),'95.0'))
test(21,'309','Round the lower bound up and the upper bound down. The only integer in the interval is four.',
     s.ceiling(R('161.19')/42)-4,s.floor(R('161.19')/38)-4)
test(22,'2131 2131.2','Invert the power law using the full temperature ratio 646/512. The log quotient is 1.002321938… .',
     rounded(ln(R('1.2624'))/ln(R(646,512)),'1.0023'))
test(25,'83','Expand span 82 and collect the terms in the difference of the two readings.',
     k*(x-y-16*z)-(x-y)-((k-1)*(x-y)-16*k*z))
test(27,'96 96.2','On the reversible isothermal comparison path use p = aT/V and dS = a dV/V. Doubling volume gives aT ln 2.',
     s.integrate(a*t/x,(x,v,2*v))-a*t*ln(2),t*D(a*ln(x),x)-a*t/x)
test(28,'312 312.2','At fixed β differentiate span 311. Check hydrostatic balance on the exponential profile with inverse scale βmg.',
     D(F(z)/b,z)-D(F(z),z)/b,D(n*exp(-b*m*g*z),z)/b+m*g*n*exp(-b*m*g*z))
test(29,'82','Treat initial concentration as constant and differentiate the scaled curve.',-D(c*F(t),t)+c*D(F(t),t))
test(29,'1156.2','The product is 204,593.4 kilogram-meters. The nearest hundred is 204,600.',rounded(1100*10333*R(18,1000)/100,'2046'))
test(30,'1580','Convert the sixth root growth factor to percent before whole-percent rounding.',rounded(100*(2**R(1,6)-1),'12'))
test(32,'66 66.2','Join the two lines before multiplying the pressure and gravity ratios by 1.002700.',
     rounded(760/R('762.511')*R('1.0027')*R('980.939')/R('981.193'),'0.99914'))
test(33,'23','For ν = c/λ the absolute Jacobian converts spectral density per frequency to density per wavelength.',-D(c/x,x)-c/x**2)
test(34,'601 602','The products are 90,777.6 and 31,718.8. Both are shown to the nearest hundred.',
     rounded(R('51.2')*1773/100,'908'),rounded(R('17.9')*1772/100,'317'))
test(34,'2205 2205.2','The reciprocal temperature difference is 1/4400. Using 1.96/1.29 gives 22,638.518… to three decimals, or 22,640 to the nearest ten.',
     1/(R(1,1200)-R(1,1650))-4400,rounded(440*R('12.3')*ln(R(196,129)),'2264'))
test(39,'272 274','Normalize the geometric recurrence for 0 < η ≤ 1. Its sum is the initial term divided by η. Divide the resulting probability by the bin width.',
     h/(1-(1-h))-1,h*(1-h)**n/x-(1-h)*h*(1-h)**(n-1)/x)
