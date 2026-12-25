"""Third pass. Use preceding premises only. Never substitute the target itself."""
import sympy as S

# Exclude indexed differentials and bound expression growth.
def usable(form):
    return (form and form.value.count_ops() <= 18 and
            not any(str(s).startswith('d_') for s in form.value.free_symbols))


def contextual(left, right, history):
    if not usable(left) or not usable(right):
        return
    x,y = left.value,right.value
    if x == y or not (x.free_symbols or y.free_symbols):
        return
    # Most recent simple definition for each name. Disallow self-reference,
    # duplicate premises and reverse use of the relation under test.
    known = {}
    for ref,a,b in history:
        if a.is_Symbol and a not in b.free_symbols and b.count_ops() <= 14:
            known[a] = (ref,b)
    if known.get(x,(None,None))[1]==y or known.get(y,(None,None))[1]==x:
        return
    if not known:
        return
    refs = []
    seen = set()
    for depth in range(4):
        mapping = {}
        for k in sorted((x.free_symbols | y.free_symbols) & known.keys(),key=str):
            ref,val = known[k]
            if k in seen or (k==x and val==y) or (k==y and val==x):
                continue
            mapping[k] = val
            refs.append(ref)
            seen.add(k)
        if not mapping or len(seen)>8:
            break
        if any(val.free_symbols & seen for val in mapping.values()):
            return
        x,y = x.xreplace(mapping),y.xreplace(mapping)
        if (x.has(S.zoo,S.oo,-S.oo,S.nan) or y.has(S.zoo,S.oo,-S.oo,S.nan)
            or (x-y).count_ops()>36):
            return
        source = ', '.join(refs)
        if x==y or (x.free_symbols==y.free_symbols and
                    (x-y).is_rational_function() and S.cancel(x-y)==0):
            return 'chain',source+' → zero residual'
        if not x.free_symbols and not y.free_symbols:
            if (right.scale and not right.symbols and x.is_real and y.is_real
                and abs(x-y)<=right.scale/2):
                return 'chain',source+' → '+str(x.evalf(14))
            return


def detail(left,right,kind,history):
    # A calculated RHS or a matching textual precedent alone cannot establish
    # the equality. Store these as supporting evidence in the open record.
    if kind=='fragment':
        return 'Inspect the full display above for broken delimiters or a continuation.'
    if kind=='repeat':
        return 'The two strings coincide. No independent premise is supplied.'
    if not left or not right:
        return ''
    x,y = left.value,right.value
    if x.is_Symbol and right.ops and not right.symbols and y.is_real:
        return 'Right side evaluated alone → '+str(y.evalf(14))+'. Check the inputs and the assignment.'
    for ref,u,v in reversed(history):
        if x==u and y==v:
            return 'Same parsed relation as '+ref+'. Repetition supplies no independent proof.'
    return ''


def isolate(left,right,history):
    """Recover a named quantity from a different, nearby equation linear in it."""
    if not usable(left) or not usable(right) or not left.value.is_Symbol:
        return
    key,answer=left.value,right.value
    if key in answer.free_symbols:
        return
    known={}
    for ref,a,b in history:
        if a.is_Symbol and not b.free_symbols and b.is_real:
            known[a]=(ref,b)
    for ref,a,b in reversed(history):
        if a==key or b==key or key not in (a.free_symbols|b.free_symbols):
            continue
        if (a-b).count_ops()>20 or not (a-b).is_rational_function(key):
            continue
        residual,den=S.together(a-b).as_numer_denom()
        slope=residual.diff(key)
        if not slope or key in slope.free_symbols or slope.count_ops()>15:
            continue
        candidate=-residual.subs(key,0)/slope
        if candidate.count_ops()>24 or den.subs(key,candidate)==0:
            continue
        inputs=candidate.free_symbols-answer.free_symbols
        if key in inputs or not inputs<=known.keys() or len(inputs)>5:
            continue
        subs={s:known[s][1] for s in sorted(inputs,key=str)}
        value=candidate.xreplace(subs)
        if value.has(S.zoo,S.nan,S.oo,-S.oo):
            continue
        if not slope.xreplace(subs) or not den.subs(key,candidate).xreplace(subs):
            continue
        delta=value-answer
        if delta==0 or (delta.count_ops()<34 and delta.is_rational_function() and S.cancel(delta)==0):
            result='zero residual'
        elif (right.scale and not right.symbols and not value.free_symbols
              and value.is_real and abs(delta)<=right.scale/2):
            result=str(value.evalf(14))
        else:
            continue
        refs=[ref]+[known[s][0] for s in subs]
        return 'isolate',', '.join(refs)+' → '+result
