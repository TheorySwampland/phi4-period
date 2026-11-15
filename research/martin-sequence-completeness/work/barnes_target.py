"""Infer a Barnes-compatible target frame from an exact gamma potential.

Convention: period(state) = product Gamma(L)^e_L * period(initial).
The caller must justify the local period identities and their continuation to
a common positive domain for the old/new parameter forms. This module proves
neither of those.
It only performs the exact normalization, lattice, and graph-matching checks.
For standard first-transition-core periods, core-gamma-domain.md now proves
that any actual Barnes-compatible linear target must be a permutation.
"""

from collections import Counter
from fractions import Fraction
from itertools import permutations

import networkx as nx


STANDARD_PARAMETER = ((1, 0, 0), (0, 1, 0), (0, 0, 1))


def determinant(matrix):
    a, b, c = matrix
    return (a[0] * (b[1]*c[2]-b[2]*c[1])
            - a[1] * (b[0]*c[2]-b[2]*c[0])
            + a[2] * (b[0]*c[1]-b[1]*c[0]))


def cofactor(matrix, row, column):
    remaining = [[value for j, value in enumerate(values) if j != column]
                 for i, values in enumerate(matrix) if i != row]
    value = remaining[0][0]*remaining[1][1] - remaining[0][1]*remaining[1][0]
    return (-1 if (row+column) % 2 else 1) * value


def relative_matrix(new_parameter, old_parameter):
    """Return T with alpha_new=T*alpha_old, when alpha=B*coordinates."""
    denominator = determinant(old_parameter)
    assert denominator
    return tuple(tuple(sum(Fraction(new_parameter[i][k] * cofactor(old_parameter, j, k), denominator)
                           for k in range(3)) for j in range(3)) for i in range(3))


def parameter_candidates(gamma_potential, old_parameter=STANDARD_PARAMETER):
    """Return all exact target assignments allowed by W(old)/W(new)."""
    old_parameter = tuple(tuple(form) for form in old_parameter)
    old_det = determinant(old_parameter)
    assert old_det
    potential = Counter()
    for form, exponent in gamma_potential:
        potential[tuple(form)] += exponent
    if any(exponent % 2 for exponent in potential.values()):
        return []
    target = Counter(old_parameter)
    for form, exponent in potential.items():
        target[form] -= exponent // 2
    if any(count < 0 for count in target.values()) or sum(target.values()) != 3:
        return []
    forms = tuple(form for form, count in sorted(target.items()) for _ in range(count))
    old_sum = tuple(map(sum, zip(*old_parameter)))
    if tuple(map(sum, zip(*forms))) != old_sum:
        return []
    result = []
    for new_parameter in sorted(set(permutations(forms))):
        if abs(determinant(new_parameter)) != abs(old_det):
            continue
        result.append(new_parameter)
    return result


def transform_template(template, new_parameter):
    """Template edge triples are in its named a',b',c' coordinates."""
    result = template.copy()
    for u, v, data in result.edges(data=True):
        original = template[u][v]['weight']
        value = tuple(sum(original[i] * new_parameter[i][j] for i in range(3)) for j in range(3))
        assert any(value), 'an invertible frame cannot annihilate a template edge'
        data['weight'] = value
    return result


def match_target(graph, gamma_potential, target_template, old_parameter=STANDARD_PARAMETER):
    """Return actual weighted-graph matches, not merely gamma candidates."""
    if len(graph) != len(target_template) or graph.number_of_edges() != target_template.number_of_edges():
        return []
    result = []
    for new_parameter in parameter_candidates(gamma_potential, old_parameter):
        target = transform_template(target_template, new_parameter)
        matcher = nx.isomorphism.GraphMatcher(graph, target,
                     edge_match=lambda left, right: left['weight'] == right['weight'])
        if not matcher.is_isomorphic():
            continue
        relative = relative_matrix(new_parameter, old_parameter)
        result.append({'parameter_form': [list(form) for form in new_parameter],
                       'parameter_matrix': [[str(value) for value in row] for row in relative],
                       'absolute_jacobian': 1,
                       'vertex_mapping': dict(matcher.mapping)})
    return result
