# Integer dimension criterion for Martin identities

Research date: 2026-11-15. Status: proposed proof, awaiting independent review. The criterion below converts an identity holding in a family of integer dimensions into equality of all Martin terms. In particular it applies to the weighted five-twist theorem whenever both endpoint graphs are in the specified four-regular domain. It does not assume that an arbitrary numerical equality in dimension four extends to other dimensions.

## Statement

Let \(G_1,G_2\) be admissible completed four-regular graphs. Put \(H_i=G_i\setminus v_i\), \(m_i=2|V(G_i)|-4\), and

\[
I_i(s)=\left.\int_{\mathbb R_{>0}^{m_i-1}}
\frac{\prod_{e\ne e_0}x_e^{s-1}\,dx_e}{\Psi_{H_i}(x)^{2s}}
\right|_{x_{e_0}=1}.
\]

For every positive integer \(k\), consider the position-space period of \(H_i\) in the integer dimension \(D=4k\), with the same weight

\[
\nu_k=\frac{k}{2k-1}
\]

on every edge. If these weighted periods are equal for every \(k\geq1\), then

\[
M(G_1^{[r]})=M(G_2^{[r]})\qquad(r\geq1).
\]

All these weighted integrals converge: the completion and internal-cut conditions are just the original conditions multiplied by \(\nu_k>0\).

The conclusion includes equality of vertex counts; equal size is not an extra hypothesis.

## Schwinger normalization

The supplied [Schnetz source](../input/arxiv-2505.02578v1/source/main.tex), equation with source label “para”, writes the position period as

\[
P_{D,\nu}(H)
=\frac{\Gamma(\lambda+1)}{\prod_e\Gamma(\lambda\nu_e)}
\int\Omega\,\frac{\prod_e x_e^{\lambda(1-\nu_e)}}{\Psi_H^{\lambda+1}},
\qquad D=2\lambda+2.
\]

Set \(\lambda=2k-1\) and \(\nu_e=\nu_k\). Then

\[
\lambda+1=2k,\qquad \lambda\nu_k=k,\qquad
\lambda(1-\nu_k)=k-1.
\]

Consequently

\[
J_i(k):=P_{4k,\nu_k}(H_i)=\frac{\Gamma(2k)}{\Gamma(k)^{m_i}}\,I_i(k).
\tag{1}
\]

First recover the edge count from these values. If \(\lambda_i=\min F_i(e^y)>0\), then

\[
I_i(k)\leq \lambda_i^{1-k}I_i(1).
\]

On a fixed ball of positive volume where \(F_i(e^y)\leq B_i\), the reverse bound \(I_i(k)\geq c_i B_i^{-k}\) holds. Thus \(\log I_i(k)=O(k)\), and Stirling's formula in (1) gives

\[
\lim_{k\to\infty}\frac{\log J_i(k)}{k\log k}=2-m_i.
\]

Equality of all \(J_i(k)\) forces \(m_1=m_2=:m\), hence equal vertex counts. The gamma prefactor is now common, finite, and nonzero at every positive integer, so \(I_1(k)=I_2(k)\) for every \(k\geq1\).

## Positive integer samples determine the family

Write \(F_i\) for the graph Laurent polynomial from [the graph bridge](graph-bridge.md), so \(I_i(s)=\int F_i(e^y)^{-s}dy\). Its positive minimum \(\lambda_i\) exists. Push the finite measure \(F_i(e^y)^{-1}dy\) forward by

\[
t=F_i(e^y)^{-1}.
\]

The resulting measure \(\mu_i\) is supported in \([0,\lambda_i^{-1}]\), has no atom at zero, and has moments

\[
\int t^j\,d\mu_i(t)=I_i(j+1)\qquad(j\geq0).
\]

Embed both supports in \([0,L]\), where \(L=\max(\lambda_1^{-1},\lambda_2^{-1})\). Equality of all these moments implies equality of integrals of polynomials. Uniform approximation of continuous functions on the compact interval by polynomials then implies \(\mu_1=\mu_2\). Hence

\[
I_1(s)=\int t^{s-1}d\mu_1(t)
=\int t^{s-1}d\mu_2(t)=I_2(s)
\qquad(s>0).
\]

The possibly unbounded integrand near zero for \(0<s<1\) causes no ambiguity: both integrals converge by the graph bridge, and equal measures have equal integrals of positive measurable functions. Holomorphy gives equality throughout \(\operatorname{Re}s>0\), and their meromorphic continuations then agree. No use of noninteger-dimensional Euclidean space or interpolation of values at integers is required.

## Recover the Martin sequence

The pole formula derived in [the Mellin converse](mellin-converse.md) gives, with \(d=m-1\),

\[
\operatorname{CT}F_i^r
=\frac{\lim_{s\to-r}(s+r)^dI_i(s)}
{\lim_{s\to0}s^dI_i(s)}
\qquad(r\geq0).
\tag{2}
\]

The denominator is the positive tropical integral. Equality of the entire Mellin functions implies equality of every constant term. The common-size Panzer–Yeats normalization

\[
M(G_i^{[r]})=\frac{(r!)^m}{(2r)!}\operatorname{CT}F_i^r
\]

proves the criterion.

## Five twist application

Suppose a five-twist as in Schnetz's theorem with source label “thm:main” connects admissible four-regular endpoints with unit weights in dimension four. The theorem is stated for general \(D=2\lambda+2\) and edge weights. Besides planarity of the insertion with the cut vertices on the outer face, its weight conditions are:

* A face with \(N\) edges has total weight \((N-2)D/(2\lambda)\).
* The total weight of edges between the external vertices on the outer face is unchanged under the reflection.

At unit weights and \(D=4\), the face condition forces \(N=4\). Under the uniform replacement by \(\nu_k\), each such face has weight

\[
4\nu_k=\frac{4k}{2k-1}
=\frac{(4-2)(4k)}{2(2k-1)}.
\]

The second condition is preserved by the same uniform scaling. Each internal four-valent vertex has weighted degree

\[
4\nu_k=\frac{D}{\lambda},
\]

and a nontrivial cut still satisfies the convergence condition because its edge count exceeds four. The reflection only rearranges the existing insertion; completing it changes edges and weights, not the vertex set. Thus the endpoint vertex counts agree.

The weighted five-twist theorem consequently supplies the hypothesis of the integer dimension criterion for every \(k\geq1\). Therefore a five-twist between graphs in the problem's domain preserves the entire raw Martin sequence.

This conclusion is an implication of the present proposed Mellin pole argument and the supplied general-dimensional theorem. It is not a claim that the five-twist generates all period equalities. In fact, v2 says its direct four-regular instances through eleven loops already follow from ordinary twists.

For chains through other weighted graph classes, the criterion applies whenever one proves equality of the same uniformly weighted endpoint periods in every dimension \(4k\), with endpoint vertex counts equal and all steps justified. A numerical equality known only at \(k=1\) is insufficient.

## Remaining numerical question

The original converse would follow if every equality \(I_1(1)=I_2(1)\) for admissible graph periods forced equality of all integer samples \(I_1(k)=I_2(k)\), with appropriate graph-size control. The present criterion proves this extension for the specified dimension-uniform identity, not for arbitrary numerical equality.
