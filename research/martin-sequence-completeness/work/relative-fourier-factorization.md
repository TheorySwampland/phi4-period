# Factorization of the relative Fourier star

Research date: 2026-11-15. Every boundary allocation for the initial uniform singleton Fourier patch has an explicit boundary-preserving factorization. Three positive allocations require two star insertions, one safe four-star reflection, and one compensated twist; two positive allocations require one insertion, one reflection, and one twist; one positive allocation gives the unchanged star. These words use the minimum possible numbers of auxiliary vertices, respectively two, one, and zero. No original boundary vertex is integrated, contracted, or relabeled. Thus these local Fourier replacements introduce no additional generator beyond the existing moves. This does not assert that a previous bounded search explored the required words.

The word below was derived algebraically and checked by [a deterministic certificate](relative_fourier_factorization.py), with [the full edge and Gamma record](relative-fourier-factorization.json). No patch orbit was searched. The derivation awaits independent review.

## Source and target

Let \(p,q,s>0\), \(r=p+q+s\), \(h=2r\), and work in dimension \(D=4r\). The four marked boundary points are \(A,x_1,x_2,x_3\). The source has one integrated center \(u\), joined to every marked point with exponent \(r\).

The target has three integrated centers \(u,v,w\), with an exponent-\(r\) triangle, and spokes

\[
\begin{array}{c|cc}
\text{center}&\text{edge to }A&\text{edge to its marked point}\\\hline
u&p&\omega_{ux_1}=2r-p\\
v&q&\omega_{vx_2}=2r-q\\
w&s&\omega_{wx_3}=2r-s.
\end{array}
\]

The target also has boundary exponents

\[
\omega_{x_2x_3}=-p,\qquad
\omega_{x_1x_3}=-q,\qquad
\omega_{x_1x_2}=-s.
\tag{1}
\]

Any pre-existing six boundary-to-boundary powers can be added to both sides: they factor out of the integral and remain untouched as background data. Hence the construction does not assume an identity for any exterior graph.

## Forward word

Use the [positive star insertion with signed residual powers](signed-period-move.md#inverse-star-insertion-without-a-capacity-constraint), the [four-star reflection](four-star-reflection.md#reflection-identity) in its period convention, and the [compensated twist](signed-period-move.md#signed-compensated-twist).

**1. Insert \(v\) into the triangle \((u,x_2,x_3)\).** Select

\[
(\beta_{ux_2},\beta_{ux_3},\beta_{x_2x_3})=(r-p,r,p).
\]

Their sum is \(2r\). The new spokes are

\[
(\omega_{vu},\omega_{vx_2},\omega_{vx_3})=(2r-p,r,r+p).
\]

The old \(ux_3\) edge disappears, \(ux_2\) becomes \(p\), and the boundary edge \(x_2x_3\) becomes \(-p\).

**2. Reflect at \(u\) with pairing \((A,x_2)\mid(x_1,v)\).** In this order its old spokes are

\[
(r,p,r,2r-p),
\]

and the reflection shift is \(\delta=r-p\). The new spokes in the same order are

\[
(2r-p,r,p,r).
\]

The background changes are

\[
\omega_{Ax_2}=-(r-p),\qquad \omega_{x_1v}=r-p.
\]

The old and new spoke multisets agree, so this reflection has Gamma multiplier one.

**3. Insert \(w\) into \((v,x_1,x_3)\).** Select

\[
(\beta_{vx_1},\beta_{vx_3},\beta_{x_1x_3})=(s,r+p,q).
\]

Again the sum is \(2r\). The new spokes are

\[
(\omega_{wv},\omega_{wx_1},\omega_{wx_3})=(2r-q,r-p,2r-s).
\]

The edge \(vx_3\) disappears, \(vx_1\) becomes \(q\), and \(x_1x_3\) becomes \(-q\).

**4. Twist the two-center interior \(\{u,v\}\).** Its ordered separator is

\[
(A,x_1,x_2,w),
\]

and the double transposition is \((A\ x_1)(x_2\ w)\). This permutes attachments to the separator; it does not relabel any marked boundary point. The interior charges in this order are

\[
(2r-p,r-s,2r,2r-q).
\]

Consequently the compensated-twist shifts are

\[
t=r-p=q+s,\qquad z=s.
\]

They change the four separator edges by

\[
\Delta\omega_{Ax_2}=r-p,\quad
\Delta\omega_{x_1w}=-(r-p),\quad
\Delta\omega_{Aw}=s,\quad
\Delta\omega_{x_1x_2}=-s.
\]

The first two cancel existing edges. The latter two create the target \(A\)-spoke and the remaining boundary factor in (1). Directly swapping the interior attachments gives exactly the target \(r\)-triangle and its other five spokes. The certificate checks equality of the labeled edge lists, rather than equality only up to isomorphism.

## Gamma factor and reverse reduction

Write \(\kappa_r(L)=\Gamma(L)/\Gamma(2r-L)\). The first insertion has multiplier

\[
\kappa_r(p)\kappa_r(r-p).
\]

The second has multiplier

\[
\kappa_r(q)\kappa_r(s)\kappa_r(r+p)
=\frac{\kappa_r(q)\kappa_r(s)}{\kappa_r(r-p)}.
\]

Reflection and twist contribute one. Hence the exact pointwise identity is

\[
\boxed{\mathcal I_{\mathrm{target}}
=\kappa_r(p)\kappa_r(q)\kappa_r(s)\,
\mathcal I_{\mathrm{source}}.}
\tag{2}
\]

Choosing the distinguished parameter \(p=\ell_3\), with \(q=\ell_1\), \(s=\ell_2\), gives exactly the two formal insertion multisets \(\{\ell_3,r-\ell_3,r\}\) and \(\{\ell_1,\ell_2,r+\ell_3\}\). The scalar cancellation therefore has a concrete graph realization.

For direct inverse use, start at the target and perform the same twist on \(\{u,v\}\), now with shifts \(t=-(q+s)\), \(z=-s\). The vertex \(w\) becomes a three-star with spokes to \((x_3,v,x_1)\) equal to

\[
(2r-s,2r-q,q+s).
\]

Contract \(w\); the selected triangle multiset is \(\{q,s,r+p\}\). Reflect \(u\) in the same pairing as above, now with \(\delta=p-r\). This cancels \(Ax_2\) and \(x_1v\). The remaining \(v\)-star has spokes to \((u,x_2,x_3)\) equal to \((2r-p,r,r+p)\). Its contraction produces the original uniform star and cancels every residual boundary edge. The two contraction factors give the reciprocal of (2). The certificate explicitly reconstructs all four reverse steps and the final zero counter.

## Direct two-allocation word

For this section let \(p,q>0\) and \(r=p+q\). The allocation is \((p,q,0)\). The following direct word uses only positive star arguments; no zero-argument Gamma factor or limiting operation is needed.

Insert \(v\) into \((u,x_2,x_3)\) with selected exponents \((q,r,p)\). Its spokes to \((u,x_2,x_3)\) are \((r+q,r,r+p)\), while \(ux_2\) becomes \(p\), \(ux_3\) disappears, and \(x_2x_3\) becomes \(-p\).

Next reflect \(u\) in the pairing \((A,x_2)\mid(x_1,v)\). Its old spokes in this order are \((r,p,r,r+q)\), so the **forward** shift is

\[
\delta=2r-r-p=r-p=q.
\]

The new spokes are \((r+q,r,p,r)\). The reflection creates boundary exponent \(\omega_{Ax_2}=-q\) and edge \(\omega_{x_1v}=q\). At this stage the \(v\)-spokes to \((u,x_1,x_2,x_3)\) are \((r,q,r,r+p)\). The old and new \(u\)-spoke multisets agree, so the reflection factor is one. The negative shift \(p-r=-q\) belongs to the reverse reflection.

Finally twist the two-center interior \(\{u,v\}\) at ordered boundary \((A,x_1,x_2,x_3)\), using \((A\ x_1)(x_2\ x_3)\). Its boundary charges are \((r+q,r,2r,r+p)\), giving shifts \((t,z)=(q,0)\). This cancels \(Ax_2\), creates \(x_1x_3=-q\), and leaves exactly

\[
\omega_{uv}=\omega_{ux_3}=\omega_{vx_3}=r,
\qquad
(\omega_{uA},\omega_{ux_1},\omega_{vA},\omega_{vx_2})
=(p,r+q,q,r+p),
\]

with boundary exponents \(x_2x_3=-p\), \(x_1x_3=-q\). Thus \(x_3\) is the unexpanded corner of the relative-dual triangle, and the four original boundary points remain fixed.

The insertion contributes \(\kappa_r(p)\kappa_r(q)\); reflection and twist contribute one. Hence

\[
\mathcal I_{\mathrm{two\ allocations}}
=B_r(p)\,\mathcal I_{\mathrm{uniform\ star}},
\qquad B_r(p)=\kappa_r(p)\kappa_r(r-p).
\]

All arguments \(p,q,r,r+p,r+q\) lie in \((0,2r)\). Signed powers again occur only between the original marked boundary points. The [separate deterministic replay](relative_fourier_factorization_q2.py) and [its record](relative-fourier-factorization-q2.json) check this three-move word without rewriting the three-allocation certificate or any inverse-pass archive.

## Allocation count and minimal size

For one positive allocation, its value is \(r\). The relative dual's boundary triangle edge of exponent \(r\) cancels the exterior correction \(-r\), leaving the same uniform four-star with its center renamed. Its multiplier is \(\kappa_r(r)=1\).

Consequently every nonempty allocation support of the initial uniform-star patch is explicitly factored:

| Positive allocations \(m\) | Word | New auxiliary vertices | Maximum patch vertices |
| --- | --- | ---: | ---: |
| 1 | Identity up to center renaming | 0 | 5 |
| 2 | Insert, reflect, twist | 1 | 6 |
| 3 | Insert, reflect, insert, twist | 2 | 7 |

The output has \(m\) integrated vertices and the source has one. Since only insertion adds a vertex in this move set, at least \(m-1\) insertions are necessary. Each displayed word achieves this bound with no forward contraction, and never exceeds its endpoint vertex count. This proves minimal auxiliary count, without classifying all shortest words.

## Boundary and convergence condition

Every original boundary vertex remains unintegrated throughout. In the three-allocation word, the first and second insertions integrate only their new centers; reflection integrates only \(u\); the twist acts on the kernel with only \(u,v\) integrated and \(w\) held as a separator point. Subsequent integration over \(w\) is justified by convergence and positive Fubini. All nonzero edges incident to any integrated center remain positive in this word. Signed powers occur only between the original marked boundary points, so even the twist meets the earlier positive-local-patch restriction.

All selected insertion and reflection arguments lie strictly between zero and \(2r\). The certificate also checks exact local collision power counts. For every set \(T\) of integrated vertices, it verifies

\[
\begin{aligned}
\omega(E(T))&<2r(|T|-1) &&(|T|\geq2),\\
\omega(E(T))+\sum_{v\in T}\omega_{vb}&<2r|T|
&&\text{for each fixed boundary }b.
\end{aligned}
\]

All margins are nonzero coefficientwise nonnegative forms in \(p,q,s\), so these are full-cone inequalities. Internal degree \(4r\) and inversion identify the corresponding infinity conditions with boundary collisions. The same checks are made for the two-center twist kernel. No exterior identity is used in this convergence certificate.

The source has one internal vertex and the target has three. Within the move set where insertion adds one vertex, contraction removes one, and reflection/twist preserve vertex count, two insertions are the minimum possible. The displayed word attains that count without a forward contraction, and its maximum seven-vertex size equals the target size. This is a vertex-count minimality statement, not a classification of all shortest words.

## Static inverse-pattern consequence

The word proves a direct local reduction rule. If three support-degree-four vertices form an exponent-\(r\) triangle, share a neighbor \(A\), and have remaining distinct neighbors \(x_i\) with spoke exponents

\[
(\omega_{Av_i},\omega_{x_iv_i})=(\ell_i,2r-\ell_i),
\qquad \ell_i>0,\qquad \ell_1+\ell_2+\ell_3=r,
\]

replace them by one uniform \(r\)-star at \(A,x_1,x_2,x_3\), add \(\ell_i\) to the edge opposite \(x_i\), and multiply the period by \(\prod_i\kappa_r(\ell_i)^{-1}\). The exterior boundary exponents are arbitrary. This is an application of the proven local word, requiring no new move search.

One authorized static pass applied this rule to the saved [10,000-state meet](relative-fourier-meet.json.gz) and [12,746-state signed-interior extension](relative-fourier-signed-pass.json.gz), with no output expansion. Their coefficient forms are integers. Three full-cone-positive nonzero coefficient triples summing to \((1,1,1)\) must be the three coordinate vectors, so every eligible \(\{\ell_1,\ell_2,\ell_3\}\) is \(\{a,b,c\}\). Each inverse therefore cancels the symmetric seed Gamma counter exactly.

The [static script](relative_fourier_inverse.py) exhausted all 22,746 saved states in 0.92 seconds. It considered 768 exponent-\(r\) triangles with degree-four centers and accepted 270 inverse patterns. The reduced outputs give six nine-vertex graph classes, all represented among the two initial cores in their six parameter frames. There is no genuinely new reduced class, no opposite-initial-core hit, and no cross-source meet.

The [compressed record](relative-fourier-inverse.json.gz) retains input and proof digests, exact parent archive indices, seed frames, pattern exponents, output edges, and zero Gamma counters. The input archives were unchanged. No output was expanded, no previous cut table was rerun, and neither the 60-second cap nor an orbit continuation was needed.

Run the exact certificate with:

    uv run --with networkx research/martin-sequence-completeness/work/relative_fourier_factorization.py

The separate static inverse-pattern command is:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/relative_fourier_inverse.py

The direct two-allocation replay is separate:

    uv run --with networkx research/martin-sequence-completeness/work/relative_fourier_factorization_q2.py

The three-allocation proof JSON and the inverse-pass archives retain their original bytes and source hashes. Proof-note digests in the historical inverse-pass record identify the note version used for that pass, before this later two-allocation section was added.
