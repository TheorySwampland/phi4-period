# /// script
# requires-python = ">=3.11"
# ///
"""Finite illustrations of the all-loop canonical binary closure criterion.

Uses exact integer edge weights. The proof for arbitrary words is in the note.
"""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path


def edge(first, second):
    return tuple(sorted((first, second)))


def covariant_integrand(word):
    assert word and word[0] == "1" and "11" not in word
    weights = Counter({edge(i, 5): 1 for i in range(1, 5)})
    for vertex, bit in enumerate(word[1:], 6):
        previous = 1 if bit == "0" else 4
        updated = Counter()
        for (first, second), weight in weights.items():
            updated[edge(vertex if first == previous else first,
                         vertex if second == previous else second)] += weight
        for boundary in (1, 2, 4):
            updated[edge(vertex, boundary)] += 1
        updated[edge(2, 4) if bit == "0" else edge(1, 2)] -= 1
        weights = updated
    return {pair: weight for pair, weight in weights.items() if weight}


def complete(weights):
    result = Counter(weights)
    for first, second in combinations(range(1, 5), 2):
        result[(first, second)] += 1
    return {pair: weight for pair, weight in result.items() if weight}


def alternating_order(length):
    return list(range(5, length + 5)) + ([1, 4, 3, 2] if length % 2 else [4, 1, 3, 2])


def cycle_square(order):
    return {
        edge(order[index], order[(index + distance) % len(order)])
        for index in range(len(order)) for distance in (1, 2)
    }


def words(length, prefix="1"):
    if len(prefix) == length:
        yield prefix
    else:
        yield from words(length, prefix + "0")
        if prefix[-1] == "0":
            yield from words(length, prefix + "1")


def main():
    summary = []
    for length in range(1, 11):
        count = 0
        positive = []
        for word in words(length):
            count += 1
            before = covariant_integrand(word)
            after = complete(before)
            degrees = Counter()
            for (first, second), weight in after.items():
                degrees[first] += weight
                degrees[second] += weight
            assert set(degrees.values()) == {4}
            defects = sum(word[i:i + 2] == "00" for i in range(length - 1))
            numerator_multiplicity = -sum(weight for weight in after.values() if weight < 0)
            assert numerator_multiplicity == defects
            assert all(weight <= 1 for weight in after.values())
            if defects == 0:
                positive.append(word)
                assert set(after) == cycle_square(alternating_order(length))
        assert len(positive) == 1
        summary.append({"length": length, "word_count": count, "unit_word": positive[0]})
    report = {
        "status": "Finite exact illustration; arbitrary-length claim has a separate induction proof",
        "source": "https://arxiv.org/html/2506.20095v3#S3.SS2",
        "rule": "total numerator multiplicity after K4 closure equals number of overlapping 00 occurrences",
        "range": summary,
        "example": [
            {
                "word": word,
                "completed_edges": [[*pair, weight] for pair, weight in sorted(complete(covariant_integrand(word)).items())],
            }
            for word in ("101010", "1001010", "1010010", "1010101")
        ],
    }
    output = Path(__file__).with_name("binary-canonical-closure.json")
    output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
