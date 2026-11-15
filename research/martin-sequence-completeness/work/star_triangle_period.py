"""Exact convergence certificate for the complex weighted-period chains.

This checks a new property of the saved combinatorial certificate: every
nontrivial completed cut has exponent sum strictly greater than D=4(a+b+c)
throughout Re(a),Re(b),Re(c)>0. It also records gamma-factor cancellation.
"""

from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent


def main():
    path = WORK / 'star-triangle-certificate.json'
    certificate = json.loads(path.read_text())
    output = {'purpose': 'Absolute convergence on the complete positive-real-part parameter tube',
              'source_certificate_sha256': sha256(path.read_bytes()).hexdigest(),
              'dimension': 'D=4s, a+b+c=s; s is fixed and positive',
              'cut_excess': 'sum of crossing edge exponents minus 4(a+b+c)',
              'case': []}
    for case in certificate['case']:
        gamma = Counter()
        state_result = []
        for index, state in enumerate(case['chain']):
            edges = state['edges']
            nodes = sorted({x for u, v, value in edges for x in (u, v)})
            profile = Counter()
            for size in range(2, len(nodes)-1):
                for chosen in combinations(nodes, size):
                    if nodes[0] not in chosen:
                        continue
                    side = set(chosen)
                    excess = tuple(sum(value[j] for u, v, value in edges if (u in side) != (v in side))-4 for j in range(3))
                    assert min(excess) >= 0 and any(excess), (index, chosen, excess)
                    profile[excess] += 1
            move = state['move']
            if move and move['kind'] != 'twist':
                alpha = [tuple(value) for value in move['star_weight']]
                beta = [tuple(value) for value in move['triangle_weight']]
                # A zero triangle exponent gives Gamma(0), which is not
                # covered by this convergent analytic certificate.
                assert all(min(value) >= 0 and any(value) for value in (*alpha, *beta))
                numerator, denominator = (beta, alpha) if move['kind'] == 'triangle_to_star' else (alpha, beta)
                gamma.update(numerator)
                gamma.subtract(denominator)
            state_result.append({'index': index, 'vertices': len(nodes),
                                 'nontrivial_cut_count': sum(profile.values()),
                                 'excess_profile': [[list(value), count] for value, count in sorted(profile.items())],
                                 'coefficient_lower_bound_relative_to_min_parameter': min(sum(value) for value in profile),
                                 'gamma_factor': [[list(value), count] for value, count in sorted(gamma.items()) if count]})
        assert not any(gamma.values())
        output['case'].append({'identity': case['identity'], 'state': state_result,
                               'all_cuts_strictly_convergent': True, 'final_gamma_factor': 1})
    output['total_nontrivial_cut_count'] = sum(state['nontrivial_cut_count'] for case in output['case'] for state in case['state'])
    (WORK/'star-triangle-period.json').write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({'case_count': len(output['case']), 'total_nontrivial_cut_count': output['total_nontrivial_cut_count'],
                      'strict_positive_cone_convergence': True, 'both_gamma_factors': 1}, indent=2))


if __name__ == '__main__':
    main()
