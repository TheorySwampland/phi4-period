"""Structural diagnostics of the retained output10 symbolic frontier."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import gzip
import json
from pathlib import Path
import time

import networkx as nx

import double_transition_star as base
from double_transition_duality import at_center
from double_transition_extension import matrix_rank
from double_transition_extension import parameter_frames, transform_graph

WORK = Path(__file__).resolve().parent
SOURCE = WORK / "double-transition-duality-extension.json.gz"


def central(graph, drop_zero=False):
    out = nx.Graph()
    out.add_nodes_from(graph)
    for u, v, data in graph.edges(data=True):
        value = at_center(data["weight"])
        if value or not drop_zero:
            out.add_edge(u, v, weight=(value,))
    return out


def rank_mod(rows, prime=1009):
    matrix = [[x % prime for x in row] for row in rows]
    pivot = 0
    for column in range(5):
        row = next((i for i in range(pivot, len(matrix)) if matrix[i][column]), None)
        if row is None:
            continue
        matrix[pivot], matrix[row] = matrix[row], matrix[pivot]
        scale = pow(matrix[pivot][column], -1, prime)
        matrix[pivot] = [x*scale % prime for x in matrix[pivot]]
        for i in range(pivot+1, len(matrix)):
            scale = matrix[i][column]
            if scale:
                matrix[i] = [(a-scale*b) % prime for a, b in zip(matrix[i], matrix[pivot])]
        pivot += 1
        if pivot == 5:
            break
    return pivot


def summarize():
    started = time.monotonic()
    with gzip.open(SOURCE, "rt") as stream:
        result = json.load(stream)
    states = result["state"]
    symbolic, kept, physical = defaultdict(list), defaultdict(list), defaultdict(list)
    ranks = Counter()
    depth = []
    max_by_depth = defaultdict(int)
    zero_count = Counter()
    values = Counter()
    low_rank = []
    for index, row in enumerate(states):
        graph = base.decode(row["edges"])
        forms = [data["weight"] for u, v, data in graph.edges(data=True)]
        rank = rank_mod(forms)
        if rank < 5:
            rank = matrix_rank(forms)
        ranks[rank] += 1
        if rank < 5:
            low_rank.append(index)
        current_depth = 0 if row["parent"] is None else depth[row["parent"]]+1
        depth.append(current_depth)
        max_by_depth[current_depth] = max(max_by_depth[current_depth], max(abs(x) for form in forms for x in form))
        zero_count[sum(at_center(form) == 0 for form in forms)] += 1
        values.update(at_center(form) for form in forms)
        symbolic[base.canonical(graph)].append(index)
        kept[base.canonical(central(graph))].append(index)
        physical[base.canonical(central(graph, True))].append(index)
    groups = sorted(kept.values(), key=lambda group: (-len(group), group[0]))
    initial_group = next(group for group in groups if 0 in group)
    summary = {
        "source": SOURCE.name, "state_count": len(states),
        "exact_symbolic_graph_count_ignoring_gamma": len(symbolic),
        "central_graph_count_retaining_generic_zero_edges": len(kept),
        "central_graph_count_dropping_zero_edges": len(physical),
        "central_repeat_size_distribution": dict(sorted(Counter(map(len, kept.values())).items())),
        "rank_distribution": dict(sorted(ranks.items())),
        "rank_below_five_state": low_rank,
        "max_absolute_form_coefficient_by_depth": dict(sorted(max_by_depth.items())),
        "max_depth": max(depth), "central_edge_value_range": [min(values), max(values)],
        "generic_edges_zero_at_center_distribution": dict(sorted(zero_count.items())),
        "initial_central_group": initial_group,
        "largest_central_group": groups[:20],
        "elapsed_seconds": time.monotonic()-started,
    }
    (WORK / "double-transition-transport-summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    with gzip.open(WORK / "double-transition-central-class.json.gz", "wt") as stream:
        json.dump({"source": SOURCE.name, "central_group": groups, "rank_below_five_state": low_rank}, stream, separators=(",", ":"))
    print(json.dumps(summary), flush=True)


def inverse(matrix):
    rows = [list(map(Fraction, row))+[Fraction(int(i == j)) for j in range(5)] for i, row in enumerate(matrix)]
    for column in range(5):
        pivot = next(i for i in range(column, 5) if rows[i][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        rows[column] = [x/scale for x in rows[column]]
        for i in range(5):
            if i != column and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [x-scale*y for x, y in zip(rows[i], rows[column])]
    return [row[5:] for row in rows]


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, column)) for column in zip(*b)] for row in a]


def matrix_data(matrix):
    return [[int(x) if x.denominator == 1 else str(x) for x in row] for row in matrix]


def transport(first, second, max_maps=100):
    """Return T with first-edge forms times T equal second-edge forms."""
    edges, basis = [], []
    for u, v, data in first.edges(data=True):
        if matrix_rank(basis+[data["weight"]]) > len(basis):
            edges.append((u, v))
            basis.append(data["weight"])
        if len(basis) == 5:
            break
    if len(basis) < 5:
        return None
    inv = inverse(basis)
    matcher = nx.isomorphism.GraphMatcher(
        central(first), central(second), edge_match=lambda a, b: a["weight"] == b["weight"],
    )
    maps = 0
    for mapping in matcher.isomorphisms_iter():
        maps += 1
        if maps > max_maps:
            break
        target = [second[mapping[u]][mapping[v]]["weight"] for u, v in edges]
        matrix = multiply(inv, target)
        if all(multiply([data["weight"]], matrix)[0] == list(second[mapping[u]][mapping[v]]["weight"])
               for u, v, data in first.edges(data=True)):
            identity = [[Fraction(int(i == j)) for j in range(5)] for i in range(5)]
            power = identity
            order = None
            traces = []
            for n in range(1, 61):
                power = multiply(power, matrix)
                traces.append(sum(power[i][i] for i in range(5)))
                if power == identity:
                    order = n
                    break
                if any(abs(value.numerator) > 10**12 for row in power for value in row):
                    break
            return {
                "matrix": matrix_data(matrix), "mapping": mapping, "maps_tested": maps,
                "order_if_at_most_60": order,
                "trace_power": [int(t) if t.denominator == 1 else str(t) for t in traces],
                "witness_first_edges": edges,
                "all_edge_forms_verified": True,
            }
    return None


def transports(max_pairs):
    started = time.monotonic()
    with gzip.open(SOURCE, "rt") as stream:
        data = json.load(stream)
    with gzip.open(WORK / "double-transition-central-class.json.gz", "rt") as stream:
        groups = json.load(stream)["central_group"]
    initial = next(group for group in groups if 0 in group)
    groups = [initial] + [group for group in groups if group is not initial]
    found = []
    failed = []
    attempts = 0
    for group in groups:
        if attempts >= max_pairs:
            break
        if len(group) < 2:
            continue
        first_index = group[0]
        first = base.decode(data["state"][first_index]["edges"])
        if len(first) != 10:
            continue
        for second_index in group[1:]:
            if attempts >= max_pairs:
                break
            attempts += 1
            item = transport(first, base.decode(data["state"][second_index]["edges"]))
            if item is None:
                failed.append([first_index, second_index])
            else:
                matrix = [[Fraction(value) for value in row] for row in item["matrix"]]
                transported_gamma = tuple(sorted(
                    (tuple(multiply([form], matrix)[0]), power)
                    for form, power in data["state"][first_index]["gamma"]
                ))
                target_gamma = tuple((tuple(form), power) for form, power in data["state"][second_index]["gamma"])
                item["gamma_counter_transported"] = transported_gamma == target_gamma
                found.append({"state_pair": [first_index, second_index], **item})
    result = {"source": SOURCE.name, "pair_limit": max_pairs, "attempted_pairs": attempts,
              "successful_transport": found, "no_transport_within_mapping_cap": failed,
              "mapping_cap_per_pair": 100, "elapsed_seconds": time.monotonic()-started}
    (WORK / "double-transition-transport.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps(result), flush=True)


def frame_quotient():
    started = time.monotonic()
    with gzip.open(SOURCE, "rt") as stream:
        result = json.load(stream)
    states = result["state"]
    frames = list(parameter_frames())
    forms = {tuple(form) for row in states for u, v, form in row["edges"]}
    forms.update(tuple(form) for row in states for form, power in row["gamma"])
    transformed = [
        {form: tuple(sum(form[j]*subs[j][i] for j in range(5)) for i in range(5)) for form in forms}
        for swap, p, q, subs in frames
    ]
    graphs = [base.decode(row["edges"]) for row in states]
    def gamma_frame(row, index):
        return tuple(sorted((transformed[index][tuple(form)], power) for form, power in row["gamma"]))
    initial_key = base.canonical(graphs[0])
    initial_gamma = tuple((tuple(form), power) for form, power in states[0]["gamma"])
    symmetry_frames = []
    for i, (swap, p, q, subs) in enumerate(frames):
        graph = transform_graph(graphs[0], subs)
        if base.canonical(graph) == initial_key and gamma_frame(states[0], i) == initial_gamma:
            matcher = nx.isomorphism.GraphMatcher(graph, graphs[0], edge_match=lambda a, b: a["weight"] == b["weight"])
            assert matcher.is_isomorphic()
            symmetry_frames.append({"frame": i, "block_swap": swap, "permutation": [p, q],
                                    "substitution_rows": subs, "vertex_mapping": dict(matcher.mapping)})
    def quotient(indices):
        groups = defaultdict(list)
        for index, (row, graph) in enumerate(zip(states, graphs)):
            values = []
            for frame in indices:
                edges = tuple(sorted(transformed[frame][tuple(form)] for u, v, form in row["edges"]))
                values.append((edges, gamma_frame(row, frame), frame))
            profile = min((edges, gamma) for edges, gamma, frame in values)
            candidates = [frame for edges, gamma, frame in values if (edges, gamma) == profile]
            keys = [(base.canonical(transform_graph(graph, frames[frame][3])), frame) for frame in candidates]
            key, frame = min(keys)
            groups[(key, profile[1])].append({"state": index, "frame": frame})
        return groups
    safe_groups = quotient([row["frame"] for row in symmetry_frames])
    all_groups = quotient(list(range(72)))
    output = {
        "source": SOURCE.name, "state_count": len(states), "unique_forms": len(forms),
        "initial_graph_and_gamma_symmetry": symmetry_frames,
        "safe_symmetry_quotient_count": len(safe_groups),
        "safe_class_size_distribution": dict(sorted(Counter(map(len, safe_groups.values())).items())),
        "full_72_frame_quotient_count": len(all_groups),
        "full_class_size_distribution": dict(sorted(Counter(map(len, all_groups.values())).items())),
        "full_frame_scope": "Combinatorial orbit count only; source-frame transport must be retained if used beyond the proved initial symmetry subgroup",
        "elapsed_seconds": time.monotonic()-started,
    }
    (WORK / "double-transition-frame-quotient-summary.json").write_text(json.dumps(output, indent=2)+"\n")
    with gzip.open(WORK / "double-transition-frame-class.json.gz", "wt") as stream:
        json.dump({"safe_group": list(safe_groups.values()), "full_group": list(all_groups.values()),
                   "initial_symmetry": symmetry_frames}, stream, separators=(",", ":"))
    print(json.dumps(output), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--transports", action="store_true")
    parser.add_argument("--frames", action="store_true")
    parser.add_argument("--pairs", type=int, default=100)
    args = parser.parse_args()
    if args.frames:
        frame_quotient()
    elif args.transports:
        transports(args.pairs)
    else:
        summarize()
