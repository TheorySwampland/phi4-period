"""One static planar-duality scan of the stored double-transition closure."""

import argparse
from collections import Counter
import gzip
from hashlib import sha256
from itertools import permutations, product
import json
from pathlib import Path
import time

import networkx as nx

import double_transition_star as base

WORK = Path(__file__).resolve().parent
CENTRAL = (3, 1, 1, 1, 1)


def at_center(form):
    return sum(a*b for a, b in zip(form, CENTRAL))


def counter_decode(value):
    return tuple((tuple(form), count) for form, count in value)


def dual_completion(graph, embedding):
    visited = set()
    halfedge_face = {}
    faces = []
    for u in embedding:
        for v in embedding.neighbors_cw_order(u):
            if (u, v) in visited:
                continue
            face = embedding.traverse_face(u, v, visited)
            index = len(faces)
            faces.append(face)
            for a, b in zip(face, face[1:]+face[:1]):
                halfedge_face[a, b] = index
    dual = nx.Graph()
    dual.add_nodes_from(range(len(faces)+1))
    infinity = len(faces)
    alpha, beta, raw, loops = [], [], [], []
    for u, v, data in graph.edges(data=True):
        a, b = halfedge_face[u, v], halfedge_face[v, u]
        old = data["weight"]
        new = base.sub(base.HALF, old)
        row = {"primal": [u, v], "dual": [a, b], "alpha": old, "beta": new}
        raw.append(row)
        alpha.append(old)
        beta.append(new)
        if a == b:
            loops.append(row)
            continue
        dual.add_edge(a, b, weight=base.add(base.ew(dual, a, b), new))
    if loops:
        return None, alpha, beta, {"faces": faces, "raw": raw, "loops": loops}
    completion = []
    for u in range(len(faces)):
        form = base.sub(base.FULL, base.degree(dual, u))
        if any(form):
            dual.add_edge(u, infinity, weight=form)
        completion.append([u, infinity, form])
    return dual, alpha, beta, {
        "faces": faces, "raw": raw, "loops": [], "infinity": infinity, "completion": completion,
    }


def cut_check(graph):
    nodes = sorted(graph)
    position = {u: i for i, u in enumerate(nodes)}
    edges = [(1 << position[u], 1 << position[v], data["weight"]) for u, v, data in graph.edges(data=True)]
    count, central_bad, cone_bad = 0, [], []
    minimum = None
    for mask in range(1, 1 << len(nodes), 2):
        if not 2 <= mask.bit_count() <= len(nodes)-2:
            continue
        form = base.neg(base.FULL)
        for u, v, weight in edges:
            if bool(mask & u) != bool(mask & v):
                form = base.add(form, weight)
        count += 1
        value = at_center(form)
        minimum = value if minimum is None else min(minimum, value)
        if value <= 0:
            central_bad.append({"side": [u for i, u in enumerate(nodes) if mask >> i & 1], "margin": form})
        if not base.nonnegative(form) or not any(form):
            cone_bad.append({"side": [u for i, u in enumerate(nodes) if mask >> i & 1], "margin": form})
    return {
        "nontrivial_cuts_checked": count,
        "strict_at_central_ray": not central_bad,
        "minimum_central_margin": minimum,
        "bad_central_cut": central_bad,
        "strict_in_positive_product_interior": not cone_bad,
        "bad_full_cone_cut_count": len(cone_bad),
        "first_bad_full_cone_cut": cone_bad[:1],
    }


def run(seconds):
    started = time.monotonic()
    source_path = WORK / "double-transition-star-initial.json.gz"
    raw = source_path.read_bytes()
    source = json.loads(gzip.decompress(raw))
    graphs = base.load_graphs()
    targets = {}
    for pair, _ in base.independent_pair_orbits(graphs[35]):
        for swap in (False, True):
            ordered = base.TRIPLES[::-1] if swap else base.TRIPLES
            for p, q in product(permutations(range(3)), repeat=2):
                target = base.core(graphs[35], pair, (tuple(ordered[0][i] for i in p), tuple(ordered[1][i] for i in q)))
                targets.setdefault(base.canonical(target), (pair, swap, p, q, target))
    known = {}
    for i, state in enumerate(source["state"]):
        graph = base.decode(state["edges"])
        known.setdefault(base.canonical(graph), []).append((i, counter_decode(state["factor"])))
    counts = Counter()
    output = []
    output_seen = {}
    candidate = []
    larger_example = []
    scanned = 0
    stopped = None
    for index, state in enumerate(source["state"]):
        if time.monotonic()-started >= seconds:
            stopped = "time_limit_in_static_planarity_scan"
            break
        graph = base.decode(state["edges"])
        bad = [(u, v) for u, v, data in graph.edges(data=True)
               if at_center(data["weight"]) <= 0 or at_center(base.sub(base.HALF, data["weight"])) <= 0]
        for deleted in sorted(graph):
            counts["vertex_deletion"] += 1
            if any(deleted not in edge for edge in bad):
                counts["nonpositive_decompletion_at_center"] += 1
                continue
            decompleted = graph.copy()
            decompleted.remove_node(deleted)
            counts["positive_decompletion_at_center"] += 1
            if not nx.is_connected(decompleted):
                counts["disconnected_decompletion"] += 1
                continue
            planar, embedding = nx.check_planarity(decompleted)
            if not planar:
                counts["positive_nonplanar_decompletion"] += 1
                continue
            counts["positive_planar_decompletion"] += 1
            dual_size = decompleted.number_of_edges()-len(decompleted)+3
            counts[f"eligible_dual_vertices_{dual_size}"] += 1
            if dual_size > 10:
                counts["eligible_dual_above_size_cap"] += 1
                if len(larger_example) < 12:
                    larger_example.append({"source_state": index, "deleted": deleted, "dual_vertices": dual_size})
                continue
            updated, alpha, beta, move = dual_completion(decompleted, embedding)
            provenance = {"source_state": index, "origin_pair": state["origin"], "deleted": deleted, "move": move}
            if updated is None:
                counts["dual_loop_obstruction"] += 1
                candidate.append({**provenance, "output": None})
                continue
            assert len(updated) == dual_size
            degree_ok = all(base.degree(updated, u) == base.FULL for u in updated)
            assert degree_ok
            factor = base.factor_update(counter_decode(state["factor"]), beta, alpha)
            key = base.canonical(updated)
            fullkey = key, factor
            if fullkey not in output_seen:
                number = len(output)
                output_seen[fullkey] = number
                full_nonnegative = all(base.nonnegative(data["weight"]) for u, v, data in updated.edges(data=True))
                center_nonnegative = all(at_center(data["weight"]) >= 0 for u, v, data in updated.edges(data=True))
                row = {
                    "edges": base.encode(updated), "vertices": len(updated), "factorial_potential": factor,
                    "factorial_interpretation": "Martin multiplier" if full_nonnegative else "inverse period-gamma bookkeeping only",
                    "degree_regular": degree_ok,
                    "all_edges_nonnegative_on_product_cone": full_nonnegative,
                    "all_edges_nonnegative_at_center": center_nonnegative,
                    "raw_beta_nonnegative_on_product_cone": all(base.nonnegative(form) for form in beta),
                    "first_source": provenance, "known_source_match": None, "target_match": None, "cut_check": None,
                }
                if key in known:
                    row["known_source_match"] = [
                        {"state": old, "same_potential": old_factor == factor} for old, old_factor in known[key]
                    ]
                if key in targets:
                    pair, swap, p, q, target = targets[key]
                    matcher = nx.isomorphism.GraphMatcher(updated, target, edge_match=lambda x, y: x["weight"] == y["weight"])
                    assert matcher.is_isomorphic()
                    row["target_match"] = {"pair": pair, "block_swap": swap, "permutation": [p, q],
                                           "factor_one": not factor, "mapping": dict(matcher.mapping)}
                output.append(row)
            candidate.append({**provenance, "output": output_seen[fullkey]})
        scanned += 1
        if index % 500 == 0:
            print(json.dumps({"scanned": scanned, "seconds": round(time.monotonic()-started, 3),
                              "eligible": counts["positive_planar_decompletion"], "outputs": len(output)}), flush=True)
    checked = 0
    # At least one exact representative cut check per distinct output if budget permits.
    for row in output:
        if time.monotonic()-started >= seconds:
            stopped = stopped or "time_limit_before_all_output_cut_checks"
            break
        row["cut_check"] = cut_check(base.decode(row["edges"]))
        checked += 1
    result = {
        "purpose": "One static planar-duality scan of the stored 3593-state two-transition closure",
        "source": source_path.name, "source_sha256": sha256(raw).hexdigest(),
        "source_state_count": len(source["state"]), "source_states_scanned": scanned,
        "coordinate": ["r", "a", "b", "d", "e"], "central_ray": CENTRAL,
        "eligibility": "0<alpha_e<2r at the central ray after deletion; connected planar decompletion",
        "embedding_scope": "one NetworkX embedding per eligible decompletion; not all embeddings",
        "constructed_dual_vertex_cap": 10,
        "counter_update": "formal factorial counter += [2r-alpha]-[alpha]; signed outputs use period bookkeeping only",
        "count": dict(counts), "distinct_output_count": len(output), "outputs_cut_checked": checked,
        "time_limit_seconds": seconds, "elapsed_seconds": time.monotonic()-started, "stopped": stopped,
        "larger_dual_example": larger_example, "candidate": candidate, "output": output,
    }
    with gzip.open(WORK / "double-transition-duality.json.gz", "wt") as stream:
        json.dump(result, stream, separators=(",", ":"))
    summary = {k: v for k, v in result.items() if k not in {"candidate", "output"}}
    summary["output_overview"] = [
        {"output": i, **{k: v for k, v in row.items() if k not in {"edges", "first_source"}}}
        for i, row in enumerate(output)
    ]
    (WORK / "double-transition-duality-summary.json").write_text(json.dumps(summary, indent=2)+"\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "output_overview"}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--seconds", type=int, default=60)
    run(parser.parse_args().seconds)
