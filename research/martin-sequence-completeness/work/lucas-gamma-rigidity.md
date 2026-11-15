# Lucas rigidity for paired scalar Gamma certificates

Research date: 2026-11-15. This proves a graph-specific obstruction beyond the periodic Gamma constraints. Conditional on the proposed [Gamma-period transfer](gamma-period-transfer.md) and [Gamma saddle obstruction](gamma-asymptotic-obstruction.md), every paired complementary scalar Gamma counter between primitive uniform four-regular endpoints is zero. The conclusion holds at every denominator and across different endpoint sizes; physical multiplier one need not be assumed. It excludes the entire formal paired denominator-701 family. The proof does not cover arbitrary unpaired counters, a Barnes-integrated core identity, or general numerical period equalities.

**Stronger continuation:** [complementary scalar Gamma rigidity](scalar-gamma-rigidity.md) removes the pairing hypothesis using denominator-compatible Lucas indices. The paired proof below remains valid as a separate derivation, but unpaired rational scalar counters are no longer an unresolved case within the direct homogeneous certificate class.

## Statement

Let a homogeneous convergent scalar certificate connect primitive completed four-regular graphs \(G_1,G_2\). Write \(n_i=|V(G_i)|\), \(m_i=2n_i-4\), and suppose its dimension-dependent period multiplier has the complementary form

\[
f(s)=\prod_{j=1}^{q-1}
\left[\frac{\Gamma(js/q)}{\Gamma((2q-j)s/q)}\right]^{e_j},
\qquad e_j\in\mathbb Z,
\qquad q\geq2.
\tag{1}
\]

Assume the **paired condition**

\[
e_j=e_{q-j}\qquad(1\leq j<q).
\tag{2}
\]

The middle coefficient at \(j=q/2\), when present, is unrestricted except by the usual size charge. That charge gives

\[
\sum_{j<q}(q-j)e_j=q(n_2-n_1).
\]

By (2), \(\sum j e_j=(q/2)\sum e_j\). Consequently

\[
S:=\sum_{j<q}e_j=2(n_2-n_1)=m_2-m_1.
\tag{3}
\]

**Theorem.** Under these hypotheses and the stated transfer/saddle premises, every \(e_j=0\). In particular, the endpoint sizes agree and the homogeneous multiplier is identically one.

## Graph Lucas relation

For each decompleted graph, fix one Schwinger parameter equal to one and use

\[
L_i(x)=\frac{\Psi_i(x,1)^2}{\prod_e x_e},
\qquad a_{i,r}=\operatorname{CT}L_i^r.
\]

Multiaffinity of \(\Psi_i\) puts every exponent coordinate of \(L_i\) in \(\{-1,0,1\}\). For a prime \(p\), Frobenius gives

\[
L_i(x)^{lp+s}\equiv L_i(x^p)^lL_i(x)^s\pmod p.
\]

If \(0\leq s<p\), every exponent of \(L_i^s\) lies in \([-s,s]^d\). Its only vector divisible coordinatewise by \(p\) is zero. Thus

\[
a_{i,lp+s}\equiv a_{i,l}a_{i,s}\pmod p.
\tag{4}
\]

This argument works independently of the two graph dimensions. It uses the cube support of the graph Laurent polynomial, rather than the proposed analytic results.

The exact Martin normalization is

\[
M(G_i^{[r]})=\frac{(r!)^{m_i}}{(2r)!}a_{i,r}.
\]

The transfer and saddle theorems imply

\[
\frac{M(G_2^{[r]})}{M(G_1^{[r]})}=\frac1{f(r)}.
\]

It follows that

\[
H_r:=(r!)^S f(r)=\frac{a_{1,r}}{a_{2,r}}.
\tag{5}
\]

Each fixed coefficient \(a_{i,l}\) is a positive integer. Therefore, for fixed \(l\), (4) allows division outside a finite set of primes and gives

\[
H_{lp+1}\equiv H_lH_1\pmod p.
\tag{6}
\]

## Exact prime block

By pairing the denominator indices in (1),

\[
f(r)=\prod_{j<q}\left(\frac{jr}{q}\right)_r^{-e_j}
\qquad(r\in\mathbb Z_{>0}),
\tag{7}
\]

so every displayed value is positive and rational. Here \((x)_r=x(x+1)\cdots(x+r-1)\).

Fix \(l\geq1\). Let \(p\equiv1\pmod q\) be sufficiently large, and put \(a=j/q\), with \(0<a<1\). In the product

\[
(a(lp+1))_{lp+1}=\prod_{i=0}^{lp}\bigl(a(lp+1)+i\bigr),
\]

the factors divisible by \(p\) occur precisely at

\[
i=a(p-1)+kp,\qquad k=0,\ldots,l-1.
\]

They equal \(p(a(l+1)+k)\). For sufficiently large \(p\), every such factor has valuation exactly one. The remaining factors in each of the \(l\) complete blocks have product \(-1\) modulo \(p\), and the extra final factor has residue \(a\). Hence

\[
\frac{(a(lp+1))_{lp+1}}{p^l}
\equiv(-1)^l a\,(a(l+1))_l\pmod p.
\tag{8}
\]

Likewise,

\[
\frac{(lp+1)!}{p^l}\equiv(-1)^l l!\pmod p.
\tag{9}
\]

Use (3), (7), (8), and (9) in \(H_{lp+1}\). All powers of \(p\) and all signs cancel, including when \(S\) is negative. Since \(f(1)=\prod_j(j/q)^{-e_j}\), the result is

\[
H_{lp+1}\equiv
(l!)^S f(1)
\prod_{j<q}\left(\frac{j(l+1)}q\right)_l^{-e_j}
\pmod p.
\tag{10}
\]

On the other hand, (6) is

\[
H_{lp+1}\equiv(l!)^S f(l)f(1)\pmod p.
\]

After canceling fixed nonzero rational factors, the two right sides differ by a fixed rational number independent of \(p\). There are infinitely many primes \(p\equiv1\pmod q\), a special case of [Dirichlet's theorem](https://arxiv.org/abs/0808.1408). Thus equality modulo all sufficiently large such primes forces the exact identity

\[
\prod_{j<q}\left(\frac{j(l+1)}q\right)_l^{-e_j}=f(l)
\qquad(l\geq1).
\tag{11}
\]

No hypothesis \(f(1)=1\) was used: its value canceled.

## Forced first-order recurrence

Comparing (7) at \(r=l+1\) with (11) gives

\[
\boxed{
\frac{f(l+1)}{f(l)}
=\prod_{j<q}
\left(\frac{(q+j)l+j}{q}\right)^{-e_j}
\qquad(l\geq1).
}
\tag{12}
\]

This is a necessary first-order rational recurrence for a graph-realizable paired counter. It is stronger than the physical-unit and periodic conditions alone.

## Rational root obstruction

Define the full counter \(E_N\), for \(1\leq N<2q\), by

\[
E_j=e_j,\qquad E_q=0,\qquad E_{2q-j}=-e_j.
\]

Then \(f(qt)=\prod_N\Gamma(Nt)^{E_N}\). Multiplying (12) over \(l=qt,qt+1,\ldots,qt+q-1\) and using Gamma recurrence yields, initially at every integer \(t\geq1\),

\[
\prod_{N=1}^{2q-1}(Nt)_N^{E_N}
=
\prod_{N=q+1}^{2q-1}
\prod_{s=1}^{q}
\left(Nt+\frac{Ns}{q}-1\right)^{E_N}.
\tag{13}
\]

To obtain the right side, use \(N=q+j\) and \(E_{q+j}=-e_j\), the latter following from the paired condition. Both sides are rational functions of \(t\). Agreement at infinitely many positive integers makes (13) a rational-function identity.

Suppose the counter is nonzero, and choose its largest nonzero argument index \(N_*\). Complementarity ensures \(q<N_*<2q\). The left side has nonzero order \(E_{N_*}\) at

\[
t_*=-1/N_*\in(-1/q,-1/(2q)).
\]

Indeed, its factor \(N_*t+1\) vanishes there, while no smaller integer argument index can have a factor vanishing at \(-1/N_*\).

The right-side linear factors have roots

\[
t=\frac1N-\frac{s}{q},\qquad q<N<2q,\quad1\leq s\leq q.
\]

For \(s=1\), these roots lie in \((-1/(2q),0)\). For \(s\geq2\), they lie strictly below \(-1/q\). Thus the right side has no zero or pole anywhere in \((-1/q,-1/(2q))\), contradicting its required nonzero order at \(t_*\). Every counter coefficient must vanish. Equation (3) then forces equal endpoint sizes. ∎

## Scope and consequence

The [denominator-701 prime-isolation argument](lucas-gamma-obstruction.md) is an independent special case of this stronger paired result. The nonzero formal vectors guaranteed by the dimension count remain valid solutions of the earlier algebraic constraints. They cannot be realized by the specified graph certificates because they violate the graph Lucas recurrence (12).

The result covers all rational denominators, including composite and even denominators and an arbitrary midpoint coefficient at \(j=q/2\), provided the lower counter obeys (2). It allows arbitrary endpoint size change before concluding that this change must vanish. This proof does not establish that an arbitrary complementary counter is paired; the [stronger continuation](scalar-gamma-rigidity.md) instead bypasses that issue and excludes unpaired counters directly.
