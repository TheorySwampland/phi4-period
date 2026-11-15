"""Exact orbit and forest-gluing calculations for cyclic rotor tensors."""

from functools import lru_cache
from itertools import combinations, product
import json
from pathlib import Path


WORK = Path(__file__).resolve().parent


def canonical_partition(blocks):
    return tuple(sorted(tuple(sorted(block)) for block in blocks))


def partitions(n):
    def extend(vertex, blocks):
        if vertex == n:
            yield canonical_partition(blocks)
            return
        for block in blocks:
            block.append(vertex)
            yield from extend(vertex + 1, blocks)
            block.pop()
        blocks.append([vertex])
        yield from extend(vertex + 1, blocks)
        blocks.pop()

    yield from extend(0, [])


def move_partition(partition, permutation):
    return canonical_partition(
        tuple(permutation[vertex] for vertex in block) for block in partition
    )


def move_graph(weights, permutation):
    pairs = list(combinations(range(len(permutation)), 2))
    index = {pair: position for position, pair in enumerate(pairs)}
    result = [0] * len(weights)
    for multiplicity, (first, second) in zip(weights, pairs):
        pair = tuple(sorted((permutation[first], permutation[second])))
        result[index[pair]] = multiplicity
    return tuple(result)


def regular_multigraphs(n, degree):
    adjacency = [[0] * n for _ in range(n)]

    def rows(vertex, remaining):
        if vertex == n - 1:
            if remaining[vertex] == 0:
                yield tuple(adjacency[i][j] for i, j in combinations(range(n), 2))
            return

        def fill(neighbor, residual):
            if neighbor == n:
                if residual == 0:
                    yield from rows(vertex + 1, remaining)
                return
            for value in range(min(residual, remaining[neighbor]) + 1):
                adjacency[vertex][neighbor] = value
                remaining[neighbor] -= value
                yield from fill(neighbor + 1, residual - value)
                remaining[neighbor] += value
            adjacency[vertex][neighbor] = 0

        old = remaining[vertex]
        remaining[vertex] = 0
        yield from fill(vertex + 1, old)
        remaining[vertex] = old

    yield from rows(0, [degree] * n)


def forest_partition(edges, n):
    parent = list(range(n))

    def root(vertex):
        while parent[vertex] != vertex:
            vertex = parent[vertex]
        return vertex

    for first, second in edges:
        first, second = root(first), root(second)
        if first == second:
            return None
        parent[first] = second
    blocks = {}
    for vertex in range(n):
        blocks.setdefault(root(vertex), []).append(vertex)
    return canonical_partition(blocks.values())


def compatible(first, second, n):
    if len(first) + len(second) != n + 1:
        return False
    fixed_edges = [
        edge for block in first + second for edge in zip(block, block[1:])
    ]
    joined = forest_partition(fixed_edges, n)
    return joined is not None and len(joined) == 1


def edge_list(weights, n):
    return [
        [first + 1, second + 1, multiplicity]
        for (first, second), multiplicity in zip(combinations(range(n), 2), weights)
        if multiplicity
    ]


def orbit_summary(n, degree):
    states = set(regular_multigraphs(n, degree))
    remaining = set(states)
    orbit = []
    chiral_count = 0
    reflection = [(-vertex) % n for vertex in range(n)]
    while remaining:
        representative = min(remaining)
        rotations = [
            move_graph(representative, [(vertex + shift) % n for vertex in range(n)])
            for shift in range(n)
        ]
        members = set(rotations)
        remaining -= members
        reflected = move_graph(representative, reflection)
        is_chiral = reflected not in members
        if is_chiral:
            chiral_count += len(members)
        orbit.append({
            "edge_multiplicity": edge_list(representative, n),
            "size": len(members),
            "reflection_rotation": None if is_chiral else rotations.index(reflected),
        })
    return {
        "boundary_size": n,
        "degree": degree,
        "state_count": len(states),
        "chiral_state_count": chiral_count,
        "orbit": orbit if (n, degree) == (5, 2) else None,
    }


def quotient_witness(n, weights, exterior):
    pairs = list(combinations(range(n), 2))
    edges = [edge for edge, value in zip(pairs, weights) for _ in range(value)]
    full_mask = (1 << len(edges)) - 1
    all_partitions = list(partitions(n))
    allowed = {partition: [] for partition in all_partitions}
    for mask in range(full_mask + 1):
        partition = forest_partition(
            [edge for index, edge in enumerate(edges) if mask >> index & 1], n
        )
        if partition is not None:
            for other in all_partitions:
                if compatible(partition, other, n):
                    allowed[other].append(mask)

    @lru_cache(None)
    def contraction(exterior_tuple):
        choices = sorted((allowed[partition] for partition in exterior_tuple), key=len)

        @lru_cache(None)
        def extend(color, used):
            if color == len(choices):
                return int(used == full_mask)
            return sum(
                extend(color + 1, used | selected)
                for selected in choices[color]
                if not selected & used
            )

        return extend(0, 0)

    direct = []
    reflected = []
    for shift in range(n):
        rotation = [(vertex + shift) % n for vertex in range(n)]
        reflection = [(-vertex + shift) % n for vertex in range(n)]
        direct.append(contraction(tuple(sorted(
            move_partition(partition, rotation) for partition in exterior
        ))))
        reflected.append(contraction(tuple(sorted(
            move_partition(partition, reflection) for partition in exterior
        ))))
    return {
        "boundary_size": n,
        "color_count": len(exterior),
        "edge_multiplicity": edge_list(weights, n),
        "exterior_partition": [
            [[vertex + 1 for vertex in block] for block in partition]
            for partition in exterior
        ],
        "cyclic_pairing_by_rotation": direct,
        "reflected_pairing_by_rotation": reflected,
        "cyclic_pairing": sum(direct),
        "reflected_pairing": sum(reflected),
        "difference": sum(direct) - sum(reflected),
    }


def chiral_network_check():
    edges = set()
    for index in range(5):
        for edge in [
            ((0, index), (1, index)),
            ((0, index), (2, index)),
            ((1, index), (1, (index + 1) % 5)),
            ((2, index), (2, (index + 2) % 5)),
            ((1, index), (2, (index + 1) % 5)),
        ]:
            edges.add(frozenset(edge))
    extensions = []
    for flips in product((0, 1), repeat=5):
        permutation = {(0, index): (0, -index % 5) for index in range(5)}
        for index in range(5):
            permutation[(1, index)] = (1 + flips[index], -index % 5)
            permutation[(2, index)] = (2 - flips[index], -index % 5)
        image = {frozenset(permutation[vertex] for vertex in edge) for edge in edges}
        if image == edges:
            extensions.append(flips)
    return {
        "boundary_size": 5,
        "internal_vertex_count": 10,
        "edge_count": len(edges),
        "possible_reflection_extensions_checked": 32,
        "actual_reflection_extensions": extensions,
    }


def main():
    five = quotient_witness(
        5,
        (0, 0, 1, 3, 2, 2, 0, 1, 1, 0),
        (
            ((0, 3, 4), (1,), (2,)),
            ((0,), (1,), (2,), (3,), (4,)),
            ((0, 1, 3), (2, 4)),
            ((0,), (1, 2), (3,), (4,)),
        ),
    )
    six = quotient_witness(
        6,
        (0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0),
        (
            ((0, 1, 2, 3), (4,), (5,)),
            ((0, 2), (1,), (3,), (4,), (5,)),
        ),
    )
    assert (five["cyclic_pairing"], five["reflected_pairing"]) == (1344, 1248)
    assert (six["cyclic_pairing"], six["reflected_pairing"]) == (16, 0)
    report = {
        "purpose": "Exact virtual rotor tensor obstruction, not a single-graph period counterexample",
        "partition_orbit_summary": [
            {
                "boundary_size": n,
                "partition_count": len(list(partitions(n))),
                "chiral_partition_count": sum(
                    move_partition(partition, [(-vertex) % n for vertex in range(n)])
                    not in {
                        move_partition(partition, [(vertex + shift) % n
                                                    for vertex in range(n)])
                        for shift in range(n)
                    }
                    for partition in partitions(n)
                ),
            }
            for n in (3, 4, 5, 6)
        ],
        "orbit_summary": [orbit_summary(n, degree)
                          for n, degree in [(5, 2), (5, 4), (6, 2)]],
        "five_boundary_witness": five,
        "six_boundary_witness": six,
        "chiral_network": chiral_network_check(),
    }
    (WORK / "rotor-theory.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "orbit_count": [
            {key: value for key, value in record.items() if key != "orbit"}
            for record in report["orbit_summary"]
        ],
        "five_boundary_pairing": [five["cyclic_pairing"], five["reflected_pairing"]],
        "six_boundary_pairing": [six["cyclic_pairing"], six["reflected_pairing"]],
    }, indent=2))


if __name__ == "__main__":
    main()
