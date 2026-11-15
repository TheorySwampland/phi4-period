# Residue-direction balance for a rational Gamma counter

Research date: 2026-11-15. This note characterizes part of the residue filter for a parameter-dependent rational Gamma counter. It gives an exact denominator condition and a nonzero complementary counter passing every residue test. The example does **not** have a physical-unit Gamma specialization and is not a graph certificate.

## Residue hypothesis

Put \(r=a+b+c\). Let \(E_L\in\mathbb Z\) be a finite counter of nonzero rational linear forms \(L\), positive on the cone \(a,b,c>0\), and let \(q\) be a common coefficient denominator. The input to this note is the family of rational-function identities

\[
\prod_{L:\,(qL)(\xi)\not\equiv0\pmod q}L(a,b,c)^{E_L}=1
\qquad\bigl(\xi\in(\mathbb Z/q\mathbb Z)^3\bigr).
\tag{R}
\]

In the proposed graph application, this condition comes from comparing two divisibility strata of the periodic reflection factor along every positive integer ray. It does not assert that a higher-degree ray constant is one. The statements below are algebraic consequences of (R), independent of that analytic derivation.

## Exact denominator condition

Every positive rational direction has a unique primitive vector \(V\in\mathbb Z_{\ge0}^3\). Write its forms as

\[
L=\frac m d V,\qquad m,d\in\mathbb Z_{>0},\qquad \gcd(m,d)=1.
\]

Here \(d\) is the reduced coefficient denominator, and \(L(x)\) is integral at an integer vector \(x\) exactly when \(d\mid V(x)\). Define

\[
S_d(V)=\sum_{L=(m/d)V}E_L.
\]

**Lemma.** The factor-degree part of (R), separately in every true rational direction, is equivalent to

\[
S_d(V)=0\qquad(d>1).
\tag{1}
\]

Integer forms are invisible to this condition.

**Proof.** Unique factorization gives

\[
\sum_{d\nmid V(\xi)}S_d(V)=0.
\tag{2}
\]

The map \(V:(\mathbb Z/q\mathbb Z)^3\to\mathbb Z/q\mathbb Z\) is surjective because the coefficients of \(V\) have greatest common divisor one. Thus (2) holds with \(V(\xi)\) replaced by every residue \(k\). At \(k=1\), it says \(\sum_{d>1}S_d(V)=0\). Subtracting from this equality gives \(\sum_{1<d\mid k}S_d(V)=0\). Taking \(k\) through the divisors of \(q\) and applying divisor induction proves (1). Conversely, (1) makes (2) immediate. ∎

The complement operation preserves the reduced denominator. Indeed, the numerator vector of \(2r-(m/d)V\) is \(2d\mathbf1-mV\). Its coefficient gcd is relatively prime to \(d\): a prime dividing both would divide every coefficient of the primitive vector \(V\). Consequently, complement antisymmetry can be analyzed separately at each reduced denominator, but it may connect several different true rational directions at that denominator.

## Prime-denominator constant condition

Suppose now that the only noninteger forms have denominator a prime \(p\), and (1) holds. Write them as \((m/p)V\). The remaining constant part of (R) is equivalent to the following condition for every projective direction \(\mathcal V\in\mathbb P^2(\mathbb F_p)\) and every ordinary prime \(\ell\):

\[
\sum_{L=(m/p)V:\,[V\bmod p]=\mathcal V}
E_L\,v_\ell(m)=0.
\tag{3}
\]

The denominator contribution vanishes by (1). To prove that these conditions are separate, use the functions

\[
I_{\mathcal V}(\xi)=\mathbf1_{V(\xi)\ne0}
\quad\text{on }\mathbb F_p^3.
\]

Their Gram matrix has diagonal \(p^2(p-1)\) and off-diagonal \(p(p-1)^2\): two distinct directions define independent linear equations. The matrix is positive definite, since its diagonal minus its off-diagonal is \(p(p-1)>0\). The functions are therefore linearly independent over \(\mathbb Q\). Applying this to each prime valuation of the constant part of (R) gives (3), and the converse follows by reconstruction of positive rational constants.

Several true rational directions may reduce to the same projective direction modulo \(p\). Equation (3) balances their scalar factors collectively; it does not balance each true direction separately.

## A denominator-five circulation

For a linear form \(V\), set

\[
W=5r-V,\qquad X=\frac{5r+V}{3},\qquad
Y=\frac{10r-V}{3},
\]

and define the formal Gamma quotient

\[
C_V=
\frac{\Gamma(2V/5)\Gamma(3Y/5)\Gamma(W/5)\Gamma(2X/5)}
{\Gamma(2W/5)\Gamma(V/5)\Gamma(3X/5)\Gamma(2Y/5)}.
\tag{4}
\]

Use either \(V_i=r+3i\), for \(i=a,b,c\), or \(V_r=r\). For \(V_a\), the primitive coefficient vectors of \((V,W,X,Y)\) are

\[
(4,1,1),\quad(1,4,4),\quad(3,2,2),\quad(2,3,3).
\]

The other coordinate cases are permutations. For \(V_r\), the four forms are \(r,4r,2r,3r\). Every Gamma argument in (4) is positive on the full cone and has coefficients strictly between zero and two.

The four identities

\[
2V+2W=10r,\quad V+3Y=10r,\quad
3X+W=10r,\quad2X+2Y=10r
\]

show complement antisymmetry about \(r\). In each true direction, the exponents sum to zero. For a coordinate case, all four vectors are projectively proportional modulo five. Thus at a fixed residue either all eight displayed arguments are nonintegral or none is. In the former case their rational-function product is one, since the scalar products on both sides are \(2\cdot3\cdot1\cdot2\). This proves (R) for each \(C_{V_i}\). The same argument works for \(C_{V_r}\).

The signed sum of Gamma arguments in (4) is

\[
\sum_LE_LL=\frac{4V-10r}{15}.
\]

It equals \(\tfrac25(2i-r)\) for \(V_i=r+3i\), and \(-2r/5\) for \(V_r=r\). Therefore

\[
F=\frac{C_{V_a}C_{V_b}C_{V_c}}{C_{V_r}}
\tag{5}
\]

is a nonzero rational-form counter with complement antisymmetry, zero argument-sum charge, full-cone argument bounds, and every residue identity (R).

## The physical specialization still fails

The example (5) deliberately stops short of the physical-unit hypothesis. On \(r=1\), put \(x=(1+3a)/5\). Its coordinate factor is

\[
C_{V_a}=
\frac{\Gamma(2x)\Gamma(2-x)\Gamma(1-x)\Gamma(2(1+x)/3)}
{\Gamma(2-2x)\Gamma(x)\Gamma(1+x)\Gamma(2(2-x)/3)}.
\]

At \(a=-7/6\), hence \(x=-1/2\), the factor \(\Gamma(2x)\) has a pole. The other arguments are \(5/2,3/2,1/3\) in the numerator and \(3,-1/2,1/2,5/3\) in the denominator, so none cancels that pole. At a generic point of this hyperplane, the factors depending on \(b\) and \(c=1-a-b\) are finite and nonzero; \(C_{V_r}(1)\) is a finite positive constant. Hence (5) has a genuine pole on its physical specialization and cannot be one there.

This supplies an exact limit to the residue-direction route: all integer-ray stratum comparisons, even with complement symmetry and zero charge, do not alone eliminate rational variable-dependent counters. The physical meromorphic divisor condition must supply additional information. The [integer-form rigidity theorem](physical-gamma-rigidity.md) uses that information directly; the present construction neither disproves a rational extension nor supplies an admissible graph identity.
