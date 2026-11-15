# Positive quadrature for the twin-transition weight

Research date: 2026-11-15. This derives an exact one-sum representation of the scalar twin-transition convolution. It is a nontermwise transformation, with a common positive grid that separates the three aggregate parameters. It does not identify the \(31/35\) graph sums by itself.

For \(A,B,C,r\in\mathbb Z_{\geq0}\) with \(A+B+C=2r\), put

\[
H_r(A,B,C)=
\sum_{a+b+c=r}\binom Aa^2\binom Bb^2\binom Cc^2,
\qquad
W_r(A,B,C)=\frac{H_r(A,B,C)}{(A!B!C!)^2}.
\tag{1}
\]

Binomial coefficients outside their ordinary support are zero.

## Polynomial change of basis

Define the arcsine moment polynomial

\[
R_n(y)=
\sum_{j=0}^{\lfloor n/2\rfloor}
\binom n{2j}\binom{2j}{j}
\frac{y^{n-2j}}{4^j}
=\frac1\pi\int_0^\pi(y+\cos\phi)^n\,d\phi.
\tag{2}
\]

The first values are

\[
R_0=1,\quad R_1=y,\quad R_2=y^2+\frac12,\quad
R_3=y^3+\frac32y,\quad
R_4=y^4+3y^2+\frac38.
\]

They have parity \(n\), and \(R_n(y)>0\) for \(y>0\). Their generating function and recurrence are

\[
\sum_{n\geq0}R_n(y)z^n
=\frac1{\sqrt{1-2yz+(y^2-1)z^2}},
\]

\[
(n+1)R_{n+1}(y)
=(2n+1)yR_n(y)+n(1-y^2)R_{n-1}(y).
\tag{3}
\]

For \(y\ne0\), the same polynomial has the terminating hypergeometric form

\[
R_n(y)=y^n\,{}_2F_1\!\left(-\frac n2,\frac{1-n}{2};1;y^{-2}\right).
\]

Let \(B_n(t)=\sum_k\binom nk^2t^k\). The exact polynomial identity

\[
B_n(t)=(2\sqrt t)^n
R_n\!\left(\frac{1+t}{2\sqrt t}\right)
\tag{4}
\]

follows by writing

\[
B_n(t)
=\operatorname{CT}_z
(1+\sqrt t\,z)^n(1+\sqrt t\,z^{-1})^n
=\operatorname{CT}_z
\bigl(1+t+\sqrt t(z+z^{-1})\bigr)^n.
\]

The apparent square roots cancel by the parity of \(R_n\). Thus (4) is a polynomial identity, not an analytic branch convention.

## Exact positive one-sum formula

Since \(H_r=[t^r]B_A(t)B_B(t)B_C(t)\), put \(t=e^{2i\theta}\) in the coefficient integral and use \(A+B+C=2r\). Equation (4) gives

\[
\boxed{
H_r(A,B,C)=
\frac{4^r}{\pi}\int_0^\pi
R_A(\cos\theta)R_B(\cos\theta)R_C(\cos\theta)\,d\theta.
}
\tag{5}
\]

The polynomial in \(\cos\theta\) has even parity and degree \(2r\).

Set

\[
q=\left\lfloor\frac r2\right\rfloor+1,\qquad
y_j=\cos\frac{(2j-1)\pi}{4q},
\qquad j=1,\ldots,q.
\]

These nodes are strictly positive. Apply the \(2q\)-node Gauss–Chebyshev rule and pair its positive and negative nodes. The rule is exact through degree \(4q-1\geq2r\), so

\[
\boxed{
H_r(A,B,C)=\frac{4^r}{q}
\sum_{j=1}^{q}R_A(y_j)R_B(y_j)R_C(y_j).
}
\tag{6}
\]

Equivalently,

\[
\boxed{
W_r(A,B,C)=\frac{4^r}{q}
\sum_{j=1}^{q}
\frac{R_A(y_j)}{(A!)^2}
\frac{R_B(y_j)}{(B!)^2}
\frac{R_C(y_j)}{(C!)^2}.
}
\tag{7}
\]

The grid and weights depend only on \(r\), and every factor in every summand is positive. This separates the \(A,B,C\) dependence on the plane \(A+B+C=2r\).

The standard quadrature nodes and weights are recorded in [DLMF 3.5.23](https://dlmf.nist.gov/3.5.E23); polynomial exactness is [DLMF 3.5.20_1](https://dlmf.nist.gov/3.5.E20_1). It can also be seen directly by expanding a polynomial of degree at most \(4q-1\) in Chebyshev polynomials: the discrete average of every nonconstant mode below frequency \(4q\) vanishes.

For example, \(r=3\) gives \(q=2\), with \(y_1=\cos(\pi/8)\), \(y_2=\cos(3\pi/8)\). For \(A=B=C=2\),

\[
R_2(y_1)=\frac{4+\sqrt2}{4},\qquad
R_2(y_2)=\frac{4-\sqrt2}{4},
\]

so (6) gives

\[
H_3(2,2,2)
=32\left[
\left(\frac{4+\sqrt2}{4}\right)^3+
\left(\frac{4-\sqrt2}{4}\right)^3
\right]=88.
\]

## Minimal common real grid

The node count in (6) is minimal among formulas that use a common set of finite real evaluation nodes and weights independent of \(A,B,C\) for the products \(R_A R_B R_C\).

First, the \(r+1\) polynomials

\[
R_A(y)R_{2r-A}(y),\qquad A=0,\ldots,r,
\]

span all even polynomials of degree at most \(2r\). To prove this, let \(\mu_{2j}=\binom{2j}{j}/4^j\). Their coefficient of \(y^{2r-2l}\) is

\[
f_l(A)=
\sum_{j=0}^l
\mu_{2j}\mu_{2l-2j}
\binom A{2j}\binom{2r-A}{2l-2j}.
\]

As a polynomial in \(A\), it is symmetric about \(A=r\), has degree \(2l\), and has nonzero leading coefficient

\[
\sum_{j=0}^l
\frac{\mu_{2j}\mu_{2l-2j}}{(2j)!(2l-2j)!}>0.
\]

It is therefore a degree-\(l\) polynomial in \((A-r)^2\). At \(A=0,\ldots,r\), these squares are distinct, so the coefficient matrix is a Vandermonde matrix followed by an invertible triangular change of basis. The spanning claim follows.

If a quadrature formula used \(q'<q\) finite real nodes \(z_1,\ldots,z_{q'}\), exactness on the products would imply exactness on every even polynomial of degree at most \(2r\). But the polynomial

\[
\prod_{j=1}^{q'}(y^2-z_j^2)^2
\]

has degree \(4q'\leq2r\), vanishes at all the proposed nodes, and has a strictly positive arcsine integral. This is impossible.

This is a minimum-node statement for the common-evaluation form. It is not a minimum rank theorem for arbitrary separable functions of \(A,B,C\).

## Legendre functional

There is a complementary exact spectral form. For a polynomial \(f\) of degree at most \(2r\), define

\[
\mathcal L_r(f)=[t^r](1-t)^{2r}
f\!\left(\frac{1+t}{1-t}\right).
\]

The standard binomial representation of the Legendre polynomial gives

\[
H_r(A,B,C)=\mathcal L_r(P_A P_B P_C).
\]

Every odd Legendre degree is killed, while for \(0\leq j\leq r\),

\[
\boxed{
\mathcal L_r(P_{2j})
=(-1)^{r+j}
\frac{(2j)!(r+j)!(2r-2j)!}
{(j!)^2(r-j)!(r!)^2}.
}
\tag{8}
\]

One derivation uses the Cauchy-weight representation

\[
\mathcal L_r(f)=
\frac{(-1)^r4^r}{\pi}
\int_{-\infty}^{\infty}\frac{f(-iu)}{(1+u^2)^{r+1}}\,du.
\]

Insert

\[
P_{2j}(x)=
(-1)^j\frac{(1/2)_j}{j!}
\,{}_2F_1(-j,j+1/2;1/2;x^2).
\]

The beta moments turn the finite integral into

\[
(-1)^{r+j}\binom{2r}{r}
\frac{(1/2)_j}{j!}\,
{}_2F_1(-j,j+1/2;1/2-r;1).
\]

The terminating [Chu–Vandermonde identity](https://dlmf.nist.gov/15.4.E24) evaluates the last factor as \((-r-j)_j/(1/2-r)_j\), which simplifies to (8). No convergence condition on a nonterminating hypergeometric series is needed.

Thus a Legendre expansion of the triple product leaves a single final sum with explicit factorial eigenvalues. The positive quadrature formula (6) avoids computing those expansion coefficients and supplies a directly separable alternative.

## Check and scope

The [bounded exact check](twin_weight_quadrature.py) compares the original convolution with the arcsine-moment expression for all triples with \(r\leq3\), and checks (8) for the same range. Its [result](twin-weight-quadrature.json) records 50 convolution cases and 10 Legendre-functional cases, all equal. These checks concern only the newly derived scalar identities; no graph Martin values or signed-anchor invariants were evaluated.

For graph use, (7) replaces the two-dimensional split convolution by a single positive spectral sum. A target still has to produce the same contraction with the aggregated nonnegative core. The formula does not supply a Gamma-one pointwise identity, and does not by itself overcome the target's larger exponent-parameter rank.
