# Rationalization of a finite convergent scalar certificate

Research date: 2026-11-15. This removes rational internal weights as a restriction in [scalar Gamma rigidity](scalar-gamma-rigidity.md). A finite four-dimensional certificate using the stated convergent scalar star, compensated-twist, and four-star-reflection identities admits a rational realization with the same endpoint graphs and move topology. The endpoints therefore have the same size, full homogeneous periods, and complete Martin sequence. The original real-weight multiplier also has an empty Gamma counter. These conclusions inherit the proposed transfer and saddle premises of scalar Gamma rigidity; they do not establish the unrestricted numerical-period converse.

## Finite certificate domain

Fix a finite chain in dimension four between primitive completed four-regular graphs with exponent one on each endpoint edge. Intermediate weights may be arbitrary real numbers, including signed residual edge weights. Require every step to be an ordinary convergent identity of the class already established in [the signed move note](signed-period-move.md) and [the four-star period formula](star-triangle-period.md): all local Gamma arguments are strictly positive, and every intermediate completed graph satisfies the strict cut criterion.

Fix the discrete data from this witness: vertex labels, inserted and removed vertices, selected triangles, reflection pairings, twist separators and interior sides, zero-edge support, and the final endpoint isomorphism. Introduce variables for every intermediate edge exponent and every selected or allocated local weight. At dimension four, all necessary equations have rational coefficients:

* Endpoint exponents are fixed to one or zero, and every intermediate vertex has degree four.
* A star insertion has \(\beta_1+\beta_2+\beta_3=2\), with complementary spokes \(2-\beta_i\); its edge updates are linear.
* A reflection has spoke sum four, complementary spoke updates, and linear background-edge changes.
* Compensated twist corrections are rational linear combinations of the side degrees, with coefficients such as \(1/2\).
* Every edge required to vanish, including edges absent across a chosen separator, is fixed to zero by an exact linear equation.

The remaining validity conditions are finitely many strict rational affine inequalities: positivity and upper bounds of local arguments, the chosen signs of nonzero residual edges, and the strict completed cut inequalities. Any saturated capacity constraint needed by a chosen move is retained as an equality; any positive remainder is retained by a strict inequality. The graphs and the chain are finite, so the full list of cuts is finite.

Thus the actual witness belongs to a set

\[
\mathcal U=\{x\in\mathbb R^N:Ax=b,\ Bx>c\},
\qquad A,b,B,c\text{ rational}.
\tag{1}
\]

This is a nonempty relatively open rational polyhedral set. Discrete support changes have already been fixed, so they do not introduce additional nonlinear conditions.

## Rational witness

**Lemma.** Every nonempty set of the form (1) contains a rational point.

**Proof.** Rational Gaussian elimination writes the nonempty affine solution space as

\[
x=x_0+Vz,
\]

where \(x_0,V\) are rational. The finitely many strict inequalities define a nonempty open subset of the real parameter space for \(z\). Density of rational points supplies a rational \(z\) in that subset. If the affine space has dimension zero, its unique point \(x_0\) is already rational. ∎

Apply the lemma to the fixed certificate. It preserves its endpoint graphs, exact zero edges, permitted supports, selected moves, and every strict local and global convergence condition. It need not preserve the numerical values of its intermediate weights.

No equation asserting that the original Gamma product equals one is imposed during rationalization. Such an equation would generally be nonlinear, and it is unnecessary: the rational rigidity theorem applies to any valid chain between these uniform endpoints, without assuming its physical multiplier is one.

## Homogeneous lift

A fixed numerical witness in dimension four already determines a homogeneous family. Multiply every edge weight, selected triangle weight, and compensation weight by \(s>0\), and replace the dimension by \(4s\). The local equations are homogeneous in the weights and dimension. Every positive local argument stays positive, every strict cut inequality scales by \(s\), and every exact support zero remains zero.

Therefore the rationalized chain is valid in each integer dimension \(4s\). Its finitely many rational coefficients admit a common denominator, so [scalar Gamma rigidity](scalar-gamma-rigidity.md) applies. It gives

\[
|V(G_1)|=|V(G_2)|,\qquad
J_1(s)=J_2(s),\qquad
M(G_1^{[r]})=M(G_2^{[r]})\quad(r\geq1).
\tag{2}
\]

The homogeneous period equality holds throughout the positive Mellin family and its common meromorphic continuation. In particular, the physical periods agree.

The original real witness can be scaled in exactly the same way. A numerical selection of parameters at dimension four, even if described without any scaling rule, is therefore not an escape from the homogeneous theorem: the rule is supplied by scaling that finite selection. This statement uses the homogeneity of the specified local identities, not an assumption about an arbitrary identity valid only in dimension four.

## Original real multiplier

After combining equal real slopes, write the original chain's multiplier as

\[
f_{\mathbb R}(s)=\prod_{c>0}\Gamma(cs)^{e(c)},
\]

with finite support. Since the rational realization has established equal endpoint sizes, the local count and size balances give equally many numerator and denominator arguments and equal argument sums. Write these positive real argument lists as \(u=(u_1,\ldots,u_p)\) and \(v=(v_1,\ldots,v_p)\), with common total \(C\). The original scaled chain and (2) imply

\[
f_{\mathbb R}(k)=1\qquad(k=1,2,\ldots).
\tag{3}
\]

The Dirichlet-auxiliary transfer works with positive real slopes, not only rational ones. For \(p\geq2\), put

\[
U_u(e^y)=
\frac{(1+\sum_{j=1}^{p-1}e^{y_j})^C}
{e^{\sum_{j=1}^{p-1}u_jy_j}}.
\]

If \(\delta=\min_i u_i>0\), then

\[
\log U_u(e^y)\geq\delta\|y\|_\infty.
\]

Indeed, setting \(M=\max(0,y_1,\ldots,y_{p-1})\) bounds the logarithm below by \(u_pM+\sum_{j<p}u_j(M-y_j)\). Thus \(U_u\) is positive and coercive, and its Mellin integral is

\[
B_u(s)=\int_{\mathbb R^{p-1}}U_u(e^y)^{-s}\,dy
=\frac{\prod_i\Gamma(u_i s)}{\Gamma(Cs)},
\qquad\Re s>0.
\tag{4}
\]

Define \(U_v,B_v\) similarly. Equation (3) says \(B_u(k)=B_v(k)\) for every positive integer \(k\). Push the finite measure \(U_u^{-1}dy\) forward under \(x=U_u^{-1}\). Its support is compact and its \(k\)-th moment is \(B_u(k+1)\). Compact moment determinacy gives equality of the two pushforward measures, hence \(B_u(s)=B_v(s)\) for \(\Re s>0\). The explicit Gamma formulas imply

\[
f_{\mathbb R}(s)\equiv1
\]

meromorphically. The empty-list and single-argument cases are immediate.

Finally suppose a merged slope counter remained nonzero. Let \(c_*\) be its largest slope. At \(s=-1/c_*\), the factor \(\Gamma(c_*s)^{e(c_*)}\) has a nonzero pole or zero order. Every smaller slope has argument in \((-1,0)\), where Gamma is finite and nonzero, so nothing cancels that order. This contradicts the identity. Therefore

\[
\boxed{e(c)=0\quad\text{for every real slope }c.}
\tag{5}
\]

The original irrational-weight certificate has a literally empty Gamma counter, not merely a multiplier that accidentally equals one at physical dimension four.

## Scope

This corollary covers a finite direct chain of the stated homogeneous scalar local identities, with uniform rational endpoint data and strict ordinary convergence. It permits irrational internal selections and negative residual edge weights.

It does not rationalize fixed irrational external edge data, additive or summation identities, regularized or divergent steps, singular local Gamma arguments, infinite chains, or a transition-core identity followed by a nontrivial Barnes integration. Extra imposed nonlinear parameter relations are also outside the rational-polyhedral lemma unless they can be discarded while preserving the required graph identity. Equality of two numerical periods without a certificate of this type remains outside the conclusion.
