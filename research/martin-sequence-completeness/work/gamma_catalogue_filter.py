"""Exact low-loop endpoint filters for the new scalar Gamma potentials.

Uses published Martin1/Martin2 data and closes signatures under arbitrary
grade-bounded products. The latter is an OVERAPPROXIMATION: no assumption is
made that every formal product has enough triangles for graph realization.
No new Martin term or numerical period is evaluated.
"""

from collections import defaultdict
from fractions import Fraction
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re


WORK = Path(__file__).resolve().parent
SOURCE = WORK/'source/martin4-2304.05299v2.txt.gz'


def main():
    raw = gzip.decompress(SOURCE.read_bytes())
    values = {}
    for power, loop, label, expression in re.findall(r'Martin([12])\[(\d+),(\d+)\]\s*:=\s*([^;]+);', raw.decode()):
        value = 1
        for factor in expression.split('*'):
            match = re.fullmatch(r'(\d+)(?:\^(\d+))?', factor.strip())
            assert match, expression
            value *= int(match[1])**int(match[2] or 1)
        values[int(power), int(loop), int(label)] = value
    labels = sorted((loop, label) for power, loop, label in values if power == 1)
    assert all((2, loop, label) in values for loop, label in labels)
    maximum = max(loop-1 for loop, label in labels)
    signature = [set() for _ in range(maximum+1)]
    source_count = [0]*(maximum+1)
    for loop, label in labels:
        signature[loop-1].add((values[1, loop, label], values[2, loop, label]))
        source_count[loop-1] += 1
    irreducible_count = list(map(len, signature))
    assert signature[0] == {(1, 1)} and not signature[1]
    for grade in range(2, maximum+1):
        for left in range(2, grade//2+1):
            right = grade-left
            for a, b in signature[left]:
                for c, d in signature[right]:
                    signature[grade].add((a*c, b*d))
    first_groups = []
    for group in signature:
        by_first = defaultdict(list)
        for first, second in group:
            by_first[first].append(second)
        first_groups.append(by_first)

    # Any negative potential power is covered by reversing the graph pair.
    cross_ratio = Fraction(637, 117612)
    cross = []
    for drop in range(1, maximum+1):
        expected = cross_ratio**drop
        hit = []
        shared = 0
        lower = None
        lower_witness = None
        for high in range(drop, maximum+1):
            low = high-drop
            for first in first_groups[high].keys() & first_groups[low].keys():
                shared += 1
                candidate = Fraction(min(first_groups[low][first]), max(first_groups[high][first]))
                if lower is None or candidate < lower:
                    lower = candidate
                    lower_witness = {'higher_grade': high, 'lower_grade': low, 'first_Martin': first,
                                     'higher_second': max(first_groups[high][first]),
                                     'lower_second': min(first_groups[low][first])}
            for first, second in signature[high]:
                wanted = second*expected
                if wanted.denominator == 1 and (first, wanted.numerator) in signature[low]:
                    hit.append({'higher_grade': high, 'lower_grade': low, 'first_Martin': first,
                                'higher_second': second, 'lower_second': wanted.numerator})
        cross.append({'potential_power': drop, 'expected_second_ratio': str(expected),
                      'shared_first_groups': shared, 'minimum_possible_second_ratio': str(lower) if lower else None,
                      'lower_bound_witness': lower_witness, 'match': hit})

    same_ratio = Fraction(1925, 168912)
    lower = Fraction(1)
    lower_witness = None
    for grade, groups in enumerate(first_groups):
        for first, second in groups.items():
            candidate = Fraction(min(second), max(second))
            if candidate < lower:
                lower = candidate
                lower_witness = {'grade': grade, 'first_Martin': first,
                                 'lower_second': min(second), 'higher_second': max(second)}
    result = {'purpose': 'Exact endpoint exclusion for specified Gamma potentials; no new sequence prefix',
              'source': SOURCE.name, 'uncompressed_sha256': sha256(raw).hexdigest(),
              'catalogue_graph_records': len(labels), 'maximum_loop_order': maximum+1,
              'scope': 'Published three-cut-irreducible factors plus an overapproximation of every grade-bounded product',
              'grade_count': [{'grade': g, 'source_graphs': source_count[g],
                               'source_signature_count': irreducible_count[g],
                               'all_product_signature_count': len(signature[g])} for g in range(maximum+1)],
              'q10_cross_size': cross,
              'q16_same_size': {'expected_second_ratio': str(same_ratio),
                               'minimum_possible_second_ratio': str(lower),
                               'lower_bound_witness': lower_witness,
                               'all_nonzero_integer_powers_excluded_by_bound': same_ratio < lower},
              'any_cross_size_match': any(item['match'] for item in cross)}
    (WORK/'gamma-catalogue-filter.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'records': len(labels), 'loop_limit': maximum+1,
                      'total_product_signatures': sum(map(len, signature)),
                      'cross_matches': sum(len(row['match']) for row in cross),
                      'cross_minimum': cross[0]['minimum_possible_second_ratio'],
                      'same_size_minimum': str(lower),
                      'q16_all_powers_excluded': same_ratio < lower}, indent=2))


if __name__ == '__main__':
    main()
