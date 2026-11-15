# Rigidity of complementary scalar Gamma certificates

Research date: 2026-11-15. This proves that a homogeneous convergent scalar star/twist/reflection chain between primitive uniformly weighted four-regular endpoints has zero Gamma counter. It applies at every rational denominator and across potentially different endpoint sizes, without assuming physical multiplier one or pairing the lower arguments. The theorem uses the proposed [Gamma-period transfer](gamma-period-transfer.md) and [saddle obstruction](gamma-asymptotic-obstruction.md), and shares their pending-review status. The additional input is an elementary Lucas congruence of the graph constant-term sequences. The result is a rigidity theorem for this certificate class, not a proof of the unrestricted numerical-period converse.

**Finite real-weight extension:** [certificate rationalization](finite-certificate-rationalization.md) removes rational internal weights for a finite strictly convergent chain with the stated uniform endpoints. It also supplies the homogeneous lift from a numerical four-dimensional witness and proves that the original real Gamma counter is empty.

## Statement

Let \(G_1,G_2\) be primitive completed four-regular graphs and put

\[
n_i=|V(G_i)|,\qquad m_i=2n_i-4,\qquad S=m_2-m_1.
\]

Suppose a homogeneous convergent scalar certificate gives a period multiplier

\[
J_2(s)=f(s)J_1(s),\qquad
f(s)=\prod_{j=1}^{2q-1}\Gamma(js/q)^{E_j},
\tag{1}
\]

with integer counter and rational denominator \(q\geq2\), satisfying

\[
E_j=-E_{2q-j},\qquad E_q=0,
\qquad \sum_j jE_j=-qS.
\tag{2}
\]

These are the complement and size-charge conditions of scalar star insertion, contraction, and four-star reflection. The same chain is assumed valid in each positive integer dimension \(4s\), as in the transfer theorem.

**Theorem, conditional on the stated transfer and saddle results.** Every \(E_j=0\). Consequently \(S=0\), the endpoint vertex numbers agree, the full homogeneous periods agree, and all replicated Martin invariants agree.

No condition \(E_j=E_{q-j}\) is imposed. The theorem therefore includes, and strengthens, the earlier [paired Lucas rigidity argument](lucas-gamma-rigidity.md).

## Graph normalization and Lucas congruence

For each endpoint, use the graph Laurent polynomial

\[
L_i(x)=\frac{\Psi_i(x,1)^2}{\prod_e x_e},
\qquad a_{i,r}=\operatorname{CT}L_i^r.
\]

Since \(\Psi_i\) is multiaffine, every exponent coordinate of \(L_i\) lies in \(\{-1,0,1\}\). Frobenius and a support bound give, for every prime \(p\),

\[
a_{i,lp+s}\equiv a_{i,l}a_{i,s}\pmod p
\qquad(l\geq0,\ 0\leq s<p).
\tag{3}
\]

Indeed, \(L_i^{lp+s}\equiv L_i(x^p)^lL_i(x)^s\pmod p\). Every exponent of the second factor lies in \([-s,s]^d\), whose only vector divisible coordinatewise by \(p\) is zero. Thus the two constant terms factor.

The transfer and saddle theorems supply

\[
\frac{M(G_2^{[r]})}{M(G_1^{[r]})}=\frac1{f(r)}
\qquad(r\geq1).
\tag{4}
\]

Together with the exact source normalization

\[
M(G_i^{[r]})=\frac{(r!)^{m_i}}{(2r)!}a_{i,r},
\]

this gives the positive rational sequence

\[
H_r:=(r!)^S f(r)=\frac{a_{1,r}}{a_{2,r}}.
\tag{5}
\]

For each fixed \(l\), the nonzero integer coefficients \(a_{i,l},a_{i,1}\) exclude only finitely many primes. Consequently (3) implies

\[
H_{lp+1}\equiv H_lH_1\pmod p
\tag{6}
\]

for every sufficiently large prime. The normalization (5) is essential when endpoint sizes differ.

## Denominator-compatible prime block

Fix \(h\geq1\) and specialize (6) to \(l=qh\). Choose a sufficiently large prime \(p\equiv1\pmod q\). For \(j\ne q\), define

\[
b_j=\{j/q\}=
\begin{cases}
j/q,&j<q,\\
j/q-1,&j>q.
\end{cases}
\qquad 0<b_j<1.
\]

Gamma recurrence is exact at the selected index:

\[
f(qhp+1)=f(1)
\prod_j(j/q)_{jhp}^{E_j}.
\tag{7}
\]

Here every Pochhammer length \(jhp\) is integral; no relation among Gamma values at unrelated rational arguments is needed.

In each complete block of \(p\) factors of \((j/q)_{jhp}\), exactly one factor is divisible by \(p\). In the first block its index is

\[
i_0=
\begin{cases}
b_j(p-1),&j<q,\\
b_j(p-1)-1,&j>q.
\end{cases}
\]

It lies between zero and \(p-1\) for all sufficiently large \(p\), and the factor at that index equals \(b_jp\). Subsequent blocks have respective divisible factors \((b_j+k)p\), for \(k=0,\ldots,jh-1\). For fixed \(h\), sufficiently large \(p\) makes each such factor have valuation exactly one. The other factors in each block run through all nonzero residues, with product \(-1\). Therefore

\[
\frac{(j/q)_{jhp}}{p^{jh}}
\equiv(-1)^{jh}(b_j)_{jh}\pmod p.
\tag{8}
\]

Similarly,

\[
\frac{(qhp+1)!}{p^{qh}}
\equiv(-1)^{qh}(qh)!\pmod p.
\tag{9}
\]

The total exponent of \(p\), and the total sign exponent, in \(H_{qhp+1}\) are

\[
h\sum_j jE_j+qhS=0
\]

by (2). Thus (5), (7), (8), and (9) give

\[
H_{qhp+1}\equiv
f(1)((qh)!)^S\prod_j(b_j)_{jh}^{E_j}
\pmod p.
\tag{10}
\]

The graph Lucas relation (6) gives the same left side as

\[
H_{qh}H_1=((qh)!)^Sf(qh)f(1).
\]

All factors being canceled are fixed positive rational numbers: \(f(1)=H_1\) by (5), and \(f(qh)=\prod_j\Gamma(jh)^{E_j}\) is rational by integer Gamma evaluation. After excluding finitely many additional primes, cancellation is legitimate modulo \(p\). Infinitely many primes \(p\equiv1\pmod q\) exist by [Dirichlet's theorem](https://arxiv.org/abs/0808.1408). A fixed nonzero rational number cannot vanish modulo infinitely many primes. Hence

\[
\boxed{
\prod_j(b_j)_{jh}^{E_j}
=f(qh)=\prod_j\Gamma(jh)^{E_j}
\qquad(h\geq1).
}
\tag{11}
\]

This exact necessary identity is the new graph-specific constraint.

## Rational root obstruction

Take the ratio of (11) at consecutive integers \(h+1\) and \(h\). It gives

\[
\prod_j\left[
\frac{(jh+b_j)_j}{(jh)_j}
\right]^{E_j}=1
\qquad(h\geq1).
\tag{12}
\]

Both sides are rational functions of \(h\), so equality at infinitely many positive integers makes (12) a rational-function identity.

Suppose some counter coefficient is nonzero, and let \(N\) be its largest index. Complementarity implies

\[
q<N<2q.
\]

The denominator factor \((Nh)_N\) has a zero at

\[
h_*=-1/N\in(-1/q,-1/(2q)).
\]

No denominator factor with smaller index vanishes there: this would require an integer \(k=j/N\) with \(0<j<N\). Thus the denominator contribution has nonzero order \(-E_N\) at \(h_*\).

None of the shifted numerator factors has a root in this interval. Explicitly:

* If \(j<q\), its roots are \(-1/q-k/j\), for \(k=0,\ldots,j-1\), all at or below \(-1/q\).
* If \(j>q\), its first root is \(1/j-1/q\in(-1/(2q),0)\). Its remaining roots are at or below \(-1/q\).

Therefore the numerator cannot cancel the nonzero order at \(h_*\), contradicting (12). All counter coefficients vanish. The balance (2) then gives \(S=0\), and (1), (4) supply the claimed period and Martin equalities. ∎

## Consequence and limitation

The formal nonzero vectors guaranteed at denominator 701 remain valid solutions of the earlier physical-unit, rationality, positivity, and periodic equations. They fail the additional graph Lucas identities (11). The argument excludes them without constructing a vector, searching graph paths, or computing a Martin prefix.

More generally, the result closes the entire **direct homogeneous rational scalar** star/twist/reflection multiplier route: such a chain between primitive uniform endpoints can only have multiplier one, and it preserves the complete Martin sequence. The physical-period-unit condition is a consequence, rather than an assumption.

The hypotheses remain material. A core identity followed by nontrivial Barnes integration, additive or dimension-specific identities outside the stated homogeneous local formulas, regularized or divergent intermediate steps, fixed irrational external edge data, or equality of numerical periods without such a chain remains outside the theorem and its extension. By contrast, [finite-certificate rationalization](finite-certificate-rationalization.md) shows that irrational internal weights and a numerical parameter choice made only at dimension four do not escape the rigidity result when all specified local steps are strictly convergent. Thus the original completeness problem remains open unless a separate argument shows that all physical equalities admit certificates of this restricted type.

## Targeted exact check

The [small script](scalar_gamma_lucas.py) checks the new block congruences (8)–(10) directly modulo primes for five representative counters: paired and unpaired counters, an even-denominator midpoint, and both signs of the endpoint size change. It uses two values of \(h\) and two sufficiently large primes \(p\equiv1\pmod q\) in each case. All 20 checks pass, including exact cancellation of the total \(p\)-valuation. The [record](scalar-gamma-lucas.json) retains the primes and residues. This supports the bookkeeping of the new lemma; the universal result rests on the derivation above, not on these finite examples.

    uv run research/martin-sequence-completeness/work/scalar_gamma_lucas.py
