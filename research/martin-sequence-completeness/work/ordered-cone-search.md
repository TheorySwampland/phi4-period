# Ordered-cone star search

Research date: 2026-11-15. This is a bounded search for an identity between \(K_{31,3}(a,b,c)\) and \(K_{35,1}(a,b,c)\) on an open positive parameter cone. The [chamber continuation argument](chamber-continuation.md) explains why one such analytic identity could suffice for the original periods and Martin sequences. No connecting certificate was found in the runs below.

## Coordinate

On \(a>b>c>0\), set

\[
x=a-b,\qquad y=b-c,\qquad z=c.
\]

Then \(a=x+y+z\), \(b=y+z\), \(c=z\), and an old coefficient triple transforms as

\[
(A,B,C)\longmapsto(A,A+B,A+B+C).
\]

The duplication form \(r=a+b+c\) becomes \(x+2y+3z\). The regular degree and half-degree forms are therefore \((4,8,12)\) and \((2,4,6)\).

The other tested orderings first reorder the coefficient triple and then take these prefix sums. Both endpoints retain the same original parameter labels; no permutation is applied to only one endpoint.

All graph edge forms are coefficientwise nonnegative and nonzero in the new coordinates. Every inserted or contracted star and its associated selected triangle have three nonzero forms. Thus all those forms are strictly positive inside the tested cone. Factorial ratios are retained as exact signed multisets of linear forms.

## Result

The [script](ordered_cone_star.py) uses compensated twists, triangle-to-star insertion, and star contraction. It permits contraction down to four vertices and uses the upper bounds in the table.

| Cone | Triangle insertion | Maximum vertices | Canonical states | States requiring the cone | Result |
| --- | --- | --- | --- | --- | --- |
| \(a>b>c>0\) | Whole bundle | 11 | 36 | 0 | Queue exhausted; no target |
| \(b>a>c>0\) | Whole bundle | 11 | 36 | 0 | Queue exhausted; no target |
| \(b>c>a>0\) | Whole bundle | 11 | 36 | 0 | Queue exhausted; no target |
| \(a>b>c>0\) | Proper sub-bundle allowed | 10 | 436 | 384 | Queue exhausted; no target |

Every run has zero conflicting factorial potentials. “States requiring the cone” counts states whose edge forms have a negative coefficient after transforming back to the original parameter basis. The partial-triangle run introduces forty distinct such edge forms, including \(b-c\), \(2b-2c\), and \(2b-c\). Thus restricting the parameter domain enlarges the available states, even though this bounded search does not connect the pair.

Each whole-triangle run processes 432 labeled twists, 8 insertions, and 48 contractions. The partial-triangle run processes 5,642 labeled twists, 676 insertions, and 432 contractions. All runs finish in under three seconds each, well below their 5,000-state and time limits.

The [compact summary](ordered-cone-search.json) links the full state records:

* [Whole triangle, \(a>b>c\)](ordered-cone-star-11.json.gz).
* [Whole triangle, \(b>a>c\)](ordered-cone-star-11-102.json.gz).
* [Whole triangle, \(b>c>a\)](ordered-cone-star-11-120.json.gz).
* [Partial triangle, \(a>b>c\)](ordered-cone-star-10-partial.json.gz).

These exclusions concern the stated moves, integer coefficient forms in the chosen cone coordinates, and vertex bounds. Larger graphs, narrower positive cones, rational coefficient forms, and other identities remain outside them. No finite Martin prefix was evaluated. The chamber argument does not by itself establish pointwise Martin identities for boundary triples with a zero parameter; such cores can be analytically divergent.

## Reproduction

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/ordered_cone_star.py --max-vertices 11 --limit 5000 --seconds 120
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/ordered_cone_star.py --max-vertices 11 --order 102 --limit 5000 --seconds 30
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/ordered_cone_star.py --max-vertices 11 --order 120 --limit 5000 --seconds 30
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/ordered_cone_star.py --max-vertices 10 --partial --limit 5000 --seconds 60
