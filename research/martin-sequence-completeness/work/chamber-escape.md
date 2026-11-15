# Arbitrary-chamber obstruction for whole-triangle moves

Research date: 2026-11-15. An exact rational feasibility calculation closes the arbitrary-positive-chamber version of one bounded search: whole-triangle insertion, compensated twist, and strict star contraction cannot leave the known 36-state component with at most eleven vertices. This is a structural search obstruction, not a result about all period identities. Independent review and novelty assessment remain outstanding.

## Bounded statement

Start with \(K_{31,3}(a,b,c)\), retaining the original parameter labels. Allow:

* Compensated four-vertex twists.
* Replacement of three whole, nonzero triangle bundles by their unique star.
* Contraction of a three-neighbor star whose three triangle forms are nonzero.
* Between four and eleven vertices.

Require every present edge multiplicity and every local star/triangle gamma argument to be strictly positive on some nonempty open region with \(a,b,c>0\). The region may be narrower than any ordering or dominance chamber.

Under these restrictions there is no chain to \(K_{35,1}(a,b,c)\). The proof is finite closure: the original global-cone search supplies a 36-state set containing the initial graph and excluding the target. Every formal outgoing operation from every member either stays in that set or fails the necessary positivity inequalities on every open positive chamber.

This remains an obstruction if additional cut-convergence conditions are imposed. The calculation uses a weaker necessary condition and does not assume that every graph in the seed set is a convergent period graph.

## Exact feasibility criterion

For one formal candidate, collect the nonzero homogeneous linear forms describing all present output edge weights and all local star/triangle arguments. Let them be \(L_1(a,b,c),\ldots,L_N(a,b,c)\). A zero local gamma argument is rejected immediately.

By homogeneity, the existence of an open positive chamber is equivalent to

\[
a+b+c=1,\qquad a,b,c>0,\qquad L_j(a,b,c)>0\quad(1\leq j\leq N).
\]

Intersect the closed unit simplex with \(L_j\geq0\), using exact rational polygon clipping. The strict system is feasible exactly when the resulting polygon has nonzero two-dimensional area.

One implication is immediate: a strict solution has a neighborhood inside the simplex plane. Conversely, a polygon of nonzero area cannot lie in the zero hyperplane of any nonzero homogeneous linear form, or on a coordinate boundary. The arithmetic mean of its vertices therefore satisfies every strict inequality. This also supplies an exact rational witness.

The [script](chamber_escape.py) generates formal compensated twists with coefficientwise sign filters disabled, then applies this complete positivity test. It similarly tests all whole-triangle insertions and star contractions. The graph coefficient forms remain in the original \(a,b,c\) basis. Hence the test is not restricted to a preselected cone basis or a sampled parameter point.

## Closure calculation

The seed is the saved [36-state whole-triangle component](star-triangle-orbit-0-11.json.gz). The [full calculation](chamber-escape.json.gz) records its uncompressed digest, each formal move, each feasible rational witness, and the matching seed-state index.

| Operation | Formal candidates | Positive on an open chamber | Infeasible on every open positive chamber | New graph outside the seed |
| --- | --- | --- | --- | --- |
| Compensated twist | 1,826 | 432 | 1,394 | 0 |
| Whole-triangle insertion | 8 | 8 | 0 | 0 |
| Star contraction | 48 | 48 | 0 | 0 |

All positive-feasible candidates remain among the 36 seed states. A chain leaving that set would have a first outgoing step, contradicting this table. Since the target is absent from the seed, narrowing or changing the positive parameter chamber cannot repair this bounded whole-triangle route.

Cut-convergence inequalities were deliberately omitted. No target or positive-feasible escape appeared, so no additional cut verification was needed. A positive-feasible escape would have required separate treatment of convergence before being promoted to an analytic certificate.

The restrictions matter: proper triangle sub-bundles, more than eleven vertices, numerator edges with negative exponents, singular limiting arguments, reparameterizations of the target, and other graph identities are outside the statement.

## Stronger-cone probe

Before the arbitrary-chamber calculation, four new whole-triangle probes used the following coordinate maps:

| Cone | Substitution | Half-degree form |
| --- | --- | --- |
| \(a>b+c\), \(b,c>0\) | \(a=x+y+z,\ b=y,\ c=z\) | \((2,4,4)\) |
| \(b>a+c\), \(a,c>0\) | Permuted dominant substitution | \((2,4,4)\) |
| \(c>a+b\), \(a,b>0\) | Permuted dominant substitution | \((2,4,4)\) |
| \(a<b+c,\ b<a+c,\ c<a+b\) | \(a=y+z,\ b=x+z,\ c=x+y\) | \((4,4,4)\) |

Each exhausts 36 states at maximum eleven vertices, with 432 labeled twists, 8 insertions, and 48 contractions. The records are [dominant \(a\)](dominant-cone-star-11.json.gz), [dominant \(b\)](dominant-cone-star-11-102.json.gz), [dominant \(c\)](dominant-cone-star-11-201.json.gz), and [the triangle cone](triangle-cone-star-11.json.gz). The arbitrary-chamber test above subsumes these negative whole-triangle results.

## Partial-insertion frontier

A separate new run extends partial insertion on \(a>b>c>0\) to maximum eleven vertices. It reaches the 20,000-state limit after finishing 34 state expansions: 20,025 states are stored and 19,991 remain queued. The small overshoot comes from completing the current expansion. Runtime is 3.09 seconds; there is no target hit.

The [saved frontier](ordered-cone-star-11-partial.json.gz) contains all edge forms, factorial potentials, parent moves, and queue indices. Its counts are 491 labeled twists, 20,889 insertions, and 33 contractions. This is an incomplete search, and the whole-triangle closure theorem does not apply to it. No larger partial run was launched after this rapid growth.

These results concern open positive parameter domains. They make no claim about pointwise Martin identities at boundary triples with a zero parameter; the analytic limitation is recorded in [chamber continuation](chamber-continuation.md).

## Reproduction

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/chamber_escape.py
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/ordered_cone_star.py --cone dominant --max-vertices 11 --limit 5000 --seconds 30
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/ordered_cone_star.py --cone triangle --max-vertices 11 --limit 5000 --seconds 30
    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/ordered_cone_star.py --partial --max-vertices 11 --limit 20000 --seconds 120
