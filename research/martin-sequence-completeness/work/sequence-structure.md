# Martin sequence size and finite comparison

The raw Martin sequence determines the number of vertices of every graph in the specified domain. Equality of two such sequences can also be reduced to a finite exact calculation once a proved recurrence is available. These statements do not settle either implication involving numerical period equality.

## Normalization

Let \(G\) have \(n\geq3\) vertices, let \(H=G\setminus v\), and put \(h=n-2\) and \(m=2h\). Write

\[
M_r=M(G^{[r]}),\qquad
a_r=[x_1^r\cdots x_m^r]\Psi_H^{2r}.
\]

Panzer–Yeats, Corollary 5.20 (source label `martin-power-from-diagonal`), gives

\[
M_r=\frac{(r!)^m}{(2r)!}\,a_r.
\tag{1}
\]

The corollary uses the spanning-tree polynomial rather than its complementary polynomial. In the present case these yield the same coefficient: substitution \(x_e\mapsto x_e^{-1}\), followed by multiplication by \((\prod_e x_e)^{2r}\), exchanges them and fixes the diagonal exponent \(r\).

## Size recovery

**Proposition.** For every graph in the problem's domain,

\[
\lim_{r\to\infty}\frac{\log M_r}{r\log r}=2n-6.
\tag{2}
\]

**Proof.** Four-edge connectivity implies \(M(G)>0\), and the spanning-tree partition theorem therefore supplies two complementary spanning trees of \(H\). Their complementary edge monomials occur in \(\Psi_H\). Selecting each of these two monomials \(r\) times in \(\Psi_H^{2r}\) gives

\[
\binom{2r}{r}\leq a_r\leq\Psi_H(1,\ldots,1)^{2r}
=\tau(H)^{2r},
\tag{3}
\]

where \(\tau(H)\) is the spanning-tree count. In particular, \(\log a_r=O(r)\). Taking logarithms in (1) and applying Stirling's formula yields

\[
\log M_r=(m-2)r\log r+O(r).
\]

This proves (2). The doubled triangle has \(m=2\), \(a_r=\binom{2r}{r}\), and \(M_r=1\), consistently with (2). ∎

Consequently, equal raw sequences imply equal vertex numbers, so comparing factorial-normalized diagonal sequences is legitimate *after* size equality has been established. The full conjecture would also imply that graphs of different loop orders never have exactly equal periods. That consequence concerns numerical equality; differing expected transcendental weights alone cannot prove it.

There is even an explicit, though impractical, finite separation bound for graphs of different sizes. Suppose \(m_1\geq m_2+2\), and set \(\tau_2=\tau(H_2)\). Equations (1)–(3) give

\[
\frac{M_{1,r}}{M_{2,r}}
\geq\frac{(r!)^{m_1-m_2-2}(2r)!}{\tau_2^{2r}}
\geq\left(\frac{r}{\tau_2^2}\right)^r.
\]

Thus \(r=\tau_2^2+1\) certainly separates the sequences. This bound is a deduction here, not an efficiency claim.

## Finite equality certificate

Set \(a_0=1\). Homogeneity of \(\Psi_H\) gives

\[
\sum_{r\geq0}a_r z^r
=\operatorname{Diag}\frac{1}{1-\Psi_H(x)}.
\tag{4}
\]

For two graphs of the same size, their sequence difference is therefore the diagonal of

\[
R(x)=\frac1{1-\Psi_{H_1}(x)}-\frac1{1-\Psi_{H_2}(x)}.
\]

The rational-diagonal structure is established in Panzer–Yeats, Corollary 5.22. Effective creative telescoping provides a route to computing an annihilating differential equation and hence a recurrence for the difference. This algorithmic ingredient is standard; see [Bostan, Lairez and Salvy, 2013](https://arxiv.org/abs/1301.4313).

More concretely, suppose a **proved** recurrence for \(b_r=a_{1,r}-a_{2,r}\) is supplied:

\[
\sum_{j=0}^{d}p_j(r)b_{r+j}=0\quad(r\geq r_*),
\qquad p_d\not\equiv0.
\]

Choose an integer \(N\geq r_*\) larger than every integer root of \(p_d\). Then the finite checks \(b_0=\cdots=b_{N+d}=0\) imply \(b_r=0\) for every \(r\geq0\), by forward induction. Integer roots can be bounded and checked exactly. A recurrence guessed from a prefix is insufficient until its applicability to the graph sequence has been proved.

This supplies a finite certificate framework for the sequence side. It provides neither a universal small prefix bound nor a proof that equality of periods has such certificates.

## Source

* [Specified problem](../input/25-martin-sequence-completeness.md).
* [Panzer–Yeats source](../input/arxiv-2304.05299v2/source/main.tex): labels `prop:edge-cuts`, `thm:Martin=ST-partitions`, `martin-power-from-diagonal`, and `cor p recursive`.
* [Creative telescoping for rational functions using the Griffiths–Dwork method](https://arxiv.org/abs/1301.4313), Bostan–Lairez–Salvy, 2013.

The size limit and explicit separation bound have complete elementary derivations above; they have not been assigned a separate independent review.
