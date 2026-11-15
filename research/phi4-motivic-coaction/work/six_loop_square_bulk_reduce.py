"""Reduce the directly integrated square bulk using finite word relations.

No target coefficients are input. Coefficients are solved in explicit MZV bases,
then exact shuffle/stuffle/duality relation witnesses are retained.
"""
from pathlib import Path
import json
import sys
import sympy as s
import six_loop_stokes as a
from six_loop_angular_mzv import zeta_product, witness, serialize
from six_loop_square_endpoint import relation_system


def main():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('six-loop-square-bulk.json')
    data=json.loads(path.read_text())
    values={a.index(tuple(map(int,w))):s.Rational(c) for w,c in data['MZV_words'].items()}
    standard={
        6:[('zeta(6)',{(6,):1}),('zeta(3)^2',zeta_product((3,),(3,)))],
        7:[('zeta(7)',{(7,):1}),('zeta(2)*zeta(5)',zeta_product((2,),(5,))),('zeta(3)*zeta(4)',zeta_product((3,),(4,)))],
        8:[('zeta(5,3)',{(5,3):1}),('zeta(8)',{(8,):1}),('zeta(3)*zeta(5)',zeta_product((3,),(5,))),('zeta(2)*zeta(3)^2',zeta_product((2,),(3,),(3,)))],
    }
    output={}
    for weight in sorted(set(map(sum,values))):
        val={k:v for k,v in values.items() if sum(k)==weight}
        slots,matrix,labels,_=relation_system(weight)
        rr,piv=matrix.rref()
        def normal(row):
            row=row.copy()
            for i,p in enumerate(piv): row-=row[p]*rr[i,:]
            return row
        free=[i for i in range(len(slots)) if i not in piv]
        basis=standard[weight]
        vv=a.vector(val,slots)
        rows=[a.vector(v,slots) for _,v in basis]
        bmat=s.Matrix([[normal(row)[i] for row in rows] for i in free])
        target=s.Matrix([normal(vv)[i] for i in free])
        sol,params=bmat.gauss_jordan_solve(target)
        assert not params
        rem=dict(val)
        for c,(_,v) in zip(sol,basis): rem=a.add(rem,a.scale(v,-c))
        wit=witness(rem,slots,matrix,labels)
        output[weight]={'input_word_vector':serialize(val),'relation_rank':len(piv),
                        'basis_coefficient':{name:str(c) for (name,_),c in zip(basis,sol)},
                        'relation_witness':wit,'exact_witness_residual':'0'}
        print(weight,output[weight]['basis_coefficient'],flush=True)
    result={'scope':'Exact MZV reduction of a directly integrated word polynomial; coefficients computed without target input', 'input_file':path.name, 'weight':output}
    path.with_name(path.stem+'-reduce.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()
