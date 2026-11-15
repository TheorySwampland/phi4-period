"""Bounded exact rank certificates for the pointed Martin operator.

Run with uv run research/martin-sequence-completeness/work/telescoping_rank.py.
The modular rank is a lower bound for rational rank. The nonzero Martin
functional gives the complementary upper bound, so codimension one is exact.
"""

from itertools import combinations
from time import monotonic
from pathlib import Path

P=1000003

def arrays(deg):
    n=len(deg); edges=list(combinations(range(n),2)); idx={e:t for t,e in enumerate(edges)}
    a=[0]*len(edges)
    def visit(i,remain):
        if i==n-1:
            if remain[i]==0: yield tuple(a)
            return
        need=remain[i]
        if need<0 or need>sum(remain[i+1:]): return
        def distribute(j,left):
            if j==n:
                if left==0: yield from visit(i+1,remain)
                return
            for value in range(min(left,remain[j])+1):
                a[idx[i,j]]=value;remain[j]-=value
                yield from distribute(j+1,left-value)
                remain[j]+=value
            a[idx[i,j]]=0
        yield from distribute(i+1,need)
    yield from visit(0,list(deg))

def calc(n,k,limit=30):
    start=monotonic();edges=list(combinations(range(n),2));idx={e:t for t,e in enumerate(edges)}
    ei=lambda i,j:idx[tuple(sorted((i,j)))]
    basis=list(arrays([2*k]*n)); index={a:i for i,a in enumerate(basis)}
    piv={}; rows=0
    for i,l in combinations(range(n),2):
        deg=[2*k]*n;deg[i]-=1;deg[l]-=1
        for a in arrays(deg):
            for x in range(n):
                if x in(i,l):continue
                row={}
                for j in range(n):
                    if j==x:continue
                    m=a[ei(x,j)]
                    if not m:continue
                    for sign,u,v in[(1,i,j),(-1,l,j)]:
                        if u==v:continue
                        b=list(a);b[ei(x,j)]-=1
                        b[ei(x,l if sign==1 else i)]+=1;b[ei(u,v)]+=1
                        col=index[tuple(b)];row[col]=(row.get(col,0)+sign*m)%P
                row={c:v for c,v in row.items() if v}
                rows+=1
                while row:
                    p=min(row)
                    if p not in piv:
                        inv=pow(row[p],-1,P);row={c:v*inv%P for c,v in row.items()};piv[p]=row;break
                    factor=row[p]
                    for c,v in piv[p].items():
                        w=(row.get(c,0)-factor*v)%P
                        if w:row[c]=w
                        else:row.pop(c,None)
                if len(piv)==len(basis)-1:
                    return {'n':n,'k':k,'dim':len(basis),'rank':len(piv),'rows':rows,'seconds':monotonic()-start,'complete':False,'rank_certified':True}
                if monotonic()-start>limit:
                    return {'n':n,'k':k,'dim':len(basis),'rank':len(piv),'rows':rows,'seconds':monotonic()-start,'complete':False,'rank_certified':False}
    return {'n':n,'k':k,'dim':len(basis),'rank':len(piv),'rows':rows,'seconds':monotonic()-start,'complete':True,'rank_certified':len(piv)==len(basis)-1}

if __name__=='__main__':
 import json
 result={'purpose':'Finite pointed-operator rank certificates, not an all-r exceptional identity','modulus':P,'per_case_seconds_cap':30,'case':[]}
 for n,k in [(4,1),(4,2),(4,3),(4,4),(5,1),(5,2),(5,3),(6,1),(6,2)]:
  row=calc(n,k);result['case'].append(row)
  print(json.dumps(row),flush=True)
 Path(__file__).with_name('telescoping-rank.json').write_text(json.dumps(result,indent=2)+'\n')
