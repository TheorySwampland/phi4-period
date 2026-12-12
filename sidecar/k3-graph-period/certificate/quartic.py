# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Exact verification of the singular surface and twenty rational divisor classes."""
import json
import sympy as s

a,b,c,d=s.symbols("a b c d")
variables=(a,b,c,d)
F=b*(a+c)*(a*c+b*d)-a*d*(b+c)*(c+d)
points=[(0,0,0,1),(0,0,1,0),(0,1,0,0),(1,0,0,0),(0,0,-1,1),(1,1,-1,1)]
lines=[(c,d),(b,d),(a,d),(b,c),(a,c),(a,b),(a+c,d),(c,b-d),(b,c+d),
       (a-b,c+d),(a-b,b-d),(a-b,b+c),(a+c,c+d),(a-d,b+c)]
rows=[s.Matrix([[s.diff(f,x) for x in variables] for f in fs]) for fs in lines]


def verify_singular_locus():
    """On each last-nonzero-coordinate chart the support is exactly the list."""
    gradient=[s.diff(F,x) for x in variables]
    for i,x in enumerate(variables):
        chart={x:1,**{y:0 for y in variables[i+1:]}}
        polynomials=[g.subs(chart) for g in gradient]
        expected=[p[:i] for p in points if p[i]==1 and not any(p[i+1:])]
        assert expected
        if not i:
            assert not any(polynomials)
            continue
        G=s.groebner(polynomials,*variables[:i],domain=s.QQ)
        for j,y in enumerate(variables[:i]):
            support=sorted(set(p[j] for p in expected))
            test=s.prod(y-v for v in support)
            assert G.reduce(test**16)[1]==0
        from itertools import product
        candidates=product(*(sorted(set(p[j] for p in expected)) for j in range(i)))
        actual=[p for p in candidates if not any(g.subs(dict(zip(variables,p))) for g in polynomials)]
        assert sorted(actual)==sorted(expected)


def blowups(f,x):
    """Rank two has a unique possible infinitely near singular point."""
    out=[]
    for _ in range(12):
        zero={v:0 for v in x}
        assert f.subs(zero)==0
        if any(f.diff(v).subs(zero) for v in x):
            return out
        Q=s.hessian(f,x).subs(zero)
        out.append(Q.rank())
        if Q.rank()==3:
            return out
        assert Q.rank()==2
        kernel=Q.nullspace()[0]
        k=next(j for j in range(3) if kernel[j])
        tr={v:x[k]*((0 if k==i else v)+kernel[i]/kernel[k])
            for i,v in enumerate(x)}
        f=s.cancel(f.subs(tr,simultaneous=True)/x[k]**2)
        assert f.is_polynomial(*x)
    raise ValueError("unresolved")


def intersection(i,j):
    if i==j:
        return -2
    if i>j:
        return intersection(j,i)
    if i>=14:
        return 0
    if j>=14:
        return int((rows[i]*s.Matrix(points[j-14])).is_zero_matrix)
    common=rows[i].col_join(rows[j])
    assert common.rank()>=3
    return int(common.rank()==3 and all(not(intersection(i,k) and intersection(j,k))
                                       for k in range(14,20)))


def main():
    verify_singular_locus()
    record=[]
    for p in points:
        k=max(i for i,v in enumerate(p) if v)
        sub={x:v+(0 if i==k else x) for i,(x,v) in enumerate(zip(variables,p))}
        record.append(blowups(s.expand(F.subs(sub,simultaneous=True)),
                              variables[:k]+variables[k+1:]))
    for R in rows:
        v,w=R.nullspace()
        assert s.expand(F.subs(dict(zip(variables,v+s.Symbol("t")*w)),simultaneous=True))==0
    matrix=s.Matrix(20,20,intersection)
    assert matrix.det()==-7
    print(json.dumps(dict(points=points,hessian_ranks=record,
                          lines=[[str(f) for f in l] for l in lines],
                          matrix=[[int(v) for v in r] for r in matrix.tolist()],
                          determinant=int(matrix.det())),separators=(",",":")))


if __name__=="__main__":
    main()
