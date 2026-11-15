"""Exact test of the proposed symmetrized weighted-core identity.

The default tests (a,b,c)=(2,0,0); --center tests selected (1,1,1)
cores; --slide gives one diagnostic of the six-neighbor interpolation.
Run with uv run --with networkx --with pynauty <this-file>.
"""

import argparse
from itertools import combinations, product
import json
from math import factorial
from pathlib import Path
import time

import pynauty

from exceptional_pair import first_reduction, load_graphs


WORK = Path(__file__).resolve().parent


def matrix(graph, coordinate):
    nodes = sorted(graph)
    return tuple(
        tuple(2 * graph.get_edge_data(u, v, {}).get("weight", (0, 0, 0))[coordinate] for v in nodes)
        for u in nodes
    )


def specialized_matrix(graph, triple):
    nodes = sorted(graph)
    return tuple(
        tuple(
            sum(a * b for a, b in zip(
                graph.get_edge_data(u, v, {}).get("weight", (0, 0, 0)),
                triple,
            ))
            for v in nodes
        )
        for u in nodes
    )


def certificate(a):
    n = len(a)
    adjacency = {i: [] for i in range(n)}
    classes = {0: set(range(n))}
    index = n
    for i in range(n):
        for j in range(i + 1, n):
            weight = a[i][j]
            if not weight:
                continue
            adjacency[index] = [i, j]
            adjacency[i].append(index)
            adjacency[j].append(index)
            classes.setdefault(weight, set()).add(index)
            index += 1
    graph = pynauty.Graph(
        number_of_vertices=index,
        adjacency_dict=adjacency,
        vertex_coloring=[classes[key] for key in sorted(classes)],
    )
    return (
        tuple((color, len(classes[color])) for color in sorted(classes)),
        pynauty.certificate(graph),
    )


def complete_side(a, side):
    other = set(range(len(a))) - set(side)
    side = sorted(side)
    result = [[0] * (len(side) + 1) for _ in range(len(side) + 1)]
    for i, u in enumerate(side):
        for j, v in enumerate(side):
            result[i][j] = a[u][v]
        result[i][-1] = result[-1][i] = sum(a[u][v] for v in other)
    return tuple(map(tuple, result))


def transitions(a, vertex, half_degree):
    n = len(a)
    neighbors = [i for i in range(n) if a[vertex][i]]
    row = [a[vertex][i] for i in neighbors]
    size = len(neighbors)
    pairing = [[0] * size for _ in range(size)]
    numerator = 1
    for d in row:
        numerator *= factorial(d)
    keep = [i for i in range(n) if i != vertex]
    position = {old: new for new, old in enumerate(keep)}

    def recurse(index, remaining, denominator):
        while index < size and remaining[index] == 0:
            index += 1
        if index == size:
            output = [[a[u][v] for v in keep] for u in keep]
            for i in range(size):
                for j in range(i + 1, size):
                    x, y = position[neighbors[i]], position[neighbors[j]]
                    output[x][y] += pairing[i][j]
                    output[y][x] += pairing[i][j]
            assert numerator % denominator == 0
            yield numerator // denominator, tuple(map(tuple, output))
            return
        later = list(range(index + 1, size))

        def allocate(offset, demand, current, divisor):
            if offset == len(later):
                if demand == 0:
                    yield from recurse(index + 1, current, divisor)
                return
            j = later[offset]
            cap = min(demand, current[j], half_degree - a[neighbors[index]][neighbors[j]])
            for count in range(cap + 1):
                pairing[index][j] = count
                updated = current.copy()
                updated[j] -= count
                if demand - count > sum(updated[k] for k in later[offset + 1 :]):
                    continue
                yield from allocate(offset + 1, demand - count, updated, divisor * factorial(count))
            pairing[index][j] = 0

        rest = remaining.copy()
        rest[index] = 0
        yield from allocate(0, remaining[index], rest, denominator)

    yield from recurse(0, row, 1)


class Martin:
    def __init__(self, degree=8, state_limit=200000, seconds=180):
        assert degree > 0 and degree % 2 == 0
        self.degree = degree
        self.half_degree = degree // 2
        self.cache = {}
        self.calls = 0
        self.state_limit = state_limit
        self.deadline = time.monotonic() + seconds
        self.start = time.monotonic()
        self.factor_cut_count = 0

    def __call__(self, a):
        self.calls += 1
        if self.calls % 1000 == 0:
            if len(self.cache) >= self.state_limit or time.monotonic() > self.deadline:
                raise RuntimeError("explicit state or elapsed-time limit")
        n = len(a)
        if any(a[i][i] for i in range(n)):
            return 0
        if any(sum(row) != self.degree for row in a):
            raise ValueError(("wrong regular degree", self.degree, a))
        if n == 3:
            return 1
        if any(a[i][j] > self.half_degree for i in range(n) for j in range(i + 1, n)):
            return 0
        key = certificate(a)
        if key in self.cache:
            return self.cache[key]
        for count in range(2, n // 2 + 1):
            for side in combinations(range(n), count):
                inside = sum(a[i][j] for i, j in combinations(side, 2))
                cut = self.degree * count - 2 * inside
                if cut < self.degree:
                    self.cache[key] = 0
                    return 0
                if cut == self.degree:
                    other = set(range(n)) - set(side)
                    value = factorial(self.half_degree) * self(complete_side(a, side)) * self(complete_side(a, other))
                    self.cache[key] = value
                    self.factor_cut_count += 1
                    return value
        if n == 4:
            values = [a[0][i] for i in range(1, 4)]
            top = 1
            bottom = 1
            for value in values:
                top *= factorial(value)
                bottom *= factorial(self.half_degree - value)
            assert top % bottom == 0
            value = top // bottom
            self.cache[key] = value
            return value
        vertex = min(
            range(n),
            key=lambda i: (
                sum(bool(x) for x in a[i]),
                tuple(-x for x in sorted(a[i], reverse=True)),
            ),
        )
        value = sum(coefficient * self(reduced) for coefficient, reduced in transitions(a, vertex, self.half_degree))
        self.cache[key] = value
        return value


def corner_test():
    graphs = load_graphs()
    martin = Martin()
    result = {
        "purpose": "Exact auxiliary symmetrized-core test at (a,b,c)=(2,0,0), not a main-sequence prefix",
        "corner": [2, 0, 0],
        "complete": False,
        "graph": {},
    }
    try:
        for label in (30, 36, 31, 35):
            rows = []
            result["graph"][str(label)] = rows
            for vertex in sorted(graphs[label]):
                core = first_reduction(graphs[label], vertex)
                values = [martin(matrix(core, coordinate)) for coordinate in range(3)]
                row = {
                    "removed_vertex": vertex,
                    "three_corner_values": values,
                    "corner_sum": sum(values),
                    "S3_symmetrized_value": 2 * sum(values),
                }
                rows.append(row)
                print(json.dumps({"graph": label, **row, "cached_states": len(martin.cache)}), flush=True)
        result["pair"] = {}
        for left, right in ((30, 36), (31, 35)):
            matches = [
                [first["removed_vertex"], second["removed_vertex"]]
                for first, second in product(result["graph"][str(left)], result["graph"][str(right)])
                if first["corner_sum"] == second["corner_sum"]
            ]
            result["pair"][f"{left}-{right}"] = {"matching_removed_vertices": matches}
        result["complete"] = True
    except RuntimeError as error:
        result["limit"] = str(error)
    result["cached_states"] = len(martin.cache)
    result["calls"] = martin.calls
    result["factor_cut_count"] = martin.factor_cut_count
    result["elapsed_seconds"] = time.monotonic() - martin.start
    (WORK / "symmetrized-core.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "graph"}), flush=True)


def center_test():
    graphs = load_graphs()
    martin = Martin(degree=12, state_limit=200000, seconds=180)
    result = {
        "purpose": "Auxiliary symmetrized-core interior test, not a main-sequence prefix",
        "triple": [1, 1, 1],
        "state_limit": 200000,
        "runtime_limit_seconds": 180,
        "complete": False,
        "case": [],
    }
    try:
        for left, u, right, v in ((31, 3, 35, 1), (30, 3, 36, 1), (30, 5, 36, 2)):
            row = {"pair": [left, right], "removed": [u, v]}
            result["case"].append(row)
            for label, removed in ((left, u), (right, v)):
                core = first_reduction(graphs[label], removed)
                value = martin(specialized_matrix(core, (1, 1, 1)))
                row.setdefault("Martin_value", []).append(value)
                print(json.dumps({
                    "graph": label,
                    "removed": removed,
                    "value": value,
                    "cached_states": len(martin.cache),
                    "elapsed_seconds": time.monotonic() - martin.start,
                }), flush=True)
            row["equal"] = row["Martin_value"][0] == row["Martin_value"][1]
        result["complete"] = True
    except RuntimeError as error:
        result["limit"] = str(error)
    result["cached_states"] = len(martin.cache)
    result["calls"] = martin.calls
    result["factor_cut_count"] = martin.factor_cut_count
    result["elapsed_seconds"] = time.monotonic() - martin.start
    (WORK / "symmetrized-core-center.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result), flush=True)


def slide_test():
    graph = load_graphs()[30]
    nodes = sorted(graph)
    index = {v: i for i, v in enumerate(nodes)}
    first, second, fixed = (9, 10), (1, 8), (2, 6)
    center, r = 3, 2
    martin = Martin(degree=8, seconds=60)

    def bump(a, u, v, amount):
        i, j = index[u], index[v]
        a[i][j] += amount
        a[j][i] += amount

    def transfer(a, pair, amount):
        for vertex in pair:
            bump(a, center, vertex, amount)
        bump(a, *pair, -amount)

    def interpolated(t):
        a = [[r * int(graph.has_edge(u, v)) for v in nodes] for u in nodes]
        transfer(a, first, t)
        transfer(a, second, -t)
        return a

    values = [martin(tuple(map(tuple, interpolated(t)))) for t in range(r + 1)]
    report = {
        "purpose": "Single exact diagnostic of slide interpolation and six-neighbor row recurrence",
        "r": r,
        "M_t": values,
        "row": [],
    }
    for t in range(r):
        overdegree = interpolated(t)
        transfer(overdegree, first, 1)
        row = {"t": t}
        for name, left, right in (
            ("AB", first, second),
            ("AC", first, fixed),
            ("BC", second, fixed),
        ):
            branches = []
            for u, v in product(left, right):
                a = [part.copy() for part in overdegree]
                transfer(a, (u, v), -1)
                branches.append({"pair": [u, v], "M": martin(tuple(map(tuple, a)))})
            row[name] = {"branch": branches, "sum": sum(part["M"] for part in branches)}
        row["row_residual"] = (
            2 * (t + 1) * values[t]
            - 2 * (r - t) * values[t + 1]
            + (r - 2 * t - 1) * row["AB"]["sum"]
            + r * (row["AC"]["sum"] - row["BC"]["sum"])
        )
        report["row"].append(row)
    report["cached_states"] = len(martin.cache)
    (WORK / "slide-interpolation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report), flush=True)


def reflection_test():
    graph = load_graphs()[30]
    nodes = sorted(graph)
    index = {v: i for i, v in enumerate(nodes)}
    center, r = 3, 3
    martin = Martin(degree=12, state_limit=200000, seconds=180)
    report = {
        "purpose": "Discriminating test of interior slide reflection, not an endpoint-sequence prefix",
        "r": r,
        "interior": [],
        "complete": False,
        "state_limit": 200000,
        "runtime_limit_seconds": 180,
    }
    try:
        for t in (1, 2):
            a = [[r * int(graph.has_edge(u, v)) for v in nodes] for u in nodes]
            def bump(u, v, amount):
                i, j = index[u], index[v]
                a[i][j] += amount
                a[j][i] += amount
            for u in (9, 10):
                bump(center, u, t)
            bump(9, 10, -t)
            for u in (1, 8):
                bump(center, u, -t)
            bump(1, 8, t)
            value = martin(tuple(map(tuple, a)))
            report["interior"].append({"t": t, "M": value})
            print(json.dumps({"t": t, "M": value, "cached_states": len(martin.cache)}), flush=True)
        report["equal"] = report["interior"][0]["M"] == report["interior"][1]["M"]
        report["difference"] = report["interior"][0]["M"] - report["interior"][1]["M"]
        report["complete"] = True
    except RuntimeError as error:
        report["limit"] = str(error)
    report["cached_states"] = len(martin.cache)
    report["elapsed_seconds"] = time.monotonic() - martin.start
    (WORK / "slide-reflection.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--center", action="store_true")
    parser.add_argument("--slide", action="store_true")
    parser.add_argument("--reflection", action="store_true")
    arguments = parser.parse_args()
    if arguments.reflection:
        reflection_test()
    elif arguments.slide:
        slide_test()
    elif arguments.center:
        center_test()
    else:
        corner_test()
