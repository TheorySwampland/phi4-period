# Two-transition star search for the remaining exceptional pair

**Subsequent target status.** The [common-good-corner obstruction](independent-transition-good-martin.md) now excludes all 4,032 standard double-core and 25,920 triple-core complementary homogeneous Gamma-multiplied pointwise identities, including nonconstant multipliers, under its stated counter and analytic premises. The [finite real-chain extension](corner-mixture-gamma-rigidity.md) applies under its ordinary convergence hypotheses. This record preserves the earlier finite move class and computations; a larger orbit cannot repair the endpoint invariant mismatch.

Research date: 2026-11-15. This finite search excludes the specified whole-triangle, full-product-cone move class for \(P_{8,31}/P_{8,35}\) with at most ten vertices. The search exhausted its queue in 17.29 seconds; its conclusion is not a timeout or state-limit observation. It does not settle the exceptional identity or exclude partial triangle insertion, signed weights, a smaller parameter chamber, or a larger vertex cap.

## Parameter domain

Remove two independent vertices from a completed graph. Each vertex supplies the usual three opposite-pair transition parameters. Use

\[
(a,b,c),\qquad(d,e,f),\qquad
a+b+c=d+e+f=r,
\]

and represent every edge form in the independent coordinates

\[
(r,a,b,d,e),\qquad c=r-a-b,\quad f=r-d-e.
\]

The cross-section \(r=1\) of the nonnegative parameter domain is the product of two triangles. It has the nine vertices

\[
(1,a,b,d,e),\qquad
(a,b),(d,e)\in\{(1,0),(0,1),(0,0)\}.
\]

A homogeneous linear edge form is nonnegative throughout the domain if and only if its values at all nine vertices are nonnegative. The implementation uses this exact integer test. A nonzero form passing it is strictly positive in the relative interior, although it may vanish on boundary faces.

Every reduced core has eight vertices and weighted degree \(4r\). The first source graph has fourteen independent-pair orbits under its automorphism group; the target graph has four. Target matching permits both permutations within each parameter triple and exchange of the two triples, giving all 72 domain automorphisms of this form. After exact weighted isomorphism, these choices give 117 target parameter cores.

Using only source orbit representatives does not discard a case: a source graph automorphism acts on the two removed vertices and on their opposite-pair matchings by precisely such a block exchange and within-block permutations. The move class is equivariant under those changes of variables, and they are all permitted at the target.

## Move class

The search retains only forms with integer coefficients in the five coordinates and applies the following moves:

* A whole triangle with nonzero edge forms \(\beta_{12},\beta_{13},\beta_{23}\), summing to \(2r\), can be replaced by a new three-star. Its spoke at vertex \(i\) is \(2r-\beta_{jl}\). No residual triangle bundle is retained.
* A compensated twist can act on a union of components on one side of a four-vertex separator. All resulting edge forms must pass the nine-corner nonnegativity test.
* A support-degree-three star can be contracted when its three complementary triangle forms are nonnegative on the whole product domain. Existing triangle edges are retained and their forms are added to the new ones.

The vertex cap is ten. A lower cutoff of four was supplied to the implementation, but no state with fewer than eight vertices was reached, so that cutoff never prevented a move.

Every star insertion multiplies the Martin value by

\[
\frac{\prod_i \alpha_i!}{\prod_{i<j}\beta_{ij}!},
\]

and contraction uses the inverse ratio. The state key includes the exact signed multiset of factorial arguments, as well as the weighted graph. A target requires the potential to be exactly one. In fact, no target graph was encountered even with a nontrivial potential.

The compensated-twist generator examines every component-side split, up to replacing that side by its complement, and all three double transpositions. Its half-sum shifts remain integral: the total boundary degree of an interior side equals \(4r\) times its vertex count minus twice its internal edge sum, so every coefficient of that total is even.

## Exhausted closure

| Quantity | Count |
| --- | --- |
| Initial source independent-pair cores | 14 |
| Target cores including allowed parameter changes | 117 |
| Reachable states | 3,593 |
| Eight-vertex states | 23 |
| Nine-vertex states | 482 |
| Ten-vertex states | 3,088 |
| Generated compensated twists | 17,245 |
| Generated whole-triangle insertions | 1,182 |
| Generated safe contractions | 4,589 |
| Remaining queue | 0 |
| Target hit, with any potential | 0 |

The generated-move counts include moves returning to a state already present. The state limit of 15,000 and runtime limit of 180 seconds were both inactive.

## Edge-form obstruction

The eight-vertex part has a particularly simple separation from the target:

* Its 23 states have 19 distinct multisets of edge forms.
* The 117 target cores have 81 distinct multisets of edge forms.
* These two multiset collections are disjoint.

Thus the lower-state obstruction is visible before inspecting which vertices carry the edge forms or requiring a zero factorial counter.

Seventeen of the 23 lower states already belong to the twist-only closure of the fourteen source seeds. The other six arise through star moves. They all have the same factorial potential

\[
F(a,b,c)
=
\frac{(r-a)!\,(r-b)!\,(r+a+b)!}
{c!\,(r+a)!\,(r+b)!},
\qquad c=r-a-b.
\]

This factor depends only on the first transition block. The six state indices in the retained closure are \(54,60,76,82,145,158\), originating from removed pairs \(\{1,6\}\), \(\{1,8\}\), and \(\{1,10\}\). They provide explicit lower graphs outside the twist-only component, but none has even the edge-form multiset of a target.

## Reproduction and retained state

The implementation is [double_transition_star.py](double_transition_star.py). Its independent-pair source and target labels use the existing version-locked ancillary graph data through the existing graph-loading helper. It changes no earlier search script.

Run the bounded closure with:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_star.py --seconds 180 --limit 15000 --maximum 10 --minimum 4 --tag initial

Run the lower-state extraction on the saved closure with:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/double_transition_star.py --tag initial --analyze-existing

The [complete compressed closure](double-transition-star-initial.json.gz) contains each graph's five-coordinate edge forms, factorial counter, source pair, parent, and move. The [summary](double-transition-star-initial-summary.json) records the exhausted queue and move counts. The separate [obstruction record](double-transition-star-initial-obstruction.json) records the disjoint edge-form collections and six nontrivial lower potentials.

This is a finite exact exclusion for the stated move grammar. Whole-triangle insertion is a restriction: reversing a contraction in the presence of existing triangle edges can require a partial insertion, which this search does not admit. Therefore the result must not be described as exclusion of the unrestricted star–triangle equivalence class.

## Separate duality extension

A subsequent [static planar-duality scan](double-transition-duality.md) is outside this move grammar. It constructs 29 distinct outputs with at most ten vertices, including a new globally nonnegative ten-vertex graph and a new signed eight-vertex graph with period-gamma counter zero. Neither is a direct target. The authorized no-insertion continuation from the latter graph exhausts in two states; an exact parameter-span obstruction then excludes every inherited-form chain from it. The positive ten-vertex output receives one bounded reduction extension, stopping at ten thousand new states with an incomplete queue retained. Larger eligible dual completions remain unexpanded.
