# Convergent period moves with signed edge exponents

Research date: 2026-11-15. This note gives a larger analytic certificate class for the remaining converse exploration. Intermediate graphs may carry negative edge exponents, while all completed cut inequalities remain strict. Their ordinary Martin invariants are not defined; the resulting endpoint Martin identities instead follow from the Barnes reconstruction and integer-dimension criterion. The arguments are proposed derivations pending independent review.

## Signed period domain

Let a loopless weighted graph have a real exponent \(\omega_{ij}\) on each unordered vertex pair, with zero denoting an absent edge. A negative exponent contributes the numerator factor \((x_{ij}^2)^{|\omega_{ij}|}\). This factor is positive at real distinct Euclidean positions.

Assume every vertex has incident exponent sum \(D\), and every cut with at least two vertices on each side satisfies

\[
c(S):=\sum_{i\in S,\ j\notin S}\omega_{ij}>D.
\tag{1}
\]

The supplied [Schnetz source](../input/arxiv-2505.02578v1/source/main.tex) explicitly allows real edge weights and states the completed convergence criterion as prop:conv1. With its weights multiplied by \(\lambda\), this is exactly (1). The completed period is finite and positive. Its integrand has no sign cancellations, even when some exponents are negative.

Regularity rewrites (1) as

\[
w(E(S))<\frac D2(|S|-1)
\tag{2}
\]

for every nontrivial vertex subset \(S\).

## Signed compensated twist

Split the graph at four boundary vertices \(B=(1,2,3,4)\), with interior sides \(A,C\) and no edges between the two interiors. Let \(d_i\) be the exponent sum from boundary vertex \(i\) into \(A\). Apply \(\sigma=(12)(34)\) to attachments from \(A\), and change the boundary exponents by

\[
\delta_{13}=t,\quad\delta_{24}=-t,\quad
\delta_{14}=u,\quad\delta_{23}=-u,
\]

where

\[
t=\frac{d_1-d_2+d_3-d_4}{2},\qquad
u=\frac{d_1-d_2-d_3+d_4}{2}.
\tag{3}
\]

Every vertex retains degree \(D\).

**Proposition.** The operation preserves all strict cut inequalities (1), without requiring nonnegative old or new edge exponents.

**Proof.** Consider a nontrivial cut \(S\) of the new graph and put \(T=S\cap B\). By taking its complement, assume \(|T|\leq2\).

If \(T=\varnothing\), the cut weight is unchanged. If \(|T|=2\), the net boundary-edge correction across the cut is zero. Either \(\sigma T=T\), so the old cut is unchanged, or \(\sigma T=B\setminus T\). In the latter case, replace \(S\cap A\) by its complement within \(A\) in the old graph. Its cut weight is exactly the new cut weight. Both corresponding old sides contain two boundary vertices, so the old cut is nontrivial and exceeds \(D\).

If \(T=\{i\}\), write \(S_A=S\cap A\) and \(S_C=S\cap C\). There are no edges between these interiors and no boundary edge inside \(S\). Its new induced edge sum is the sum of the old induced edge sums on

\[
S_A\cup\{\sigma(i)\},\qquad S_C\cup\{i\}.
\]

Whenever \(S_A\) is nonempty, the first set is a nontrivial old subset whose complement contains the other three boundary vertices. Equation (2) bounds its induced weight strictly by \(D|S_A|/2\). If \(S_A\) is empty, its induced weight is zero. The same statement holds for \(S_C\). At least one is nonempty, since \(S\) is not a singleton. Adding the bounds gives

\[
w_{\rm new}(E(S))<\frac D2(|S_A|+|S_C|)
=\frac D2(|S|-1),
\]

which is the required new cut inequality. ∎

The period identity also extends to these signed weights. Allocate the required boundary exponent portions to \(A\), allowing signed portions; multiplication of distance powers is valid for arbitrary real exponents. These allocations make the boundary degrees pairwise equal. The weighted four-point double-transposition identity then applies. Both full periods converge by the proposition, and both integrands are positive. Thus this is an equality of ordinary convergent integrals, without a regulator or a subtraction prescription.

This extension concerns period integrals. It is not an extension of the combinatorial Martin recursion to negative multiplicities.

## Inverse star insertion without a capacity constraint

Choose any three old vertices \(1,2,3\) and strictly positive selected exponents

\[
\beta_{12}+\beta_{13}+\beta_{23}=D/2.
\]

Subtract \(\beta_{ij}\) from the old exponent on each pair and insert a new center \(o\) with spoke exponents

\[
\alpha_1=D/2-\beta_{23},\quad
\alpha_2=D/2-\beta_{13},\quad
\alpha_3=D/2-\beta_{12}.
\tag{4}
\]

All \(\alpha_i\) lie strictly between zero and \(D/2\). There is no requirement \(\beta_{ij}\leq\omega_{ij}\): the residual exponent \(\omega_{ij}-\beta_{ij}\) may be negative, including when the old pair was absent.

Integrating the new star gives the old period multiplied by

\[
\frac{\Gamma(\beta_{12})\Gamma(\beta_{13})\Gamma(\beta_{23})}
{\Gamma(\alpha_1)\Gamma(\alpha_2)\Gamma(\alpha_3)}.
\tag{5}
\]

This follows from the convergent star–triangle integral. Since the residual distance powers are positive for real positions, positive Fubini also proves global convergence from convergence of the old graph.

There is a direct cut proof. For a new cut excluding \(o\), let \(t\) be the number of triangle vertices in it. Relative to the corresponding old cut, the weight changes by zero for \(t=0,1\), by \(2\beta_{ij}>0\) when it contains exactly \(i,j\), and by \(D\) when it contains all three. Old nontrivial cuts remain strict. If the old complement was a singleton, a new nontrivial cut contains at least two triangle vertices, so its old weight \(D\) increases strictly. The case of empty old complement isolates \(o\) and is trivial.

Conversely, lift an old nontrivial cut by putting \(o\) on the side containing the majority of the triangle vertices. Its weight is unchanged, so contraction preserves all old strict cuts. In a convergent \(D\)-regular graph on at least four vertices, each edge has exponent below \(D/2\) by the cut isolating its two endpoints. A three-neighbor vertex therefore has all three spoke exponents positive: each exceeds \(D\) minus the sum of two quantities smaller than \(D/2\). Its contraction automatically satisfies the positive local hypotheses.

## Two-saturated insertion

An economical new insertion class saturates two existing positive bundles:

\[
\beta_{12}=\omega_{12},\qquad
\beta_{13}=\omega_{13},\qquad
\beta_{23}=D/2-\omega_{12}-\omega_{13}>0.
\]

The first two old bundles disappear, while the third residual exponent may become negative. This uses finitely many candidate choices per vertex triple and retains the support disconnections needed to activate the new star.

For example, a transition triangle with weights \((a,b,c)\) and \(r=a+b+c\), in dimension \(D=4r\), admits

\[
\beta=(a,b,r+c).
\]

The third residual exponent is \(-r\). Such an insertion is impossible in the earlier nonnegative-edge search, but is a valid convergent integral identity by (4)–(5).

## Exact gamma bookkeeping

Suppose all exponents are integer linear forms in independent positive parameters \(a,b,c\), the regular degree is \(D=4(a+b+c)\), and every selected star/triangle argument is positive throughout that cone. The local argument forms have coefficients between 0 and 2 and are neither identically zero nor identically \(2(a+b+c)\).

Track the multiplier as a signed multiset of these gamma argument forms: insertion adds the three \(\beta\) forms and subtracts the three \(\alpha\) forms; contraction reverses this; a twist contributes nothing. An empty final multiset proves multiplier one.

In this homogeneous class the bookkeeping is also unique for a given reachable weighted graph. To prove this without assuming a noninteger-dimensional Euclidean integral, take a positive integer direction \((a,b,c)=(A,B,C)t\) for which all distinct argument forms have distinct integer values \(n_Lt\). For coefficient digits \(0,1,2\), \((A,B,C)=(1,3,9)\) suffices.

If two paths to the same weighted graph had different counters \(e_L\), equality of its positive finite period in every integer dimension \(D=4(A+B+C)t\) would force

\[
\prod_L\Gamma(n_Lt)^{e_L}=1\qquad(t=1,2,\ldots).
\tag{6}
\]

Taking ratios at consecutive \(t\) gives a rational function equal to one at infinitely many points:

\[
\prod_L\prod_{j=0}^{n_L-1}(n_Lt+j)^{e_L}=1.
\]

Let \(n\geq2\) be the largest argument value with nonzero exponent. The root \(t=-1/n\) belongs to its factor with \(j=1\), and to no smaller argument value. Its exponent must therefore vanish, a contradiction. Descending leaves only \(n=1\), where the factor \(t^{e_1}\) again forces \(e_1=0\). Hence all counters vanish. A graph-only canonical search cannot lose a second path with a different valid gamma potential.

The same argument works for any finite collection of homogeneous positive integer forms, by choosing a generic positive integer direction with distinct values.

## Bounded search is finite

For a cut-convergent graph on \(n\geq4\) vertices, the two-vertex cuts and regular degrees imply

\[
(4-n)D/2<\omega_{ij}<D/2.
\tag{7}
\]

Indeed, all \(n-2\) other exponents incident to \(i\) are smaller than \(D/2\), and their sum is \(D-\omega_{ij}\). Missing edges count as exponent zero.

If these inequalities hold throughout \(a,b,c>0\) and \(D=4(a+b+c)\), every integer coefficient of an edge form lies between \(8-2n\) and 2. Thus, with a fixed vertex bound \(N\), only finitely many weighted graphs can occur. There are also finitely many positive integer-coefficient star selections with sum \(2(a+b+c)\).

Together with unique gamma bookkeeping, this gives a finite decision procedure for connectivity by the specified signed twist and positive-argument star moves at a fixed vertex bound. It is not a bound on the vertices needed by an arbitrary period identity.

## Endpoint consequence

A gamma-canceling signed certificate between the \(31/35\) weighted cores, with all star arguments positive, would prove their core-period identity. The [Barnes reconstruction](star-triangle-period.md) and [chamber continuation criterion](chamber-continuation.md) would then give the original physical-period equality and all original Martin terms. No Martin value of a signed intermediate graph is required.

This route lies outside the [positive-edge chamber obstruction](chamber-escape.md). The latter remains correct within its stated class.
