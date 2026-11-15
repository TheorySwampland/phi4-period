"""Compute finite canonical amplitude orbits under balanced twist and planar duality.

Run: uv run --no-project --with networkx==3.7 python <script>
Uses the existing complete graph census; requires nauty labelg.
"""

import itertools
import json
from pathlib import Path
import shutil
import subprocess

import networkx as nx


def encode(graph):
    return nx.to_graph6_bytes(graph, header=False).decode().strip()


def twists(graph):
    for ports in itertools.combinations(sorted(graph), 4):
        rest = graph.copy()
        rest.remove_nodes_from(ports)
        pieces = sorted(nx.connected_components(rest), key=lambda nodes: sorted(nodes))
        if len(pieces) < 2:
            continue
        a, b, c, d = ports
        permutations = [((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))]
        for mask in range(1, (1 << len(pieces)) - 1):
            part = set().union(*(pieces[i] for i in range(len(pieces)) if mask & (1 << i)))
            incidence = {p: sum(graph.has_edge(v, p) for v in part) for p in ports}
            for pairs in permutations:
                if any(incidence[u] != incidence[v] for u, v in pairs):
                    continue
                permutation = {u: v for u, v in pairs}
                permutation.update({v: u for u, v in pairs})
                attachments = [(v, p) for v in part for p in ports if graph.has_edge(v, p)]
                changed = graph.copy()
                changed.remove_edges_from(attachments)
                changed.add_edges_from((v, permutation[p]) for v, p in attachments)
                if set(map(frozenset, graph.edges)) == set(map(frozenset, changed.edges)):
                    continue
                assert all(degree == 4 for _, degree in changed.degree)
                yield changed, {"kind": "balanced twist", "port_pair": pairs, "internal_vertex": sorted(part)}


def planar_dual(graph):
    planar, embedding = nx.check_planarity(graph)
    if not planar:
        return None
    half_edge_face = {}
    for u, v in embedding.edges:
        if (u, v) in half_edge_face:
            continue
        face = embedding.traverse_face(u, v)
        index = len(set(half_edge_face.values()))
        for a, b in zip(face, face[1:] + face[:1]):
            half_edge_face[a, b] = index
    dual = nx.MultiGraph()
    dual.add_nodes_from(set(half_edge_face.values()))
    for u, v in graph.edges:
        dual.add_edge(half_edge_face[u, v], half_edge_face[v, u])
    if nx.number_of_selfloops(dual) or nx.Graph(dual).number_of_edges() != dual.number_of_edges():
        return None
    dual = nx.Graph(dual)
    if any(degree not in (3, 4) for _, degree in dual.degree):
        return None
    tri = [v for v, degree in dual.degree if degree == 3]
    if len(tri) != 4:
        return None
    infinity = max(dual) + 1
    dual.add_edges_from((infinity, v) for v in tri)
    return dual


def main():
    directory = Path(__file__).parent
    source = json.loads((directory / "graph-enumeration.json").read_text())
    reduction = json.loads((directory / "completion-reduction.json").read_text())
    product = {
        row["loop"]: {entry["completion_graph6"] for entry in row["completion"] if entry["factorization"] is not None}
        for row in reduction["loop"]
    }
    labelg = shutil.which("labelg")
    if labelg is None:
        raise SystemExit("nauty labelg is required")
    result = {"scope": "Orbits of a certified finite move list; not a classification of all period identities", "networkx": nx.__version__, "labelg": labelg, "loop": []}
    for row in source["loop"]:
        loop = row["loop"]
        keys = {entry["graph6"] for entry in row["completion_class"]}
        candidates = []
        for key in sorted(keys):
            graph = nx.from_graph6_bytes(key.encode())
            for transformed, move in twists(graph):
                candidates.append((key, encode(transformed), move))
            for vertex in sorted(graph):
                ordinary = graph.copy()
                ordinary.remove_node(vertex)
                dual = planar_dual(ordinary)
                if dual is not None:
                    candidates.append((key, encode(dual), {"kind": "planar dual of decompletion", "deleted_vertex": vertex}))
        labelled = subprocess.run(
            [labelg, "-q"], input="".join(encoded + "\n" for _, encoded, _ in candidates),
            text=True, capture_output=True, check=True,
        ).stdout.splitlines() if candidates else []
        assert len(labelled) == len(candidates)
        relations = {}
        rejected = 0
        for (source_key, _, move), target in zip(candidates, labelled, strict=True):
            if target not in keys:
                assert move["kind"] == "balanced twist"
                rejected += 1
                continue
            if source_key == target:
                continue
            pair = tuple(sorted((source_key, target)))
            relations.setdefault(pair, {"source": source_key, "target": target, "move": move})
        relation_graph = nx.Graph()
        relation_graph.add_nodes_from(keys)
        relation_graph.add_edges_from(relations)
        orbits = []
        for orbit in sorted(nx.connected_components(relation_graph), key=lambda nodes: sorted(nodes)):
            factorable = sorted(orbit & product[loop])
            orbits.append({"completion_graph6": sorted(orbit), "product_representative": factorable})
        count_without_product = sum(not entry["product_representative"] for entry in orbits)
        result["loop"].append({
            "loop": loop, "completion_count": len(keys), "candidate_move_count": len(candidates),
            "rejected_nonprimitive_twist": rejected, "relation_count": len(relations),
            "orbit_count": len(orbits), "orbit_without_product": count_without_product,
            "relation": list(relations.values()), "orbit": orbits,
        })
        print(f"h={loop}: completions={len(keys)}, relations={len(relations)}, orbits={len(orbits)}, without product={count_without_product}")
    modular_data = json.loads((directory / "modular-framing.json").read_text())
    modular_graph = nx.Graph(modular_data["ordered_G8_edge"])
    tri = [vertex for vertex, degree in modular_graph.degree if degree == 3]
    infinity = max(modular_graph) + 1
    modular_graph.add_edges_from((infinity, vertex) for vertex in tri)
    modular_key = subprocess.run(
        [labelg, "-q"], input=encode(modular_graph) + "\n", text=True,
        capture_output=True, check=True,
    ).stdout.strip()
    eight = next(row for row in result["loop"] if row["loop"] == 8)
    modular_orbit = next(row for row in eight["orbit"] if modular_key in row["completion_graph6"])
    result["modular_example"] = {
        "source": "modular-framing.json", "completion_graph6": modular_key,
        "recorded_relation_component": modular_orbit,
    }
    destination = directory / "amplitude-orbit.json"
    destination.write_text(json.dumps(result, indent=2) + "\n")
    print(f"Wrote {destination}")


if __name__ == "__main__":
    main()
