# Reconstruction after two independent vertex transitions

**Application update.** These reconstruction formulas remain valid. For the specific \(31/35\) pair, the [common-good-corner obstruction](independent-transition-good-martin.md) excludes all 4,032 standard double-core and 25,920 triple-core complementary homogeneous Gamma-multiplied pointwise identities, even with nonconstant multipliers, under the recorded counter and analytic premises. The [finite real-chain extension](corner-mixture-gamma-rigidity.md) applies under its ordinary convergence hypotheses. Additive identities and identities holding only after summation or Barnes integration remain outside that exclusion.

Research date: 2026-11-15. This supplies the normalization and convergence domain for a new two-transition search on the remaining exceptional pair. It is a proposed extension of the established one-transition formulas, pending independent review. The two removed vertices must be nonadjacent. No endpoint certificate is claimed here.

## Core and coefficient formula

Let \(G\) be an admissible simple completed four-regular graph and let \(U=\{u,v\}\) be an independent vertex pair. Remove both vertices. Put exponent or multiplicity \(r\) on surviving old edges. On the four neighbors of \(u\), add its three opposite-pair matchings with weights \(a,b,c\); on the neighbors of \(v\), use \(d,e,f\), with

\[
a+b+c=d+e+f=r.
\]

Call the resulting \(4r\)-regular core \(K_{G,U}(a,b,c;d,e,f)\). Because \(u,v\) are nonadjacent, eliminating one changes none of the four incident bundles at the other.

Applying the source four-neighbor transition twice therefore gives the exact combinatorial formula

\[
\boxed{
M(G^{[r]})=(r!)^8
\sum_{\substack{a+b+c=r\\d+e+f=r}}
\frac{M(K_{G,U}(a,b,c;d,e,f))}
{(a!b!c!d!e!f!)^2}.
}
\tag{1}
\]

All six parameters in the sum are nonnegative integers. No primitive-convergence assumption is needed for the intermediate combinatorial core.

Consequently a pointwise core identity for every such tuple proves equality of the original full Martin sequences if its target map permutes the entries within each triple and may exchange the two triples. These 72 parameter frames preserve the coefficient weight and the summation domain.

## Central cut margin

The core need not be strictly cut-convergent on the entire product of positive simplices. There is, however, a uniform convergent neighborhood of its center.

For a nontrivial core cut, place each removed vertex on a side containing a majority of its four old neighbors. With zero, one, three, or four neighbors on a chosen side, replacing that star by the three matchings changes no cut weight. With a two-versus-two split, exactly one matching, of weight \(z\), stays entirely on the two sides. The new cross weight is \(2(r-z)\), replacing the old \(2r\), so the change is \(-2z\).

Both sides of the core cut contain at least two vertices. Adding the removed vertices on the selected sides therefore produces a nontrivial original cut, whose weight is at least \(6r\). At

\[
a=b=c=d=e=f=r/3,
\]

the total loss is at most \(4r/3\). Every nontrivial core cut thus has weight at least

\[
\boxed{14r/3>4r.}
\tag{2}
\]

The inequalities remain strict on an open neighborhood of the central ray. More explicitly, inside the positive product simplex the only additional constraints can come from original six-edge cuts splitting both removed neighbor sets two-versus-two; their condition is \(z_1+z_2<r\). Original cuts of weight at least \(8r\) are automatically strict there. These are homogeneous linear inequalities, so the resulting convergence domain is convex.

This establishes the central domain for every independent pair, without inferring convergence at all positive parameter values or at boundary tuples.

## Double Barnes reconstruction

In dimension \(D=4k\), put exponent \(k\) on each original edge and denote the core period by \(C_{G,U}^{(k)}\). Choose the three fixed position vertices outside \(U\). Conditional on the remaining positions, the two eliminated four-star integrations are independent because there is no edge \(uv\).

Apply the [four-star Barnes formula](star-triangle-period.md) to each. It gives

\[
\boxed{
P_k(G)=\frac1{\Gamma(k)^8}
\int_{\mathcal B_k\times\mathcal B_k}
\Gamma(a)^2\Gamma(b)^2\Gamma(c)^2
\Gamma(d)^2\Gamma(e)^2\Gamma(f)^2
C_{G,U}^{(k)}(a,b,c;d,e,f)
\frac{da\,db\,dd\,de}{(2\pi i)^4},
}
\tag{3}
\]

where \(c=k-a-b\), \(f=k-d-e\), and each triple has real part \((k/3,k/3,k/3)\).

The absolute value of the complex core integrand is its real-exponent integrand. Bound (2) makes that integral finite. Each triple's squared gamma product decays exponentially in its two imaginary directions, as in the one-transition proof. The product of the two bounds is integrable in all four imaginary variables. Thus the exchanges needed in (3) are justified by absolute convergence.

A gamma-one core identity on any open part of a common convergence chamber, for every positive integer \(k\), analytically continues to the central double Barnes contour. The two initial core domains and their parameter-permuted versions are convex and contain the central ray. Substituting in (3) proves equal original periods at every integer dimension, hence full-family and Martin equality by the proposed integer-dimension criterion.

Unlike a general Barnes reparameterization, the 72 frames above simply permute gamma factors and preserve the product contours.

## Exact search coordinates

A convenient independent coordinate system is

\[
(r,a,b,d,e),\qquad c=r-a-b,\qquad f=r-d-e.
\]

For a linear form, nonnegativity on the complete product of closed transition simplices is equivalent to its nonnegativity at the nine vertices

\[
r=1,\qquad (a,b),(d,e)\in\{(1,0),(0,1),(0,0)\}.
\tag{4}
\]

Thus an exact global sign test requires only nine integer evaluations, even though the coordinate tuple may contain negative entries. A nonzero form nonnegative on this whole product is strictly positive at the central point.

A whole-triangle insertion selects three existing nonnegative forms summing to \(2r\); their complementary star forms are automatically nonnegative. Together with integer compensated twists and contractions whose full factorial counter cancels, such a chain can prove (1) directly, including its combinatorial boundary tuples. Its positive-central version also supplies the analytic proof (3).

Rational intermediate forms can instead be treated analytically when the local identities and strict cut convergence are justified; a finite sample of parameter values alone does not prove either a global sign condition or a core identity.

The prior failure of direct relabelling after two eliminations does not exclude chains in this larger reduced-core move class. This note supplies a certificate criterion, not evidence that such a chain has been found.
