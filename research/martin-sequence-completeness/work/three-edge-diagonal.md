# Three edge diagonal certificate

Research date: 2026-11-15. Status: proposed proof, pending independent review. For graph polynomials, equality of a three-edge partial-diagonal sequence is equivalent to equality of four antipodal coefficient products, and its first four polynomial terms suffice to certify it. The certificate's application to either exceptional eight-loop pair is excluded by an exact necessary specialization. It does not prove or refute either exceptional identity.

## Trilinear coefficient

Let

\[
P(x,y,z)=\sum_{v\in\{0,1\}^3}c_v\,x^{v_1}y^{v_2}z^{v_3}
\]

over a characteristic-zero coefficient ring. Form the four antipodal products

\[
A_{\{v,\bar v\}}=c_vc_{\bar v},
\qquad \bar v=(1,1,1)-v,
\]

and the two parity products

\[
U=c_{000}c_{011}c_{101}c_{110},\qquad
V=c_{111}c_{100}c_{010}c_{001}.
\]

Write \(A_1,\ldots,A_4\) for the antipodal products in any order, and \(S=U+V\). Notice \(UV=A_1A_2A_3A_4\).

**Proposition.** For every nonnegative integer \(r\),

\[
\begin{aligned}
[x^ry^rz^r]P^{2r}
=(2r)!\Bigg(&
\sum_{\substack{n_1+\cdots+n_4=r\\n_i\geq0}}
\prod_{i=1}^4\frac{A_i^{n_i}}{(n_i!)^2}\\
&+\sum_{t=1}^{\lfloor r/2\rfloor}(U^t+V^t)
\sum_{\substack{n_1+\cdots+n_4=r-2t\\n_i\geq0}}
\prod_{i=1}^4\frac{A_i^{n_i}}{n_i!(n_i+t)!}
\Bigg).
\tag{1}
\end{aligned}
\]

**Proof.** A monomial in the expansion is specified by nonnegative multiplicities \(m_v\) of the eight coefficient terms, with \(\sum_vm_v=2r\). The three diagonal conditions say

\[
\sum_v m_v(2v-\mathbf1)=0.
\]

Orient each antipodal pair from its even-parity vertex to its odd-parity vertex. The four even-parity sign vectors have rank three and sum to zero. Hence the differences between the multiplicities at the two ends of the four pairs must all equal one common integer \(t\).

For \(t=0\), both multiplicities in pair \(i\) equal \(n_i\), with \(\sum n_i=r\). For \(t>0\), the even multiplicity is \(n_i+t\), the odd multiplicity is \(n_i\), and \(\sum n_i=r-2t\). This contributes \(U^t\prod A_i^{n_i}\). Negative \(t\) gives the same factorial denominator and the factor \(V^{|t|}\). The multinomial coefficient for each pattern is \((2r)!\) divided by the eight multiplicity factorials. Summing these disjoint cases proves (1). ∎

Since

\[
U^t+V^t=S(U^{t-1}+V^{t-1})
-(A_1A_2A_3A_4)(U^{t-2}+V^{t-2}),
\]

the entire sequence in (1) is determined by the unordered four antipodal products and \(S\). No separate choice between \(U\) and \(V\) is needed.

## Principal minor relation

For a graph polynomial, the eight coefficients satisfy the Cayley hyperdeterminant relation

\[
e_1(A)^2-4e_2(A)+4S=0,
\qquad S=e_2(A)-\frac14e_1(A)^2,
\tag{2}
\]

where \(e_j(A)\) are the elementary symmetric functions of the four antipodal products.

Here is a direct derivation. Use the symmetric determinant representation from [the Dodgson-ratio note](dodgson-ratio.md). If the selected edge columns are \(u_1,u_2,u_3\), write

\[
\Psi=\det\!\left(N+\sum_{i=1}^3 x_i u_i u_i^T\right).
\]

Over the rational function field where \(N\) is invertible, set \(d=\det N\) and \(K_{ij}=u_i^TN^{-1}u_j\). The determinant lemma gives \(c_S=d\det K_{S,S}\), including \(c_{\varnothing}=d\). For

\[
K=\begin{pmatrix}p&u&v\\u&q&w\\v&w&t\end{pmatrix},
\]

the normalized coefficient list, in binary order, is

\[
1,\ p,\ q,\ pq-u^2,\ t,\ pt-v^2,\ qt-w^2,\
pqt+2uvw-pw^2-qv^2-tu^2.
\]

Substitution into \(e_1^2-4e_2+4S\) gives zero by polynomial expansion. The expression is homogeneous of degree four in the coefficients, so the common factor \(d\) does not affect the vanishing. This proves the relation when \(N\) is invertible; replacing \(N\) by \(N+\epsilon I\) and then setting \(\epsilon=0\) extends the polynomial identity to singular backgrounds and zero coefficients.

The [exact algebra calculation](three_edge_algebra.py) retains this six-variable expansion and the resulting formulas in [three-edge-algebra.json](three-edge-algebra.json).

## Complete graph certificate

For a graph polynomial \(\Psi_H\), choose three edges and expand in their variables as \(P\). The coefficients \(c_v\) are polynomials in the remaining edges. If two decompletions of the same size have, under one relabeling of their remaining edge variables,

\[
\{A_{1,1},A_{1,2},A_{1,3},A_{1,4}\}
=\{A_{2,1},A_{2,2},A_{2,3},A_{2,4}\},
\tag{3}
\]

then (2) also identifies \(S\), and (1) makes their three-edge diagonal polynomials equal for every \(r\). Taking the remaining diagonal coefficients and using the common Panzer–Yeats factorial normalization proves equality of all raw Martin terms.

There is also a converse for the **partial** diagonal. Put \(D_r=[x^ry^rz^r]P^{2r}\). Formula (1), followed by (2), gives

\[
\begin{aligned}
D_1&=2e_1,\\
D_2&=36e_2,\\
D_3&=-70e_1^3+480e_1e_2+240e_3,\\
D_4&=-\frac{1225}{2}e_1^4+2100e_1^2e_2
+6300e_2^2+4200e_1e_3+4200e_4.
\end{aligned}
\tag{4}
\]

These equations recover \(e_1,e_2,e_3,e_4\) successively from \(D_1,D_2,D_3,D_4\). The monic quartic with those elementary coefficients recovers the antipodal products as a multiset over the fraction field. Therefore the following are equivalent under a fixed background edge relabeling:

* The four antipodal products agree as a multiset.
* The first four partial-diagonal polynomials agree.
* Every partial-diagonal polynomial agrees.

This is a finite polynomial certificate. It is **not** a claim that four full Martin values suffice. Taking the remaining diagonal can erase differences between partial-diagonal polynomials, so the original exceptional sequences can agree even when this certificate fails.

## Exceptional pair test

The [script](three_edge_probe.py) tests the necessary consequence of (2) obtained by setting all remaining edge variables to one. At that point \(c_v\) is the exact number of spanning trees whose edge complements have pattern \(v\) on the selected triple.

All spanning trees are enumerated as acyclic subsets of size \(|V(H)|-1\). Their edge masks give the eight integer coefficient counts for every triple. Isomorphic decompletions are removed before the search; this loses no possibility because every triple is examined in each retained representative.

| Completed graph | Nonisomorphic decompletions | Selected triples per decompletion | Total marked cases |
| --- | --- | --- | --- |
| \(P_{8,30}\) | 5 | 560 | 2800 |
| \(P_{8,31}\) | 7 | 560 | 3920 |
| \(P_{8,35}\) | 2 | 560 | 1120 |
| \(P_{8,36}\) | 2 | 560 | 1120 |

For both pairs \(30,36\) and \(31,35\), the sets of fingerprints

\[
\bigl(\operatorname{sort}(A_1,A_2,A_3,A_4),S\bigr)
\]

are disjoint; \(S\) is determined by the other entries through (2). The implementation checks (2) exactly in all 8,960 marked cases and stores the four-product fingerprint. Therefore no choices of decompletion, three marked edges, and a permutation of the remaining edges make the three-edge partial-diagonal sequences identical. This is an exact exclusion of the stated strategy; it does not rely on a finite Martin prefix or numerical period estimates.

The [result file](three-edge-probe.json) records the chosen decompletion representatives, their spanning-tree counts, case counts, and zero candidate intersections. Reproduce it with:

    uv run --with networkx --with numpy research/martin-sequence-completeness/work/three_edge_probe.py

The symbolic identities in (2) and (4) are reproduced by:

    uv run --with sympy research/martin-sequence-completeness/work/three_edge_algebra.py

The two-edge analogue is developed in [the fishnet and mutation note](fishnet-symmetry.md). More general rational changes of the background variables, composites of mutations, and identities between sums of partial-diagonal polynomials are not excluded by the specialization used here.
