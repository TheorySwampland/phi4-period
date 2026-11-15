# A Lucas obstruction to paired scalar Gamma certificates

Research date: 2026-11-15. This adds a graph-specific restriction beyond the periodic Gamma constraints. It excludes every nonzero paired denominator-701 counter from a homogeneous physical-unit certificate between primitive uniform endpoints of equal size. The argument uses the proposed Gamma-period transfer and saddle theorem; those dependencies retain their pending-review status. The Lucas congruence and rational prime-isolation argument below are elementary. No unrestricted completeness theorem is claimed.

**Stronger continuation:** the [general complementary scalar theorem](scalar-gamma-rigidity.md) now removes the prime-denominator, pairing, equal-size, and physical-unit assumptions. The prime-isolation construction below is retained as an exact special-case certificate of the added Lucas obstruction.

## Graph Lucas congruence

For a primitive completed four-regular graph \(G\), fix a decompletion and one Schwinger parameter equal to one. Its Laurent polynomial is

\[
L_G(x)=\frac{\Psi_G(x,1)^2}{\prod_e x_e},
\qquad a_{G,r}=\operatorname{CT}L_G^r.
\]

Multiaffinity of \(\Psi_G\) puts every exponent coordinate of \(L_G\) in \(\{-1,0,1\}\). For a prime \(p\), Frobenius gives

\[
L_G(x)^{mp+s}\equiv L_G(x^p)^mL_G(x)^s\pmod p
\qquad(0\leq s<p).
\]

Every exponent of \(L_G^s\) lies in \([-s,s]^d\). The only vector in this box divisible coordinatewise by \(p\) is zero. Taking constant terms therefore proves

\[
\boxed{a_{G,mp+s}\equiv a_{G,m}a_{G,s}\pmod p.}
\tag{1}
\]

In particular, \(a_{G,p+1}\equiv a_{G,1}^2\pmod p\). The [source diagonal normalization](sequence-structure.md) is

\[
M(G^{[r]})=\frac{(r!)^m}{(2r)!}a_{G,r}.
\]

For equal-size endpoints the normalization cancels from their ratio. If their first Martin values agree, then \(a_{G_1,1}=a_{G_2,1}>0\), and for every prime not dividing this fixed positive integer,

\[
\frac{M(G_2^{[p+1]})}{M(G_1^{[p+1]})}
=\frac{a_{G_2,p+1}}{a_{G_1,p+1}}
\equiv1\pmod p.
\tag{2}
\]

This congruence is uniform in graph size. It does not require computing any graph Martin prefix.

## Paired Gamma form

Let \(q\) be an odd prime. In the scalar convention \(D=4qt\), write

\[
F(t)=\prod_{i=1}^{2q-1}\Gamma(it)^{e_i},
\qquad e_i=-e_{2q-i},\qquad e_q=0.
\]

Assume the lower exponents are paired:

\[
e_j=e_{q-j}=u_j,
\qquad 1\leq j\leq(q-1)/2.
\]

The equal-size charge is \(\sum_j u_j=0\). Gamma recurrence gives the rational value

\[
F(n/q)=\prod_j
\left[(nj/q)_n\,(n-nj/q)_n\right]^{-u_j}
\qquad(n\geq1).
\tag{3}
\]

Suppose an actual homogeneous certificate has physical multiplier \(F(1/q)=1\). The first-Martin constraint then gives equality of the first Martin terms. The [Gamma saddle obstruction](gamma-asymptotic-obstruction.md) also gives

\[
R_n:=\frac{M(G_2^{[n]})}{M(G_1^{[n]})}
=\frac1{F(n/q)}.
\tag{4}
\]

Consequently (2) requires \(F((p+1)/q)\equiv1\pmod p\) for every sufficiently large prime outside a fixed finite exceptional set.

## Prime block calculation

Take \(a=j/q\), with \(1\leq j<q\), and a prime \(p>2q\). Define

\[
k=[jp^{-1}]_q\in\{1,\ldots,q-1\},\qquad a^*=k/q.
\]

The product

\[
(a(p+1))_{p+1}=\prod_{i=0}^{p}\bigl(a(p+1)+i\bigr)
\]

has exactly one factor divisible by \(p\). Its index is

\[
i_0=\frac{kp-j}{q}\in\{1,\ldots,p-1\},
\]

and the factor equals \(p(a+a^*)\). Because \(j+k<2q<p\), it has valuation exactly one. The other factors with indices \(0,\ldots,p-1\) run through all nonzero residues, with product \(-1\); the final index \(p\) contributes residue \(a\). Hence

\[
\frac{(a(p+1))_{p+1}}p
\equiv-a(a+a^*)\pmod p.
\tag{5}
\]

The complement \(1-a\) has dash value \(1-a^*\). Multiplying the two versions of (5) and substituting into (3), all powers of \(p\) cancel because \(\sum_j u_j=0\). The remaining factor \(\prod_j[a(1-a)]^{-u_j}=F(1/q)\) is one. Therefore, if \(c=p^{-1}\bmod q\),

\[
F((p+1)/q)\equiv
\prod_j\left[
\frac{(j+[cj]_q)(2q-j-[cj]_q)}{q^2}
\right]^{-u_j}\pmod p.
\tag{6}
\]

For a fixed nonzero residue \(c\bmod q\), the right side is a fixed positive rational number. [Dirichlet's theorem](https://arxiv.org/abs/0808.1408) supplies infinitely many primes \(p\equiv c^{-1}\pmod q\). Excluding the finitely many primes dividing the first graph coefficient or the fixed rational denominators does not change this. Equations (2), (4), and (6) force the exact rational identity

\[
\boxed{
\prod_{j=1}^{(q-1)/2}
\left[
\frac{(j+[cj]_q)(2q-j-[cj]_q)}{q^2}
\right]^{u_j}=1
\qquad(c\in\mathbb F_q^\times).
}
\tag{7}
\]

Indeed, a nonzero rational number minus one cannot have numerator divisible by infinitely many primes. The residues \(c=1\) and \(c=-1\) give no new condition: the former reduces to the physical-unit identity, and the latter has every displayed factor equal to one. The other residues carry the obstruction.

## Prime isolation theorem

**Theorem, conditional on the stated transfer and saddle premises.** Let \(q\) be an odd prime for which there is a prime \(\ell\) satisfying

\[
q<\ell<\frac{3q}{2}.
\]

Then a paired scalar Gamma physical-unit certificate between equal-size primitive uniform endpoints must have \(u_j=0\) for every \(j\).

**Proof.** Put \(\delta=\ell-q\). For any target \(j\in\{1,\ldots,(q-1)/2\}\), choose

\[
c_j=-1-\delta j^{-1}\pmod q.
\]

Since \(0<\delta+j<q\), this residue is nonzero; it is also different from \(-1\). At the target,

\[
[c_jj]_q=q-\delta-j,
\]

so the two numerator factors in (7) are \(q-\delta\) and \(q+\delta=\ell\).

For any index \(i\), both numerator factors lie strictly between zero and \(2q\). Since \(\ell>q\), divisibility by \(\ell\) is possible only when one factor is exactly \(\ell\). Modulo \(q\), this requires

\[
(1+c_j)i\equiv\pm\delta\pmod q.
\]

The only solutions are \(i\equiv\pm j\pmod q\). Exactly one lies in the half-range used in (7), namely \(j\). Thus the \(\ell\)-adic valuation of the left side of (7) is exactly \(u_j\), forcing \(u_j=0\). This holds for every target. ∎

## Denominator 701

Both 701 and 709 are prime, and \(701<709<3\cdot701/2\). Taking \(\delta=8\), the theorem excludes every nonzero paired denominator-701 potential from the specified graph certificates. It therefore excludes the entire formal family whose dimension was proved at least three in [the stratum note](scalar-periodic-filter.md).

There is no contradiction with that existence proof: those vectors satisfy physical-unit, rationality, positivity, and periodic constraints, but violate the additional graph Lucas identities (7). No large Gamma vector needs to be constructed to obtain the exclusion.

The [small exact script](lucas_gamma_obstruction.py) verifies primality and, for all 350 target indices, verifies that the prescribed residue row has exactly one nonzero 709-adic coefficient, equal to one at that target. Its [compact record](lucas-gamma-obstruction.json) stores the formula, counts, sample residue rows, and a digest of the complete residue witness. Run it with:

    uv run research/martin-sequence-completeness/work/lucas_gamma_obstruction.py

The theorem stated here is restricted to paired counters at an odd prime denominator satisfying the displayed interval-prime condition. It does not address arbitrary complementary counters, all composite denominators, or numerical period identities lacking a homogeneous Gamma certificate.
