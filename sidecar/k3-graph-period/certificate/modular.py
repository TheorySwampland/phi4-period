# /// script
# dependencies = ["sympy==1.14.0"]
# ///
"""Birational logarithmic form of the three G8 sectors, over Q."""
from itertools import combinations, product
from math import prod
import json
import sympy as s

E=[(3,4),(1,4),(1,3),(1,2),(2,7),(2,5),(5,8),(7,8),(8,9),
   (5,9),(4,9),(4,7),(3,5),(3,6),(6,7),(6,9)]
V=set(range(1,10))
X=dict(zip(range(1,17),s.symbols('x1:17')))
from sympy.polys.rings import ring
RING,*GENERATORS=ring(",".join(str(X[i]) for i in range(4,17)),s.ZZ)
T=dict(zip(range(4,17),GENERATORS))


def check_graph():
    assert len(E)==2*(len(V)-1)
    assert max(sum(v in e for e in E) for v in V)<=4
    assert all(sum(set(e)<=set(S) for e in E)<=2*k-3
               for k in range(2,len(V)) for S in combinations(V,k))


def forest():
    """Complement monomials of the three-terminal polynomials on G8 minus its triangle."""
    indices=range(4,17)
    parts={frozenset({1}):[],frozenset({3}):[],frozenset({4}):[]}
    k=[]
    for n in [6,7]:
        for A in combinations(indices,n):
            label={i:i for i in V}
            for i in A:
                v,w=E[i-1]
                x,y=label[v],label[w]
                label={j:(x if u==y else u) for j,u in label.items()}
            if len(set(label.values()))!=9-n:
                continue
            terminals=(1,3,4)
            if len(set(label[v] for v in terminals))!=9-n:
                continue
            term=prod(T[i] for i in indices if i not in A)
            if n==6:
                k.append(term)
            else:
                isolated=[i for i in terminals if sum(label[i]==label[j] for j in terminals)==1]
                parts[frozenset(isolated)].append(term)
    return [sum(L) for L in [k,*parts.values()]]


def reduce(f,g,t):
    # determinant of the two rows of the order-one polynomials
    assert f.degree(t)<=1 and g.degree(t)<=1
    return f.diff(t)*g.subs(t,0)-g.diff(t)*f.subs(t,0)


def same(f,g):
    if s.expand(f-g)==0:
        return 1
    assert s.expand(f+g)==0
    return -1


def chain():
    k,p,q,r=forest()
    m=q+r
    t=T[4]
    assert m.degree(t)==0
    assert k.diff(t)==m
    assert p*m+q*r==k*p.diff(t)
    pairs=[(q,r),(q,m),(r,m)]
    # The x4 step is kept factored.
    D=reduce(q,r,T[5])
    signs=[1,1,-1]
    for (a,b),sign in zip(pairs,signs):
        assert reduce(a,b,T[5])==sign*D
    rows=[]
    for i in range(6,12):
        C,L=D.factor_list()
        factors=[f for f,n in L for _ in range(n)]
        grouped=None
        for mask in product(range(2),repeat=len(factors)):
            f=C*RING.one*prod(a for a,l in zip(factors,mask) if not l)
            g=RING.one*prod(a for a,l in zip(factors,mask) if l)
            if max(f.degree(T[i]),g.degree(T[i]))>1:
                continue
            candidate=reduce(f,g,T[i])
            if candidate:
                grouped=(f,g,candidate)
                break
        assert grouped
        f,g,D=grouped
        rows.append(dict(variable=i,degrees=[int(h.degree(T[i])) for h in [f,g]],
                         term_counts=[len(h) for h in [f,g,D]]))
    x,y,u,z=(X[i] for i in range(12,16))
    gamma=(z+1)*u+z
    F=y**2*z*(gamma+x+u*x)+x*(gamma+y)*(gamma+x*y+x+u*x+z*y+u*y)
    sign=same(D.subs(T[16],1).as_expr(),F)
    R=s.cancel(F.subs({x:gamma*x,y:gamma*y},simultaneous=True)/gamma**3)
    assert R.is_polynomial(x,y,u,z) and s.degree(R,u)==1
    P=s.expand(gamma.diff(u)*R.subs(u,0)-gamma.subs(u,0)*R.diff(u))
    a,b,c=s.symbols("a b c")
    J=b*(a+c)*(a*c+b)-a*(b+c)*(c+1)
    sigma=same(s.cancel((c+1)*P.subs({x:b-1,y:(a-1)/(c+1),z:c})),J)
    return dict(forest_terms=[len(f) for f in [k,p,q,r]],common_fifth=signs,
                reduction=rows,eleventh_sign=sign,last_sign=sigma)


if __name__=="__main__":
    check_graph()
    print(json.dumps(chain(),separators=(",",":")))
