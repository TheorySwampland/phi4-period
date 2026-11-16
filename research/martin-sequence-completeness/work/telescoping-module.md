# Polynomial certificate for the exceptional Martin identity

Research date: 2026-11-15. This exploration replaces an unrestricted search among weighted graphs by a fixed polynomial differential-operator certificate problem. The module construction does not itself prove an exceptional all-index identity. The two \(30/36\) pointwise candidates below were subsequently proved by the [star–triangle certificate](star-triangle-certificate.md); the \(31/35\) pointwise candidate and a certificate within this polynomial module remain unresolved.

## Pointwise candidate

Use the first-transition core \(K_{G,u}(a,b,c)\) and sorted-neighbor convention of [exceptional-pair.md](exceptional-pair.md). The previous corner and symmetric-interior tests did not distinguish pointwise equality from a sum over parameter permutations. The first asymmetric interior triple \((2,1,1)\), together with its three distinct permutations, does distinguish them.

The [exact calculation](telescoping-core-probe.json) supports all three stronger candidates:

\[
\begin{aligned}
M(K_{31,3}(a,b,c))&=M(K_{35,1}(a,b,c)),\\
M(K_{30,3}(a,b,c))&=M(K_{36,1}(a,c,b)),\\
M(K_{30,5}(a,b,c))&=M(K_{36,2}(c,a,b)).
\end{aligned}
\tag{1}
\]

Each parameter permutation in (1) agrees with the already recorded corner data as well as the new asymmetric interior orbit. The corresponding \(S_3\)-summed values at \((2,1,1)\) are:

| Candidate | Common symmetrized value |
| --- | --- |
| \(31,3\) and \(35,1\) | \(1733702443893058925279808847872000\) |
| \(30,3\) and \(36,1\) | \(1452869966543090530911919276032000\) |
| \(30,5\) and \(36,2\) | \(1493215752728990901760847511552000\) |

The individual values, not just their sums, are retained in the result. The calculation used 5,728 cached states and approximately 1.5 seconds, below its stated 200,000-state and 180-second limits. It tests auxiliary identities, not another prefix of the original Martin sequences. The second and third equalities in (1) now have exact certificates for arbitrary nonnegative integer parameters; the first remains a conjectural auxiliary identity.

A later [fully distinct test](telescoping-core-distinct.md) treats only the remaining \(31/35\) candidate on all six permutations of \((3,2,1)\). Every same-assignment difference is zero. This covers a six-element parameter orbit, whereas \((2,1,1)\) still has two equal entries. The new test retains the pointwise candidate but does not prove an all-parameter identity.

If any candidate (1) is established for all nonnegative integers \(a,b,c\), the exact first-transition factorial sum immediately proves the corresponding exceptional Martin-sequence equality. Thus a pointwise weighted-core certificate remains a viable and more focused target despite the previously proved absence of termwise weighted graph isomorphisms and twists.

## Fixed polynomial module

Let \(z_{ij}=z_{ji}\), \(z_{ii}=0\), be independent variables for unordered pairs of \(n\) labeled vertices. For fixed \(k\), define a linear functional on monomials of vertex degree \(2k\) by

\[
\Lambda_{n,k}(z^a)=M(G_a),
\]

where \(G_a\) is the loopless multigraph of edge multiplicities \(a_{ij}\). For distinct \(x,i,l\), put

\[
\mathcal R_{x;i,l}
=\sum_{j\ne x}
(z_{xl}z_{ij}-z_{xi}z_{lj})\,\partial_{xj}.
\tag{2}
\]

The [algebra note](telescoping-algebra.md) derives from the excess-degree identity that

\[
\Lambda_{n,k}(\mathcal R_{x;i,l}P)=0
\tag{3}
\]

whenever \(P\) has vertex degree \(2k-1\) at \(i,l\) and \(2k\) at all other vertices. The operator raises the two deficient degrees by one. It is divergence-free and tangent to the determinant of the symmetric zero-diagonal matrix \(Z=(z_{ij})\), although these geometric facts alone are not the proof of (3).

Consequently, to prove a Martin relation it is sufficient to express its graph-monomial difference as a sum of operators (2) applied to polynomials with the indicated multidegrees. For the exceptional pair this gives a ring with 45 variables and 360 operator generators, independent of the sequence index. Polynomial degrees grow with the index. No claim is made that this module contains every Martin relation for arbitrary \(n,k\).

## Cubic attachment identity

For the known five-vertex replacement in the labeled graph \(G_{30}=P_{8,30}\), set

\[
q=z_{31}z_{38}z_{9,10},\qquad
p=z_{18}z_{39}z_{3,10},\qquad
Q=\prod_{e\in E(G_{30})\setminus\{13,38,9\,10\}}z_e.
\]

Thus \(Q\) has seventeen edge factors, \(Qq\) is the monomial of \(G_{30}\), and \(Qp\) is the monomial of a relabeling of \(G_{36}\). The fixed polynomial certificate target is

\[
Q^r(p^r-q^r)
=\sum_{x,i,l}\mathcal R_{x;i,l}P^{(r)}_{x;i,l}.
\tag{4}
\]

Such an identity, with the correct multidegrees, would prove the exceptional equality for every \(r\geq1\).

There is a short attachment identity before the common background is included. Put

\[
R_1=\mathcal R_{3;1,9},\quad
R_2=\mathcal R_{3;8,10},\quad
U=z_{38}z_{3,10},\quad V=z_{31}z_{39}.
\]

Direct differentiation gives

\[
R_1U+R_2V=2(p-q).
\tag{5}
\]

The unwanted terms cancel pairwise. The fact that the bare attachment difference is an operator image does not prove (4): an image of a derivation is not an ideal, and multiplying by \(Q^r\) creates a Leibniz correction. This is the algebraic form of the failure of a universal five-vertex move.

## Explicit background obstruction

Let

\[
S_r=\frac{p^r-q^r}{p-q}=\sum_{j=0}^{r-1}p^j q^{r-1-j},
\qquad W=UR_1+VR_2.
\]

Applying the product rule to (5) gives the exact polynomial identity

\[
2Q^r(p^r-q^r)
=R_1(UQ^rS_r)+R_2(VQ^rS_r)-B_r,
\tag{6}
\]

where

\[
B_r=W(Q^rS_r)
=rQ^{r-1}S_r\,WQ+Q^rWS_r.
\tag{7}
\]

The two displayed certificate inputs in (6) have exactly the degree deficiencies required in (3). Therefore

\[
M(G_{36}^{[r]})-M(G_{30}^{[r]})
=-\frac12\Lambda_{10,2r}(B_r).
\tag{8}
\]

The obstruction has a particularly small differentiated background: the only factors of \(Q\) incident to vertex 3 are \(z_{32}\) and \(z_{36}\). Hence

\[
WQ=\frac{Q}{z_{32}}Wz_{32}+\frac{Q}{z_{36}}Wz_{36},
\]

and for \(j=2,6\),

\[
Wz_{3j}
=U(z_{39}z_{1j}-z_{31}z_{9j})
+V(z_{3,10}z_{8j}-z_{38}z_{10j}).
\tag{9}
\]

All expressions in (6)–(9) are polynomial, since the displayed divisors are factors of \(Q\).

For further symbolic elimination it is useful to write

\[
X=z_{38}z_{3,10}z_{19}
+z_{38}z_{39}z_{1,10}
+z_{31}z_{3,10}z_{89}
+z_{31}z_{39}z_{8,10}.
\]

Then

\[
Wp=p(X-2q),\qquad Wq=q(2p-X).
\tag{10}
\]

Equations (7), (9), and (10) give a fixed-variable description of every residual term. A new certificate must remove \(B_r\), for example by operators centered at other vertices. Reusing (6) alone would merely restate the unknown endpoint equality.

## A two-slide shortcut that does not close

The automorphism of \(G_{30}\) exchanges the slide centered at 3 with the one centered at 4:

\[
\{24,47,56\}\longmapsto\{27,45,46\}.
\]

The two changes have disjoint edge support and can be applied simultaneously. Their four corners have labels

\[
\begin{array}{c|cc}
&\text{second slide absent}&\text{second slide present}\\ \hline
\text{first slide absent}&P_{8,30}&P_{8,36}\\
\text{first slide present}&P_{8,36}&P_{8,21}
\end{array}
\]

under graph isomorphism. An explicit map from the doubly changed labels \(1,\ldots,10\) to the version-locked \(P_{8,21}\) labels is \((2,9,8,3,1,6,7,4,5,10)\). The last graph has first Martin value \(542\), whereas \(P_{8,30}\) and \(P_{8,36}\) have value \(602\), as listed in the supplied Panzer–Yeats table. Thus this commuting square cannot close by identifying its opposite corners. Its symmetry exchanges the two single-slide paths, not either path with the unchanged graph.

## Local orthogonal reduction and torsion

There is a useful interpretation of a fixed-center operator. Delete row and column \(x\) from \(Z\), writing the remaining matrix as \(C\), and put \(v=(z_{xj})_{j\ne x}\). Where \(\det C\ne0\),

\[
\det Z=-\det C\,v^TC^{-1}v.
\]

The operators centered at \(x\) send

\[
v\longmapsto v_\ell Ce_i-v_iCe_\ell.
\]

They generate infinitesimal orthogonal transformations for the form \(v^TC^{-1}v\). Formal Gaussian contraction with covariance \(C\) sends a row monomial \(v^m\) to the sum over pairings of its incident half-edges, with each pair contributing \(C_{ij}\). This is exactly the polynomial star-elimination expression underlying the Martin recursion.

However, localization loses a genuine polynomial obstruction. Already in row degree two, \(v_i^2\) contracts to \(C_{ii}=0\), but it does not lie in the polynomial span of the fixed-center operator images: every coefficient of every such image belongs to the ideal generated by the entries of \(C\), whereas \(v_i^2\) does not. On the other hand,

\[
\mathcal R_{x;i,\ell}(v_i^2)=-2C_{i\ell}v_i^2.
\]

Thus its nonzero quotient class is killed by every \(C_{i\ell}\), and hence by \(\det C\). This explicitly exhibits determinant torsion that disappears after passing to \(\mathbb Q(C)\). A proof using only generic orthogonal invariant theory would miss it.

Other-center operators can remove such classes after imposing the full regular multidegree, as the four-vertex theorem demonstrates. Proving that this always happens, or adjoining and controlling the known zero monomials with an overlarge edge multiplicity, is a possible route to general fixed-degree module completeness. It is not established here.

## Boundary and continuation

The accompanying algebra note gives a determinant-log generating function, finite PDE certificate system, and a proof that the pointed relations have codimension one for four vertices at every even regular degree. Exact finite rank certificates extend this observation to several higher-vertex cases. They do not prove a general module-completeness theorem or an exceptional certificate at ten vertices.

The polynomial presentation also makes one continuous shortcut impossible. For \(q(u)=Q((1-u)q+up)\),

\[
\Lambda_{10,2r}(q(u)^r)
=\sum_{t=0}^r\binom rt(1-u)^{r-t}u^t M(G_t).
\]

The Bernstein basis is linearly independent, so this would be constant in \(u\) only if all the interpolation values \(M(G_t)\) were equal. Their recorded \(r=2\) values disprove that. A continuous-flow certificate must therefore use additional auxiliary monomials, or the proof must retain a genuinely discrete cancellation; linear mixing of the two endpoint graph monomials cannot suffice.

The useful next step within this module is a certificate for the remaining \(31/35\) pointwise candidate, or a mixed-vertex operator cancellation of the explicit \(B_r\) for \(30/36\). The latter now has zero Martin evaluation by the separate graph certificate, but its displayed operator decomposition is still unavailable. The previous reflection parities remain false. This module work does not resolve the original single-period converse.

The asymmetric probe is reproducible with:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/telescoping_core_probe.py
