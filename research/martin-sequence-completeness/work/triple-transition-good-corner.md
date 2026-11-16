# Common good corners for three independent transitions

Research date: 2026-11-15. **All 25,920 triple-template/frame cases admit full-rank common good unit corners and a strictly convergent positive mixture. There are no failures.** This completes the finite common-corner geometry for the only shared independent-transition counts \(p=2,3\). No Martin value, higher index, or weighted-graph orbit is computed here.

## Template and corner convention

The parameters are three triples

\[
(a_i,b_i,c_i),\qquad a_i+b_i+c_i=r,\qquad i=1,2,3.
\]

Use the seven independent coordinates

\[
x=(r,a_1,b_1,a_2,b_2,a_3,b_3).
\]

A unit corner at \(r=1\) selects one of the three matchings in each block. Its cell is a triple in \(\{0,1,2\}^3\), where \(0,1,2\) mean \(a,b,c\), respectively. A corner is good when the resulting completed four-regular graph has minimum edge cut at least four; primitive connectivity is not required.

The 17 source independent triples reduce to ten graph-automorphism templates. The 16 target triples reduce to two. Relative parameter frames form \(S_3\wr S_3\), with \(3!\,6^3=1,296\) elements. This gives \(10\cdot2\cdot1,296=25,920\) template/frame cases.

The exact bad-corner lists and central margins are:

| Graph and removed triple | Bad cells | Minimum central cut excess |
| --- | --- | --- |
| \(31;\{1,6,7\}\) | \(011,100\) | 4 |
| \(31;\{1,6,8\}\) | none | 4 |
| \(31;\{1,9,10\}\) | \(122\) | 4 |
| \(31;\{3,4,5\}\) | \(000,001,002\) | 2 |
| \(31;\{3,5,9\}\) | \(022\) | 4 |
| \(31;\{3,5,10\}\) | \(022\) | 4 |
| \(31;\{4,5,9\}\) | \(000,011\) | 4 |
| \(31;\{4,6,7\}\) | \(000,011\) | 4 |
| \(31;\{5,9,10\}\) | \(000,111,222\) | 4 |
| \(31;\{6,7,8\}\) | \(000,111,222\) | 4 |
| \(35;\{1,6,8\}\) | none | 4 |
| \(35;\{2,4,7\}\) | \(000\) | 4 |

The central point is \(x=(3,1,1,1,1,1,1)\), where the completed degree is 12. “Cut excess” means cut weight minus 12 for a cut with at least two vertices on each side. Thus the minimum central nontrivial cut is 14 or 16, and every template has a strictly convergent center. This is an exact cut computation, not an assumption about three-vertex separators in the original graphs.

## Complete common-corner result

The target masks have only two parameter orbits: the full 27-corner mask and a mask missing one corner. The latter has 27 distinct positions of its missing corner. The computation caches those mask orbits and then caches exact rank certificates by the resulting common mask.

There are 180 distinct common masks:

| Good corners in the common mask | Number of distinct masks |
| --- | --- |
| 23 | 48 |
| 24 | 51 |
| 25 | 53 |
| 26 | 27 |
| 27 | 1 |

Every mask has rank seven in the displayed coordinates. The record gives a seven-point integer basis for each mask, with determinant \(1\) in 171 cases and \(-1\) in nine cases. Thus these are unimodular bases rather than merely floating-point rank estimates.

There is also a short structural explanation for full rank. A nonzero linear form on the parameter space either is constant and nonzero on all unit corners, or varies among the three choices of at least one block. In the latter case, after fixing the other two blocks, it can vanish at at most two of that block's three choices. It therefore vanishes on at most \(2\cdot3^2=18\) of the 27 corners. Any set of at least 19 corners spans the seven-dimensional homogeneous space. Every common mask here has at least 23.

The complete surviving geometry count is consequently 25,920, and the failure list is empty.

## Strict positive mixture

Fix a common mask \(S\), and let \(v_s\) be its corner points. For a nontrivial cut of either endpoint, its excess over \(4r\) is a linear form \(L(x)\) satisfying \(L(v_s)\geq0\) at every common good corner.

If all these values were zero, rank seven would make \(L\) identically zero. The strictly positive central margin computed above rules that out. Therefore every strictly positive mixture

\[
x=\sum_{s\in S}t_sv_s,\qquad t_s>0,
\]

has a strictly positive nontrivial cut excess on both endpoints. Because corner cut excesses are nonnegative even integers, one even has

\[
L(x)\geq2\min_{s\in S}t_s>0.
\]

Every nonzero supported edge form is also positive on this cone: its nonnegative unit-corner values cannot all vanish on a full-rank set. The image of the positive color cone is open in the seven-dimensional parameter space.

In particular the uniform average of the common corners is an explicit rational strictly convergent point. Every mask record stores its numerator and denominator, as well as the seven-point determinant certificate. Relative frames transport the target corner mask and its cut forms exactly, so the argument applies to every frame represented by that record.

## Gamma-theorem scope

The result supplies the good-unit-corner, full-rank, and strict-mixture geometry needed by [corner-mixture Gamma rigidity](corner-mixture-gamma-rigidity.md) for every shared triple template and relative frame. Combined with the [double-core geometry](double-transition-good-corner.md), it completes this finite endpoint application for \(p=2,3\).

The [unit-corner Martin obstruction](double-transition-corner-martin.md) already excludes standard gamma-one pointwise independent-transition identities for \(p\geq2\), under its stated all-dimensional transfer premise. The present calculation does not reopen that target. Its role is to extend the physical-constant multiplier rigidity application to the remaining triple families. Nonconstant prefactors, additive or parameter-integrated identities, and the original numerical period equality remain separate questions.

## Artifact

The [script](triple_transition_good_corner.py) performs one static calculation of the 324 unit-corner graphs, central cut margins, and finite parameter-mask action. It does not count spanning trees or explore a graph-move orbit.

    uv run --with networkx research/martin-sequence-completeness/work/triple_transition_good_corner.py

The [complete record](triple-transition-good-corner.json.gz) includes all template corner-cut witnesses, all 1,296 frame maps, grouped coverage of every case, all 180 rational mixture and determinant certificates, and an empty failure list. The [summary](triple-transition-good-corner-summary.json) records the terminal count and every template mask. The scan finished in about 0.071 seconds, well below its single 60-second bound. No further calculation was performed.
