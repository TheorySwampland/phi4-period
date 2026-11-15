"""Assemble independently certified square, endpoint and fourth-moment values.

This reads existing exact certificates; it does not rerun the endpoint integral
or use desired coefficients to choose any integration output.
"""
from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json


def main():
    base=Path(__file__).parent
    load=lambda name:json.loads((base/name).read_text())
    square=load('six-loop-square-bulk-reduce.json')['weight']
    endpoint=load('six-loop-square-endpoint.json')['grade']
    moment=load('six-loop-fourth-moment-reduce.json')['weight']['8']['basis_coefficient']
    residual=defaultdict(Q)
    for graded,multiplier in ((square,Q(1,2)),(endpoint,Q(16))):
        for grade,record in graded.items():
            assert record['exact_witness_residual']=='0'
            for name,c in record['basis_coefficient'].items(): residual[name]+=multiplier*Q(c)
    signed=residual.copy()
    angular=load('six-loop-angular-mzv.json')
    assert all(v=='0' for v in angular['exact_witness_residual'].values())
    j=angular['J_reduction']; e=angular['Epi_reduction']
    assert Q(j['zeta(3)^2'])+16*Q(e['zeta(3)^2'])==0
    # pi^2=6 zeta(2), and the saved finite witness gives zeta(2)zeta(6)=5/3 zeta(8).
    signed['zeta(8)']+=6*(Q(j['zeta(6)'])+16*Q(e['zeta(6)']))*Q(5,3)
    ladder={name:(signed.get(name,Q(0))-Q(c))/16 for name,c in moment.items()}
    clean=lambda p:{k:str(v) for k,v in p.items() if v}
    output={'scope':'Finite explicit word-model relation; graph-frame and global contour transport remain separate',
            'input':['six-loop-square-bulk-reduce.json','six-loop-square-endpoint.json','six-loop-angular-mzv.json','six-loop-fourth-moment-reduce.json'],
            'N':clean(residual),'M_plus_16L':clean(signed),
            'M':clean({k:Q(v) for k,v in moment.items()}),'L':clean(ladder)}
    (base/'six-loop-word-relation.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,indent=2))

if __name__=='__main__':main()
