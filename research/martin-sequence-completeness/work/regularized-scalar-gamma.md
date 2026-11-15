# Meromorphic extension of scalar Gamma rigidity

Research date: 2026-11-15. This gives a sufficient extension to regularized scalar manipulations when they establish an actual meromorphic identity between the ordinary endpoint period families. Negative Gamma slopes are then impossible, even in the presence of a rational prefactor. The rational-slope case reduces to the existing rigidity theorem. A formal regularized chain at dimension four, or only its integer-dimensional samples, does not by itself establish the required family identity. The elementary pole lemma is independent of the proposed graph interpolation results; the final graph-rigidity conclusion retains their pending-review status.

## Required endpoint identity

Let \(G_1,G_2\) be primitive completed four-regular graphs, with normalized homogeneous periods \(J_i(s)\). The sufficient analytic hypothesis is an identity

\[
J_2(s)=R(s)g(s)J_1(s),\qquad
g(s)=\prod_{c\in C}\Gamma(cs)^{e(c)},
\tag{1}
\]

meromorphic on \(\Re s>0\), where \(C\) is a finite set of nonzero real slopes, \(e(c)\in\mathbb Z\), and \(R\) is a nonzero rational function. Equal slopes have already been merged. The endpoint functions in (1) are the ordinary Schwinger-normalized graph families, not separately chosen finite parts of divergent intermediate integrals. In particular, they are holomorphic near every positive real \(s\), with finite strictly positive values there.

It is enough to establish (1) on a nonempty open subset, or a positive real interval, if both sides are already meromorphic on the connected right half-plane: the identity theorem then supplies the stated hypothesis. A single value \(s=1\), or the discrete set of positive integers, has no such interior accumulation point.

## Elimination of a negative slope

**Lemma.** Under (1), every negative slope has zero merged counter.

**Proof.** Suppose \(-a_*\), with \(a_*>0\), has the largest magnitude among the remaining negative slopes. At

\[
s_p=p/a_*,
\]

the factor \(\Gamma(-a_*s)^{e(-a_*)}\) has a nonzero zero or pole order whenever \(p\) is a positive prime.

For any smaller negative slope \(-a\), a pole at \(s_p\) would require \(p(a/a_*)\) to be an integer. This never occurs if \(a/a_*\) is irrational. If \(a/a_*=m/n\) is reduced with \(0<m<n\), it requires \(n\mid p\), which excludes all sufficiently large primes. Positive-slope Gamma factors are finite and nonzero at every \(s_p>0\). Finally, \(R\) has only finitely many zeros and poles, so infinitely many sufficiently large \(s_p\) avoid them too.

At each of those points the right side of (1) has a nonzero zero or pole order, whereas \(J_2/J_1\) is holomorphic and nonzero. This is impossible. Remove the largest negative slope and repeat over the finite list. ∎

When \(R=1\), the shorter nearest-pole proof suffices: at \(s=1/a_*\), all smaller negative Gamma arguments lie in \((-1,0)\), while all positive ones are positive. The infinite-prime version is needed because a rational prefactor might cancel that first pole, but cannot cancel infinitely many isolated ones.

## Complementary reduction

Suppose the merged counter obeys the scalar complement relation

\[
e(c)=-e(2-c),
\tag{2}
\]

with no residual zero-slope factor. Extend \(e\) by zero outside its finite support, including \(e(0)=0\). The lemma eliminates \(c<0\); relation (2) then eliminates \(c>2\). It also gives \(e(2)=0\) and \(e(1)=0\). Thus the only possible remaining slopes satisfy

\[
0<c<2,\qquad c\ne1.
\]

**Rational-slope corollary.** Assume, in addition, that the remaining slopes are rational, \(R\in\mathbb Q(s)^\times\), and the size charge has its usual value

\[
\sum_c c\,e(c)=-(m_2-m_1),\qquad m_i=2|V(G_i)|-4.
\tag{3}
\]

Then [rational-prefactor rigidity](rational-prefactor-rigidity.md) applies and gives

\[
e(c)=0\text{ for every }c,\qquad R(s)=1,
\qquad J_1(s)=J_2(s),
\]

with equal endpoint sizes and complete Martin sequences. For \(R=1\), the needed result is already [scalar Gamma rigidity](scalar-gamma-rigidity.md). Once (1) is established, these proofs use the endpoint identity and counter conditions; they do not need the intermediate regularized expressions to be separately convergent.

This is a sufficient regularization extension. It is not a rule asserting that a formal regularized local manipulation automatically proves (1).

## Real-weight parameter family

For arbitrary real slopes, the negative-slope elimination is unconditional under (1). Applying the rational rigidity theorem afterward requires an additional justification; positivity of the surviving slopes does not itself rationalize a previously divergent chain.

A sufficient justification is a **joint meromorphic parameter identity**. Fix the finite move topology and the rational affine equations imposing uniform endpoints. Suppose the claimed regularized identity is established jointly in \(s\) and the free weight parameters throughout a nonempty relatively open neighborhood of this affine parameter locus. Require the slopes to be rational affine functions of those parameters, the rational prefactor to depend rationally on them, and the chosen point to avoid residual zero-slope singularities. Exact support zeros are retained as rational linear equations; nonzero slope and support signs can be retained as strict inequalities.

The rational-density argument in [finite-certificate rationalization](finite-certificate-rationalization.md) then supplies a nearby rational parameter point at which the same **already proved** meromorphic endpoint identity holds. The rational-slope corollary establishes equality of the fixed endpoint families. Returning to the original real parameter value in (1) therefore gives \(R(s)g(s)\equiv1\).

This also forces the original real counter to empty. Negative slopes have already vanished. If a positive slope remained, choose the largest one and use sufficiently large prime-indexed negative poles, exactly as in the lemma with signs reversed. Smaller positive slopes miss those poles, while a rational prefactor can cancel only finitely many. Hence no positive counter survives, and \(R=1\).

A one-variable identity at one fixed irrational weight vector does not, by itself, supply the joint-parameter hypothesis. The present note proves negative-slope elimination in that situation but does not silently infer rationalization or full real-slope rigidity from it.

## Integer-sample ambiguity

The positive Dirichlet-auxiliary transfer argument cannot simply be reused with negative slopes: its positive measures are then unavailable. There is a concrete complementary Gamma ambiguity.

Define

\[
F_c(s)=
\frac{\Gamma(-2s)\Gamma(-3s)\Gamma(3s)\Gamma(8s)}
{\Gamma(-s)\Gamma(-6s)\Gamma(4s)\Gamma(5s)}.
\tag{4}
\]

Its counter satisfies (2), has equal numerator and denominator counts, and has slope sum four, consistent with the formal size charge \(m_2-m_1=-4\). [Gamma reflection](https://dlmf.nist.gov/5.5.E3) gives the exact meromorphic identity

\[
F_c(s)=\bigl(4\cos^2(\pi s)-3\bigr)G(s),
\qquad
G(s)=\frac{\Gamma(s)\Gamma(6s)\Gamma(8s)}
{\Gamma(2s)\Gamma(4s)\Gamma(5s)}.
\tag{5}
\]

For completeness, the trigonometric factor is

\[
\frac{\Gamma(2s)\Gamma(-2s)\Gamma(3s)\Gamma(-3s)}
{\Gamma(s)\Gamma(-s)\Gamma(6s)\Gamma(-6s)}
=\frac{\sin(\pi s)\sin(6\pi s)}
{\sin(2\pi s)\sin(3\pi s)}
=4\cos^2(\pi s)-3.
\]

Every positive-integer singularity in (4) is removable, and

\[
F_c(k)=G(k)>0\qquad(k=1,2,\ldots).
\]

Yet \(F_c(1/6)=0\), and \(F_c(1/2)=-3G(1/2)<0\), while \(G\) is finite and strictly positive throughout the positive axis. Thus all integer samples can coincide with a different positive Gamma interpolant without identifying the original mixed-sign meromorphic multiplier.

This is an algebraic sampling example, not a pair of graph endpoints. It shows why a general mixed-sign interpolation step is invalid; additional graph-specific information would be needed to recover the original function from integer identities alone.

## Zero slope and finite part

A formal factor \(\Gamma(0\cdot s)\) is undefined for every \(s\). It is not a meromorphic function to which (1) applies. Such a factor must first be resolved in a specified analytic regulator, keeping the complete endpoint identity and all normalization factors.

Some zero-slope limits merely produce rational prefactors. For example,

\[
\lim_{\epsilon\to0}\frac{\Gamma(\epsilon s)}{\Gamma(\epsilon)}=\frac1s.
\]

If the resulting full identity has the form (1), the rational-prefactor theorem still covers it. The fact that a regulator was used is not itself an escape.

The **final** counter must still satisfy complementarity and the endpoint normalization balance. Removing a singular zero-slope factor can destroy that property. For example,

\[
\lim_{\epsilon\to0}
\epsilon\,\frac{\Gamma(\epsilon)}{\Gamma(2s-\epsilon)}
=\frac1{\Gamma(2s)}.
\]

The surviving slope-two factor has no slope-zero partner. This limit is not itself a graph identity, but it illustrates why complementarity of the unprocessed formal expression cannot replace checking the actual renormalized multiplier.

Other regularized cancellations leave terms outside a multiplicative homogeneous Gamma quotient. If

\[
I(s,\epsilon)=\frac{A(s)}\epsilon+B(s)+O(\epsilon),
\qquad c(s,\epsilon)=c_0(s)+\epsilon c_1(s)+O(\epsilon^2),
\]

then

\[
\operatorname{FP}_{\epsilon=0}[cI]
=c_0B+c_1A.
\tag{6}
\]

The residue term cannot be recovered by multiplying the two finite parts. A concrete Gamma example is

\[
\lim_{\epsilon\to0}\Gamma(\epsilon)
\left[\frac{\Gamma(as+\epsilon)}{\Gamma(as)}-1\right]
=\psi(as),\qquad a,s>0,
\tag{7}
\]

where \(\psi\) is the logarithmic derivative of Gamma. This is a finite derivative contribution, not the original pure Gamma-counter expression. Likewise, shifting a Barnes contour across a pole adds its residue; a correct endpoint relation can acquire additive terms instead of remaining \(J_2=FJ_1\).

Equations (6)–(7) identify a real analytic mechanism outside the rigidity hypotheses. They do not establish that such a mechanism produces a primitive-period counterexample. A dimension-four finite-part calculation must retain these terms and prove its own endpoint identity; deleting a zero coefficient times a pole, or silently discarding contour residues, does not provide one.
