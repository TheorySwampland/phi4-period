# Gamma rigidity for a finite corner mixture

Research date: 2026-11-15. The [multivariate one-transition theorem](multivariate-core-gamma-rigidity.md) extends to any finite number of independent colors. Its arithmetic proof only needs nonzero corner constant terms and strict convergence of positive mixtures. It also forces the same size-normalized Martin invariant at every corresponding corner, without assuming that the Gamma multiplier is physically constant. The remaining integer-form physical Gamma argument works in every color dimension. This proposed extension retains the transfer, interpolation, and saddle premises of the preceding theorem; it does not settle an arbitrary numerical-period equality.

## Corner hypothesis

For each endpoint \(\nu=1,2\), let \(G_{\nu,1},\ldots,G_{\nu,k}\), \(k\geq2\), be loopless four-regular multigraphs on a common vertex set of size \(n_\nu\geq3\). Integer parallel edges are allowed. Assume every proper nonempty cut in every corner has at least four edges. Define

\[
K_\nu(x)=\sum_{i=1}^k x_iG_{\nu,i},
\qquad r=\sum_{i=1}^kx_i,
\qquad x_i>0.
\]

Require the following strict full-cone condition: for each endpoint and each cut with at least two vertices on both sides, at least one corner has cut size strictly greater than four. Because every corner cut is at least four, this is exactly the condition that every positive mixture have cut weight strictly greater than \(4r\). Thus both completed endpoint periods are ordinarily convergent throughout the positive color cone. A corner itself may be nonprimitive and have a divergent period.

The color variables are independent. The graph family is allowed to depend on fewer linear combinations of them; no extra equation is imposed on the variables themselves beyond \(r=1\) when taking the physical specialization.

## Theorem

Suppose a genuine homogeneous pointwise identity of these endpoint periods has a finite complementary Gamma multiplier

\[
F(x)=\prod_L\Gamma(L(x))^{E_L},\qquad
E_{2r-L}=-E_L,
\qquad
\sum_LE_LL=-\delta r,
\]

where \(\delta=2(n_2-n_1)\). Every coefficient of every surviving rational linear form \(L\) lies in \([0,2]\); the zero forms \(0,2r\) are excluded and the middle form \(r\) cancels. Assume the identity supplies Gamma-weighted transfer, negative-index interpolation, and periodic saddle constancy on every positive integer color ray, including the differing-size normalization when \(\delta\ne0\).

**Theorem.** Every argument with a noninteger coefficient has exponent zero. If \(F\) is constant on a relatively open subset of the full physical simplex \(\{x_i>0,\ r=1\}\), then its entire counter is empty. Consequently \(F\equiv1\), the physical constant is one, \(n_1=n_2\), and the full endpoint families and their integer-weighted Martin invariants agree.

The coefficient bounds are a hypothesis on the reduced counter. For a certificate initially justified only in a smaller chamber, any use of the [endpoint-domain reduction](core-gamma-domain.md) to obtain those bounds remains an explicit analytic premise.

### Arithmetic reduction

Set \(m_\nu=2n_\nu-4\). Decomplete the corner graphs at a common retained vertex, keep their \(k m_\nu\) colored unit-edge variables distinct, and let \(T_\nu\) be the spanning-tree polynomial of their union. The exact colored coefficient normalization is

\[
A_\nu(x)=\operatorname{CT}
\prod_{i=1}^k
\left(\frac{T_\nu^2}{\prod_{e\text{ of color }i}z_e}\right)^{x_i},
\qquad
M(K_\nu(x))=
\frac{\prod_i(x_i!)^{m_\nu}}{(2r)!}\,A_\nu(x).
\]

Four-edge connectivity of each corner implies two spanning trees in its decompletion by the partition argument in the preceding theorem. Therefore every \(A_\nu(e_i)\) is positive. At each corner low digit, the corresponding Laurent factor has exponent coordinates in \([-1,1]\) on that color and \([0,2]\) on all other colors. Frobenius consequently gives

\[
A_\nu(\ell u+e_i)
\equiv A_\nu(u)A_\nu(e_i)\pmod\ell
\qquad(\ell>2\text{ prime}).
\]

All other steps of [the denominator-compatible prime-block proof](multivariate-core-gamma-rigidity.md) carry over unchanged with \(k\)-vectors. For different endpoint sizes, the effective counter for \(A_1/A_2\) adds \(\delta\) copies of each integer form \(x_i\), making its argument charge zero. Writing \(L=N\cdot x/q\), the resulting rational identities are

\[
\prod_N
\left[
\frac{(N\cdot h+b_{N,i})_{N_j}}
     {(N\cdot h+1)_{N_j}}
\right]^{E_N}=1,
\qquad i,j\in\{1,\ldots,k\},
\]

where \(b_{N,i}=\{N_i/q\}\) for a noninteger coefficient and \(b_{N,i}=1\) otherwise. The added integer forms cancel individually in these ratios. No identity with a corner period is used; the unknown rational corner Gamma constant cancels between neighboring interior indices.

Unique factorization separates homogeneous directions \(N=tV\). For a fixed coordinate \(i\), choose the largest \(t=T\) with nonzero counter and noninteger \(TV_i/q\). The denominator root \(V\cdot h=-1/T\) cannot be canceled: a numerator would force \(V_i/q=1/T+u/t\), with \(u\geq0\), giving either \(TV_i/q=1\) or \(TV_i/q\geq2\). Both contradict the selected coefficient's nonintegrality and bound. This eliminates every noninteger coefficient, in any number of colors.

### Integer physical closure

It remains to prove integer-form physical rigidity in arbitrary color dimension. Put \(\kappa(L)=\Gamma(L)/\Gamma(2r-L)\). Every surviving coefficient vector lies in \(\{0,1,2\}^k\).

On \(r=1\), two nonconstant forms have parallel gradients exactly when their coefficient vectors satisfy

\[
v'=\alpha v+\beta\mathbf1.
\]

If \(v\) uses all three levels \(0,1,2\), integrality forces \(\alpha,\beta\in\mathbb Z\). The cube width then forces \(\alpha=\pm1\), so \(v'=v\) or \(v'=2\mathbf1-v\). Thus this complementary pair is the only factor in its gradient direction. Its pole hyperplane \(L=0\), at a generic point, forces its exponent to vanish.

Every remaining nonconstant vector uses two levels. Its gradient class is indexed by an unordered nonempty proper subset \(S\mid S^c\). Writing \(f=\sum_{i\in S}x_i\), the three complementary representatives are exactly

\[
\kappa(f),\qquad\kappa(r+f),\qquad\kappa(2f).
\]

At \(r=1\), the pole at \(f=-1/2\) first kills the exponent of \(\kappa(2f)\). The pole at \(f=0\) then kills \(\kappa(f)\), and that at \(f=-1\) kills \(\kappa(r+f)\). Distinct unordered subsets give nonparallel gradients, so other classes cannot cancel these generic divisors. When \(k=2\), there is just one such class and the same one-variable argument applies. Constant integer forms are only \(0,r,2r\), already excluded or canceled.

The counter is therefore empty, with physical constant one. Its size charge forces \(\delta=0\), completing the proof. ∎

## Corner scaling without physical constancy

**Corollary.** Under the corner, complementary-counter, size-charge, and analytic hypotheses above, every corresponding corner satisfies

\[
\boxed{
\frac{M(G_{1,i})}{M(G_{2,i})}=2^{n_1-n_2},
\qquad
2^{-n_1}M(G_{1,i})=2^{-n_2}M(G_{2,i}).
}
\tag{C}
\]

No physical constancy, physical-unit value, or boundary period identity is assumed. In particular, same-size endpoints must have equal Martin invariants at every selected common good corner, even when their permitted Gamma multiplier depends nontrivially on the parameters.

**Proof.** Use the prime-block identity before taking neighboring-index ratios, namely equation (10) of [the multivariate proof](multivariate-core-gamma-rigidity.md). Fractional elimination leaves only coefficients \(c_{L,i}=L(e_i)\in\{0,1,2\}\), so every block parameter \(b_{N,i}\) is one. The Pochhammer quotient on the left of that identity is therefore one, yielding

\[
\frac{A_1(e_i)}{A_2(e_i)}=B_i,
\qquad
B_i=\prod_L\Gamma(1+c_{L,i})^{E_L}.
\tag{C1}
\]

This also holds across sizes. The effective counter adds \(\delta\) copies of every \(x_j\), but their boundary Gamma factors are \(\Gamma(2)^\delta\) for \(j=i\) and \(\Gamma(1)^\delta\) otherwise; all equal one. Thus (C1) contains precisely the original counter's boundary factor.

Complementation sends \(c_{L,i}\) to \(2-c_{L,i}\). The exponents with coefficient one cancel in complementary pairs, so

\[
\sum_{L:c_{L,i}=1}E_L=0,
\qquad
2\sum_{L:c_{L,i}=2}E_L
=\sum_LE_Lc_{L,i}=-\delta.
\]

Since \(\Gamma(1)=\Gamma(2)=1\) and \(\Gamma(3)=2\),

\[
B_i=2^{\sum_{c_{L,i}=2}E_L}
=2^{-\delta/2}=2^{n_1-n_2}.
\]

At a unit color the factorial normalization is independent of endpoint size: \(A_\nu(e_i)=2M(G_{\nu,i})\). Substitution proves (C). The equivalent forward ratio for the convention \(J_2=FJ_1\) is \(M(G_{2,i})/M(G_{1,i})=2^{n_2-n_1}\). ∎

## Double-transition application criterion

For two transition triples, label the nine unit corners by cells \((i,j)\) of a \(3\times3\) array. For a fixed source/target frame, call a cell common good when both completed corner graphs have every cut at least four. Choose a set \(\mathcal E\) of common good cells and introduce independent positive colors \(y_{ij}\), one per chosen cell. Its row and column margins are

\[
a_i=\sum_{j:(i,j)\in\mathcal E}y_{ij},
\qquad
b_j=\sum_{i:(i,j)\in\mathcal E}y_{ij},
\qquad
r=\sum_{(i,j)\in\mathcal E}y_{ij}.
\]

The corresponding core is exactly the positive mixture of those unit-corner graphs. If the bipartite cell graph on all three row and all three column vertices is connected, the margin map has rank five. Indeed, after changing the signs of the column coordinates its matrix is an oriented vertex-edge incidence matrix of a connected graph, whose rank is six minus one. At \(r=1\), the image has full relative dimension four. Thus positive colors parameterize an open chamber in the full double-transition parameter space.

To obtain strict convergence, it is enough that the selected common good corner vectors span that five-dimensional homogeneous space and that both original families have a strict interior cut point. Every cut margin is a nonnegative linear functional on the selected corners. If it vanished at all of them, spanning would make it identically zero, contradicting the strict interior point. Hence each nontrivial cut is strictly positive on a positive mixture of all selected colors. The strict point need not lie in their convex hull.

Under these conditions the fractional-elimination theorem and corner-scaling corollary apply to a pointwise complementary Gamma identity pulled back to the independent color variables. Full rank ensures that distinct original argument forms remain distinct after pullback. Physical constancy additionally gives the full-counter rigidity conclusion, which extends from the resulting open chamber to the original homogeneous endpoint families by their analytic identity principle. The corner necessary condition itself does not require physical constancy. Additive identities and factors present only inside a Barnes integral remain outside these pointwise conclusions.

This note supplies the application criterion; the common-good-corner classification and its exact rank certificates are recorded separately. No new graph scan was performed for the theorem.

The [exact common-corner record](double-transition-good-corner-summary.json) reports that all \(14\times4\times72=4032\) source-template/target-template/relative-frame cases satisfy the criterion. Every target template has all nine good cells. Thirteen source templates do as well; the remaining source template has eight, omitting only one cell. Thus each common cell graph is \(K_{3,3}\) or \(K_{3,3}\) with one edge removed, and is connected. The [compressed certificate](double-transition-good-corner.json.gz) supplies determinant-\(\pm1\) five-corner bases. Consequently the abstract rigidity theorem applies on an open common chamber in every one of these cases, subject to its pointwise-identity and analytic premises.

In fact one uniform choice works: take all eight cells except \((a,d)\), with row labels \(a,b,c\) and column labels \(d,e,f\). They are common good corners for every source template and every target frame and contain a unimodular five-corner basis. The central physical parameter point is a strictly positive mixture of all eight: give weight \(1/6\) to \((a,e),(a,f),(b,d),(c,d)\), and weight \(1/12\) to \((b,e),(b,f),(c,e),(c,f)\). Both margin triples are then \((1/3,1/3,1/3)\). Thus the same eight-color cone gives a common open chamber containing the central point throughout the classification.

## Independent-transition exclusion

The [exact unit-corner Martin matrices](double-transition-corner-martin.md) disagree in every one of the 4,032 standard frames. All eighteen matrices have total sum 624. Every target corner is good and has positive Martin invariant. Thirteen source templates have all nine corners good, so their matrix disagreement already occurs at a common good corner.

The exceptional source template \(\{3,4\}\) has only one bad corner, \((a,d)\), whose Martin value is zero. Its corresponding target value is positive in every frame. If all eight common good corner values agreed, the equal total sums would force agreement at the ninth corner as well, a contradiction. Thus every case has a mismatch on common good support. More generally, equal matrix totals show that a nonzero matrix difference cannot be supported on a single cell; hence the uniform eight-color support excluding \((a,d)\) already contains a mismatch in every case.

The endpoint cores have the same number of vertices, so (C) requires equality on precisely those common good colors. This gives a contradiction without ever requiring the multiplier to be constant on the physical simplex. The double-core inference uses the existing corner matrices and their total sums; it needs no new count or higher-index value.

The [subsequent common-good-corner calculation](independent-transition-good-martin.md) also excludes every standard triple-core case. Its [geometry certificate](triple-transition-good-corner.md) supplies full-rank common-good supports and strictly convergent positive mixtures for all ten source templates, two target templates, and 1,296 relative frames. The exact calculation adds only the 324 unit-corner Martin values of those twelve templates and finds an unequal positive-positive corner in every one of the 25,920 comparisons. Both endpoints now have seven vertices, so (C) again requires equality at every selected common good corner.

| Independent transitions | Endpoint vertex count | Cases with a common-good mismatch | Survivors |
| --- | ---: | ---: | ---: |
| 2 | 8 | 4,032 | 0 |
| 3 | 7 | 25,920 | 0 |

The [complete common-good witness record](independent-transition-good-martin.json.gz) contains explicit mismatches for every case, with both Martin values positive. Therefore, under the stated counter, convergence, transfer, interpolation, and saddle hypotheses, **no complementary homogeneous Gamma-multiplied pointwise identity exists in any of these standard double- or triple-core cases**, including a nonconstant physical Gamma multiplier. Physical constancy is unnecessary. These exhaust the shared independent-transition counts greater than one because \(P_{8,35}\) has no independent set of size four.

Finite real-coefficient ordinary convergent chains are excluded in both the double- and triple-core cases by the [finite-certificate rationalization argument](multivariate-core-gamma-rigidity.md): keep the rational endpoint corner families fixed and rationalize the finite internal linear data on a strict chamber. Any such real witness would produce a rational certificate with the same endpoint period ratio, contradicting (C) at its recorded common good corner. No physical constancy or prescribed Gamma value needs to be retained during this replacement. Additive identities, regulator-residue identities, and unevaluated Barnes-integrated factors remain outside this conclusion.

The good-corner geometry supplies the hypotheses for this obstruction; it does not supply an endpoint equality. Equality of the original graph periods, the one-transition problem, more general noncomplementary prefactors, and identities outside the stated homogeneous pointwise class remain open.
