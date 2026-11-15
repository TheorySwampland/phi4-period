"""Discriminate pointwise symmetrized-core certificates from outer-sum ones.

This tests one asymmetric interior parameter triple, not a Martin-sequence prefix.
Run with uv run --with networkx --with pynauty <this-file>.
"""

from itertools import permutations
import json
from pathlib import Path
import time

from exceptional_pair import first_reduction, load_graphs
from symmetrized_core import Martin, specialized_matrix


WORK = Path(__file__).resolve().parent


def main():
    graphs = load_graphs()
    triple = (2, 1, 1)
    parameter = sorted(set(permutations(triple)))
    martin = Martin(degree=16, state_limit=200000, seconds=180)
    report = {
        "purpose": "First asymmetric interior test of a proposed pointwise symmetrized identity",
        "triple": triple,
        "permutation_multiplicity": 2,
        "state_limit": 200000,
        "runtime_limit_seconds": 180,
        "complete": False,
        "case": [],
    }
    try:
        for left, u, right, v in ((31, 3, 35, 1), (30, 3, 36, 1), (30, 5, 36, 2)):
            row = {"pair": [left, right], "removed": [u, v], "side": []}
            report["case"].append(row)
            for label, removed in ((left, u), (right, v)):
                core = first_reduction(graphs[label], removed)
                values = [martin(specialized_matrix(core, abc)) for abc in parameter]
                result = {
                    "graph": label,
                    "removed": removed,
                    "parameter": parameter,
                    "Martin_value": values,
                    "symmetrized_value": 2 * sum(values),
                }
                row["side"].append(result)
                print(json.dumps({
                    "graph": label, "removed": removed,
                    "symmetrized_value": result["symmetrized_value"],
                    "cached_states": len(martin.cache),
                }), flush=True)
            row["difference"] = row["side"][0]["symmetrized_value"] - row["side"][1]["symmetrized_value"]
            row["equal"] = row["difference"] == 0
        report["complete"] = True
    except RuntimeError as exc:
        report["limit"] = str(exc)
    report["cached_states"] = len(martin.cache)
    report["calls"] = martin.calls
    report["elapsed_seconds"] = time.monotonic() - martin.start
    (WORK / "telescoping-core-probe.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "case"}), flush=True)


if __name__ == "__main__":
    main()
