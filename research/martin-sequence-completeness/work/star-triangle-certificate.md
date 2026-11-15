# Star–triangle certificate for the exceptional Martin identity

Research date: 2026-11-15. This note gives an explicit all-parameter certificate for

\[
M(P_{8,30}^{[r]})=M(P_{8,36}^{[r]})\qquad(r\geq1).
\tag{1}
\]

The combinatorial argument uses only the Martin recursion and the balanced-twist theorem from the supplied [Panzer–Yeats source](../input/arxiv-2304.05299v2/source/main.tex), respectively the statements labeled def:Martin-intro and prop:twist. It does not use period recovery, numerical integration, or any finite-prefix inference. Together with the separately proposed [recovery theorem](recovery.md), (1) implies the corresponding equality of periods. **Continuation:** the [direct weighted-integral proof](star-triangle-period.md) now obtains that period equality and the full positive Mellin-family equality from the same certificate, independently of recovery. These are exploration results pending independent review; novelty has not been established. The general completeness conjecture and the other exceptional pair remain unresolved.

## Local identity

Let \(\Delta\) be a loopless \(2k\)-regular multigraph with at least four vertices. Select triangle edge bundles of multiplicities \(\beta_{12},\beta_{13},\beta_{23}\geq0\) with

\[
\beta_{12}+\beta_{13}+\beta_{23}=k.
\]

The selected bundles may be proper sub-bundles of the edges present. Remove them and insert a new vertex \(o\), connected to the three triangle vertices by

\[
\alpha_1=k-\beta_{23},\qquad
\alpha_2=k-\beta_{13},\qquad
\alpha_3=k-\beta_{12}.
\]

The resulting graph \(Y\) is again \(2k\)-regular. Its Martin invariant is

\[
M(Y)=
\frac{\alpha_1!\alpha_2!\alpha_3!}
{\beta_{12}!\beta_{13}!\beta_{23}!}\,M(\Delta).
\tag{2}
\]

**Proof.** Expand the Martin recursion at \(o\). Any pairing of two half-edges ending at the same neighbor creates a self-loop and contributes zero. The unique loopless transition multiplicities solve

\[
d_{12}+d_{13}=\alpha_1,\quad
d_{12}+d_{23}=\alpha_2,\quad
d_{13}+d_{23}=\alpha_3,
\]

and are \(d_{ij}=\beta_{ij}\). The number of labeled half-edge pairings with these multiplicities is \(\prod_i\alpha_i!/\prod_{i<j}\beta_{ij}!\). Every surviving transition reconstructs \(\Delta\). This proves (2), including zero multiplicities under \(0!=1\). ∎

The reverse operation contracts a vertex with exactly these three incident bundles and multiplies the invariant by the reciprocal factor. All intermediate graphs in the certificate below have nine or ten vertices, so neither operation encounters the exceptional three-vertex normalization.

## Compensated twist

For an ordered four-vertex separator \(B=(i,j,k,l)\), choose an interior side \(A\). Write \(d_i,d_j,d_k,d_l\) for the multiplicities from the separator vertices into \(A\). Exchange the attachments from \(A\) by \((ij)(kl)\), and adjust the separator bundles by

\[
\delta_{ik}=t,\quad\delta_{jl}=-t,\quad
\delta_{il}=w,\quad\delta_{jk}=-w,
\]

where

\[
t=\frac{d_i-d_j+d_k-d_l}{2},\qquad
w=\frac{d_i-d_j-d_k+d_l}{2}.
\tag{3}
\]

If all resulting multiplicities are nonnegative, the operation preserves \(M\). Indeed, allocate \(t\) copies of \(jl\) to \(A\) when \(t\geq0\), or \(-t\) copies of \(ik\) when \(t<0\). Allocate \(w\) copies of \(jk\) when \(w\geq0\), or \(-w\) copies of \(il\) when \(w<0\). The resulting side degrees satisfy the balanced-twist conditions. Twisting those allocated edges gives exactly (3). This is the source theorem applied at each integer parameter specialization; the signs need not be constant on the parameter cone. The earlier [weighted-symmetry note](weighted-symmetry.md) develops this operation.

## Transition core

For a simple four-regular graph \(G\), remove a vertex \(u\) with sorted neighbors \(i<j<k<l\). Give every surviving old edge multiplicity \(r=a+b+c\). Add multiplicity \(a\) on \(ij,kl\), \(b\) on \(ik,jl\), and \(c\) on \(il,jk\). Denote this \(4r\)-regular graph by \(K_{G,u}(a,b,c)\).

The Martin recursion gives

\[
M(G^{[r]})=(r!)^4
\sum_{\substack{a,b,c\geq0\\a+b+c=r}}
\frac{M(K_{G,u}(a,b,c))}{(a!b!c!)^2}.
\tag{4}
\]

The denominator and summation region are invariant under every permutation of \(a,b,c\).

The original completed graph labels are those of the version-locked author table, whose edge lists and SHA-256 digest are included in [the compact certificate](star-triangle-certificate.json). For a readable identification, the edge sets are

\[
\begin{aligned}
E(G_{30})=\{&
12,13,14,15,23,24,(2,10),36,38,47,49,56,57,58,67,69,\\
&(7,10),89,(8,10),(9,10)\},\\
E(G_{36})=\{&
12,13,14,15,23,26,28,37,39,45,46,47,58,(5,10),69,\\
&(6,10),78,79,(8,10),(9,10)\}.
\end{aligned}
\]

Here \(ij\) denotes the undirected edge \(\{i,j\}\), with pairs involving vertex 10 written explicitly.

## First certificate

The stronger identity is

\[
M(K_{G_{30},3}(a,b,c))
=M(K_{G_{36},1}(a,c,b))
\qquad(a,b,c\in\mathbb Z_{\geq0},\ a+b+c\geq1).
\tag{5}
\]

Start at \(K_{G_{30},3}\) and set \(k=2r\). On the triangle \((1,2,8)\), the bundle multiplicities in the order \(12,18,28\) are

\[
\beta=(2a+b+c,\ c,\ b).
\]

Their sum is \(2r=k\). Replace this whole triangle by a star centered at the unused label 3. Its multiplicities in the order \(31,32,38\) are

\[
\alpha=(2a+b+2c,\ 2a+2b+c,\ b+c).
\]

This multiplies \(M\) by

\[
F(a,b,c)=
\frac{(2a+b+2c)!\,(2a+2b+c)!\,(b+c)!}
{(2a+b+c)!\,c!\,b!}.
\tag{6}
\]

Apply the following seven compensated twists in order. The entries \(B,A,t,w\) have exactly the meaning of (3).

| Step | Ordered separator \(B\) | Interior side \(A\) | \(t\) | \(w\) |
| --- | --- | --- | --- | --- |
| 1 | \((3,5,4,6)\) | \(\{1\}\) | \(a+c\) | \(0\) |
| 2 | \((1,7,6,8)\) | \(\{2,3,4,9,10\}\) | \(-r\) | \(b\) |
| 3 | \((2,7,4,6)\) | \(\{1,5,8,9,10\}\) | \(-a-b\) | \(0\) |
| 4 | \((1,4,3,8)\) | \(\{2,5\}\) | \(a\) | \(a+c\) |
| 5 | \((1,7,3,9)\) | \(\{2,4,5,8,10\}\) | \(0\) | \(r\) |
| 6 | \((1,7,3,5)\) | \(\{2,6,8,9\}\) | \(-a\) | \(0\) |
| 7 | \((1,7,2,5)\) | \(\{3,4,6,9,10\}\) | \(-c\) | \(0\) |

After these twists, vertex 2 has only the neighbors \(4,6,8\), with incident multiplicities

\[
(2a+b+2c,\ b+c,\ 2a+2b+c).
\]

Contract this star. It creates triangle bundles on \(46,48,68\) of multiplicities

\[
(c,\ 2a+b+c,\ b).
\]

The contraction multiplies \(M\) by \(F^{-1}\). The final graph is exactly \(K_{G_{36},1}(a,c,b)\) under the relabeling

\[
\begin{array}{c|rrrrrrrrr}
\text{final label}&1&3&4&5&6&7&8&9&10\\
\hline
\text{target label}&8&9&3&6&5&4&2&10&7.
\end{array}
\]

All intermediate edge multiplicities have nonnegative coefficient triples in \(a,b,c\), every vertex has degree \(4(a+b+c)\), and each listed side has no edge to the opposite interior. Thus every step is valid on the entire nonnegative integer parameter cone, including its boundary. The compact JSON records the complete edge list after every step, and [the replay script](star_triangle_certificate.py) checks these properties and the final relabeling directly. Equations (2) and (3), followed by cancellation of (6), prove (5).

Substituting (5) into (4), then exchanging \(b\) and \(c\) in the summation, proves (1).

## Second certificate

A different deletion gives the additional all-parameter identity

\[
M(K_{G_{30},5}(a,b,c))
=M(K_{G_{36},2}(c,a,b)).
\tag{7}
\]

It uses one star insertion on \((6,7,8)\), six compensated twists, and one star contraction. Its inserted triangle weights are \((a+b+2c,b,a)\); the star weights are \((a+2b+2c,2a+b+2c,a+b)\). The contraction has the same multisets of triangle and star weights, so its factorial factor cancels too. The full chain and final vertex map are included as the second case of the same compact certificate. This provides a second proof of (1), though it is not an independently commissioned review.

## Reproduction and scope

Replay the compact certificate with no optional package dependency:

    uv run python research/martin-sequence-completeness/work/star_triangle_certificate.py

The successful readback checks both all-parameter identities, the 9- and 8-move chain lengths, the source graph definitions, all intermediate degrees, all separator conditions, every edge form, the exact factorial cancellations, and both final isomorphisms. The two source graph labels are linked to the locked table by its digest. The replay is finite symbolic arithmetic; it does not sample parameter values.

The search code [star_triangle_orbit.py](star_triangle_orbit.py) found the certificates after 352 and 1,725 canonical weighted states. Although the search allowed eleven vertices, both extracted chains use at most ten. The older first-transition twist exclusion remains correct: it kept the vertex set fixed. Star insertion leaves that restricted class and creates separators on which further twists act. No earlier exclusion needs to be withdrawn.

Targeted tests before discovery are retained in [pointwise-core-2-1-0.json](pointwise-core-2-1-0.json) and [pointwise-core-3-2-1-first.json](pointwise-core-3-2-1-first.json). They motivated an all-parameter identity but are not evidence needed for this proof.

For \(P_{8,31}/P_{8,35}\), the whole-triangle search exhausts 6, 36, and 227 states with maximum vertex counts 10, 11, and 12, respectively, without a match. At maximum 13 it reaches the 10,000-state cap with 321 states still queued; this is not an exhaustive exclusion. Allowing proper triangle sub-bundles and contraction down to four vertices exhausts 52 states at maximum 10 and 1,954 at maximum 11, again without a match. These results concern only the specified move class and parameter presentation. The second pair, and especially numerical-period rigidity in the general graph class, remain open targets.

The search archive is indexed in [star-triangle-search.json](star-triangle-search.json); the large orbit records are compressed. A bidirectional partial-triangle search at maximum 12 first stops at 15,002 states, then resumes to 62,820 states before its 120-second continuation limit. Its two queues still contain 28,448 and 25,457 states, respectively, and no meeting certificate is found. The [saved continuation](star-triangle-bridge-0-12-100000.json.gz) retains all states and FIFO progress, so the search can resume without repeating the explored portion. The [bridge script](star_triangle_bridge.py) supports this directly.

Allowing one selected triangle bundle to be identically zero gives a valid additional move, provided the replacement star still has three nonzero symbolic bundles. At maximum 10 the enlarged core search exhausts 69 states without a match. The bounded exclusions above do not include this extra move unless stated explicitly.

The [sparse-index criterion](sequence-rigidity.md) also permits a direct search on the complete duplicated graphs with rational weights. Two homogeneous searches start from \(G_{31}^{[qr]}\) and \(G_{35}^{[qr]}\), use multiplicities that are integer multiples of the free parameter \(r\), and track every factorial factor symbolically. At \(q=2\) and \(q=3\), with maximum 12 vertices, one side's queue exhausts without a certificate. The combined searches contain 477 and 1,517 states, respectively. These searches find no certificate with the stated denominator and vertex bound. They operate on a free duplication parameter, rather than only the numerical indices 2 and 3, and do not disprove the exceptional identity.

A later continuation of the partial-triangle core search reaches 93,069 combined states, with 64,621 processed, and exhausts the right queue without a certificate; 28,448 left-side states remain unprocessed. The [terminal saved frontier](star-triangle-bridge-0-12-200000.json.gz) records this result. The \(q=2\) direct completed-graph search at maximum 13 vertices instead stops at its 240-second limit with 19,881 states and queues of 5,401 and 3,105; [its saved state](star-triangle-rational-31-35-q2-max13.json.gz) remains resumable. The subsequent [reflection route](four-star-reflection.md) introduces a compressed local move and a structural activation criterion, rather than only enlarging these bounds.
