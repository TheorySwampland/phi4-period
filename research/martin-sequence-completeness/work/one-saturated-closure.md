# Direct one-saturated insertion closure

Research date: 2026-11-15. The omitted one-saturated insertion class does not produce a new reduced core for the initial pair \(K_{31,3}(a,b,c),K_{35,1}(a,b,c)\) in the finite full-positive-cone model below. The active profiles collapse to three already present in the earlier search. The target-side closure also exhausts, and the two stored components have no weighted graph intersection under any parameter permutation. This is a bounded move-class obstruction, not a proof that the two periods differ.

## Finite model

Write \(r=a+b+c\), with \(a,b,c>0\). Enumerate all ordered triples of nonzero nonnegative integer coefficient forms \(\beta_1,\beta_2,\beta_3\) whose coefficientwise sum is \((2,2,2)\). Each selected triangle argument is strictly positive, and every complementary star argument \(2r-\beta_i\) is strictly positive. There are 138 ordered selections and 26 unordered profiles. The [pruning note](one-saturated-pruning.md) derives these counts by inclusion-exclusion and Burnside's lemma.

Insert a selected three-star on each triple of initial vertices. Background residual edges may have either sign. Exactly one selected bundle must equal its old edge form for a one-saturated insertion. The old [signed period theorem](signed-period-move.md) justifies these local integral identities; the search does not assign Martin values to signed intermediate graphs. In the convention \(P_H=F_H P_G\), insertion multiplies the potential by

\[
\frac{\prod_i\Gamma(\beta_i)}{\prod_i\Gamma(2r-\beta_i)}.
\]

All further moves are signed compensated twists, safe four-star reflections with positive old and complementary spokes, and cancellation-safe positive three-star contractions. No further insertion is generated during the closure, and no new computation exceeds ten vertices.

## Activation and profile collapse

Both initial supports are four-vertex-connected, and every support-degree-four vertex has four equal spokes \(r\). The initial signed-twist class is a singleton. The source fact is retained from its closed component; processing the target root in this run likewise produces no other nine-vertex graph.

For a one-saturated insertion on \(\{x,y,z\}\), with \(xy\) saturated and new center \(v\), a new four-separator containing \(v\) exists exactly when \(xy\) is a bridge of \(G-\{z,p,q\}\) for some \(p,q\). The separate nonidentity safe-reflection test is retained as an OR-condition. Existing separators are covered by the signed-twist closure; the two initial supports have no three-separators, so the bridge test does not discard an inherited center-containing separator.

The census is:

| Initial core | Zero saturated | Exactly one saturated | Active one-saturated | Inactive one-saturated | Exactly two saturated | Three saturated |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| \(K_{31,3}\) | 10,424 | 1,134 | 328 | 806 | 32 | 2 |
| \(K_{35,1}\) | 10,552 | 1,020 | 316 | 704 | 16 | 4 |

Every active placement has both a center-containing separator and a safe nonidentity reflection. Only three of the 26 profiles activate:

| Selected beta multiset | Active placements on \(K_{31,3}\) | Active placements on \(K_{35,1}\) |
| --- | ---: | ---: |
| \(\{r,a,b+c\}\) | 108 | 108 |
| \(\{r,b,a+c\}\) | 110 | 104 |
| \(\{r,c,a+b\}\) | 110 | 104 |

All 328 active source placements are already weighted-isomorphic to states in the original 2,604-state two-saturated component. None needs the later 510-state lower extension as its anchor.

The [first-active-placement argument](one-saturated-pruning.md) explains why the omitted inert placements cannot be essential for reaching a new reduced core. Until a retained placement is reached, the new center is the unique potentially contractible vertex; contracting it returns to the root and cancels the insertion gamma counter. Every nonidentity move that continues the excursion is an old-separator twist omitting this center. Such twists descend to twists of the initial core and relocate the same beta multiset. Relocation can change saturation, so a first active placement may differ from the original one. Its graph can nevertheless be seeded directly with the identical gamma counter. All placements with at least two saturated edges remain covered: the source has its previously closed component, and this run explicitly adds the target's 20 such placements. The local identities are reversible with reciprocal gamma factors, so the same reasoning applies from either endpoint.

This pruning does not enumerate all ten-vertex graphs. In particular, the [previous one-saturated witness](new-lower-insertion.md) with profile \(\{b,b+c,2a+c\}\) creates a new ten-vertex component relative to the old two-saturated seeds, but its initial placements are inert. The first-active argument shows why that graph-count increase alone supplies no new reduced-core mechanism in this one-auxiliary model. The witness remains a valid seed for a two-auxiliary construction, which this obstruction does not cover.

## Closure result

The run reused 3,114 processed source graphs: the original 2,604 and the 510 processed ten-vertex graphs retained from the terminal alternating-exposure experiment. It replayed neither closure. All active source seeds were already in the original component.

On the target side, the 316 active one-saturated placements and 20 placements with at least two saturated edges collapse to 93 distinct ten-vertex seeds. Together with the target root, they close to 1,147 states: one nine-vertex root and 1,146 ten-vertex states. The source cache has one nine-vertex root and 3,113 ten-vertex states. The combined archive contains 4,261 states.

The target closure processes 22,656 signed twists, 3,368 safe four-star reflections, and 516 contractions. Both queues finish empty. There is no gamma conflict, new reduced core, or endpoint hit. A subsequent static comparison transforms each of the 1,147 target states into all six parameter frames: all 6,882 comparisons miss every source weighted graph, even before comparing gamma counters.

The closure terminates naturally after 8.44 seconds, below the 180-second and 30,000-new-state limits. The permutation comparison takes 0.87 seconds. No maximum-eleven extension is made. Exact cut readback is unnecessary because no certificate is found; the already established signed move theorems supply the search's convergence premise.

## Scope and record

The complete negative result concerns new reduced-core or endpoint reachability from these initial roots, this finite integer-coefficient profile set, and the stated one-auxiliary moves. The pruning theorem preserves this reachability and the literal gamma counter, while omitting inert graph families. It must not be applied unchanged after finding a different reduced core. More general coefficient forms, other chambers, and interactions requiring two auxiliary vertices remain outside the finite claim.

The retained 510 source anchors were originally discovered through two-auxiliary paths. Their use only enlarges the known source component for intersection checking; the current run performs no such path. Since every active source placement already belongs to the original 2,604-state component, these extra anchors are unnecessary for the source-side first-activation obstruction.

Reproducible record:

* [Insertion census script](one_saturated_insertions.py) and [full census](one-saturated-insertion.json.gz).
* [Closure script](one_saturated_closure.py), [full state archive](one-saturated-closure.json.gz), and [compact summary](one-saturated-closure-summary.json).
* [Pruning proof](one-saturated-pruning.md).

The archive retains exact edge forms, gamma counters, parent moves for new states, source artifact anchors and SHA-256 hashes for cached states, initial insertion provenance, bounds, and the empty frontier. Reproduction uses `uv run --with networkx --with pynauty research/martin-sequence-completeness/work/one_saturated_closure.py --seconds 180 --limit 30000` from the repository root.
