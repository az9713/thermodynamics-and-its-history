"""Vienna II 76 pp. 385-408. Historical approximations and modern checks."""
from math import exp, log, fsum, factorial, prod, comb, isclose, lgamma, pi
from collections import Counter


def rows(n, units, low=0):
    if not n:
        if not units:
            yield ()
        return
    for digit in range(low, units//n + 1):
        for rest in rows(n-1, units-digit, digit):
            yield (digit,) + rest


def multiplicity(row):
    return factorial(len(row)) // prod(factorial(w) for w in Counter(row).values())


def normalized(weights):
    total = fsum(weights)
    return tuple(w/total for w in weights)


def optimize(energies, g, target):
    """Maximize -sum q_i log(q_i/g_i) with fixed mean, by bisection."""
    def law(b):
        return normalized([w*exp(-b*e) for w,e in zip(g,energies)])

    def mean(b):
        return fsum(q*e for q,e in zip(law(b),energies))
    lo, hi = -16., 16.
    assert mean(lo) > target > mean(hi)
    for _ in range(100):
        mid = (lo+hi)/2
        if mean(mid) < target:
            hi = mid
        else:
            lo = mid
    assert isclose(mean(mid),target)
    return mid, law(mid)


def entropy(q,g):
    return -fsum(u*log(u/v) for u,v in zip(q,g) if u)


beta,qstar = optimize(range(8),[1]*8,1)
x = exp(-beta)
assert abs(6*x**9-7*x**8+2*x-1)<1e-14
assert isclose(x,0.5088733676938)
assert isclose(7*qstar[0],7*(1-x)/(1-x**8))
assert 7*(1-x)/(1-x)**8 > 7
seed = .5078125
newton = seed-(6*seed**9-7*seed**8+2*seed-1)/(54*seed**8-56*seed**7+2)
print("x printed, first Newton, root", .5088742, newton, x)
print("7q*",[round(7*v,8) for v in qstar])
printed = [34535,17574,8943,4551,2316,1178,599,304]
assert sum(printed)==70000 and sum(i*w for i,w in enumerate(printed))==69989
rounded = [round(7*v) for v in qstar]
assert sum(rounded)==6 and sum(i*w for i,w in enumerate(rounded))==4
rounded[3] += 1
assert rounded == [3,2,1,1,0,0,0,0]
for row in rows(7,7):
    q = [row.count(i)/7 for i in range(8)]
    gap = entropy(qstar,[1]*8)-entropy(q,[1]*8)
    kl = fsum(u*log(u/v) for u,v in zip(q,qstar) if u)
    assert kl>0 and isclose(kl,gap)
for g in ([1,1,1],[1,4,1]):
    beta,q = optimize(range(3),g,1)
    assert all(isclose(u,v) for u,v in zip(q,normalized(g)))

ranked = sorted(((multiplicity(r),r) for r in rows(13,19)),reverse=True)
assert len(ranked)==471 and sum(x[0] for x in ranked)==comb(31,12)
assert [m for m,_ in ranked[:4]]==[4324320,3603600,2702700,2702700]
assert ranked[0][1]==tuple(map(int,"0000011122345"))
print("13,19",len(ranked),"rows, top four",ranked[:4])
print("geometric estimates", [13**2/32*(19/32)**j for j in range(7)])
# Phi(0) by continuity in the definition, p. 387. Asymptotic log term positive.
for w in (100,1000):
    phi = lgamma(w+1)-w*(log(w)-1)-0.5*log(2*pi)
    assert abs(phi-.5*log(w)-1/(12*w))<1.e-8
# Fixed-grid large-n test, then a separate small-cell limit at fixed mean.
diffs = []
for scale in (1,10,100,1000):
    w = [3*scale,2*scale,scale,scale,0,0,0,0]
    n = sum(w)
    rate = (lgamma(n+1)-fsum(lgamma(j+1) for j in w))/n
    diffs.append(entropy([j/n for j in w],[1]*8)-rate)
assert all(a>b>0 for a,b in zip(diffs,diffs[1:]))
print("fixed-grid log count rate errors",diffs)
errors = []
for k in (10,100,1000,10000):
    eps,mu = 1/k,2
    digit = k
    r = mu/(mu+eps)
    errors.append(abs((1-r)*r**digit/eps-exp(-1/mu)/mu))
assert all(a>b>0 for a,b in zip(errors,errors[1:]))
print("continuum energy density errors at X=1",errors)
print("PASS: finite count modes, constraints, optimizer, changed weights, asymptotic checks")
