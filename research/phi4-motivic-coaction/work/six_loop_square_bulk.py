"""Finite tensor-word integration of the symmetric six-loop square bulk.

The input is the density in six-loop-angular-current.md, equation (17).
No expected value of that integral is supplied to this computation.
Run: uv run --no-project --with sympy==1.14.0 python <script>.
"""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from pathlib import Path
import json
import time
import sympy as s
from six_loop_stokes import shuffle, regularize

x = s.Symbol('x')


def tidy(a):
    return {k: v for k, v in a.items() if v}


def add(*args):
    result = defaultdict(Q)
    for a in args:
        for k,v in a.items(): result[k] += v
    return tidy(result)


def scale(a,c):
    return {k:Q(c)*v for k,v in a.items() if c*v}


def mul(a,b):
    out=defaultdict(Q)
    for (xa,qa,ca),va in a.items():
        for (xb,qb,cb),vb in b.items():
            for wx,cx in shuffle(xa,xb).items():
                for wq,cq in shuffle(qa,qb).items():
                    out[(wx,wq,tuple(sorted(ca+cb)))] += va*vb*int(cx)*int(cq)
    return tidy(out)


def tensor(variable,word):
    return {(word if variable=='x' else (),word if variable=='q' else (),()):Q(1)}


def zeta(n):
    return {((),(),((0,)*(n-1)+(1,),)):Q(1)}


def li(variable,n):
    return tensor(variable,(0,)*(n-1)+(1,))


def make_input():
    u=tensor('x',(0,)); t=tensor('q',(0,))
    b=add(u,t); l=add(u,scale(t,-1))
    W=add(scale(li('x',1),-1),li('q',1))
    u2=mul(u,u); t2=mul(t,t); ut=mul(u,t); l2=mul(l,l)
    A=add(scale(add(li('x',2),li('q',2),scale(zeta(2),-2)),2),ut,mul(l,W))
    C=add(scale(add(li('x',4),li('q',4)),6),
          scale(mul(l,add(li('x',3),scale(li('q',3),-1))),-3),
          scale(mul(l2,add(li('x',2),li('q',2))),Q(1,2)),
          scale(mul(u2,t2),Q(1,4)),
          scale(mul(zeta(2),add(u2,scale(ut,4),t2)),-1),scale(zeta(4),-12))
    C0=add(scale(li('q',4),6),scale(mul(t,li('q',3)),-3),
           scale(mul(t2,li('q',2)),Q(1,2)),scale(mul(t,zeta(3)),3),
           scale(mul(t2,zeta(2)),Q(-1,2)),scale(zeta(4),-6))
    delta=add(li('q',2),scale(zeta(2),-1))
    # f = P_K2/K^2 + P_mix/[K(1-x)(1-q)].
    PK2=scale(mul(b,mul(A,mul(A,A))),-4)
    Pmix=add(scale(mul(mul(b,ut),mul(A,A)),-8),scale(mul(b,mul(A,C)),-32))
    # -16 S_x = P_S/[(1-x)(1-q)^2]; reflected term gives -16 S_y.
    PS=scale(mul(mul(C0,t),add(scale(delta,2),scale(mul(t,W),-1))),32)
    PSswap={(wq,wx,cs):c for (wx,wq,cs),c in PS.items()}
    return {'K2':PK2,'mixed':Pmix,'Sx':PS,'Sy':PSswap}


@lru_cache(None)
def Z(w):
    return {k:Q(v) for k,v in regularize(w).items()}


@lru_cache(None)
def endpoint_linear(w):
    """Coefficient of epsilon^1 log(epsilon)^0 in H_w(1-epsilon)."""
    out=defaultdict(Q)
    for k in range(1,len(w)+1):
        prefix=w[:k]
        if prefix.count(0)!=1: continue
        a=prefix.index(0); b=k-a-1
        coeff=(-1)**(a+1)*comb(a+b,b)
        for zw,c in Z(w[k:]).items(): out[zw] += coeff*c
    return tidy(out)


@lru_cache(None)
def double_one(w):
    """Constant cutoff term of integral H_w(q) dq/(1-q)^2."""
    if not w: return {():Q(-1)}
    if w[0]==0:
        return add(endpoint_linear(w),scale(Z(w),-1),scale(Z((1,)+w[1:]),-1))
    return add(endpoint_linear(w),scale(double_one(w[1:]),-1))


def append_constant(out,wx,cs,zw,c):
    out[(wx,tuple(sorted(cs+((zw,) if zw else ()))))]+=c


def q_integrate(groups):
    from six_loop_fibration import fibrate_moving_first
    out=defaultdict(lambda:s.Integer(0))
    # Cache numeric word products; exact rational x coefficients remain grouped.
    rational_buckets=defaultdict(lambda:defaultdict(Q))
    def add_z(wx,cs,zpoly,c,rat):
        bucket=rational_buckets[rat]
        for zw,zc in zpoly.items(): append_constant(bucket,wx,cs,zw,c*zc)
    def add_f(wx,cs,v,c,rat):
        bucket=rational_buckets[rat]
        for (fw,fcs),fc in fibrate_moving_first(v).items():
            ncs=tuple(sorted(cs+fcs))
            for sw,sc in shuffle(wx,fw).items(): bucket[(sw,ncs)]+=c*fc*int(sc)
    for kind,poly in groups.items():
        start=time.time()
        for (wx,wq,cs),c in poly.items():
            if kind=='K2':
                if not wq:
                    add_z(wx,cs,{():Q(1)},c,1/(1-x))
                elif wq[0]==0:
                    add_z(wx,cs,Z(wq),c,1/(1-x))
                    add_f(wx,cs,wq[1:],c,1/x)
                else:
                    add_f(wx,cs,wq[1:],-c,1/(x*(1-x)))
            elif kind=='mixed':
                add_z(wx,cs,Z((1,)+wq),c,1/(1-x)**2)
                add_f(wx,cs,wq,c,1/(1-x)**2)
            elif kind=='Sx':
                add_z(wx,cs,double_one(wq),c,1/(1-x))
            elif kind=='Sy':
                add_z(wx,cs,Z((1,)+wq),c,1/(1-x)**2)
        print(kind,'input',len(poly),'seconds',round(time.time()-start,2),flush=True)
    for rat,bucket in rational_buckets.items():
        for key,c in bucket.items():
            if c:out[key]+=s.Rational(c.numerator,c.denominator)*rat
    out={key:s.cancel(value) for key,value in out.items() if value}
    return {key:value for key,value in out.items() if value}


def integrate_binary_simple(poly):
    """Outer rational kernels that actually occur: 0,1 simple; 1 double."""
    out=defaultdict(Q)
    for (w,cs),rat in poly.items():
        a=s.cancel(x*rat).subs(x,0)
        c=s.cancel((x-1)**2*rat).subs(x,1)
        b=s.cancel((x-1)*(rat-c/(x-1)**2)).subs(x,1)
        assert s.cancel(rat-a/x-b/(x-1)-c/(x-1)**2)==0
        words=add(scale(Z((0,)+w),Q(a)),scale(Z((1,)+w),-Q(b)),scale(double_one(w),Q(c)))
        for constant in cs:
            new=defaultdict(Q)
            for z,zc in words.items():
                for zw,sw in shuffle(z,constant).items(): new[zw]+=zc*int(sw)
            words=tidy(new)
        for zw,zc in words.items():
            for rz,rc in Z(zw).items(): out[rz]+=zc*rc
    return tidy(out)


def encode_terms(poly):
    return [{'word':list(w),'constant_factors':[list(c) for c in cs], 'coefficient':str(v)} for (w,cs),v in sorted(poly.items())]


def main():
    start=time.time(); groups=make_input()
    print('tensor input counts',{k:len(v) for k,v in groups.items()},flush=True)
    integrated=q_integrate(groups)
    print('integrated q terms',len(integrated),'seconds',round(time.time()-start,2),flush=True)
    result={'scope':'Exact finite regularized double integration of the full symmetric square density; no expected coefficient supplied',
            'input_term_counts':{k:len(v) for k,v in groups.items()},
            'q_integral':encode_terms(integrated),
            'q_integral_term_count':len(integrated)}
    path=Path(__file__).with_name('six-loop-square-bulk.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    final=integrate_binary_simple(integrated)
    result['MZV_words']={''.join(map(str,w)):str(c) for w,c in sorted(final.items()) if c}
    result['MZV_word_count']=len(result['MZV_words'])
    result['weights']=sorted(set(map(len,final)))
    path.write_text(json.dumps(result,indent=2)+'\n')
    print({k:v for k,v in result.items() if k not in {'q_integral','MZV_words'}},flush=True)


if __name__=='__main__': main()
