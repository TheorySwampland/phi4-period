# A finite physical Gamma divisor criterion

Research date: 2026-11-15. For rational complementary Gamma counters on the full positive cone, physical divisor cancellation has an exact finite description: a periodic lattice measure and a finite center measure must both cancel in every gradient direction. A further exact prime-valuation condition removes the residual exponential and gives a complete finite test for physical constancy. It does not decide whether the remaining constant value equals one. These are proposed derivations from the standard Gamma identities cited below, pending independent review.

## One gradient direction

Put \(r=a+b+c\), specialize to \(r=1\), and group the nonconstant Gamma arguments by their physical gradient direction. Distinct gradient directions have distinct generic pole hyperplanes, so their divisors must cancel separately. Factors depending only on \(r\) have no physical divisor and are omitted here.

Choose an affine coordinate \(t\) in one gradient direction whose range on the closed positive simplex is \([0,1]\). For each complementary pair, choose its positive-slope representative. The full-cone coefficient bound then gives

\[
Q_i(t)=\frac{\Gamma(u_it+v_i)}{\Gamma(2-u_it-v_i)},
\qquad u_i>0,\quad 0\leq v_i\leq2-u_i,
\]

with rational \(u_i,v_i\). Consider \(\prod_iQ_i^{e_i}\), \(e_i\in\mathbb Z\). Define locally finite atomic measures

\[
\mu_i=\sum_{k\in\mathbb Z}\delta_{(k-v_i)/u_i},
\qquad
\nu_i=\delta_{(1-v_i)/u_i},
\]

and their signed sums \(\mu=\sum_i e_i\mu_i\), \(\nu=\sum_i e_i\nu_i\). The measure \(\mu\) records the full integer-argument lattice. The finite measure \(\nu\) records its omitted center, where the argument equals one.

**Lemma.** The physical divisor of \(\prod_iQ_i^{e_i}\) vanishes if and only if

\[
\mu=0\qquad\text{and}\qquad\nu=0.
\tag{1}
\]

**Proof.** Use the convention that zeros have positive divisor coefficient. The divisor of one factor is

\[
D_i=-\sum_{k\leq0}\delta_{(k-v_i)/u_i}
    +\sum_{k\geq2}\delta_{(k-v_i)/u_i}.
\]

Every pole lies at \(t\leq0\), every zero at \(t\geq1\), and there is no pole or zero between them. Consequently, as restrictions of atomic measures,

\[
D_i=-\mu_i+\nu_i\quad(t\leq0),\qquad
\mu_i=\nu_i\quad(0<t<1),\qquad
D_i=\mu_i-\nu_i\quad(t\geq1).
\tag{2}
\]

The endpoint formulas include possible centers at zero or one. Since the \(u_i\) are rational, \(\mu\) has a common positive period. If \(D=\sum_i e_iD_i=0\), then sufficiently far to the left the finite measure \(\nu\) is absent, so \(\mu=-D=0\) there. Periodicity forces \(\mu=0\) everywhere. Equation (2) now forces \(\nu=0\) on all three regions. Conversely, \(\mu=\nu=0\) makes every restriction of \(D\) in (2) vanish. ∎

## Finite and geometric consequence

All lattice locations and spacings are rational. Choose a common rational mesh containing every lattice and then a common integer period on that mesh. The condition \(\mu=0\) is the finite set of coefficient equations in one period. The condition \(\nu=0\) is a finite set of coefficient equations at the distinct center locations. Thus (1) supplies an exact finite linear filter for any fixed finite rational counter support; no infinite hyperplane list or numerical Gamma evaluation is needed.

The center condition gives a useful second direction balance. Within a physical gradient class, arguments share a center precisely when their homogeneous forms \(L_i-r\) are positively proportional after choosing the positive-gradient representatives. Their exponents must sum to zero separately in each such class. This differs from the [integer-ray residue balance](residue-direction-balance.md), which balances forms along the original directions \(L_i\), separately at every exact coefficient denominator.

The two conditions therefore constrain different geometry: the residue test uses homogeneous directions through zero, whereas physical divisor cancellation also sees directions through the central form \(r\) and the complete rational pole lattices. No general theorem here says their intersection consists only of scalar factors. The [denominator-five classification](rational-gamma-five.md) proves that intersection result in its bounded support, and zero size charge then eliminates the remaining scalar counter.

## Exact exponential remainder

The residual exponential can also be determined without assuming any independence of Gamma values. Fix one gradient class and write \(F_g(t)=\prod_iQ_i(t)^{e_i}\). Away from the individual Gamma poles,

\[
\frac{d^2}{dt^2}\log F_g(t)
=\sum_i e_i u_i^2
\bigl(\psi'(u_it+v_i)-\psi'(2-u_it-v_i)\bigr).
\tag{3}
\]

The standard [trigamma series, DLMF 5.15.1](https://dlmf.nist.gov/5.15.E1), expands this as

\[
\sum_i e_i\left(
\sum_{k\leq0}\frac1{(t-(k-v_i)/u_i)^2}
-\sum_{k\geq2}\frac1{(t-(k-v_i)/u_i)^2}
\right).
\tag{4}
\]

These sums converge absolutely and locally uniformly off their discrete pole sets. Their coefficient at each location is the negative of the physical divisor coefficient. Hence divisor cancellation makes (4) identically zero. The logarithmic derivative is therefore a constant \(A_g\), giving

\[
F_g(t)=C_g\exp(A_gt),\qquad C_g>0.
\tag{5}
\]

The positivity follows from real \(0<t<1\), where every individual Gamma argument lies in \((0,2)\). This derivation does not require an entire-function growth theorem or an unproved choice of logarithmic branch.

The condition \(\mu=0\) implies \(\sum_i e_i u_i=0\): each lattice has \(u_iT\) atoms in a common period of length \(T\). Evaluate the logarithmic derivative along \(t=iR\), \(R\to+\infty\). The standard [digamma asymptotic, DLMF 5.11.2](https://dlmf.nist.gov/5.11.E2), gives

\[
\psi(v_i+i u_iR)+\psi(2-v_i-i u_iR)
=2\log R+2\log u_i+o(1).
\]

The imaginary logarithmic terms cancel and the common \(\log R\) coefficient vanishes. Consequently

\[
\boxed{A_g=2\sum_i e_i u_i\log u_i.}
\tag{6}
\]

## Complete finite constancy criterion

Let \(\theta=(a,b)\), with \(c=1-a-b\), and write each normalized gradient coordinate as \(t_g(\theta)\). After the lattice and center conditions have passed in every class, (5) gives

\[
F(\theta)=C\exp\!\left(\sum_g A_g t_g(\theta)\right).
\]

Factors depending only on \(r\) are included in the constant \(C\). Therefore physical constancy is equivalent to

\[
\sum_g A_g\nabla_\theta t_g=0.
\tag{7}
\]

Every \(u_i\) and every component of \(\nabla t_g\) is rational. Factoring the positive rational numbers \(u_i\) into primes turns (7) into the finite rational linear system

\[
\boxed{
\sum_{g,i}e_i u_i\,v_p(u_i)\,\nabla_\theta t_g=0
\quad\text{for every prime appearing in some }u_i.
}
\tag{8}
\]

Indeed a rational linear relation among the logarithms of distinct primes is zero precisely when all its coefficients vanish: clear denominators, exponentiate, and use unique factorization. Thus the lattice rows, center rows, and (8) form a complete exact finite criterion for constancy on the physical simplex. No numerical Gamma evaluation is used.

For a common coefficient denominator \(q\), the finite lattice rows need no enormous common rational grid. In a normalized gradient class, write \(u_i=k_i/q\) and \(v_i=m_i/q\), where \(k_i\) is the difference between the largest and smallest coefficient numerators of the argument. Then \(1\leq k_i\leq2q\), and \(q\) is a common period. The \(i\)-th lattice has exactly \(k_i\) rational locations in that period. Store these finite locations directly and compare exact rational keys. The center has location \((q-m_i)/k_i\); the primes in (8) divide some \(k_i\) or \(q\). This gives a concrete finite construction of every row for any fixed support.

The value of the resulting constant is a separate question. It can contain constant Gamma factors, and this note supplies no general decision procedure for whether that value equals one. Nor does physical constancy alone show that a counter is realizable between graph endpoints or that its all-dimensional multiplier is trivial. The residue conditions, charge, and endpoint information retain their independent roles.
