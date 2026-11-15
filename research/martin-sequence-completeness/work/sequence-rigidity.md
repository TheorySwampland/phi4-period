# Sparse-index rigidity of the Martin sequence

Research date: 2026-11-15. This is a consequence of the proposed [recovery](recovery.md), [graph bridge](graph-bridge.md), and [Mellin converse](mellin-converse.md), under exactly their graph hypotheses. It shares their pending-review status and makes no novelty claim.

## Infinite coincidence criterion

**Proposition.** Suppose two admissible completed graphs satisfy

\[
M(G_1^{[r]})=M(G_2^{[r]})
\]

for infinitely many positive integers \(r\). Then their full Martin sequences agree, their full Mellin families agree, and their periods agree.

**Proof.** An infinite set of positive integer indices is unbounded. Along that set, the size formula

\[
\frac{\log M(G_i^{[r]})}{r\log r}\longrightarrow 2|V(G_i)|-6
\]

forces equal graph size \(n\). Thus \(m=2n-4\) and \(d=m-1\) are common, and the same factorial normalization converts both Martin sequences into \(a_{i,r}=\operatorname{CT}F_i^r\).

The saddle expansion established in the recovery argument is

\[
a_{i,r}\sim
\frac{\lambda_i^r}{(2\pi)^d}
\sum_{j\geq0}(-1)^j h_{i,j}\Gamma(d/2+j)r^{-d/2-j},
\tag{1}
\]

where \(h_{i,0}>0\) and \(\lambda_i\) is the positive minimum of \(F_i(e^y)\). Equality on the unbounded set first forces \(\lambda_1=\lambda_2=\lambda\), since otherwise the exponential rates differ.

If any density coefficient differs, let \(j\) be the first differing index. Subtract the finite asymptotic expansions through order \(j\). Then

\[
a_{1,r}-a_{2,r}
=
\frac{\lambda^r}{(2\pi)^d}
(-1)^j(h_{1,j}-h_{2,j})\Gamma(d/2+j)
r^{-d/2-j}(1+o(1)).
\]

Its coefficient is nonzero, so the difference has a fixed nonzero sign for every sufficiently large \(r\). This contradicts infinitely many coincidences. Therefore all \(h_{i,j}\) agree.

The convergent local density expansions and real analyticity on \(E>0\) give equal global densities. Hence \(I_{H_1}(s)=I_{H_2}(s)\) throughout the positive half-plane. The Mellin pole formula gives every Martin coefficient, completing the proof. ∎

The use of the Mellin converse in the last step is essential: equality of all formal saddle coefficients alone would not ordinarily rule out an exponentially small difference of two sequences. Here equality of the analytic densities removes that ambiguity.

## Eventual comparison

For any two admissible completed graphs, exactly one of the following alternatives holds:

* Their Martin sequences agree identically.
* The first Martin sequence is strictly larger at every sufficiently large index.
* The second Martin sequence is strictly larger at every sufficiently large index.

For unequal vertex counts, the graph with more vertices eventually has the larger Martin value by the size-growth formula. At the same size, unequal minima \(\lambda_i\) decide the comparison exponentially. At the same size and minimum, the first differing density coefficient decides the eventual sign by (1). If there is no differing density coefficient, the sequences agree identically.

Thus distinct admissible Martin sequences have only finitely many coincidences and cannot have infinitely many order reversals. This statement gives no explicit or uniform bound on the last coincidence. In particular, it does not turn any specified finite prefix into a complete test.

The same reasoning applies to equality of \(I_{H_1}(s_j)\) and \(I_{H_2}(s_j)\) on any real sequence \(s_j\to+\infty\). Their Laplace expansions first recover \(\lambda\), then \(d\), then every \(h_j\), without requiring a density condition on the set of samples. This uses analytic level-set densities; it is not a general sparse moment-determinacy assertion.

## Certificate consequence

It suffices to prove a Martin identity on any infinite arithmetic progression, for example

\[
M(G_1^{[qr]})=M(G_2^{[qr]})\qquad(r\geq1)
\]

for one fixed positive integer \(q\). Consequently, a direct homogeneous weighted-graph certificate may use rational coefficients of the duplication parameter, provided:

1. Every intermediate edge multiplicity is nonnegative and integral on that progression.
2. Every star or twist operation meets its exact combinatorial hypotheses there.
3. The final factorial multiplier cancels to one.
4. The endpoints are the complete duplicated graphs \(G_i^{[qr]}\), or a complete summation covering all transition terms at those indices.

This gives a possible extension of the [star–triangle route](star-triangle-certificate.md) to rational parameter weights. A certificate only for a sublattice of transition-core triples is insufficient: the first-transition sum also contains triples outside that sublattice. The entire duplicated graph identity, or its full transition sum, must first be proved on an infinite set of indices.
