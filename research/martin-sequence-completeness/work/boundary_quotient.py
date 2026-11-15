# /// script
# dependencies = ["sympy"]
# ///
"""Exact four-terminal tree-gluing algebra.

Run with uv run research/martin-sequence-completeness/work/boundary_quotient.py.
The finite calculation supports the all-index derivation in boundary-quotient.md.
"""

from itertools import permutations, product
import json
from pathlib import Path

import sympy as sp


SIZE = 4


def canonical(blocks):
    return tuple(sorted(tuple(sorted(block)) for block in blocks))


def partitions(elements):
    if not elements:
        yield ()
        return
    first, *rest = elements
    for partition in partitions(rest):
        yield ((first,),) + partition
        for index in range(len(partition)):
            yield (
                partition[:index]
                + (tuple(sorted((first,) + partition[index])),)
                + partition[index + 1 :]
            )


PARTITION = sorted(
    {canonical(partition) for partition in partitions(list(range(SIZE)))},
    key=lambda partition: (len(partition), partition),
)
CROSSING = ((0, 2), (1, 3))
NONCROSSING = [partition for partition in PARTITION if partition != CROSSING]


def join(first, second):
    blocks = [set(block) for block in first]
    for block in second:
        hits = [
            index for index, existing in enumerate(blocks)
            if existing.intersection(block)
        ]
        merged = set(block)
        for index in reversed(hits):
            merged.update(blocks.pop(index))
        blocks.append(merged)
    return canonical(blocks)


def gluing(first, second):
    return int(len(first) + len(second) == SIZE + 1 and len(join(first, second)) == 1)


def act(partition, permutation):
    return canonical(tuple(permutation[index] for index in block) for block in partition)


def kreweras(partition):
    permutation = list(range(SIZE))
    for block in partition:
        for first, second in zip(block, block[1:] + block[:1]):
            permutation[first] = second
    inverse = [permutation.index(index) for index in range(SIZE)]
    complement = [inverse[(index + 1) % SIZE] for index in range(SIZE)]
    visited = set()
    cycles = []
    for start in range(SIZE):
        if start in visited:
            continue
        cycle = []
        index = start
        while index not in visited:
            visited.add(index)
            cycle.append(index)
            index = complement[index]
        cycles.append(cycle)
    return canonical(cycles)


def label(partition):
    return "|".join("".join(str(index + 1) for index in block) for block in partition)


def star_partition(leaves):
    blocks = [tuple(leaves)] if len(leaves) > 1 else [(leaf,) for leaf in leaves]
    blocks += [(leaf,) for leaf in range(SIZE) if leaf not in leaves]
    return canonical(blocks)


def main():
    matrix = sp.Matrix([[gluing(first, second) for second in PARTITION] for first in PARTITION])
    planar = sp.Matrix([[gluing(first, second) for second in NONCROSSING] for first in NONCROSSING])
    kernel = sp.Matrix([
        1 if sorted(map(len, partition)) == [1, 3]
        else -1 if sorted(map(len, partition)) == [2, 2]
        else 0
        for partition in PARTITION
    ])
    assert matrix.rank() == 14
    assert matrix * kernel == sp.zeros(15, 1)
    assert planar.det() == -64

    star = sp.zeros(15)
    for choice in product((0, 1), repeat=SIZE):
        first = {index for index, bit in enumerate(choice) if bit}
        second = set(range(SIZE)) - first
        if first and second:
            star[PARTITION.index(star_partition(first)), PARTITION.index(star_partition(second))] += 1

    transition = sp.zeros(15)
    matching = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    for edges in matching:
        for colors in product((0, 1), repeat=2):
            result = []
            for color in range(2):
                blocks = [edge for edge, assigned in zip(edges, colors) if assigned == color]
                present = set().union(*(set(block) for block in blocks)) if blocks else set()
                blocks += [(index,) for index in range(SIZE) if index not in present]
                result.append(canonical(blocks))
            transition[PARTITION.index(result[0]), PARTITION.index(result[1])] += 1

    difference = star - transition
    discrete = sp.zeros(15, 1)
    discrete[PARTITION.index(((0,), (1,), (2,), (3,)))] = 1
    assert difference == kernel * discrete.T + discrete * kernel.T
    assert matrix * difference * matrix == sp.zeros(15)

    conjugacy = []
    for dual in [(1, 0, 3, 2), (3, 2, 1, 0), (2, 3, 0, 1)]:
        primal = [
            candidate for candidate in permutations(range(SIZE))
            if all(
                kreweras(act(partition, candidate)) == act(kreweras(partition), dual)
                for partition in NONCROSSING
            )
        ]
        assert len(primal) == 1
        conjugacy.append({
            "dual_images": [index + 1 for index in dual],
            "primal_images": [index + 1 for index in primal[0]],
        })

    result = {
        "purpose": "Exact finite tree-gluing algebra, not a numerical period screen",
        "partition": [label(partition) for partition in PARTITION],
        "gluing_matrix": [list(map(int, matrix.row(index))) for index in range(15)],
        "rank": int(matrix.rank()),
        "kernel": list(map(int, kernel)),
        "noncrossing_partition": [label(partition) for partition in NONCROSSING],
        "noncrossing_determinant": int(planar.det()),
        "star_discrepancy": [
            [label(PARTITION[first]), label(PARTITION[second]), int(difference[first, second])]
            for first in range(15) for second in range(15)
            if difference[first, second]
        ],
        "star_discrepancy_annihilated": True,
        "kreweras": {
            label(partition): label(kreweras(partition))
            for partition in NONCROSSING
        },
        "conjugacy": conjugacy,
    }
    target = Path(__file__).with_name("boundary-quotient.json")
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({
        "rank": result["rank"],
        "noncrossing_determinant": result["noncrossing_determinant"],
        "star_discrepancy_annihilated": True,
        "conjugacy": conjugacy,
    }, indent=2))


if __name__ == "__main__":
    main()
