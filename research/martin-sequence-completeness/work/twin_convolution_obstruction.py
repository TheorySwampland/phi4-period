"""Exact symbolic certificates for the twin convolution obstruction.

No graph Martin values or numerical sequence prefix are computed.
"""

from itertools import combinations
import json
from pathlib import Path

import sympy as s

from exceptional_pair import load_graphs


WORK = Path(__file__).resolve().parent


def main():
    n, k = s.symbols('n k')
    N = n+1
    coefficients = [
        -5*n*(n+1)**3*(15*n**2+10*n+2),
        4*(n+1)**2*(65*n**3+59*n**2+16*n+1),
        -2*(n+1)*(11*n+4)*(17*n**2+14*n+2),
        4*(69*n**3+104*n**2+46*n+6),
        -2*(4*n+1)*(13*n+8),
        4*(4*n+1),
    ]
    P = sum(value*k**i for i, value in enumerate(coefficients))
    R = N**7*n**3-2*(2*n+1)*(3*n**2+3*n+1)*n**3*(N-k)**4 \
        -4*(4*n-1)*(4*n+1)*(N-k)**4*(n-k)**4
    remainder = s.expand((N-k)**4*P.subs(k,k+1)-k**4*P-R)
    assert remainder == 0
    roots = [s.Rational(1), s.Rational(3,4), s.Rational(5,4)]
    candidates = []
    for size in range(4):
        for chosen in combinations(roots, size):
            shift = sum(chosen)-size
            required_degree = -s.Rational(3,2)-shift
            assert required_degree < 0
            candidates.append({'numerator_linear_parameters': list(map(str,chosen)),
                               'denominator_power_of_n_plus_1': size,
                               'power_shift': str(shift),
                               'required_polynomial_degree': str(required_degree)})
    lam, rho = s.symbols('lambda rho')
    characteristic = lam**2-12*lam-64
    growth = []
    for value in s.solve(characteristic,lam):
        exponent = s.solve(s.Eq(value*(rho+3),18-64*rho/value),rho)[0]
        assert exponent == -s.Rational(3,2)
        growth.append({'exponential_root':str(value),'power_exponent':str(exponent)})
    x = s.symbols('x12 x13 x14 x23 x24 x34')
    matching = x[0]*x[5]+x[1]*x[4]+x[2]*x[3]
    matching_rank = s.hessian(matching,x).rank()
    assert matching_rank == 6
    graphs = load_graphs()
    assert set(graphs[31][6]) == set(graphs[31][7])
    neighborhoods = {v: tuple(sorted(graphs[35][v])) for v in graphs[35]}
    assert len(set(neighborhoods.values())) == len(neighborhoods)
    result = {
        'purpose':'Symbolic Franel recurrence and universal coefficient-polynomial obstructions; no Martin prefix',
        'boundary':'A=B=r, C=0, giving H_r=sum_k binom(r,k)^4',
        'telescoper':{'P_coefficients_ascending_k':list(map(str,coefficients)),
                      'identity':'(n+1-k)^4 P(n,k+1)-k^4 P(n,k)=R(n,k)',
                      'polynomial_remainder':str(remainder),
                      'certificate_term':'k^4 P(n,k) binom(n+1,k)^4 / (n^3(n+1)^4)'},
        'hypergeometric_growth':growth,
        'normal_form_candidates':candidates,
        'matching_quadric_hessian_rank':matching_rank,
        'source_twin_pair':[6,7],
        'source_common_neighbors':sorted(graphs[31][6]),
        'target_all_neighbor_sets_distinct':True,
        'target_representative_neighbor_sets':[
            {'removed_pair':list(pair),'neighbor_sets':[list(neighborhoods[v]) for v in pair]}
            for pair in [(1,6),(1,10),(2,4),(2,7)]
        ],
    }
    (WORK/'twin-convolution-obstruction.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'telescoper_remainder':str(remainder),
                      'normal_form_candidates_rejected':len(candidates),
                      'matching_quadric_rank':matching_rank,
                      'target_neighbor_sets_distinct':True},indent=2))


if __name__=='__main__':
    main()
