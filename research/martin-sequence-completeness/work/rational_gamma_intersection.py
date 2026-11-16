"""Exact finite intersection of rational core Gamma counter constraints.

The default and first recorded calculation is q=6 only. Run from the unit root:
    uv run python work/rational_gamma_intersection.py --q 6
Each exact stage has a configurable 120-second CPU ceiling. Progress, including
the current complete rational nullspace, is written after every completed stage.
"""

from __future__ import annotations

import argparse
from collections import defaultdict, deque
from contextlib import contextmanager
from fractions import Fraction
from itertools import product
import json
from math import gcd, lcm
from pathlib import Path
import signal
import time


def factor(n):
    result = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def valuation_ratio(a, b):
    result = factor(a)
    for p, v in factor(b).items():
        result[p] = result.get(p, 0) - v
    return {p: v for p, v in result.items() if v}


@contextmanager
def cpu_limit(seconds):
    def timeout(signum, frame):
        raise TimeoutError(f"Exact stage exceeded {seconds} CPU seconds")
    old_handler = signal.signal(signal.SIGPROF, timeout)
    signal.setitimer(signal.ITIMER_PROF, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_PROF, 0)
        signal.signal(signal.SIGPROF, old_handler)


def primitive_row(values):
    denominators = [v.denominator for v in values if v]
    if not denominators:
        return None
    scale = lcm(*denominators)
    row = [int(v * scale) for v in values]
    common = gcd(*row)
    row = [v // common for v in row]
    if next(v for v in row if v) < 0:
        row = [-v for v in row]
    return tuple(row)


class RowSpace:
    def __init__(self, dimension):
        self.dimension = dimension
        self.pivots = {}

    def add(self, values):
        row = [Fraction(v) for v in values]
        for p, basis in sorted(self.pivots.items()):
            if row[p]:
                a = row[p]
                row = [x - a * y for x, y in zip(row, basis)]
        pivot = next((i for i, x in enumerate(row) if x), None)
        if pivot is None:
            return False
        divisor = row[pivot]
        self.pivots[pivot] = [x / divisor for x in row]
        return True

    def kernel(self):
        result = []
        for free in range(self.dimension):
            if free in self.pivots:
                continue
            vector = [Fraction(0)] * self.dimension
            vector[free] = Fraction(1)
            for p, row in sorted(self.pivots.items(), reverse=True):
                vector[p] = -sum(row[j] * vector[j]
                                 for j in range(p + 1, self.dimension))
            result.append(vector)
        return result


def direction_basis(q, pairs):
    """Integer free pairs plus an integral fundamental-cycle basis."""
    parent = {}
    adjacency = defaultdict(list)
    integer = []
    chords = []
    node_pairs = {}
    counts = defaultdict(lambda: {"edges": 0, "vertices": set(), "chords": 0})

    def find(v):
        parent.setdefault(v, v)
        if parent[v] != v:
            parent[v] = find(parent[v])
        return parent[v]

    for index, n in enumerate(pairs):
        c = tuple(2 * q - x for x in n)
        gn, gc = gcd(*n), gcd(*c)
        d = q // gcd(q, gn)
        assert d == q // gcd(q, gc)
        if d == 1:
            integer.append(index)
            continue
        u = (d, tuple(x // gn for x in n))
        v = (d, tuple(x // gc for x in c))
        node_pairs[index] = (u, v)
        counts[d]["edges"] += 1
        counts[d]["vertices"].update((u, v))
        ru, rv = find(u), find(v)
        if ru == rv:
            chords.append(index)
            counts[d]["chords"] += 1
        else:
            parent[ru] = rv
            adjacency[u].append((v, index))
            adjacency[v].append((u, index))

    tree_parent, depth = {}, {}
    for root in parent:
        if root in depth:
            continue
        depth[root] = 0
        todo = deque([root])
        while todo:
            u = todo.popleft()
            for v, edge in adjacency[u]:
                if v in depth:
                    continue
                depth[v] = depth[u] + 1
                tree_parent[v] = (u, edge)
                todo.append(v)

    basis = [{i: 1} for i in integer]
    labels = [{"type": "integer_pair", "numerator": pairs[i]}
              for i in integer]
    for index in chords:
        u, v = node_pairs[index]
        vector = {index: 1}
        while u != v:
            if depth[v] >= depth[u]:
                w, edge = tree_parent[v]
                vector[edge] = 1 if node_pairs[edge][0] == v else -1
                v = w
            else:
                w, edge = tree_parent[u]
                vector[edge] = -1 if node_pairs[edge][0] == u else 1
                u = w
        balance = defaultdict(int)
        for edge, coefficient in vector.items():
            a, b = node_pairs[edge]
            balance[a] += coefficient
            balance[b] -= coefficient
        assert not any(balance.values())
        basis.append(vector)
        labels.append({"type": "direction_cycle", "chord": pairs[index]})

    summaries = []
    for d, item in sorted(counts.items()):
        vertices = item.pop("vertices")
        components = len({find(v) for v in vertices})
        assert item["edges"] - len(vertices) + components == item["chords"]
        summaries.append({"denominator": d, "edge_count": item["edges"],
                          "vertex_count": len(vertices),
                          "component_count": components,
                          "cycle_dimension": item["chords"]})
    return basis, labels, summaries


def build_constraint(q, pairs, basis):
    dimension = len(basis)
    pair_rows = defaultdict(dict)
    for column, vector in enumerate(basis):
        for index, coefficient in vector.items():
            pair_rows[index][column] = coefficient
    rows = {kind: defaultdict(lambda: [0] * dimension)
            for kind in ("physical_lattice", "physical_center",
                         "physical_growth", "residue_constant", "charge")}

    def add(kind, key, index, coefficient):
        if not coefficient:
            return
        row = rows[kind][key]
        for column, value in pair_rows[index].items():
            row[column] += coefficient * value

    for index in sorted(pair_rows):
        n = pairs[index]
        c = tuple(2 * q - x for x in n)
        gradient = (n[0] - n[2], n[1] - n[2])
        if any(gradient):
            sign = 1 if next(x for x in gradient if x) > 0 else -1
            oriented = n if sign == 1 else c
            m, k = min(oriented), max(oriented) - min(oriented)
            t = tuple(Fraction(x - m, k) for x in oriented)
            # q is a common period: there are exactly k lattice atoms in it.
            locations = {Fraction(q * z - m, k) % q for z in range(k)}
            assert len(locations) == k
            for location in locations:
                add("physical_lattice", (t, location), index, sign)
            add("physical_center", (t, Fraction(q - m, k)), index, sign)
            for p, valuation in valuation_ratio(k, q).items():
                for coordinate in range(2):
                    # q*u*grad(t), including representative sign, is gradient.
                    add("physical_growth", (p, coordinate), index,
                        valuation * gradient[coordinate])

        constants = valuation_ratio(gcd(*n), gcd(*c))
        if constants:
            for residue in product(range(q), repeat=3):
                if sum(a * b for a, b in zip(n, residue)) % q:
                    for p, valuation in constants.items():
                        add("residue_constant", (residue, p), index, valuation)
        for coordinate in range(3):
            add("charge", coordinate, index, n[coordinate] - q)

    result = {}
    for kind, equations in rows.items():
        canonical = {}
        for key, row in equations.items():
            normalized = primitive_row(row)
            if normalized is not None:
                canonical.setdefault(normalized, repr(key))
        result[kind] = [(key, row) for row, key in canonical.items()]
    return result, len(pair_rows)


def lift(vector, basis, pairs):
    values = defaultdict(Fraction)
    for value, column in zip(vector, basis):
        if value:
            for edge, coefficient in column.items():
                values[edge] += value * coefficient
    values = {edge: value for edge, value in values.items() if value}
    if not values:
        return []
    scale = lcm(*(v.denominator for v in values.values()))
    integers = {edge: int(value * scale) for edge, value in values.items()}
    common = gcd(*integers.values())
    integers = {edge: value // common for edge, value in integers.items()}
    if integers[min(integers)] < 0:
        integers = {edge: -value for edge, value in integers.items()}
    return [{"numerator": pairs[edge], "exponent": value}
            for edge, value in sorted(integers.items())]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--q", type=int, default=6)
    parser.add_argument("--stage-cpu-limit", type=int, default=120)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    q = args.q
    if q < 2:
        parser.error("q must be at least 2")
    output = args.output or Path(__file__).with_name(f"rational-gamma-intersection-q{q}.json")
    record = {"common_denominator": q, "stage_cpu_limit_seconds": args.stage_cpu_limit,
              "status": "started", "stages": [],
              "basis_convention": "Rows list exponents of Gamma(N/q)/Gamma((2q*1-N)/q); omitted pairs have exponent zero. Kernel vectors are primitive integer representatives of a complete rational basis."}

    def save():
        output.write_text(json.dumps(record, indent=2) + "\n")

    try:
        started = time.process_time()
        with cpu_limit(args.stage_cpu_limit):
            pairs = [n for n in product(range(2 * q + 1), repeat=3)
                     if (0, 0, 0) < n < tuple(2 * q - x for x in n)]
            basis, labels, direction_summaries = direction_basis(q, pairs)
        record.update({"pair_count": len(pairs), "direction_graph": direction_summaries,
                       "integer_pair_count": sum(label["type"] == "integer_pair" for label in labels),
                       "initial_basis_dimension": len(basis),
                       "direction_basis": [{"label": label,
                           "counter": [{"numerator": pairs[i], "exponent": value}
                                       for i, value in sorted(column.items())]}
                                           for label, column in zip(labels, basis)],
                       "direction_cpu_seconds": time.process_time() - started})
        save()
        print(json.dumps({"direction_dimension": len(basis),
                          "denominators": direction_summaries}), flush=True)

        started = time.process_time()
        with cpu_limit(args.stage_cpu_limit):
            constraints, active_pairs = build_constraint(q, pairs, basis)
        record["active_pair_count"] = active_pairs
        record["constraint_build_cpu_seconds"] = time.process_time() - started
        record["constraint_row_counts"] = {kind: len(rows) for kind, rows in constraints.items()}
        save()
        print(json.dumps({"constraint_rows": record["constraint_row_counts"]}), flush=True)

        rowspace = RowSpace(len(basis))
        for kind, rows in constraints.items():
            started = time.process_time()
            independent = []
            with cpu_limit(args.stage_cpu_limit):
                for key, row in rows:
                    if rowspace.add(row):
                        independent.append({"label": key, "row": row})
                kernel = rowspace.kernel()
                counters = [lift(vector, basis, pairs) for vector in kernel]
            record["stages"].append({"name": kind,
                "new_rank": len(independent), "cumulative_rank": len(rowspace.pivots),
                "nullity": len(kernel), "cpu_seconds": time.process_time() - started,
                "independent_rows": independent, "complete_kernel_basis": counters,
                "r_only_kernel": all(all(len(set(term["numerator"])) == 1
                                         for term in counter) for counter in counters)})
            save()
            print(json.dumps({key: record["stages"][-1][key]
                              for key in ("name", "new_rank", "nullity", "r_only_kernel", "cpu_seconds")}), flush=True)
        record["status"] = "complete"
        record["full_surviving_kernel"] = record["stages"][-1]["complete_kernel_basis"]
        save()
    except TimeoutError as error:
        record["status"] = "stage_cpu_limit"
        record["error"] = str(error)
        save()
        print(str(error), flush=True)
        raise SystemExit(2) from error


if __name__ == "__main__":
    main()
