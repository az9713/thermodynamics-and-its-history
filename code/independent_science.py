"""Independent worked checks, one group per chapter. Run from the book root.

No project calculation code is imported. Check that cited tags still exist, then
reconstruct selected results from transcribed inputs. Illustrative inputs test
identities, not historical observations. A passing group does not certify a chapter.
"""
from itertools import permutations
from pathlib import Path
import re
import html
import mpmath as mp
import sympy as s

mp.mp.dps = 45
R = s.Rational
x, y, t, v, p, a, b, k, m, n, h, c, u, z = s.symbols("x y t v p a b k m n h c u z", positive=True)
groups = set()
display_count = 0


def displays(text, pattern, chapter):
    result = {}
    for equation in re.findall(pattern, text, re.S):
        for tag in re.findall(r"\\tag\{([^}]+)\}", equation):
            if tag in result:
                raise ValueError(f"Chapter {chapter}: duplicate tag {tag}")
            # Chapter 37 uses the bundled renderer's bold Greek workaround.
            if chapter == 37 and tag in {"37.9", "37.191"}:
                equation = equation.replace(r"\boldsymbol", r"\pmb")
            result[tag] = equation.strip()
    return result


def group(ch, labels, method):
    text = Path(f"ch{ch:02}/chapter{ch:02}.md").read_text(encoding="utf-8")
    global display_count
    web = Path(f"ch{ch:02}/chapter{ch:02}.html").read_text(encoding="utf-8")
    source = displays(re.sub("<!--.*?-->", "", text, flags=re.S), r"\$\$(.*?)\$\$", ch)
    rendered = displays(html.unescape(web), r"\\\[(.*?)\\\]", ch)
    if source != rendered or list(source) != list(rendered):
        raise ValueError(f"Chapter {ch}: check displayed equations against HTML")
    display_count += len(source)
    tags = list(source)
    for label in labels.split():
        key = f"{ch}.{label}"
        if tags.count(key) != 1:
            raise ValueError(f"Missing or ambiguous equation {key}")
    groups.add(ch)
    print(f"{ch:02} | {labels} | {method}")


def equal(lhs, rhs):
    if s.simplify(lhs - rhs) != 0:
        raise ArithmeticError((lhs, rhs))


def rounded(result, printed):
    # Half a unit of the last displayed place, including scientific notation.
    mantissa, _, exponent = printed.partition("e")
    place = int(exponent or 0) - len(mantissa.partition(".")[2])
    if abs(mp.mpf(str(result)) - mp.mpf(printed)) > mp.power(10, place) / 2:
        raise ArithmeticError((result, printed))


group(1, "41 42 43", "Boyle: reconstruct constant pressure × column length at 25 settings")
for length in range(12, 49, 2):
    volume = R(length, 4)
    pressure = R(233, 8) * 12 / volume
    equal(pressure * length, 48 * (29 + R(2, 16)))
    equal(pressure, R(233, 8) * 48 / length)

group(2, "44 45 46 47", "Integrate the piston force and locate the work maximum")
work = x + a*s.log(1-x)
equal(s.diff(work, x), 1-a/(1-x))
equal(s.diff(work, x).subs(x, 1-a), 0)
equal(s.diff(work, x, 2).subs(x, 1-a), -1/a)
for denominator, result in [(5, "0.4781"), (6, "0.5347")]:
    rounded(1-(1+mp.log(denominator))/denominator, result)

group(3, "59 60 153", "Isotropic momentum flux and heat balance of two bodies")
equal(s.integrate(x**2/2, (x,-1,1))*n*m*v**2, n*m*v**2/3)
mixed = s.solve(a*(x-t)+b*(y-t), t)[0]
equal(mixed, (a*x+b*y)/(a+b))
equal(mixed.subs({a:2,b:3,x:100,y:20}),52)

group(4, "1 2", "Integrate the cylinder area and recompute the steam ratio")
volume = s.integrate(s.pi*R(4,3)**2,(x,0,R(26,5)))
equal(volume, 416*s.pi/45)
rounded(volume.evalf(30),"29.04")
rounded((R(1258,10)/volume).evalf(30),"4.332")

group(5, "70 71", "Volume loss and mass per displaced volume")
equal(R(15,4)/75,R(1,20))
equal(R(5,2)/(75*R(1,20)),R(2,3))

group(6, "43 44 46", "Recover mass from the ratio and invert the mass difference")
equal(576*2/R("9.6"),120)
equal(s.solve(p-(x-y)*v/y, x)[0], y*(1+p/v))
equal(R(480,800),R(3,5))

group(7, "70 72 73 74", "Calibrate the thermometer at both endpoints and check ice fractions")
scale = 32+(x-32)*180/(R("215.3")-32)
equal(scale.subs(x,32),32)
equal(scale.subs(x,R("215.3")),212)
for value, expected in [(500,"22.79"),(510,"22.35")]:
    rounded(66/(value*mp.mpf(".0057915")),expected)
rounded(mp.mpf(55)*155/1700,"5.0147")
equal(s.solve(m*c*t-m*x*h,x)[0],c*t/h)

group(8, "30 31 33 34", "Solve the calorimeter balance and recompute heat and mass ratio")
equal(s.solve(m*c*(x-t)-n*(t-y),c)[0], n*(t-y)/(m*(x-t)))
equal(R("113.13")*R(".1100")*70,R("871.101"))
rounded(mp.mpf("113.13")*7000/837,"946.129")

group(9, "5b 60 61", "Invert exponential cooling and check pressure and scale ratios")
cooling = 175*mp.log(mp.mpf(500)/479)
rounded(cooling,"7.51")
rounded(50*(1-mp.exp(-cooling/175)),"2.100000000")
equal(30/R(".200"),150)
equal(R(365,180),R(73,36))

group(10, "2 10 195", "Correct residual gas for loss and compare oxygen to nitrogen volumes")
residue = (400-R("101.3")-R("99.6"))/(1-R(".004"))
rounded(residue.evalf(30),"199.90")
equal(100*(a/x)/(b/y),100*a*y/(b*x))
rounded(100*mp.mpf("1.10359")/(mp.mpf("2.265")-mp.mpf("1.10359")),"95.0216")

group(11, "43 91e 91f", "Differentiate the pressure law at the reference density")
law = p*x/y*(1+k*(x/y-1))
equal(s.diff(law,x).subs(x,y),p*(1+k)/y)
rounded(mp.mpf(186768)/mp.mpf("190.75"),"979.12")

group(12, "1 7", "Infer the inverse expansion coefficient from column heights")
cold, hot = R(".58250")-R(".03855"), R(".58250")-R(".02875")
equal(1/((hot/cold-1)/100),100*cold/(R(".03855")-R(".02875")))
rounded((100*cold/(hot-cold)).evalf(30),"5550.51")
equal(100*(R("1.375")-1)/(R("1.375")-1),100)

group(13, "2 3 3b", "Convert duty per mass and reconstruct swept volume")
rounded(30_000_000*mp.mpf(".3048")/88,"103909.1")
rounded(mp.pi*(mp.mpf("1.143")/2)**2*mp.mpf("2.1336"),"2.189")

group(14, "1 2 4", "Solve the linear gas law for its zero and compare expansions")
temperature = s.Symbol("temperature", real=True)
equal(s.solve(p*(1+a*temperature),temperature)[0],-1/a)
relative = 1-mp.mpf(".3646")/mp.mpf(".375")
rounded(relative,"0.0277")
rounded(1/relative,"36.06")

group(15, "11 134", "Integrate the falling-body work and eliminate the second heat capacity")
equal(s.integrate(m*a,(x,0,h)),m*(2*a*h)/2)
equal(h*a/(c-c/k),h*a*k/(c*(k-1)))
equal((h*a/(c-c/k)).subs({h:3,a:2,c:4,k:2}),3)

group(16, "3c 3d 302", "Check additive scale differences and 1851 duty ratios")
equal((x-y)+(y-z),x-z)
for num,den,val in [("377.1","1390",".2713"),("253","1390",".1820"),("1390","5.49","253.2")]:
    rounded(mp.mpf(num)/mp.mpf(den),val)

group(17, "32 66", "Integrate liquid heat capacity and subtract it from total steam heat")
liquid = 1+R(".00004")*x+R(".0000009")*x**2
latent = R("606.5")+R(".305")*t-s.integrate(liquid,(x,0,t))
equal(latent,R("606.5")-R(".695")*t-R(".00002")*t**2-R(".0000003")*t**3)
equal(latent.subs(t,100),R("536.5"))
equal(s.diff(c/(a+t),v),s.diff(k/v,t))

group(18, "244 245 391", "Recover the Fahrenheit offset and check a reversible reservoir pair")
equal((R("274.6")-R("2.1"))*R(9,5)-32,R("458.5"))
equal(-x/a+(x*b/a)/b,0)

group(19, "127 302", "Integrate expansion work and test the temperature ratio")
equal(s.integrate(m*b/x-a,(x,k*v,v)),m*b*s.log(1/k)-v*(1-k)*a)
rounded(100/mp.mpf("412.5"),".24242")

group(20, "247 312", "Compute pressure by collision rate, impulse and area, then recover speed")
flux = (n/3)*(c/(2*x))*(2*m*c)/(y*z)
equal(flux,n*m*c**2/(3*x*y*z))
equal(s.solve(flux-p,c**2)[0],3*p*x*y*z/(n*m))
equal(flux.subs({n:6,m:2,c:3,x:2,y:3,z:1}),6)

group(21, "129 184 364", "Check carbon multiples, heat scaling and equivalent-weight totals")
equal(200*R(".03241"),R("6.482"))
equal(100*R(".03241"),R("3.241"))
equal(R("6.482")/R("3.241"),2)
for oxygen, total in [(2,28),(4,44)]:
    equal(12+oxygen*8,total)

group(22, "22 64", "Normalize the Maxwell density and integrate its second moment")
def moment(order):
    return mp.quad(lambda q: q**(order+2)*mp.exp(-q*q),[0,1,mp.inf])
rounded(moment(2)/moment(0),"1.500000000000")
rounded(mp.quad(lambda q: mp.sqrt(2-2*q)/2,[-1,1]),"1.333333333333")

group(23, "3b 4 126", "Derive the mean relative speed from the half-angle chord")
relative = s.integrate(2*v*s.sin(x/2)*s.sin(x)/2,(x,0,s.pi))
equal(relative,4*v/3)
path = v/(relative*s.pi*a**2*n)
equal(path/a,1/(8*(s.pi*n*a**3/6)))
equal(relative.subs(v,3),4)

group(24, "68 376", "Gaussian equipartition and detailed balance for the geometric stationary family")
gauss = s.exp(-h*m*x**2/2)
equal(s.integrate(m*x**2*gauss/2,(x,0,s.oo))/s.integrate(gauss,(x,0,s.oo)),1/(2*h))
for i in range(1,8):
    for j in range(2,8):
        equal((a*k**(i-1))*(a*k**(j-1)),(a*k**i)*(a*k**(j-2)))

group(25, "126 188", "Enumerate distinct valence sequences without the factorial formula")
equal(len(set(permutations((1,2,3,4,3,2,1)))),630)
equal(128-127,1)

group(26, "370 371", "Differentiate equal-area integral including both moving endpoints")
lo, hi = s.Function("lo")(p), s.Function("hi")(p)
primitive = s.Function("A")
area = primitive(hi)-primitive(lo)-p*(hi-lo)
equal(s.diff(area,p).subs({primitive(hi).diff(p):p*hi.diff(p),
                           primitive(lo).diff(p):p*lo.diff(p)}),lo-hi)
# Independent numerical example: reduced van der Waals isotherm at T/Tc=0.9.
def area_at(pressure):
    f = lambda q: mp.mpf("7.2")/(3*q-1)-3/q**2-pressure
    liquid = mp.findroot(f,(.55,.65))
    gas = mp.findroot(f,(2,3))
    return mp.quad(f,[liquid,gas]), liquid-gas
P = mp.mpf(".647")
step = mp.mpf("1e-10")
slope = (area_at(P+step)[0]-area_at(P-step)[0])/(2*step)
rounded(slope-area_at(P)[1],"0.000000000000")

group(27, "315 316", "Solve phase equilibrium from the three chemical potentials")
mu = [-entropy*t+volume*p for entropy,volume in [(1,1),(2,3),(4,4)]]
equal(s.solve(mu[0]-mu[1],p)[0].diff(t),R(1,2))
equal(s.Matrix([[1,-2],[3,-3]]).det(),3)

group(28, "85", "Recompute oblique collision, test conservation and time reversal")
normal = s.Matrix([R(3,5),R(4,5)])
def impact(first,second):
    impulse = (first-second).dot(normal)*normal
    return first-impulse,second+impulse
before, other = s.Matrix([0,-1]),s.zeros(2,1)
equal((before-other).dot(normal),-R(4,5))
out1,out2 = impact(before,other)
equal(out1.dot(out1)+out2.dot(out2),1)
if out1+out2 != before or impact(-out1,-out2) != (-before,-other):
    raise ArithmeticError("Momentum or reversal failed")

group(29, "3 6 7", "Change log base, differentiate the rate, recompute the titration discrepancy")
equal(s.diff(s.log(x/y,10)/t,y),-1/(y*t*s.log(10)))
rounded(mp.log(10),"2.303")
fraction = 3-2*y/x
equal(s.diff(-s.log(fraction,10)/t,y),2/(t*x*fraction*s.log(10)))
# Read the manuscript rather than reusing the chapter's Python arrays.
rows = re.findall(r"^\| (\d+) \| (\d+\.\d+) \| (0\.\d{4}) \| (0\.\d{5}) \| 0\.\d{4} \|$",
                  Path("ch29/chapter29.md").read_text(), re.M)
if len(rows) != 18:
    raise ValueError("Check the 18-row kinetics table")
rates = []
for minutes, titre, remaining, printed_rate in rows:
    f = 3 - 2*mp.mpf(titre)/mp.mpf("10.21")
    rates.append(-mp.log10(f)/int(minutes))
    rounded(f,remaining)
    rounded(rates[-1],printed_rate)
rounded(mp.fsum(rates)/len(rates),"0.01349")
rounded(mp.mpf("3.696")/276*2*mp.mpf("11.25")/300*1000/mp.mpf(".0894"),"11.23")

group(30, "5 70", "Remove solvent conductance and compare two dissociation estimates")
equal(10000*(y-x)/(x*y),10000/x-10000/y)
equal(2*R(".93"),1+R(".86"))

group(31, "12 71 76", "Integrate the reversible entropy increment and normalize the velocity density")
rounded(mp.mpf("8.314462618")*mp.quad(lambda q:1/q,[1,2]),"5.763")
rounded(mp.exp(8*mp.mpf(".25")),"7.39")
equal((b/s.pi)**R(3,2)*s.integrate(s.exp(-b*x*x),(x,-s.oo,s.oo))**3,1)

group(32, "3 6", "Recompute displaced air mass and undo the volume correction")
rounded(mp.mpf(".437")*mp.mpf(".00122"),".000533")
rounded(mp.mpf("1836.30")/mp.mpf(".99988"),"1836.52")

group(33, "138 304", "Solve pressure scaling, check spectral Jacobian and radiation at 300 K")
equal(s.solve(k*x-(1+k),x)[0],(1+k)/k)
equal(((1+k)/k).subs(k,R(1,3)),4)
# Nonlinear dispersion lambda = theta^2, spectral density lambda, constant transmission 1/2.
equal(s.integrate(x/2,(x,1,4)),s.integrate(t**2/2*(2*t),(t,1,2)))
light = mp.mpf(299792458)
boltzmann, planck = mp.mpf("1.380649e-23"), mp.mpf("6.62607015e-34")
radiation = 4*mp.mpf("5.670374419e-8")/light
rounded(radiation,"7.56573e-16")
rounded(radiation*300**4,"6.1e-6")
rounded(radiation*300**4/3,"2.0e-6")

group(34, "369", "Reduce the fourth zeta value and evaluate with SI constants")
equal(48*s.pi*s.zeta(4),8*s.pi**5/15)
from_modes = 48*mp.pi*mp.zeta(4)*boltzmann**4/(light**3*planck**3)
rounded(from_modes,"7.56573e-16")

group(35, "73 74", "Recover pressure and entropy from independent free-energy derivatives")
psi = -t*(n*s.log(v)+3*n*s.log(2*s.pi*m*t)/2)
equal(-psi.diff(v),n*t/v)
equal(-psi.diff(t),(3*n*t/2-psi)/t)
equal((-psi.diff(v)).subs({n:3,t:2,v:4}),R(3,2))

group(36, "129", "Quadrature of the spectral integral independently of the zeta sum")
integral = mp.quad(lambda q:q**3/mp.expm1(q),[0,1,5,20,mp.inf])
rounded(integral-mp.pi**4/15,"0.00000000000000000000")
rounded(8*mp.pi*integral*boltzmann**4/(light**3*planck**3),"7.56573e-16")

group(37, "181 307", "Recover diffusion variance and solve buoyancy against viscous drag")
D = k*t/a
density = s.exp(-x*x/(4*D*h))/s.sqrt(4*s.pi*D*h)
equal(2*s.integrate(x*x*density,(x,0,s.oo)),2*k*t*h/a)
equal(s.solve(4*s.pi*x**3*b*a/3-6*s.pi*m*x*v,x)[0]**2,9*m*v/(2*b*a))
equal((2*D*h).subs({k:1,t:3,a:2,h:4}),12)

group(38, "184", "Differentiate the thermal oscillator energy and expand the heat capacity")
factor = -u**2*s.diff(1/(s.exp(u)-1),u)
equal(s.series(factor,u,0,6).removeO(),1-u**2/12+u**4/240)
rounded(mp.exp(1)/mp.expm1(1)**2,"0.920674")

group(39, "374 375", "Generate weighted geometric sums by repeated differentiation and sum directly")
terms = [1/(1-x)]
for _ in range(3):
    terms.append(x*s.diff(terms[-1],x))
equal(terms[3]/terms[2],(1+4*x+x**2)/(1-x**2))
sums = [mp.nsum(lambda j:j**power/2**j,[1,mp.inf]) for power in (2,3)]
rounded(sums[1]/sums[0],"4.333333333333")

# Regression checks for rounding and precision issues found in this review.
# Start from the original inputs, not rounded intermediate values.
def check_number(ch, calculation, printed):
    rounded(s.N(calculation,32), printed)
    token = printed.replace(".", "{,}") if ch == 14 else printed
    for ext in ("html", "md"):
        if token not in Path(f"ch{ch:02}/chapter{ch:02}.{ext}").read_text():
            raise ValueError(f"Chapter {ch}: missing printed value {token}")


rounded((9*2310*s.pi/4).evalf(32),"16328.4")
ratio = R("2.09")/R("4.1855")
check_number(3,ratio,"0.4993")
check_number(3,140/(1-ratio),"279.63")
for extra, expected in [(R(1,3),"13.1640"),(R(5,3),"12.9406"),(3,"12.7246")]:
    check_number(4,1728/(R("130.7")+R("1.7")*extra),expected)
check_number(4,80/(4*s.pi),"6.366")
check_number(4,R(7,3)/(R(4,32)+2/R("62.4")),"14.86")
check_number(6,R("5.67804")/(R("5.67804")+R("22.924345")*R(".037449")),"0.86866223")
check_number(6,R(".423")*R("4.8"),"2.030")
check_number(7,R("68.634")/R("29.5"),"2.3266")
check_number(7,R("68.634")/R("29.547"),"2.3229")
check_number(8,140*16*R(".917")*R("62.4")/1728,"74.175")
check_number(10,R("6.636")*R("15.074")/100,"1.00031")
check_number(11,R(".3269")/R(".215"),"1.520")
check_number(11,R("20.713")*R("46.860")/R("37.750")*R("72.415")/R("29.072"),"64.04452")
check_number(12,R("71.94")/17,"4.232")
check_number(14,R("0.1")*2090/570/760,"0.00048246")
check_number(14,R("1.1764")/R("1.1165"),"1.0536")
check_number(14,R("206.66")/R(".4739"),"436.0836")
check_number(15,R(2723,12)*R("30.13")*R("168.5")/(R("30.2")*R("11.376")),"3353")
check_number(17,R(10,373),"0.026810")
check_number(17,(R(".305")*R("80.3")+R("0.009")*10333/421)/latent.subs(t,R("180.3")),"0.05162")
check_number(18,R("4.967")/R("3.833"),"1.2959")
equal(R("402.624")/1398,R(".288"))
check_number(19,R("8.2075")*R("49.055"),"402.6189125")
check_number(19,42141/R("493.2"),"85.44")
check_number(19,R("366.7")-42141/R("493.2"),"281.26")
check_number(20,R("1897.38")/1844,"1.0289")
check_number(20,R("1.5157")/R(".0947"),"16.01")
check_number(26,(1+R(".00368")*R("13.2"))/R("76.16"),"0.0137681")
check_number(29,10*R("8.31446")*300**2/(1000*150)*2/R(".90"),"110.86")
check_number(32,R(2,3)/(R(2,3)+R(79,21)),"0.15054")
if display_count != 3305:
    raise ValueError(f"Check display inventory: {display_count}")
print(f"Matched {display_count} tagged displays in Markdown and HTML")
if groups != set(range(1,40)):
    raise RuntimeError("Missing chapter")
print("PASS: independent selections from all 39 chapters")
