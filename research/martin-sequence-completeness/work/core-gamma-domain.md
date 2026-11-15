# Core gamma domain restriction

Research date: 2026-11-15. These are proposed analytic consequences of the larger core convergence tube. They restrict two previously suggested certificate extensions. They neither settle the exceptional \(31/35\) pair nor prove the general numerical-period converse. Independent review remains pending.

## Positive boundary value

For an admissible original graph, its first-transition core period \(C_G^{(k)}(a,b,c)\) is holomorphic on

\[
V_k=\{a+b+c=k:\ \Re(a+b),\Re(a+c),\Re(b+c)>0\}.
\]

This is the [larger-tube lemma](chamber-continuation.md). On its real part the convergent integrand is positive, including when a transition exponent is zero. In particular, the core period is finite and strictly positive at every point

\[
a=0,\qquad b,c>0,\qquad b+c=k,
\tag{1}
\]

and likewise at the other two open faces. No assertion at the two-zero corners is needed below.

## Barnes target rigidity

Let \(T\) be an invertible real linear map preserving the parameter sum. Suppose there is a nonempty open cone where both \(\alpha=(a,b,c)\) and \(T\alpha\) are positive. The earlier Barnes-compatible proposal requires

\[
C_1^{(k)}(\alpha)
=|\det T|\frac{W_k(T\alpha)}{W_k(\alpha)}
C_2^{(k)}(T\alpha),
\qquad
W_k(\alpha)=\frac{\Gamma(a)^2\Gamma(b)^2\Gamma(c)^2}{\Gamma(k)^4}.
\tag{2}
\]

**Theorem.** If (2) is an identity of standard first-transition-core periods on that cone, then \(T\) is a parameter permutation. It is enough to assume the identity for one positive integer \(k\).

**Proof.** Write \(C=\mathbb R_{>0}^3\). Suppose \(T(C)\) is not contained in \(C\). The nonempty polyhedral region \(C\cap T^{-1}(C)\) then has a facet inside \(C\), where one coordinate of \(T\alpha\) vanishes. Choose a generic point on this facet. The other two target coordinates are positive: two distinct target-coordinate hyperplanes cannot contain the same facet because \(T\) is invertible. Scale the point so that the parameter sum is \(k\).

Approaching this point from \(C\cap T^{-1}(C)\), both core periods have finite strictly positive limits by (1). The old Barnes weight stays finite and positive, whereas the new one has a double gamma pole. This contradicts (2). Therefore \(T(C)\subset C\).

Apply the same argument to the inverse identity, with the two core periods interchanged. It gives \(T^{-1}(C)\subset C\). Thus both \(T\) and \(T^{-1}\) have nonnegative matrices, by continuity on the closed orthant. An invertible nonnegative matrix with nonnegative inverse is monomial: in the off-diagonal entries of \(TT^{-1}=I\), nonnegative summands cannot cancel, forcing disjoint singleton supports. The sum-preservation condition makes each nonzero entry one. Hence \(T\) is a permutation. ∎

The identity is known throughout the positive intersection from its original real open subset by holomorphy. The limiting argument uses only that connected intersection and its open face; it does not move a Barnes contour across a pole.

The [algebraic target helper](barnes_target.py) remains a valid test of the formal gamma weight and Jacobian. Its synthetic nonpermutation match is not realizable by the standard positive core periods in (2). A different class of endpoint functions, whose value vanishes or diverges on the relevant face, would need a separate analysis.

## A facet obstruction for local gamma arguments

Consider a fixed-target core identity, allowing a parameter permutation, with multiplier

\[
F(\alpha)=\prod_{L\in\mathcal A}\Gamma(L(\alpha))^{E_L},
\qquad E_L\in\mathbb Z\setminus\{0\}.
\tag{3}
\]

The set of distinct nonzero homogeneous real linear forms \(\mathcal A\) is finite; identical forms have already been combined. Assume all these forms are positive on some nonempty open subcone of \(C\). Suppose the core identity holds on that cone for every positive integer total \(k=a+b+c\).

**Lemma.** Every surviving argument form in (3) must be positive throughout \(C\). Equivalently, its coefficients in \(a,b,c\) are nonnegative and not all zero.

**Proof.** If not, the common argument-positivity cone

\[
K=C\cap\bigcap_{L\in\mathcal A}\{L>0\}
\]

has a facet inside \(C\). Choose a generic point \(v\) of that facet, normalized by \(v_a+v_b+v_c=1\). The argument forms vanishing there are positive multiples of one form \(L_0\); every other argument is strictly positive there. Positive proportionality follows from their common positive chamber.

Among the surviving arguments on this ray, choose the largest multiple \(L_*=c_*L_0\). Choose \(w\) with coordinate sum zero and \(L_*(w)=-1\). Such a vector exists because a form vanishing at the interior point \(v\) cannot be a multiple of the positive sum form. For sufficiently large positive integer \(k\), the point

\[
\alpha_k=kv+w
\]

lies in \(C\) and has total \(k\). At this point, \(L_*(\alpha_k)=-1\). Every smaller multiple of \(L_0\) lies strictly between \(-1\) and zero, and every nonproportional argument is positive. Thus exactly one surviving gamma factor has a pole. Its nonzero exponent makes \(F\) have either a zero or a pole.

For this fixed integer \(k\), the identity extends meromorphically from the original chamber to the connected positive-core tube. Both endpoint core periods are finite and strictly positive at \(\alpha_k\); their quotient cannot have a zero or pole. This contradiction proves the lemma. ∎

The proof does not assume that gamma factors with proportional arguments are independent. It uses the first negative pole of the largest surviving multiple, where none of the smaller multiples is singular.

The [effective-bound supplement](gamma-domain-rigidity.md) gives an explicit sufficient integer dimension from the chosen facet point and perturbation vector. It is part of the same proposed derivation, not a separate independent review.

## Integer-form consequence

For star/twist/reflection counters, complement symmetry pairs \(L\) with \(2r-L\), where \(r=a+b+c\). Applying the lemma to both forms forces

\[
0<L<2r\quad\text{throughout }C.
\]

If all argument coefficients are integers, they lie in \(\{0,1,2\}\). The [full-cone physical gamma rigidity theorem](physical-gamma-rigidity.md) therefore applies even when the original certificate was established only on a smaller chamber. If its multiplier becomes one on \(r=1\), the combined gamma counter must be empty, and the multiplier is identically one in every dimension.

Thus chamber restrictions may enable useful intermediate graph moves, but they do not create a hidden dimension-specific integer-form gamma multiplier between the standard fixed core endpoints. Rational argument coefficients are not covered by the finite twelve-pair rigidity theorem. The [chamber-cycle exploration](chamber-gamma-cycle.md) retains explicit examples and separate obstructions in those broader classes.
