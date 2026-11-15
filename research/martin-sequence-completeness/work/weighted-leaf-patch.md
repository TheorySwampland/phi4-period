# Leaf-compensated reflection on the initial exceptional cores

Research date: 2026-11-15. This note records the new leaf-compensated operation on the qualified initial-core patches from [the weighted five-twist census](weighted-five-patch.md). It retains the exact gamma multiplier and tests actual completed-cut convergence, allowing signed completion and exterior exponents. No nontrivial output core or \(31/35\) connection is found. The structural explanation is recorded separately in [leaf reflection structure](leaf-reflection-structure.md). These exploration results await independent review.

## Operation and domain

Use \(h=D/2=2r\), \(r=a+b+c\), and cyclic patch terminals \(x_0,x_1,x_2,x_3\). Their outer dual exponent degrees are

\[
q_i=\sum_{e\in A_i}(h-\omega_e).
\]

For the reflection exchanging \(x_0,x_2\), require both terminals to be leaves of the patch and require the symbolic equality

\[
q_0-q_1+q_2-q_3=0.
\tag{1}
\]

Let their original leaf exponents be \(w_0,w_2\), and put \(\delta=q_0-q_1\). After reflecting the patch, the new exponents at those terminals are

\[
w'_0=w_2-\delta,\qquad
w'_2=w_0+\delta.
\tag{2}
\]

The [boundary derivation](weighted-five-twist-boundary.md) obtains the multiplier

\[
C=
\frac{\kappa(w'_0)\kappa(w'_2)}
{\kappa(w_0)\kappa(w_2)},\qquad
\kappa(w)=\frac{\Gamma(h-w)}{\Gamma(w)}.
\tag{3}
\]

The other diagonal follows by cyclic relabeling. The script represents (3) as a signed multiset of gamma arguments:

\[
\frac{
\Gamma(h-w'_0)\Gamma(h-w'_2)\Gamma(w_0)\Gamma(w_2)}
{\Gamma(w'_0)\Gamma(w'_2)\Gamma(h-w_0)\Gamma(h-w_2)}.
\]

No multiplier is dropped. Completion is restored at every finite vertex \(v\) by

\[
\omega'_{\infty v}=4r-\deg_{H'}(v).
\]

The finite-edge exponent total is unchanged, so the completed degree at \(\infty\) is also \(4r\).

The local Fourier domain requires

\[
0<\Re w_0,\Re w_2,\Re w'_0,\Re w'_2<2r.
\tag{4}
\]

The completed endpoint must also satisfy every strict cut inequality

\[
\sum_{e\in\delta S}\Re\omega_e>4r
\qquad(2\leq|S|\leq |V|-2).
\tag{5}
\]

These are imposed by exact rational polygon clipping on \(a+b+c=1\), together with \(a,b,c>0\). The algorithm does not impose nonnegativity on completion spokes or exterior edges. Thus a signed exponent is rejected only if it causes failure of the stated analytic requirements, not merely because of its sign.

## Patch scope

The initial patches are connected component-side insertions after choosing a completion vertex, with four cofacial terminals and no initially assigned terminal-to-terminal edges. All their internal faces satisfy the weighted Fourier face equation as a linear identity in independent \(a,b,c\). Every planar rotation system and outer terminal-corner choice is considered.

The preceding census allowed adjacent outer-boundary chord allocations. None can coexist with the current leaf condition: every side of a four-terminal cycle touches exactly one member of either opposite terminal pair. Adding any nonzero adjacent chord therefore adds a second neighbor to at least one of the two reflected terminals. This obstruction also applies when the chord is paid for by a signed exterior numerator. Consequently the leaf census needs no nonempty chord masks.

The underlying qualified patch shapes are:

| Patch shape | \(K_{31,3}\) | \(K_{35,1}\) |
| --- | --- | --- |
| One-interior four-star | 30 | 40 |
| Two-interior binary tree | 3 | 6 |
| One quadrilateral with two leaf tails | 9 | 0 |
| Two triangles with two leaf tails | 1 | 4 |

These counts are placements, before planar embeddings and diagonal choices are counted.

## Exact result

The [script](weighted_leaf_patch.py) evaluates only the new operation, without recomputing a Martin term or rerunning the previous strict-balance reflections. Its [compressed result](weighted-leaf-patch.json.gz) retains every accepted labeled move with its signed gamma counter, local Fourier forms, normalized strict domain inequalities, rational feasible polygon, and interior witness. Distinct output graph/gamma classes are stored separately.

| Quantity | \(K_{31,3}\) | \(K_{35,1}\) |
| --- | --- | --- |
| Qualified patch placements | 43 | 50 |
| Balanced planar embeddings | 212 | 272 |
| Diagonals with both terminals leaves | 404 | 536 |
| Rejected by nonzero alternating imbalance (1) | 26 | 56 |
| Convergent leaf-compensated moves | 378 | 480 |
| Accepted moves with \(\delta\ne0\) | 108 | 216 |
| Accepted moves identical as labeled weighted graphs | 360 | 480 |
| Accepted moves isomorphic to their starting core | 378 | 480 |
| Accepted moves with nontrivial gamma multiplier | 0 | 0 |
| Distinct output graph/gamma classes | 1 | 1 |

All accepted moves have the empty signed gamma counter, so \(C=1\). No output matches the other target core under any permutation of \(a,b,c\). These outputs provide no new graph/gamma data to the Barnes-compatible target matcher.

The nonzero values of \(\delta\) occur in plain four-stars. For such a star,

\[
q_i=2h-w_i-w_{i+1},
\qquad \delta=w_2-w_0,
\]

so (2) simply restores the original two leaf exponents after their temporary exchange. These 360 and 480 moves leave the labeled graph unchanged. The remaining 18 accepted moves on \(K_{31,3}\) come from the uniform quadrilateral patches and are internal-vertex relabelings.

The rejected candidates are exactly the binary-tree and two-triangle shapes. This agrees with the [structural obstruction](leaf-reflection-structure.md), rather than relying on a finite sample of parameter values.

## Continuation

The structural formulas identify a potential activation pattern after other graph moves. A weighted square with arm exponents \(p,q,s,t\) can satisfy (1) when

\[
p+s=q+t=h.
\]

It then transfers the two leaf exponents by \(p-q\) and \(q-p\), with multiplier (3). A two-triangle patch with central exponent \(z\) instead requires equal arm columns, together with \(z+p+q=h\). These conditions fail nontrivially on the initial cores.

On a common convergent domain, the weighted-square operation factors into two four-star reflections and an internal relabeling. The two-triangle version first inserts a star, applies that square operation, and contracts it. Thus these are useful compressed patterns; they do not introduce an additional algebraic generator beyond the existing signed four-star and star–triangle moves in that domain.

No orbit expansion was performed. Larger patches, boundary diagonals, other planar allocations, and leaf moves after prior graph transformations remain outside this initial census.

Run:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/weighted_leaf_patch.py
