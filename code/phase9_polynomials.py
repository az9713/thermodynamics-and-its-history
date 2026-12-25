"""Recover exact implications of earlier rational equations by polynomial row reduction."""
from functools import lru_cache
import sympy as s



@lru_cache(maxsize=20000)
def polynomial(a,b,scalar):
    left,right=scalar(a),scalar(b)
    if not left or not right:
        return
    x,y=left.value,right.value
    if x==y or not (x.free_symbols or y.free_symbols) or not (x-y).is_rational_function():
        return
    numerator=s.together(x-y).as_numer_denom()[0].expand()
    if not numerator.free_symbols or numerator.count_ops()>26:
        return
    terms=dict(numerator.as_coefficients_dict())
    if len(terms)>8 or any(not c.is_Rational or abs(c)>10**10 for c in terms.values()):
        return
    return terms,numerator.free_symbols


def reduce_row(row,basis,trace):
    while row:
        key=max(row,key=lambda x:(x!=1,str(x)))
        if key not in basis:
            return key
        other,recipe=basis[key]
        weight=row[key]/other[key]
        for target,src in [(trace,recipe),(row,other)]:
            for variable,value in src.items():
                target[variable]=target.get(variable,0)-weight*value
                if not target[variable]:
                    del target[variable]


def certify(target,near):
    terms,names=target
    entries={}
    for ref,(other,syms) in near:
        if other==terms or not names.intersection(syms):
            continue
        entries[ref]=(other,syms)
    if len(entries)<2:
        return
    basis={}
    variables=sorted(names,key=str)
    for multiplier in [s.S.One]+variables:
        for ref,(other,syms) in entries.items():
            if multiplier!=1 and not any(k*multiplier in terms for k in other):
                continue
            row={k*multiplier:c for k,c in other.items()}
            trace={(ref,multiplier):s.S.One}
            pivot=reduce_row(row,basis,trace)
            if pivot is not None:
                # An inconsistent set of premises can entail any result.
                if pivot==1:
                    return
                basis[pivot]=(row,trace)
        residual=terms.copy()
        trace={}
        reduce_row(residual,basis,trace)
        if residual:
            continue
        weights={}
        for (ref,m),coeff in trace.items():
            weights[ref]=weights.get(ref,0)-m*coeff
        if not 2<=len(weights)<=6 or any(not c or len(str(c))>32 for c in weights.values()):
            return
        total=0
        recipe=[]
        for ref,coefficient in weights.items():
            premise=entries[ref][0]
            total+=coefficient*sum(k*v for k,v in premise.items())
            recipe.append(f'({coefficient}) × [{ref}]')
        assert (total-sum(k*v for k,v in terms.items())).expand()==0
        return ', '.join(weights)+' → '+' + '.join(recipe)



# Limit row reduction to reviewed sets of premises. A wider search also
# finds spurious matches across different examples or incompatible limits.
premises = {
    (1,190,1): '189.1 183.1',
    (1,662,1): '653.4 653.3',
    (1,1250,4): '1250.2 1250.3',
    (1,1369,1): '1366.1 1368.1',
    (2,1108,1): '1103.1 1105.2',
    (3,997,1): '985.1 995.1 996.1',
    (3,1013,1): '1003.1 1004.1',
    (3,1014,1): '1005.1 1013.1',
    (3,1028,1): '1013.1 1014.1',
    (3,1270,1): '1265.2 1265.1',
    (4,43,1): '23.1 37.1',
    (5,6,1): '4.1 5.1',
    (5,46,2): '41.1 45.1',
    (5,47,1): '46.2 46.1',
    (5,378,1): '376.1 377.1',
    (5,395,1): '376.1 378.1',
    (5,446,3): '440.1 446.1 439.1',
    (5,573,1): '571.1 570.1',
    (6,73,5): '73.1 73.3',
    (6,120,2): '115.1 114.1',
    (6,122,1): '115.1 117.1 120.1',
    (6,165,1): '164.1 163.1',
    (6,519,1): '501.1 502.1',
    (6,536,1): '533.1 534.1',
    (6,844,1): '843.1 842.1',
    (7,27,1): '22.1 24.1',
    (7,29,1): '28.1 27.1',
    (9,150,1): '149.1 142.1',
    (9,151,1): '149.1 142.2',
    (11,979,1): '978.1 977.1',
    (11,1013,4): '1013.2 1013.3',
    (12,537,2): '530.1 537.1',
    (13,1290,2): '1290.1 1277.1',
    (13,1496,1): '1494.1 1490.1 1495.1',
    (13,1934,1): '1932.1 1926.1',
    (14,297,1): '296.2 289.2',
    (14,416,1): '414.1 411.1',
    (14,493,1): '491.1 488.1',
    (14,567,1): '566.1 557.1 556.1',
    (14,830,1): '829.1 820.1',
    (14,835,1): '830.1 820.1',
    (14,1125,2): '1122.1 1123.1',
    (15,1023,1): '1012.1 1022.1',
    (15,1024,1): '1022.1 1023.1',
    (15,1032,1): '1022.1 1023.1',
    (17,1493,1): '1490.1 1491.1',
    (18,794,1): '792.1 791.1',
    (18,1372,1): '1369.1 1368.1',
    (18,1377,2): '1369.1 1368.1',
    (19,390,3): '390.1 390.2',
    (20,178,1): '175.1 177.1',
    (20,192,1): '175.1 178.1',
    (20,192,3): '175.1 192.1',
    (20,198,1): '196.1 197.1',
    (20,199,1): '196.1 198.1',
    (20,209,1): '196.1 199.1',
    (20,209,3): '196.1 209.1',
    (20,499,3): '490.1 489.2',
    (20,499,4): '490.1 499.3',
    (20,2240,1): '2239.1 2239.2',
    (22,218,1): '208.1 211.1',
    (22,461,1): '455.2 455.3',
    (22,462,1): '461.1 455.3',
    (22,746,2): '740.1 745.1',
    (22,888,1): '872.1 884.1',
    (24,669,2): '665.1 668.1',
    (24,1761,1): '1760.1 1759.1',
    (25,401,1): '399.1 400.1',
    (25,529,1): '522.1 523.1',
    (26,528,1): '526.3 527.1',
    (26,619,1): '603.1 618.2',
    (26,1385,1): '1379.1 1373.1',
    (26,2106,1): '2095.1 2104.1',
    (27,690,1): '683.2 687.1 683.3',
    (28,1104,1): '1102.1 1100.1',
    (31,2526,1): '2524.1 2525.1',
    (31,2528,1): '2523.1 2527.1',
    (33,156,1): '154.1 155.1',
    (33,1119,1): '1118.1 1112.1',
    (34,1066,1): '1049.1 1065.1',
    (34,1638,1): '1631.2 1636.1',
    (35,1496,1): '1495.1 1482.2',
    (35,1524,1): '1520.1 1506.1',
    (37,465,1): '451.1 456.1',
    (37,1147,1): '1143.1 1145.1',
    (37,1272,1): '1250.1 1271.1',
    (39,149,1): '137.1 137.2',
}


def recover(key,seq,previous,scalar):
    a,op,b=seq[key[2]-1]
    target=polynomial(a,b,scalar)
    near=[]
    for ref in premises[key].split():
        x,relation,y=previous[ref]
        if relation!='=':
            raise ValueError(ref)
        near.append((ref,polynomial(x,y,scalar)))
    note=certify(target,near)
    if op!='=' or not note:
        raise ValueError(f'Recheck derivation {key}')
    return 'combination',note
