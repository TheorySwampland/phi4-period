"""Test the first fully distinct parameter orbit of the pointwise core candidates.

This addresses a specific gap in earlier tests, which all had a repeated entry.
Run with uv run --with networkx --with pynauty <this-file> [--triple A B C].
"""

import argparse
from itertools import permutations
import json
from pathlib import Path
import time

from exceptional_pair import first_reduction, load_graphs
from symmetrized_core import Martin, specialized_matrix


WORK = Path(__file__).resolve().parent
CANDIDATES = (
    (31, 3, 35, 1, (0, 1, 2)),
    (30, 3, 36, 1, (0, 2, 1)),
    (30, 5, 36, 2, (2, 0, 1)),
)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--triple", type=int, nargs=3, default=(2, 1, 0))
    parser.add_argument("--first-only", action="store_true")
    args = parser.parse_args()
    triple = tuple(args.triple)
    if min(triple) < 0 or len(set(triple)) != 3:
        raise ValueError("Choose three distinct nonnegative entries")
    graphs = load_graphs()
    martin = Martin(degree=4*sum(triple), state_limit=200000, seconds=180)
    report = {
        "purpose": "Discriminating fully distinct orbit for pointwise weighted-core candidates",
        "triple": triple,
        "complete": False,
        "case": [],
    }
    try:
        cases = CANDIDATES[:1] if args.first_only else CANDIDATES
        for first, u, second, v, order in cases:
            first_core = first_reduction(graphs[first], u)
            second_core = first_reduction(graphs[second], v)
            row = {"pair": [first, second], "removed": [u, v],
                   "right_parameter_order": order, "orbit": []}
            report["case"].append(row)
            for abc in permutations(triple):
                target = tuple(abc[index] for index in order)
                left = martin(specialized_matrix(first_core, abc))
                right = martin(specialized_matrix(second_core, target))
                value = {"left_parameter": abc, "right_parameter": target,
                         "left_value": left, "right_value": right,
                         "difference": left-right}
                row["orbit"].append(value)
                print(json.dumps({"pair": row["pair"], **value,
                                  "cached_states": len(martin.cache)}), flush=True)
            row["pointwise_equal"] = all(item["difference"] == 0 for item in row["orbit"])
            row["symmetrized_difference"] = sum(item["difference"] for item in row["orbit"])
        report["complete"] = True
    except RuntimeError as exc:
        report["limit"] = str(exc)
    report["cached_states"] = len(martin.cache)
    report["calls"] = martin.calls
    report["elapsed_seconds"] = time.monotonic()-martin.start
    suffix = "-".join(map(str, triple)) + ("-first" if args.first_only else "")
    target = WORK / f"pointwise-core-{suffix}.json"
    target.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({key: value for key, value in report.items() if key != "case"}))


if __name__ == "__main__":
    main()
