# An exact weighted basis-polynomial countermodel

Research date: 2026-11-15. Two positive integer homogeneous multiaffine polynomials of half total degree have equal convergent projective periods and different normalized Martin sequences. Their Laurent polynomials retain the square form, cube support, full exponent lattice, and ordinary convergence used in the graph analysis. Their quadratics are also real stable. This is an exact countermodel to extending single-value injectivity to that polynomial class. It is **not** an admissible graph counterexample: the coefficients are not all one, although the common support is the set of bases of \(U_{2,4}\).

## Polynomial pair

Write \(x_{ij}=x_ix_j\) and define

\[
\begin{aligned}
\Psi_A&=3x_{12}+3x_{13}+3x_{14}+x_{23}+x_{24}+x_{34},\\
\Psi_B&=2x_{12}+2x_{13}+6x_{14}+x_{23}+x_{24}+x_{34}.
\end{aligned}
\tag{1}
\]

Each polynomial is homogeneous of degree two in four variables, is multiaffine, and has positive integer coefficients. Its six monomials are exactly the rank-two bases on four elements. The weights here are assigned to bases; in particular, \(\Psi_B\) is not merely a diagonal element-weight rescaling of the unweighted basis polynomial.

For any such polynomial, use the graph-shaped definitions

\[
P(\Psi)=\int_{\mathbb R_{>0}^3}\Psi(x_1,x_2,x_3,1)^{-2}\,dx_1dx_2dx_3,
\]

\[
a_r(\Psi)=[x_1^r x_2^r x_3^r x_4^r]\Psi^{2r},
\qquad
M_r(\Psi)=\frac{(r!)^4}{(2r)!}a_r(\Psi).
\tag{2}
\]

The result is

\[
\boxed{
P(\Psi_A)=P(\Psi_B)
=\frac{4}{3\sqrt3}\operatorname{Cl}_2(\pi/3),
\qquad M_1(\Psi_A)=9\ne10=M_1(\Psi_B).
}
\tag{3}
\]

Here \(\operatorname{Cl}_2(\theta)=\sum_{n\geq1}\sin(n\theta)/n^2\). Everything in (3) follows from the elementary integral calculation below; no numerical equality is used.

## Exact period integral

Consider the three-parameter polynomial

\[
\Psi_{A,B,C}
=Ax_{12}+Bx_{13}+Cx_{14}+x_{23}+x_{24}+x_{34},
\qquad A,B,C>0.
\]

Integrating \(x_1\) first, with \(x_4=1\), gives

\[
P(A,B,C)=\int_0^\infty\!\int_0^\infty
\frac{dx\,dy}{(Ax+By+C)(xy+x+y)}.
\]

Integrating \(y\) yields the exact one-dimensional expression

\[
P(A,B,C)=\int_0^\infty
\frac{\log\!\left(\frac{(Ax+C)(x+1)}{Bx}\right)}
{Ax^2+(A+C-B)x+C}\,dx.
\tag{4}
\]

For the parameter triples used below, the quadratic denominator is strictly positive. The integrand is \(O(|\log x|)\) at zero and \(O(\log x/x^2)\) at infinity, proving ordinary convergence.

Suppose \(a=\sqrt A,b=\sqrt B,c=\sqrt C\) are the sides of a nondegenerate Euclidean triangle, with opposite angles \(\alpha,\beta,\gamma\) and area \(K\). Substituting \(x=(c/a)t\) in (4) gives

\[
P(A,B,C)=\frac1{ac}\int_0^\infty
\frac{\log\!\left(\frac{(at+c)(ct+a)}{b^2t}\right)}
{t^2+2\cos\beta\,t+1}\,dt.
\]

Now put

\[
t=\frac{\sin\phi}{\sin(\beta-\phi)},\qquad0<\phi<\beta.
\]

The measure becomes \(dt/(t^2+2\cos\beta\,t+1)=d\phi/\sin\beta\). The sine rule gives

\[
\frac{(at+c)(ct+a)}{b^2t}
=\frac{\sin(\alpha+\phi)\sin(\alpha+\beta-\phi)}
{\sin\phi\sin(\beta-\phi)}.
\]

Using the symmetry \(\phi\leftrightarrow\beta-\phi\), followed by

\[
\int_0^\theta\log\sin u\,du
=-\theta\log2-\tfrac12\operatorname{Cl}_2(2\theta),
\]

proves

\[
\boxed{
P(A,B,C)=
\frac{\operatorname{Cl}_2(2\alpha)
+\operatorname{Cl}_2(2\beta)
+\operatorname{Cl}_2(2\gamma)}{2K}.
}
\tag{5}
\]

For the equilateral triple \((A,B,C)=(1,1,1)\), the angles are \(\pi/3\), and \(K=\sqrt3/4\). For \((1,1,3)\), the angles are \(\pi/6,\pi/6,2\pi/3\), with the same area.

The absolutely convergent Clausen series gives

\[
\operatorname{Cl}_2(2\pi/3)=\tfrac23\operatorname{Cl}_2(\pi/3),
\qquad
\operatorname{Cl}_2(4\pi/3)=-\operatorname{Cl}_2(2\pi/3).
\]

For example, the first identity follows from
\(\operatorname{Cl}_2(\theta)+\operatorname{Cl}_2(\theta+\pi)=\frac12\operatorname{Cl}_2(2\theta)\) at \(\theta=\pi/3\). Hence (5) gives

\[
P(1,1,1)=\frac4{\sqrt3}\operatorname{Cl}_2(\pi/3),
\qquad P(1,1,3)=\frac23P(1,1,1).
\]

Finally, the two-dimensional integral immediately shows

\[
P(\lambda A,\lambda B,\lambda C)=\lambda^{-1}P(A,B,C).
\]

Therefore \(P(3,3,3)=P(2,2,6)=P(1,1,1)/3\), proving (3).

## Exact normalized sequence

In a monomial contributing to the diagonal coefficient of \(\Psi_{A,B,C}^{2r}\), the four degree constraints force equal multiplicities on opposite pairs:

\[
n_{12}=n_{34}=u,\qquad n_{13}=n_{24}=v,\qquad
n_{14}=n_{23}=w,\qquad u+v+w=r.
\]

Consequently

\[
a_r=(2r)!\sum_{u+v+w=r}\frac{A^uB^vC^w}{u!^2v!^2w!^2},
\]

\[
\boxed{
M_r=(r!)^2\sum_{u+v+w=r}
\binom r{u,v,w}^{\!2}A^uB^vC^w.
}
\tag{6}
\]

This proves positive integrality for every index, with the same factorial divisibility \((r!)^{m-2}\) as the graph case at \(m=4\). In particular,

\[
M_1=A+B+C,
\qquad
M_2=4(A^2+B^2+C^2)+16(AB+AC+BC).
\]

The two sequences begin \((9,540)\) and \((10,624)\). The first value already proves the required distinction; the second is retained only as exact bookkeeping.

## General multiaffine integrality

Integrality is not a specifically graphic condition. Let

\[
\Psi=\sum_{|B|=h}c_Bx^B,
\qquad c_B\in\mathbb Z_{\geq0},\qquad m=2h.
\]

For a diagonal-contributing multiset of monomials with multiplicities \(\mu_B\), each variable occurs exactly \(r\) times. Hence each edgewise multinomial

\[
\frac{r!}{\prod_{B\ni e}\mu_B!}
\]

is integral. Multiplying over all \(2h\) variables gives

\[
\left(\frac{(r!)^2}{\prod_B\mu_B!}\right)^h\in\mathbb Z.
\]

The base is rational, so it is an integer. Every contribution

\[
\frac{(2r)!}{\prod_B\mu_B!}\prod_Bc_B^{\mu_B}
\]

to the diagonal coefficient is therefore divisible by \(\binom{2r}{r}\). It follows that

\[
\frac{(r!)^m}{(2r)!}[x_1^r\cdots x_m^r]\Psi^{2r}
\in(r!)^{m-2}\mathbb Z.
\tag{7}
\]

This is the argument of the supplied Panzer–Yeats lemma `diag-multinomial-multiple`, whose proof only needs uniform squarefree monomials, not basis exchange or graphicness. The integer coefficients add harmless factors \(\prod c_B^{\mu_B}\).

## Additional structural property

Both polynomials retain more than square structure. Their supports are all rank-two bases, so the projective exponent-difference lattice is full and the barycenter \((1/2,1/2,1/2,1/2)\) is interior to the hypersimplex. Thus the logarithm of the associated Laurent polynomial is strictly convex and coercive.

They are also real stable. Write \(\Psi(x)=x^{\mathsf T}Hx/2\), where \(H\) is the symmetric zero-diagonal coefficient matrix. Its determinant is

\[
\det H=A^2+B^2+C^2-2(AB+AC+BC).
\]

This equals \(-27\) for \(\Psi_A\) and \(-12\) for \(\Psi_B\). Every principal three-by-three coefficient matrix has signature \((1,2)\). Interlacing and the negative full determinant therefore give signature \((1,3)\) for \(H\).

If \(z=x+iy\) has every \(y_i>0\), then \(y^{\mathsf T}Hy>0\). A hypothetical zero \(\Psi(z)=0\) would require \(x^{\mathsf T}Hy=0\) and \(x^{\mathsf T}Hx=y^{\mathsf T}Hy>0\). This is impossible because the \(H\)-orthogonal complement of a positive vector is negative definite for signature \((1,3)\). Thus \(\Psi(z)\ne0\). Equivalently, these positive quadratics have the usual Lorentzian Hessian property as well.

## Six-variable extension

The example is not confined to four variables. Write each polynomial in (1) as

\[
\Psi_i=zA_i(x)+B_i(x),\qquad x=(x_1,x_2,x_3),\quad z=x_4,
\]

where

\[
\begin{aligned}
A_A&=3x_1+x_2+x_3,&B_A&=3x_1x_2+3x_1x_3+x_2x_3,\\
A_B&=6x_1+x_2+x_3,&B_B&=2x_1x_2+2x_1x_3+x_2x_3.
\end{aligned}
\]

For a common unweighted \(U_{2,4}\) factor, put

\[
A_0(y)=y_1+y_2+y_3,\qquad
B_0(y)=y_1y_2+y_1y_3+y_2y_3.
\]

Define the homogeneous multiaffine cubics in six variables

\[
\Psi_i^+(x,y)=A_i(x)B_0(y)+B_i(x)A_0(y).
\tag{8}
\]

This is the standard basis-polynomial two-sum form. Its projective period is the product of the two original periods. To see this directly, scale the three \(y\)-variables by a common \(\lambda\), after fixing one of them projectively. The measure contributes \(\lambda^2d\lambda\), while \((\Psi_i^+)^2\) contributes \(\lambda^2(\lambda A_iB_0+B_iA_0)^2\). Integration over \(\lambda\) gives \(1/(A_iB_iA_0B_0)\), and the remaining integrals factor. All integrands are positive, so this also proves ordinary convergence.

The diagonal constraint in \((A_1B_2+B_1A_2)^{2r}\) selects exactly \(r\) copies of each summand. This gives, for any balanced pair of input polynomials,

\[
P(\Psi_1\mathbin{\oplus_2}\Psi_2)=P(\Psi_1)P(\Psi_2),
\qquad
M_r(\Psi_1\mathbin{\oplus_2}\Psi_2)=M_r(\Psi_1)M_r(\Psi_2).
\tag{9}
\]

Since \(M_1(U_{2,4})=3\), the six-variable pair has

\[
P(\Psi_A^+)=P(\Psi_B^+)=\frac{16}{9}\operatorname{Cl}_2(\pi/3)^2,
\qquad M_1(\Psi_A^+)=27\ne30=M_1(\Psi_B^+).
\]

Thus the same phenomenon occurs at degree three with six variables, matching the variable count of the first nontrivial primitive graph size. Repeated two-sums give further exact examples. They remain weighted nongraph polynomials.

## Graphic limitation

A graph Kirchhoff or Symanzik polynomial, with each edge assigned its own variable, has coefficient one on every basis monomial. Both examples violate that condition. Their support \(U_{2,4}\) is itself nongraphic and self-dual, hence also noncographic. They are therefore outside the graph domain in two distinct ways.

They also fail the real rank-two Gram-determinant/Dodgson-square condition. For a general quadratic with opposite products \((A,B,C)\), write

\[
\Psi=\alpha x_1x_2+\beta(x_3,x_4)x_1
+\gamma(x_3,x_4)x_2+\delta(x_3,x_4).
\]

The quadratic \(\beta\gamma-\alpha\delta\) has discriminant

\[
(B+C-A)^2-4BC=-\Delta(A,B,C),
\qquad
\Delta=2(AB+AC+BC)-A^2-B^2-C^2.
\]

For a real rank-two Gram representation \(\det(\sum_i x_i v_i v_i^{\mathsf T})\), the Plücker relation makes this quadratic a perfect square. Thus \(\Delta=0\) is necessary. The two countermodel values are \(\Delta=27\) and \(\Delta=12\), so neither has that real determinant-square property. Real stability alone did not supply it. The [determinantal entropy test](determinantal-period-scan.md) examines the \(\Delta=0\) family separately and records its bounded outcome.

The [first small-Mellin correction](small-mellin-normalization.md) gives another precise distinction: unit graph vertex coefficients make the first subleading pole coefficient vanish, whereas these weighted examples have coefficient \(-4\log(ABC)\).

There is a separate unit-coefficient obstruction. For an actual graph polynomial, each unordered complementary spanning-tree pair contributes at least \(2\sqrt{\prod_e x_e}\) to \(\Psi\) by AM–GM. These pairs are disjoint as monomial sets, and their number is \(M_1\). Hence

\[
\lambda:=\min_{x>0}\frac{\Psi(x)^2}{\prod_e x_e}
\geq4M_1^2.
\]

For a nonunit primitive graph the inequality is strict. A degree-three vertex of its simple decompletion has a star that extends to a spanning tree; the complementary edge set isolates that vertex. Thus an unpaired positive tree monomial remains in addition to the complementary pairs, and the minimum is attained at a finite positive point. The weighted examples violate even the weak bound:

\[
\lambda_A=108<4\cdot9^2,
\qquad
\lambda_B=56+32\sqrt3<4\cdot10^2,
\]

as follows from the exact minima in [the monotonicity note](monotonicity-limit.md). This diagnoses these small examples; products with additional factors can change the ratio, so it is not presented as a general exclusion of all weighted constructions.

The note does not produce a pair of unweighted matroid basis polynomials with the same property. At rank two on four elements there is only one convergent unweighted candidate: any parallel class of size at least two makes the barycenter lie on or outside a rank-one face, causing divergence; excluding loops and parallel pairs leaves \(U_{2,4}\). The construction establishes that positivity, multiaffinity, half-degree homogeneity, square-form Laurent structure, full lattice, real stability, and integer normalized sequences still do not suffice for injectivity of a single period evaluation. Any proof for actual graphs must use further restrictions.

The subsequent [coefficient-one rank-three classification](rank3-matroid-classification.md) exhausts the convergent six-element matroid class. Its six isomorphism classes have strictly ordered periods, and indeed strictly ordered positive Mellin families. Thus these weighted examples cannot shed their coefficient weights within that entire next small matroid class either.

The [script](weighted_basis_countermodel.py) records the polynomials and checks the first two diagonal coefficients directly against (6). Its [JSON record](weighted-basis-countermodel.json) stores the exact expressions. The proof of equality is (4)–(5), and the all-index integrality proof is (6)–(7).

    uv run research/martin-sequence-completeness/work/weighted_basis_countermodel.py
