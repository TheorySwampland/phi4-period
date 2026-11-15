# Physical gamma rigidity in the full-cone integer class

Research date: 2026-11-15. This note separates a genuine specialization mechanism from an algebraic example that cannot come from the stated star moves. The result is an exact finite argument-class theorem, not a claim about every rational or chamber-dependent gamma factor.

## Necessary complement symmetry

Put \(r=a+b+c\), \(D=4r\), and \(h=2r\). For a positive star–triangle move, the three star arguments are the complements \(h-\beta\) of the triangle arguments. Therefore its gamma counter is anti-invariant under

\[
L\longmapsto 2r-L.
\]

The same holds for a safe four-star reflection. Compensated twists contribute no gamma factor. Every multiplier in this class consequently has the form

\[
F(a,b,c)=\prod_L
\left(\frac{\Gamma(L)}{\Gamma(2r-L)}\right)^{e_L}.
\tag{1}
\]

Arguments are identified up to complement; the middle argument \(L=r\) cancels.

If every argument is an integer linear form strictly between zero and \(2r\) throughout \(a,b,c>0\), each coefficient is 0, 1, or 2. Excluding 0, \(2r\), and the self-complementary form \(r\) leaves twelve complementary pairs.

## Rigidity theorem

**Theorem.** In this integer-form full-cone class, if (1) is constant on any open part of \(a+b+c=1\), every exponent \(e_L\) is zero. The constant is one, and the multiplier is identically one in all dimensions.

**Proof.** Representatives for the twelve pairs can be chosen as

\[
\begin{gathered}
a,\ b,\ c,\quad r-a,\ r-b,\ r-c,\\
2a,\ 2b,\ 2c,\\
r+a-b,\quad r+a-c,\quad r+b-c.
\end{gathered}
\]

Set \(r=1\) and \(c=1-a-b\), and consider the resulting meromorphic functions on \(\mathbb C^2\). Equality on a real open set implies a meromorphic identity.

The last three factors have pole hyperplanes in the three distinct directions \(a-b\), \(a-c\), and \(b-c\). None of the other nine factors has a pole hyperplane in those directions. A generic point on one such pole hyperplane therefore forces the corresponding exponent to vanish.

For the factor represented by \(2a\), the hyperplane \(a=-1/2\) is a pole, while the factors represented by \(a\) and \(1-a\) are regular and nonzero there. The other directions do not contribute at a generic point of that hyperplane. Hence its exponent is zero. The same reasoning removes \(2b\) and \(2c\).

Among the remaining six factors, the hyperplane \(a=0\) is a pole only of the factor represented by \(a\), and \(a=1\) is a pole only of the factor represented by \(1-a\), again at generic points. Their exponents vanish. Repeat for \(b,c\). All exponents are zero, proving the claim. ∎

Thus an empty gamma counter is a complete test for a pointwise physical-unit multiplier within this particular class. Allowing signed residual graph edges does not change this conclusion if the local gamma arguments remain in the same full-cone integer class. Rational argument forms or arguments positive only on a smaller chamber are outside the theorem.

## A rejected algebraic example

There do exist nontrivial homogeneous gamma quotients that become one on \(r=1\). For example,

\[
E_r(a,b)=
\frac{\Gamma(r+a)\Gamma(r+2b)\Gamma(2a)\Gamma(b)}
{\Gamma(a)\Gamma(2b)\Gamma(r+2a)\Gamma(r+b)}.
\tag{2}
\]

Gamma recurrence gives \(E_1=1\). At \(r=2\),

\[
E_2(a,b)=
\frac{(a+1)(2b+1)}{(2a+1)(b+1)},
\]

which is \(15/14\) at \(a=1/2,b=3/4,c=3/4\). The [exact record](dimension-specific-gamma.json) and [gamma-shift helper](physical_gamma.py) retain this calculation.

However, (2) fails the complement anti-symmetry required in (1). Some of its arguments also fail the full-cone upper bound \(L<2r\). It is therefore only an example of gamma specialization, not an admissible star-certificate potential and not a graph counterexample.

The [scalar gamma analysis](scalar-gamma-charge.md) instead imposes complement symmetry and the appropriate degree charge before testing rational arguments. Those candidates belong to a different class: at the physical dimension the arguments are fixed rational numbers, so the meromorphic two-variable pole argument above does not apply.

The later [scalar gamma rigidity theorem](scalar-gamma-rigidity.md) excludes every nonzero direct rational scalar counter between primitive uniform four-regular endpoints using graph Lucas congruences. That result is separate from the parameter-dependent theorem here.

## Search consequence

A physical-unit counterexample search must retain the local move restrictions as well as gamma identities. The present full-cone integer search can safely demand an empty counter for a pointwise core identity. The later [endpoint-domain lemma](core-gamma-domain.md) extends this conclusion to integer-form counters first justified only on a smaller chamber: every surviving argument must actually be positive on the whole endpoint cone. The same note rules out nonpermutation Barnes-compatible linear targets for standard cores. Rational parameter-dependent arguments and more general endpoint functions require separate arguments; they are not settled by the twelve-pair theorem alone.
