"""One bounded static rational-profile wall pass; generated states are never expanded.

uv run --with networkx --with pynauty rational_profile_wall.py
The only written artifact is rational-profile-wall.json.gz. No cut tables are run.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations, permutations, product
from math import lcm
from pathlib import Path
import gzip
import json
import time

import networkx as nx

from chamber_escape import positive_polygon
from exceptional_pair import first_reduction, load_graphs, permuted
from relative_fourier_meet import canonical


WORK = Path(__file__).resolve().parent
DESTINATION = WORK / 'rational-profile-wall.json.gz'
R = (1, 1, 1, 0)
H = (2, 2, 2, 0)
D = (4, 4, 4, 0)
F = (0, 0, 0, 1)
Z = (0, 0, 0, 0)
R3 = (1, 1, 1)
H3 = (2, 2, 2)
UNIT = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
SECONDS = 60
COMPUTATION_SECONDS = 54


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def neg(a):
    return tuple(-x for x in a)


def edge(graph, u, v, zero=Z):
    return graph.get_edge_data(u, v, {}).get('weight', zero)


def change_edge(graph, u, v, delta):
    value = add(edge(graph, u, v, (0,) * len(delta)), delta)
    if any(value):
        graph.add_edge(u, v, weight=value)
    elif graph.has_edge(u, v):
        graph.remove_edge(u, v)


def encoded(graph):
    return [(u, v, graph[u][v]['weight']) for u, v in sorted(tuple(sorted(e)) for e in graph.edges)]


def gamma_change(gamma, numerator=(), denominator=()):
    result = Counter(dict(gamma))
    for value in numerator:
        result[tuple(value)] += 1
    for value in denominator:
        result[tuple(value)] -= 1
    return tuple(sorted((form, count) for form, count in result.items() if count))


def prism_values(form):
    return (*form[:3], *(x + form[3] for x in form[:3]))


def prism_positive(form):
    values = prism_values(form)
    return min(values) >= 0 and any(values)


def prism_safe(form):
    return prism_positive(form) and prism_positive(sub(H, form))


def validate_graph(graph):
    lower = 8 - 2 * len(graph)
    for node in graph:
        degree = Z
        for other in graph[node]:
            degree = add(degree, edge(graph, node, other))
        assert degree == D
    for _, _, data in graph.edges(data=True):
        form = data['weight']
        assert all(isinstance(x, int) for x in form)
        values = prism_values(form)
        assert min(values) >= lower and max(values) <= 2, (form, lower)
        assert any(x > lower for x in values) and any(x < 2 for x in values)


def integer_form(form):
    values = tuple(map(Fraction, form))
    denominator = lcm(*(x.denominator for x in values))
    return tuple(int(x * denominator) for x in values)


def specialize(form, profile):
    return tuple(Fraction(form[j]) + form[3] * profile[j] for j in range(3))


def specialize_graph(graph, profile):
    result = nx.Graph()
    result.add_nodes_from(graph)
    for u, v, data in graph.edges(data=True):
        value = specialize(data['weight'], profile)
        if any(value):
            result.add_edge(u, v, weight=value)
    return result


def specialize_gamma(gamma, profile):
    result = Counter()
    for form, count in gamma:
        value = specialize(form, profile)
        assert any(value), ('zero gamma argument', form, profile)
        result[value] += count
    return tuple(sorted((form, count) for form, count in result.items() if count))


def contract(graph, center, half):
    neighbors = sorted(graph[center])
    assert len(neighbors) == 3
    alpha = [edge(graph, center, u) for u in neighbors]
    beta = [sub(half, alpha[j]) for j in (2, 1, 0)]
    result = graph.copy()
    result.remove_node(center)
    for (u, v), value in zip(combinations(neighbors, 2), beta):
        change_edge(result, u, v, value)
    return result, alpha, beta


def twist(graph, side, order):
    a, b, c, d = order
    sigma = {a: b, b: a, c: d, d: c}
    charge = []
    for v in order:
        total = Z
        for u in side:
            total = add(total, edge(graph, u, v))
        charge.append(total)
    first = add(sub(charge[0], charge[1]), sub(charge[2], charge[3]))
    second = sub(sub(charge[0], charge[1]), sub(charge[2], charge[3]))
    assert all(x % 2 == 0 for x in first + second)
    t, z = tuple(x // 2 for x in first), tuple(x // 2 for x in second)
    result = nx.Graph()
    result.add_nodes_from(graph)
    for u, v, data in graph.edges(data=True):
        if u in side and v in sigma:
            v = sigma[v]
        elif v in side and u in sigma:
            u = sigma[u]
        result.add_edge(u, v, weight=data['weight'])
    for u, v, value in ((a, c, t), (b, d, neg(t)), (a, d, z), (b, c, neg(z))):
        change_edge(result, u, v, value)
    return result, (), (), {'kind': 'signed_compensated_twist', 'boundary': order,
                            'shore': sorted(side), 't': t, 'z': z}


class TimeCap(Exception):
    pass


def main():
    assert not DESTINATION.exists(), 'The single-pass artifact already exists; refusing a rerun.'
    started = time.monotonic()
    deadline = started + COMPUTATION_SECONDS
    counts = Counter()
    context = {'stage': 'initialization'}
    states, seeds, reductions, generic_reductions, windows = [], [], [], [], []
    state_seen, reduced_seen, generic_reduced_seen = {}, {}, {}
    wall_record, profile_cache, box_seen = {}, {}, set()
    hit = None
    seed_cursor = 0
    stopped = None

    def check_time(**updates):
        context.update(updates)
        if time.monotonic() >= deadline:
            raise TimeCap

    original = load_graphs()
    base = {label: first_reduction(original[label], removed) for label, removed in ((31, 3), (35, 1))}
    targets = defaultdict(list)
    target_forms = {(0, 0, 0)}
    for label, graph in base.items():
        for frame in permutations(range(3)):
            target = permuted(graph, frame)
            targets[canonical(target)].append({'label': label, 'frame': frame})
            target_forms.update(data['weight'] for _, _, data in target.edges(data=True))

    def profile_domain(profile, extra=()):
        key = (profile, tuple(sorted(set(extra))))
        if key not in profile_cache:
            constraints = [*UNIT, profile, sub(R3, profile), *extra]
            profile_cache[key] = positive_polygon([integer_form(form) for form in constraints])
        return profile_cache[key]

    def full_cone_profile(profile):
        return all(0 <= x <= 1 for x in profile) and any(profile) and any(x != 1 for x in profile)

    def classify_reduction(graph, gamma, label, record):
        nonlocal hit
        assert len(graph) == 9
        graph_key = canonical(graph)
        known = targets.get(graph_key, [])
        key = (label, graph_key, gamma)
        counts['reduced_labeled_candidate'] += 1
        record['initial_match'] = known
        record['gamma_zero'] = not gamma
        if known and not gamma:
            counts['initial_gamma_zero_candidate'] += 1
        if key in reduced_seen:
            counts['reduced_duplicate'] += 1
            return reduced_seen[key]
        index = len(reductions)
        reduced_seen[key] = index
        novel = not (known and not gamma)
        reductions.append({'index': index, 'source_label': label, 'edges': encoded(graph),
                           'gamma': gamma, 'novel_relative_to_initial_frames': novel, **record})
        counts['reduced_class'] += 1
        if novel:
            counts['novel_reduced_class'] += 1
        if not gamma and any(row['label'] != label for row in known):
            hit = reductions[-1]
            print(json.dumps({'opposite_target_hit': index, 'source_label': label,
                              'state': record['state'], 'seconds': time.monotonic() - started}), flush=True)
        return index

    def record_wall(profile, state_index, endpoints, form):
        denominator = lcm(*(x.denominator for x in profile))
        assert denominator <= 13, (profile, form)
        domain = profile_domain(profile)
        counts['edge_wall_encounter'] += 1
        if domain is None:
            counts['edge_wall_outside_prism'] += 1
            return None
        counts['interior_edge_wall_encounter'] += 1
        if profile not in wall_record:
            wall_record[profile] = {'profile': profile, 'denominator': denominator,
                                    'full_base_cone': full_cone_profile(profile), 'domain': domain,
                                    'encounter_count': 0, 'witness': {'state': state_index,
                                    'edge': endpoints, 'form': form}}
        wall_record[profile]['encounter_count'] += 1
        return domain

    def reflection_box(graph, center, state_index):
        spokes = [edge(graph, center, u) for u in sorted(graph[center])]
        if all(prism_safe(w) for w in spokes):
            return
        counts['unsafe_four_star_center'] += 1
        for value in spokes:
            endpoints = prism_values(value)
            assert min(endpoints) >= -2 and max(endpoints) <= 2
            assert abs(value[3]) <= 4
        box = []
        for i in range(3):
            low, high = Fraction(0), Fraction(1)
            for value in spokes:
                u, v = value[i], value[3]
                if not v:
                    if not 0 <= u <= 2:
                        counts['unsafe_box_empty'] += 1
                        return
                    continue
                first, second = sorted((Fraction(-u, v), Fraction(2 - u, v)))
                low, high = max(low, first), min(high, second)
            if low > high:
                counts['unsafe_box_empty'] += 1
                return
            box.append((low, high))
        allowed = {Fraction(x) for x in (0, 1)} | {Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)}
        assert all(x in allowed for interval in box for x in interval)

        def admissible(profile):
            if not full_cone_profile(profile):
                return False
            values = [specialize(w, profile) for w in spokes]
            return all(min(w) >= 0 and any(w) and max(w) <= 2 and any(x != 2 for x in w) for w in values)

        midpoint = tuple((a + b) / 2 for a, b in box)
        assert 12 % lcm(*(x.denominator for x in midpoint)) == 0
        if not admissible(midpoint):
            counts['unsafe_box_only_degenerate'] += 1
            return
        binary = [profile for profile in product((0, 1), repeat=3)
                  if all(a <= x <= b for x, (a, b) in zip(profile, box)) and admissible(profile)]
        counts['unsafe_box_nonempty'] += 1
        if binary:
            counts['unsafe_box_has_binary_profile'] += 1
            return
        key = (tuple(box), tuple(sorted(spokes)))
        counts['pure_rational_window_occurrence'] += 1
        if key not in box_seen:
            box_seen.add(key)
            windows.append({'state': state_index, 'center': center, 'spokes': spokes,
                            'coefficient_box': box, 'midpoint': midpoint,
                            'midpoint_denominator': lcm(*(x.denominator for x in midpoint)),
                            'binary_profile': [], 'executed': False})

    def analyze(index):
        check_time(stage='analyze', state=index)
        row = states[index]
        graph, gamma, label = row['graph'], row['gamma'], row['source_label']
        incidence = defaultdict(lambda: defaultdict(list))
        for u, v, data in graph.edges(data=True):
            check_time(analysis='edge_wall', edge=(u, v))
            form = data['weight']
            if form[3]:
                profile = tuple(Fraction(-x, form[3]) for x in form[:3])
                domain = record_wall(profile, index, (u, v), form)
                if domain is not None:
                    incidence[u][profile].append(v)
                    incidence[v][profile].append(u)
        for center in sorted(graph):
            check_time(analysis='center', center=center)
            support = len(graph[center])
            if support == 4:
                reflection_box(graph, center, index)
            if support >= 4:
                for profile, vanished in incidence[center].items():
                    check_time(analysis='specialized_contraction', center=center, profile=profile)
                    if len(vanished) != support - 3:
                        continue
                    counts['three_neighbor_wall_candidate'] += 1
                    specialized = specialize_graph(graph, profile)
                    assert len(specialized[center]) == 3
                    reduced, alpha, beta = contract(specialized, center, H3)
                    feasible = profile_domain(profile, tuple(alpha + beta))
                    if feasible is None:
                        counts['three_neighbor_wall_unsafe'] += 1
                        continue
                    counts['three_neighbor_wall_safe'] += 1
                    value = gamma_change(specialize_gamma(gamma, profile), alpha, beta)
                    classify_reduction(reduced, value, label,
                                       {'state': index, 'kind': 'wall_contraction', 'center': center,
                                        'vanished_neighbor': vanished, 'profile': profile,
                                        'full_base_cone': full_cone_profile(profile), 'domain': feasible,
                                        'alpha': alpha, 'beta': beta})
                    if hit is not None:
                        return
            if support != 3:
                continue
            reduced, alpha, beta = contract(graph, center, H)
            if not all(prism_positive(w) for w in alpha + beta):
                counts['generic_three_star_unsafe'] += 1
                continue
            validate_graph(reduced)
            value = gamma_change(gamma, alpha, beta)
            key = (label, canonical(reduced), value)
            counts['generic_three_star_candidate'] += 1
            if key in generic_reduced_seen:
                continue
            generic_index = len(generic_reductions)
            generic_reduced_seen[key] = generic_index
            generic_reductions.append({'state': index, 'source_label': label, 'center': center,
                                       'edges': encoded(reduced), 'gamma': value,
                                       'alpha': alpha, 'beta': beta})
            dependent = next((data['weight'] for _, _, data in reduced.edges(data=True) if data['weight'][3]), None)
            if dependent is None:
                plain = nx.Graph()
                plain.add_nodes_from(reduced)
                for u, v, data in reduced.edges(data=True):
                    plain.add_edge(u, v, weight=data['weight'][:3])
                if all(not form[3] for form, _ in value):
                    plain_gamma = tuple((form[:3], count) for form, count in value)
                    classify_reduction(plain, plain_gamma, label,
                                       {'state': index, 'kind': 'generic_contraction', 'center': center,
                                        'generic_reduction': generic_index, 'profile': None,
                                        'full_base_cone': True, 'domain': 'full positive prism'})
                else:
                    counts['f_free_graph_dependent_gamma'] += 1
                if hit is not None:
                    return
                continue
            candidate_profiles = {tuple(Fraction(target[j] - dependent[j], dependent[3]) for j in range(3))
                                  for target in target_forms}
            for profile in sorted(candidate_profiles):
                check_time(analysis='generic_target_profile', generic_reduction=generic_index, profile=profile)
                feasible = profile_domain(profile)
                if feasible is None:
                    continue
                counts['generic_reduction_target_profile'] += 1
                specialized = specialize_graph(reduced, profile)
                specialized_value = specialize_gamma(value, profile)
                classify_reduction(specialized, specialized_value, label,
                                   {'state': index, 'kind': 'generic_contraction_target_profile',
                                    'center': center, 'generic_reduction': generic_index,
                                    'profile': profile, 'full_base_cone': full_cone_profile(profile),
                                    'domain': feasible, 'matching_edge_form': dependent})
                if hit is not None:
                    return
        row['analysis_complete'] = True

    def insert_state(graph, gamma, label, parent, move, seed_index):
        validate_graph(graph)
        key = (label, canonical(graph), gamma)
        if key in state_seen:
            counts['generic_state_duplicate'] += 1
            return state_seen[key], False
        index = len(states)
        state_seen[key] = index
        states.append({'index': index, 'graph': graph, 'gamma': gamma, 'source_label': label,
                       'parent': parent, 'move': move, 'seed': seed_index, 'analysis_complete': False})
        return index, True

    def moves(graph):
        nodes = set(graph)
        for boundary in combinations(sorted(nodes), 4):
            check_time(generation='twist', boundary=boundary)
            outside = nodes - set(boundary)
            parts = sorted(tuple(sorted(part)) for part in nx.connected_components(graph.subgraph(outside)))
            if len(parts) < 2:
                continue
            for mask in range(1, 1 << len(parts)):
                if not mask & 1 or mask == (1 << len(parts)) - 1:
                    continue
                side = set().union(*(set(parts[j]) for j in range(len(parts)) if mask >> j & 1))
                for order in (boundary, (boundary[0], boundary[2], boundary[1], boundary[3]),
                              (boundary[0], boundary[3], boundary[1], boundary[2])):
                    yield twist(graph, side, order)
        for center in sorted(graph):
            check_time(generation='reflection', center=center)
            adjacent = sorted(graph[center])
            if len(adjacent) != 4:
                continue
            if not all(prism_safe(edge(graph, center, u)) for u in adjacent):
                continue
            for index in range(1, 4):
                ordered = (adjacent[0], adjacent[index], *(u for u in adjacent[1:] if u != adjacent[index]))
                a, b, c, d = ordered
                old = [edge(graph, center, u) for u in ordered]
                delta = sub(H, add(old[0], old[1]))
                if not any(delta):
                    continue
                new = [sub(H, old[j]) for j in (1, 0, 3, 2)]
                assert all(prism_positive(w) for w in old + new)
                updated = graph.copy()
                for u, value in zip(ordered, new):
                    updated[center][u]['weight'] = value
                change_edge(updated, a, b, neg(delta))
                change_edge(updated, c, d, delta)
                yield updated, old, new, {'kind': 'safe_four_star_reflection', 'center': center,
                                         'neighbor_order': ordered, 'delta': delta,
                                         'old_spoke': old, 'new_spoke': new}

    try:
        for label, original_graph in base.items():
            graph = original_graph.copy()
            for _, _, data in graph.edges(data=True):
                data['weight'] = (*data['weight'], 0)
            new_center = next(x for x in range(1, 100) if x not in graph)
            for x, y in sorted(tuple(sorted((u, v))) for u, v, data in graph.edges(data=True) if data['weight'] == R):
                residual = graph.copy()
                residual.remove_edge(x, y)
                for z in sorted(set(graph) - {x, y}):
                    check_time(stage='seed', label=label, saturated_edge=(x, y), third_vertex=z)
                    activation = []
                    for p, q in combinations(sorted(set(graph) - {x, y, z}), 2):
                        cut = {z, p, q}
                        parts = sorted(tuple(sorted(part)) for part in nx.connected_components(residual.subgraph(set(graph) - cut)))
                        if len(parts) > 1:
                            activation.append({'old_separator': sorted(cut), 'component': parts})
                    counts['placement_with_saturated_r_edge'] += 2
                    if not activation:
                        counts['inactive_generic_placement'] += 2
                        continue
                    for swap in (False, True):
                        beta = [R, sub(R, F) if swap else F, F if swap else sub(R, F)]
                        alpha = [sub(H, beta[j]) for j in (2, 1, 0)]
                        updated = graph.copy()
                        for (u, v), weight in zip(((x, y), (x, z), (y, z)), beta):
                            change_edge(updated, u, v, neg(weight))
                        for u, weight in zip((x, y, z), alpha):
                            updated.add_edge(new_center, u, weight=weight)
                        gamma = gamma_change((), beta, alpha)
                        expected = gamma_change((), (F, sub(R, F)), (sub(H, F), add(R, F)))
                        assert gamma == expected
                        seed_index = len(seeds)
                        move = {'kind': 'profile_insertion', 'triangle': (x, y, z),
                                'beta_xy_xz_yz': beta, 'new_center': new_center,
                                'saturated_edge': (x, y), 'swap_f_r_minus_f': swap}
                        state_index, fresh = insert_state(updated, gamma, label, None, move, seed_index)
                        seeds.append({'index': seed_index, 'source_label': label, 'state': state_index,
                                      'insertion': move, 'activation': activation,
                                      'new_generic_class': fresh})
                        counts['active_generic_placement'] += 1
        seed_state_indices = list(dict.fromkeys(row['state'] for row in seeds))
        print(json.dumps({'active_seed_placements': len(seeds), 'unique_seed_states': len(seed_state_indices),
                          'seconds': time.monotonic() - started}), flush=True)
        for cursor, index in enumerate(seed_state_indices):
            seed_cursor = cursor
            context.clear()
            check_time(stage='seed_static_pass', seed_cursor=cursor, seed_state=index)
            if not states[index]['analysis_complete']:
                analyze(index)
            if hit is not None:
                break
            row = states[index]
            for move_cursor, (graph, numerator, denominator, move) in enumerate(moves(row['graph'])):
                check_time(stage='one_move', seed_cursor=cursor, seed_state=index, move_cursor=move_cursor)
                counts[move['kind'] + '_candidate'] += 1
                gamma = gamma_change(row['gamma'], numerator, denominator)
                new_index, fresh = insert_state(graph, gamma, row['source_label'], index, move, row['seed'])
                if fresh:
                    counts[move['kind'] + '_new_state'] += 1
                    analyze(new_index)
                if hit is not None:
                    break
            if hit is not None:
                break
            seed_cursor = cursor + 1
        if hit is not None:
            stopped = 'opposite_target_gamma_zero_hit'
        else:
            stopped = 'static_scope_exhausted'
    except TimeCap:
        stopped = 'time_cap'

    calculation_elapsed = time.monotonic() - started
    serialized_states = []
    for row in states:
        serialized_states.append({key: value for key, value in row.items() if key != 'graph'} | {'edges': encoded(row['graph'])})
    support_walls = [wall_record[key] for key in sorted(wall_record)]
    max_denominator = max((row['denominator'] for row in support_walls), default=0)
    max_witness = next((row for row in support_walls if row['denominator'] == max_denominator), None)
    summary = {'active_seed_placements': len(seeds), 'unique_seed_states': len(set(row['state'] for row in seeds)),
               'seed_state_cursor': seed_cursor, 'generic_state_count': len(states),
               'analyzed_generic_states': sum(row['analysis_complete'] for row in states),
               'generic_reduction_class_count': len(generic_reductions),
               'reduced_class_count': len(reductions),
               'novel_reduced_class_count': sum(row['novel_relative_to_initial_frames'] for row in reductions),
               'support_wall_count': len(support_walls), 'maximum_support_wall_denominator': max_denominator,
               'pure_rational_reflection_window_count': len(windows), 'hit': hit is not None,
               'stopped': stopped, 'calculation_seconds': calculation_elapsed}
    result = {'purpose': 'Single fresh static one-auxiliary rational-profile wall experiment',
              'scope': 'All active initial placements, then zero or one full-prism twist/reflection; no generated state expansion',
              'coordinates': ['a', 'b', 'c', 'f'], 'r': R, 'domain': 'a,b,c>0 and 0<f<a+b+c',
              'source': [{'label': 31, 'removed': 3}, {'label': 35, 'removed': 1}],
              'beta_multiset': (R, F, sub(R, F)), 'seconds_cap': SECONDS,
              'computation_seconds_cap': COMPUTATION_SECONDS,
              'activation_test': 'G-{z,p,q}, with xy deleted, disconnected; beta_xy=r equals the old xy edge',
              'inactive_scope': 'First-active relocation covers generic inactivity; specialization may change support and is not covered by the active seed restriction.',
              'gamma_convention': 'P(state)=Gamma(counter)*P(initial); insertion beta/alpha, reflection old/new, contraction alpha/beta',
              'signed_boundary_and_interior_allowed': True, 'cut_tables_executed': False,
              'full_prism_bound': '-(2*n-8)r<w<2r; degree-four spokes satisfy -2r<w<2r',
              'wall_denominator_bound': 13,
              'profile_box_endpoint_set': ['0', '1/3', '1/2', '2/3', '1'],
              'profile_box_midpoint_denominator_divides': 12,
              'box_scope': 'Only first-reflection activation windows; midpoint is an existence witness, not a complete endpoint reduction. These reflections were not executed.',
              'target_comparison': 'Both initial nine-vertex cores in all six parameter frames; exact zero Gamma counter required',
              'summary': summary, 'counts': dict(counts), 'checkpoint': context,
              'seed': seeds, 'state': serialized_states, 'generic_reduction': generic_reductions,
              'reduction': reductions, 'support_wall': support_walls,
              'maximum_denominator_witness': max_witness, 'pure_rational_reflection_window': windows,
              'opposite_target_hit': hit,
              'script_sha256': sha256(Path(__file__).read_bytes()).hexdigest()}
    text = json.dumps(result, default=lambda value: str(value) if isinstance(value, Fraction) else value,
                      separators=(',', ':'))
    DESTINATION.write_bytes(gzip.compress(text.encode(), mtime=0))
    elapsed = time.monotonic() - started
    assert elapsed < SECONDS, ('wall-clock cap exceeded', elapsed)
    print(json.dumps({'summary': summary, 'counts': dict(counts), 'total_seconds': elapsed,
                      'artifact': str(DESTINATION), 'artifact_bytes': DESTINATION.stat().st_size}, separators=(',', ':')), flush=True)


if __name__ == '__main__':
    main()
