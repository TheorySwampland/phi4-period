# Direct period proof from the weighted-core certificate

Research date: 2026-11-15. Status: complete proposed derivation, pending independent review. This note proves

\[
P(P_{8,30})=P(P_{8,36})
\tag{1}
\]

directly from convergent position-space integrals. It does not use the proposed recovery theorem, saddle expansions, or the Mellin pole theorem. The same argument gives equality of the uniformly weighted endpoint periods in every dimension \(D=4k\), \(k\geq1\), and therefore of their full positive Mellin families. The separate [combinatorial certificate](star-triangle-certificate.md) already proves their all-index Martin identity. No novelty claim is made; the general completeness conjecture remains open.

## Convention and source

Use a propagator of exponent \(\omega\),

\[
(x_{ij}^2)^{-\omega},\qquad x_{ij}^2=|x_i-x_j|^2,
\]

and normalized integration measure \(d^D x/\pi^{D/2}\). A completed conformal weighted graph has incident exponent sum \(D\) at every vertex. Its period fixes three vertices at \(0,e,\infty\), with \(|e|=1\), and integrates all remaining finite vertices. At \(D=4\), exponent one on every edge is the ordinary period normalization.

The supplied [Schnetz source](../input/arxiv-2505.02578v1/source/main.tex) gives weighted completion invariance, the convergence criterion prop:conv1, and the four-point double-transposition identity cor:doublet. In its notation the propagator exponent is \(\lambda\nu\); thus its strict cut threshold \(D/\lambda\) becomes exponent sum \(D\).

The standard conformal star Mellin representation is given in §4.1 and Appendix A of Paulos–Spradlin–Volovich, [Mellin Amplitudes for Dual Conformal Integrals](https://arxiv.org/abs/1203.6362v1). The version and download checksum are recorded in [the source provenance](source/1203.6362v1-provenance.json). The formula below is its four-point specialization, in the present propagator convention. The remaining convergence, gluing, and certificate application arguments are developed here.

## Positive transition core

Fix a positive integer \(k\), set \(D=4k\), and give every edge of an admissible simple completed graph \(G\) exponent \(k\). Denote its period by \(\mathcal P_k(G)\). For a vertex \(u\) with sorted neighbors \(i<j<l<m\), remove \(u\) and add exponents \(a,b,c\) on the opposite pairs

\[
(ij,lm),\qquad(il,jm),\qquad(im,jl),
\]

respectively, where \(a+b+c=k\). Every surviving old edge retains exponent \(k\). Let

\[
\mathcal C_{G,u}^{(k)}(a,b,c)
\]

be the resulting completed weighted period. Its vertex exponent sums are all \(4k\).

**Lemma.** This core period converges absolutely whenever

\[
\Re a>0,\qquad \Re b>0,\qquad \Re c>0,\qquad a+b+c=k.
\tag{2}
\]

**Proof.** It suffices to consider real positive parameters, since absolute values replace every exponent by its real part. For a nontrivial core cut \(S\), let \(t\) be the number of the four neighbors of \(u\) lying in \(S\). Replace \(S\) by its complementary side if necessary, so \(t\leq2\). Each side has at least two vertices, so the corresponding cut of \(G\) has at least six edges.

If \(t=0\), the core cut has exponent at least \(6k\). If \(t=1\), removing the spoke loses \(k\), while the transition adds \(a+b+c=k\); its exponent is again at least \(6k\). If \(t=2\), let \(z\in\{a,b,c\}\) be the matching weight with both pairs internal to the two sides. The added crossing exponent is \(2(k-z)\), so the core cut has exponent at least

\[
6k-2k+2(k-z)=4k+2(k-z)>4k.
\]

Every nontrivial cut therefore meets the strict weighted convergence criterion. ∎

The same argument, with strict margins on compact parameter subsets, makes the core period holomorphic on the tube (2). Directly from the positive distance powers,

\[
\left|\mathcal C_{G,u}^{(k)}(a,b,c)\right|
\leq
\mathcal C_{G,u}^{(k)}(\Re a,\Re b,\Re c).
\tag{3}
\]

## Four-star reconstruction

For four distinct finite points, the conformal four-star formula is

\[
\begin{aligned}
&\int_{\mathbb R^{4k}}\frac{d^{4k}x}{\pi^{2k}}
\prod_{j=1}^4(x-x_j)^{-2k}\\
&\quad=
\frac1{\Gamma(k)^4}
\int_{\sigma_1+i\mathbb R}\frac{da}{2\pi i}
\int_{\sigma_2+i\mathbb R}\frac{db}{2\pi i}
\Gamma(a)^2\Gamma(b)^2\Gamma(c)^2
(x_{12}^2x_{34}^2)^{-a}
(x_{13}^2x_{24}^2)^{-b}
(x_{14}^2x_{23}^2)^{-c},
\end{aligned}
\tag{4}
\]

where \(c=k-a-b\), \(\sigma_1,\sigma_2>0\), and \(\sigma_1+\sigma_2<k\). On the left, \((x-x_j)^{-2k}\) means \(|x-x_j|^{-2k}\).

The coefficient follows directly from the normalized Schwinger representation: the source includes one \(\Gamma(k)\) per incident propagator, which has been divided out here. The Symanzik constraints \(\sum_{j\ne i}\delta_{ij}=k\) give

\[
\delta_{12}=\delta_{34}=a,\quad
\delta_{13}=\delta_{24}=b,\quad
\delta_{14}=\delta_{23}=c.
\]

These two independent coordinates have the usual product Barnes measure; there is no additional factor of two.

For the ten-vertex graphs at issue, choose the completion vertex \(\infty\) outside \(u\) and its four neighbors, and keep \(u\) integrated. Insert (4) into the full period integral. Taking the symmetric contours

\[
\Re a=\Re b=\Re c=k/3
\]

gives the reconstruction identity

\[
\mathcal P_k(G)=
\frac1{\Gamma(k)^4}
\int\frac{da\,db}{(2\pi i)^2}
\Gamma(a)^2\Gamma(b)^2\Gamma(c)^2
\mathcal C_{G,u}^{(k)}(a,b,c).
\tag{5}
\]

**Absolute interchange.** Put \(a=k/3+iy\), \(b=k/3+iz\), \(c=k/3-i(y+z)\). Stirling's bound gives a polynomial times

\[
\exp\!\bigl(-\pi(|y|+|z|+|y+z|)\bigr)
\]

as a bound for the absolute gamma product. This is integrable on \(\mathbb R^2\). The absolute position-space integral of the core integrand is the finite constant \(\mathcal C_{G,u}^{(k)}(k/3,k/3,k/3)\). Thus the combined absolute integral is finite, and Fubini justifies (5). Coincident boundary points form a measure-zero set and cause no exception to this absolute-integrability argument.

The contour, gamma product, and absolute measure in (5) are invariant under every permutation of \(a,b,c\). Such permutations induce linear changes of the two imaginary coordinates with absolute determinant one. Reversing a contour orientation cancels the corresponding Jacobian sign.

## Analytic local move

The convergent star–triangle formula in dimension \(D=4k\) replaces a star with exponents \(\alpha_1+\alpha_2+\alpha_3=4k\), \(0<\Re\alpha_i<2k\), by triangle exponents

\[
\beta_{ij}=2k-\alpha_l,\qquad\{i,j,l\}=\{1,2,3\},
\]

and multiplier

\[
\frac{\Gamma(\beta_{12})\Gamma(\beta_{13})\Gamma(\beta_{23})}
{\Gamma(\alpha_1)\Gamma(\alpha_2)\Gamma(\alpha_3)}.
\tag{6}
\]

Consequently the replacement of that triangle by the star changes its period by the same multiplier in (6), since integrating the newly inserted star produces the triangle. The reverse contraction contributes its reciprocal.

The combinatorial multiplier in the Martin certificate is \(\prod\alpha_i!/\prod\beta_{ij}!\). Its signed multiset of linear forms is the negative of the gamma multiplier in (6). In the two extracted chains, the final signed multiset is empty. Hence the gamma multipliers cancel identically as functions of \(a,b,c\), just as the factorial multipliers cancel at integer parameters.

A compensated twist also preserves the weighted period. Allocate the required separator-edge exponents to the chosen side as in the combinatorial certificate. Its boundary exponent sums then satisfy \(d_1=d_2\), \(d_3=d_4\). The supplied double-transposition identity applies. Equivalently, its four-point amplitude has the form

\[
(x_{12}^2)^{-d_1}(x_{34}^2)^{-d_3} f(u,v),
\]

where both cross-ratios \(u,v\) are fixed by \((12)(34)\). This proves invariance for real convergent weights, and holomorphy extends it to the complex parameter tube.

Zero triangle exponents require care: \(\Gamma(0)\) is outside this convergent analytic argument, even though zero bundles are permitted by the Martin recursion. No such identically zero exponent occurs in either extracted certificate.

## Certificate convergence and equality

Every edge exponent in both saved chains is a nonzero linear form with nonnegative integer coefficients in \(a,b,c\). For each nontrivial cut, the [exact cut calculation](star-triangle-period.json) records

\[
\sum_{e\in\delta S}\omega_e-4(a+b+c)
=A_Sa+B_Sb+C_Sc,
\qquad A_S,B_S,C_S\geq0,\quad
A_S+B_S+C_S>0.
\tag{7}
\]

The [calculation script](star_triangle_period.py) checks all 8,499 nontrivial cuts across the 19 chain states, as well as nonzero star/triangle gamma arguments and cancellation of their products. These are new convergence checks, distinct from the earlier combinatorial replay. They prove that every intermediate period is absolutely convergent on the same parameter tube (2). Completion invariance allows the three fixed vertices to be chosen away from whichever star is being integrated.

Thus each step of the stored chain is an identity of holomorphic weighted periods. The final vertex relabeling gives

\[
\begin{aligned}
\mathcal C_{G_{30},3}^{(k)}(a,b,c)
&=\mathcal C_{G_{36},1}^{(k)}(a,c,b),\\
\mathcal C_{G_{30},5}^{(k)}(a,b,c)
&=\mathcal C_{G_{36},2}^{(k)}(c,a,b).
\end{aligned}
\tag{8}
\]

The first equality alone suffices. Insert it into (5) and permute \(b,c\) on the Barnes contour. This proves

\[
\mathcal P_k(G_{30})=\mathcal P_k(G_{36})
\qquad(k=1,2,\ldots).
\tag{9}
\]

At \(k=1\), (9) is the direct physical-period equality (1). The proof consists entirely of convergent finite-dimensional integrals.

Both endpoint graphs have ten vertices, so their decompletions have \(m=16\) edges. The known Schwinger normalization is

\[
\mathcal P_k(G_i)=\frac{\Gamma(2k)}{\Gamma(k)^{16}}\,I_i(k).
\]

The common nonzero factor in (9) gives equal positive integer Mellin samples. The compact moment argument in [the integer dimension criterion](dimensional-lift.md) then gives \(I_{30}(s)=I_{36}(s)\) for every \(\Re s>0\). This last conclusion uses neither coefficient saddle reconstruction nor meromorphic pole extraction.

## General mechanism

There is also a direct analytic form of the [four-star reflection](four-star-reflection.md). Write \(h=D/2\), let four spoke exponents \(w_1,\ldots,w_4\) sum to \(2h\), and put

\[
\eta=h-w_1-w_2,\qquad
(w'_1,w'_2,w'_3,w'_4)
=(h-w_2,h-w_1,h-w_4,h-w_3).
\]

Change the background exponents on the opposite neighbor edges by \(e'_{12}=e_{12}-\eta\), \(e'_{34}=e_{34}+\eta\). In the general four-star Symanzik representation, the row constraints imply \(\delta_{34}-\delta_{12}=\eta\). Swapping these two Mellin variables gives the new row sums \(w'_i\); the combined background-plus-Mellin exponents are unchanged. The gamma numerator and contour measure are also unchanged. Therefore

\[
\mathcal P(G')=
\frac{\prod_i\Gamma(w_i)}{\prod_i\Gamma(w'_i)}\,
\mathcal P(G)
\]

whenever both weighted periods and the displayed Barnes representation converge. A sufficient local condition is \(0<\Re w_i<h\), together with the strict global cut criterion. The corresponding combinatorial pairing swap gives the factor \(\prod_iw'_i!/\prod_iw_i!\). Thus a symbolic reflection certificate with canceling argument multisets has the same discrete/analytic correspondence as a star–triangle certificate.

For simple endpoints with at least six vertices, completion can be chosen away from a removed vertex and its four neighbors. The argument then applies whenever a first-transition-core identity has a finite symbolic chain of star–triangle moves and compensated twists, its factorial factors cancel as multisets of linear forms, all star/triangle forms have positive real part on the chosen Barnes tube, and every intermediate graph satisfies the strict weighted cut criterion. Such a chain proves both:

* An all-index Martin identity by the finite first-transition sum.
* A period identity, and an identity in every integer dimension \(4k\), by four-star Barnes reconstruction.

The two proof mechanisms use the same edge certificate with different local factors. This provides a concrete additional class of dimension-uniform period identities. It does not establish that every numerical equality of periods admits such a certificate.
