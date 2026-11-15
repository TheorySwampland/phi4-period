# Zigzag source mechanism

## Status

The primary sources give an explicit all-loop polylogarithmic ansatz and an exact coefficient formula. They do not, by themselves, identify that ansatz with the task's canonical graph framing. The remaining comparison can be localized to the graphical-function append operation and its boundary class. The new position-space bridge removes the earlier parametric-to-position ambiguity, but it does not automatically supply this append comparison.

This note extracts the usable formulas and separates their established algebra from the required geometric step. No canonical zigzag evaluation beyond the separately proved small cases is asserted here.

## Pinned source

The following author sources were downloaded from version-specific arXiv URLs. Only TeX and bibliography files were retained, with the archive hash in each directory.

| Source | Local record |
| --- | --- |
| Brown–Schnetz, *Proof of the zig-zag conjecture*, arXiv:1208.1890v2 | [ZigZagv2.tex](source/arxiv-1208.1890v2/ZigZagv2.tex) |
| Schnetz, *Graphical functions and single-valued multiple polylogarithms*, arXiv:1302.6445v1 | [gf.tex](source/arxiv-1302.6445v1/gf.tex) |
| Brown–Dupont, *Single-valued integration and double copy*, arXiv:1810.07682v3 | [main1.tex](source/arxiv-1810.07682v3/main1.tex) |

The 2013 Schnetz version is used because its theorem numbering matches the zigzag paper's citation.

## Explicit recurrence

For a word $w$ alternating in $0,1$, set $v=\widetilde w\,01\,w$. Brown–Schnetz §5 constructs

\[
f_{2w}(z)=(-1)^{|w|}
\frac{F_v(z)-F_{\widetilde v}(z)}{z-\bar z}
\]

when $w$ starts with $0$, and the corresponding formula with $\widehat F$ when it starts with $1$. Their basic functions are finite coefficients of

\[
F_v(z)=
\sum_{v=u_1u_2u_3}
L_{\widetilde u_1}(\bar z)\,S_{u_2}\,L_{u_3}(z),
\]

and similarly for $\widehat F$ and $\widehat S$. At any fixed word length, this sum is finite. The iterated integrals use $\omega_0=dz/z$, $\omega_1=dz/(z-1)$ and differentiation removes a letter from the right.

The differential system is

\[
-\frac1{z-\bar z}
\partial_z\partial_{\bar z}
\big((z-\bar z)f_{2wa}(z)\big)
=\frac{f_{2w}(z)}{(z-a)(\bar z-a)},
\qquad a=0,1,
\tag{1}
\]

with base function

\[
f_2(z)=\frac{4iD(z)}{z-\bar z}.
\]

The published identification with the graph integral invokes uniqueness in the symmetric single-valued polylogarithm class. The final specialization uses the regular value at $z=0$ for the alternating word of length $n-2$ ending in $1$. These are the two places where a canonical geometric comparison is required. [Brown–Schnetz, §5](https://arxiv.org/abs/1208.1890v2).

## Coefficient target

The coefficients relevant to the final endpoint are

\[
S_{1,0}^{1}(m,n)
=-4\binom{2m+2n}{2m}
\zeta(2m+2n+1)
\]

for the word $(10)^m0(10)^n$, and

\[
\widehat S_{1,0}^{1}(m,n)
=-4(1-2^{-2m-2n})
\binom{2m+2n}{2m+1}
\zeta(2m+2n+1)
\]

for $(10)^m1(10)^n$. Thus the endpoint coefficient extraction is

\[
\begin{aligned}
n\ {\rm even}:&\quad
-S_{1,0}^{1}\!\left(\frac{n-2}{2},\frac{n-2}{2}\right)
+S_{1,0}^{1}\!\left(\frac n2,\frac{n-4}{2}\right),\\
n\ {\rm odd}:&\quad
\widehat S_{1,0}^{1}\!\left(\frac{n-1}{2},\frac{n-3}{2}\right)
-\widehat S_{1,0}^{1}\!\left(\frac{n-3}{2},\frac{n-1}{2}\right).
\end{aligned}
\]

For $Z_5$, $w=101$, $v=10101101$, and the extracted coefficients are

\[
\widehat S_{1,0}^{1}(2,1)
=-\frac{189}{8}\zeta(7),\qquad
\widehat S_{1,0}^{1}(1,2)
=-\frac{315}{4}\zeta(7).
\]

Their difference is $441\zeta(7)/8$. This is an exact coefficient calculation, not yet a graph-period comparison.

The general rational multiplier is

\[
c_n=
4\frac{(2n-2)!}{n!(n-1)!}
\left(1-\frac{1-(-1)^n}{2^{2n-3}}\right).
\tag{2}
\]

## Motivic coefficient algebra

The special Hoffman identities used to verify the ansatz need not remain numerical assumptions. Brown proves their motivic version in *Mixed Tate motives over $\mathbb Z$*, Theorem 4.3:

\[
\zeta^{\mathfrak m}(2^{\{a\}},3,2^{\{b\}})
=2\sum_{r=1}^{a+b+1}(-1)^r
\left[
\binom{2r}{2a+2}-
(1-2^{-2r})\binom{2r}{2b+1}
\right]
\zeta^{\mathfrak m}(2r+1)
\zeta^{\mathfrak m}(2^{\{a+b+1-r\}}).
\]

This is an established motivic identity, obtained using the coaction; it is not a global numerical-period injectivity assumption. Along with shuffle and path-composition relations, it provides the arithmetic input for replacing the coefficient series by formal motivic series. [Brown, §4.1](https://arxiv.org/html/1102.1312).

This observation isolates the real problem: proving that the canonical position-space integral has the corresponding formal polylogarithmic realization. Merely replacing $S$ by $S^{\mathfrak m}$ in a numerical solution does not do that.

## Graphical append theorem

Schnetz's append theorem is more informative than a bare PDE uniqueness claim. Suppose an old graphical function has a decomposition

\[
f_G(z)=
\sum_{a,b\in\{0,1\}}
\frac{g_{a,b}(z)}
{(z-a)(\bar z-b)(z-\bar z)}
\]

with single-valued polylogarithmic numerators. Under the paper's real-analyticity and local-growth hypotheses, appending an edge gives

\[
f_{G_1}(z)=
-\frac1{2(z-\bar z)}
\left(
\int_0 dz\int_0 d\bar z+
\int_0 d\bar z\int_0 dz
\right)(z-\bar z)f_G(z).
\tag{3}
\]

Here $\int_0$ denotes the single-valued primitive fixed by the paper's normalization. The source proves equality by restricting the possible homogeneous correction to logarithms, then killing their coefficients by single-valuedness. Its PDE derivation uses the Euclidean Green function. [Schnetz, “Appending an edge”](https://arxiv.org/abs/1302.6445v1).

For a canonical lift, the useful target is a cohomological realization of (3), including the primitive normalization and the residues at $0,1,\infty$. Proving only (1) as a differential identity leaves integration constants undetermined in the realization-period ring.

## Cauchy–Stokes hypothesis

Brown–Dupont Theorem 3.17 applies when $X/\mathbb Q$ is smooth projective of dimension $n$, $A\cup B$ is a normal-crossing divisor with $A,B$ having no common component, and

\[
\omega\in\Gamma(X,\Omega_X^n(\log A)),\qquad
\nu\in\Gamma(X,\Omega_X^n(\log B)).
\]

For $H=H^n(X\setminus A\bmod B)$, it gives

\[
\mathsf s[H,[\nu(n)],[\omega]]^{\mathfrak m,\mathrm{dR}}
=(2\pi i)^{-n}\int_{X(\mathbb C)}
\nu\wedge\overline\omega.
\tag{4}
\]

Section 5.2 expresses Cauchy–Stokes through the relative connecting morphism. A simple curve case is

\[
\frac1{2\pi i}\int_{\mathbb P^1(\mathbb C)}
\frac{dz}{z}\wedge d\psi(\bar z)
=\psi(0)-\psi(\infty),
\]

for smooth $\psi$ on $\mathbb P^1(\mathbb C)$. The general form is a residue–boundary pairing. Section 5.3 is Künneth for product integrals; its statement is not an unrestricted theorem identifying arbitrary iterated fiber integrals. Section 5.1 gives a projection formula once the relevant morphism and dual class are defined. [Brown–Dupont, §§3.5–3.6 and 5](https://arxiv.org/html/1810.07682).

## Application criterion

A polylogarithm times a logarithmic Green kernel is not directly a pair of algebraic logarithmic one-forms on $\mathbb P^1$. To apply (4) to the append integral, one must either expand its polylogarithms into auxiliary algebraic iterated-integral fibers, or specify a version with the appropriate coefficients and prove that its actual integration cycle is the required twisted diagonal class.

Once that model is given, the residue/connecting-morphism calculation can transport the framing. For ordinary algebraic forms the twisted-diagonal description is concrete: the graph of complex conjugation in $X\times\overline X$ is a Betti cycle, and Künneth decomposes it using a rational basis and the Verdier pairing. This produces a finite equality of matrix coefficients. It supplies a possible mechanism, rather than an inference from equality after applying $\mathsf s$.

The exact obligations for the zigzag recursion are therefore:

* Give the algebraic position-to-complex-plane correspondence, including its angular Tate factor.
* Identify the expanded logarithmic convolution kernel and positive/real integration chain on a resolved pair.
* Express the primitive ambiguity and the puncture contributions by relative boundary or residue maps.
* Show the collision specialization $z\to0$ carries that framed class to the canonical completed/decompleted graph amplitude.

The published coefficient formula can then be used motivically. Without these comparisons, neither the all-loop formula nor the $Z_5$ specialization has been canonically established by the source argument.
