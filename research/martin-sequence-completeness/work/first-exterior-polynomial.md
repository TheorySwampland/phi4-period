# Polynomial form of the remaining exterior identity

Research date: 2026-11-15. The two five-internal-vertex exteriors in [first-core exterior](first-core-exterior.md) reduce to explicit degree-six projective Schwinger polynomials. Their distance coefficients do not agree under an edge permutation. More generally, the support counts below obstruct a monomial projective change of variables satisfying pointwise density equality for every \(r\). They do not obstruct a genuinely nonmonomial positive rational change.

## Exact projective representation

Use the ordered finite edges in the following table as \(s_1,\ldots,s_{12}\), separately for each exterior. The source has finite external vertices \((1,2,6)=(0,1,z)\) and internal vertices \((4,5,8,9,10)\). The target has finite external vertices \((2,3,4)=(0,1,z)\) and internal vertices \((6,7,8,9,10)\).

| Variable | Source edge | Target edge |
| --- | --- | --- |
| \(s_1\) | \(14\) | \(26\) |
| \(s_2\) | \(15\) | \(29\) |
| \(s_3\) | \(24\) | \(37\) |
| \(s_4\) | \(29\) | \(38\) |
| \(s_5\) | \(48\) | \(46\) |
| \(s_6\) | \(4\,10\) | \(48\) |
| \(s_7\) | \(56\) | \(67\) |
| \(s_8\) | \(58\) | \(6\,10\) |
| \(s_9\) | \(69\) | \(7\,10\) |
| \(s_{10}\) | \(6\,10\) | \(89\) |
| \(s_{11}\) | \(89\) | \(8\,10\) |
| \(s_{12}\) | \(8\,10\) | \(9\,10\) |

Put \(U=|z|^2\), \(V=|1-z|^2\), and

\[
\Phi(s;U,V)=\Phi_{01}(s)+U\Phi_{0z}(s)+V\Phi_{1z}(s).
\tag{1}
\]

For \(D=4r\) and the normalized Gaussian measure of the exterior note,

\[
F^{(r)}(z)=\frac{\Gamma(2r)}{\Gamma(r)^{12}}
\int_{\substack{s_e>0\\\sum_es_e=1}}
\left(\prod_{e=1}^{12}s_e^{r-1}\right)
\Phi(s;U,V)^{-2r}\,ds_1\cdots ds_{11}.
\tag{2}
\]

Here \(s_{12}=1-\sum_{e=1}^{11}s_e\); the simplex measure is the indicated coordinate measure, not the Euclidean surface measure.

To derive (2), Schwinger-parametrize all twelve propagators and integrate the five internal position variables. If \(Q(s)\) is their \(5\times5\) Dirichlet Laplacian, the result contains \(\det Q(s)^{-2r}\) and the exponential of the boundary Schur energy. Writing \(t_e=\lambda s_e\), the radial integral has exponent \(12r-5(2r)=2r\), giving \(\Gamma(2r)\). Its factor \((\Phi/\det Q)^{-2r}\) cancels the remaining power of \(\det Q\). This cancellation leaves exactly (2).

## Marked forest coefficients

For finite external vertices \(i,j,k\), define

\[
\Phi_{ij}(s)=
\sum_{\substack{\mathcal F\text{ spanning two-forest}\\
i,j\text{ in one component},\ k\text{ in the other}}}
\prod_{e\in\mathcal F}s_e.
\tag{3}
\]

Both forest components must contain a marked terminal. There are eight vertices, so a spanning two-forest has six edges. Thus all three coefficients are homogeneous, squarefree degree-six polynomials with coefficient one on every monomial. In (3) the monomial uses the **included** forest edges; this is the conductance convention appropriate to the position-space Schwinger parameters.

The [exact record](first-exterior-polynomial.json) lists every monomial as a six-element subset of \(\{1,\ldots,12\}\). This is an explicit representation of all six polynomials, rather than a finite numerical evaluation. The [script](first-exterior-polynomial.py) enumerates all \(\binom{12}{6}=924\) edge subsets per graph, retains the forests in (3), and checks the following Schur identity symbolically:

\[
\Phi_{ij}=v_i^T\operatorname{adj}(Q)v_j.
\tag{4}
\]

Here \(v_i\) lists conductances from terminal \(i\) to the five internal vertices. There are no finite terminal-terminal edges after the unit \(01\) edge has been removed. The equality in (4) is also the corresponding all-minors matrix-tree identity.

The resulting support counts are:

| Exterior | \(\Phi_{01}\) | \(\Phi_{0z}\) | \(\Phi_{1z}\) |
| --- | --- | --- | --- |
| Source \(31,3\) | 116 | 183 | 183 |
| Target \(35,1\) | 133 | 176 | 176 |

The exact rational factorization calculation returns one irreducible degree-six factor for each coefficient. Thus these coefficients have no nontrivial multiplicative factorization over \(\mathbb Q\). The grouped positive representations below remain useful despite this irreducibility.

Reproduction command:

    uv run --with sympy research/martin-sequence-completeness/work/first-exterior-polynomial.py

The output records the source hash, software version, complete monomial support, variable-incidence counts, exact Schur checks, and factor degrees. It computes neither Martin-sequence terms nor numerical integrals.

## Compact source formula

The source can be reduced by eliminating its three internal degree-three vertices \(5,9,10\), leaving internal vertices \(X=4\) and \(W=8\). Set

\[
A=s_2+s_7+s_8,\qquad
B=s_4+s_9+s_{11},\qquad
C=s_6+s_{10}+s_{12}.
\]

The conductance joining \(X,W\), their coupling vectors to \((0,1,z)\), and the direct terminal conductances are

\[
\begin{aligned}
k&=s_5+\frac{s_6s_{12}}{C},\\
p&=\left(s_1,\ s_3,\ \frac{s_6s_{10}}C\right),\\
q&=\left(\frac{s_2s_8}A,\ \frac{s_4s_{11}}B,\
\frac{s_7s_8}A+\frac{s_9s_{11}}B+\frac{s_{10}s_{12}}C\right),\\
h_{01}&=0,\qquad
h_{0z}=\frac{s_2s_7}A,\qquad
h_{1z}=\frac{s_4s_9}B.
\end{aligned}
\tag{5}
\]

Define

\[
P=k+\sum_i p_i,\qquad R=k+\sum_iq_i,\qquad D=PR-k^2.
\]

Then all three source coefficients are given by the compact formula

\[
\boxed{\displaystyle
\Phi_{ij}^{31}
=ABC\left[
D h_{ij}+R p_i p_j+
k(p_iq_j+q_ip_j)+P q_iq_j
\right].
}
\tag{6}
\]

All quantities inside the bracket are nonnegative for positive \(s_e\), and the displayed rational expression simplifies to the polynomial (3). Formula (6) follows from the remaining \(2\times2\) Dirichlet matrix

\[
\begin{pmatrix}P&-k\\-k&R\end{pmatrix},
\]

together with \(\det Q_{31}=ABC\,D\). It is an electrical Schur elimination, not the position-space star–triangle identity.

## Compact target formula

The target separates into two two-vertex blocks attached to the remaining internal vertex \(E=10\). Define

\[
\begin{aligned}
A_L&=s_1+s_5+s_7+s_8,& B_L&=s_3+s_7+s_9,\\
A_R&=s_4+s_6+s_{10}+s_{11},&
B_R&=s_2+s_{10}+s_{12},\\
D_L&=A_LB_L-s_7^2,&D_R&=A_RB_R-s_{10}^2,
\end{aligned}
\]

and

\[
J_L=\begin{pmatrix}B_L&s_7\\s_7&A_L\end{pmatrix},
\qquad
J_R=\begin{pmatrix}B_R&s_{10}\\s_{10}&A_R\end{pmatrix}.
\]

The conductance vectors from the terminals and \(E\) into these blocks are

\[
\begin{array}{c|cccc}
&0&1&z&E\\ \hline
u^L&(s_1,0)&(0,s_3)&(s_5,0)&(s_8,s_9)\\
u^R&(0,s_2)&(s_4,0)&(s_6,0)&(s_{11},s_{12})
\end{array}.
\]

For \(i,j\in\{0,1,z\}\), set

\[
h_{ij}=\frac{u_i^LJ_L(u_j^L)^T}{D_L}
+\frac{u_i^RJ_R(u_j^R)^T}{D_R},
\qquad
t_i=\frac{u_i^LJ_L(u_E^L)^T}{D_L}
+\frac{u_i^RJ_R(u_E^R)^T}{D_R},
\qquad S=t_0+t_1+t_z.
\tag{7}
\]

The target coefficients are

\[
\boxed{\displaystyle
\Phi_{ij}^{35}=D_LD_R\left(S h_{ij}+t_it_j\right).
}
\tag{8}
\]

This follows by eliminating the two \(2\times2\) blocks, then the remaining center \(E\). In particular \(\det Q_{35}=D_LD_R S\). Again (8) is a positive grouped rational representation whose denominators cancel to give the exact degree-six polynomial.

Equations (6) and (8) isolate the concrete algebra behind a potential nonmonomial reparametrization: the source has three linear elimination factors followed by a two-vertex interaction; the target has two quadratic block factors followed by one central interaction. The formulas do not yet supply such a reparametrization or its Jacobian.

## Obstruction to permutation and monomial maps

The two multisets of coefficient support sizes,

\[
\{116,183,183\}\ne\{133,176,176\},
\tag{9}
\]

already exclude an edge-variable permutation identifying the three polynomials, even if one also permutes the three distance colors. Consequently no colored-monomial-hypergraph isomorphism exists; an explicit isomorphism search is unnecessary once (9) is known.

A stronger statement is conditional on pointwise preservation of the full projective density for every \(r\). Fix the projective gauge \(s_{12}=1\), set

\[
\mathcal F(s;U,V)=\frac{\Phi(s;U,V)^2}{\prod_{e=1}^{12}s_e},
\qquad
\Omega_{\log}=\prod_{e=1}^{11}\frac{ds_e}{s_e},
\]

and write the integrand as \(\mathcal F^{-r}\Omega_{\log}\). Suppose a positive monomial birational map \(s=T(t)\), independent of \(U,V,r\), identifies the source and target densities for every \(r\). Comparing two values of \(r\) forces equality of the two \(\mathcal F\) functions and unit logarithmic Jacobian. Therefore

\[
\Phi_{31}(t;U,V)
=
\left(\frac{\prod_e t_e}{\prod_e T_e(t)}\right)^{1/2}
\Phi_{35}(T(t);U,V).
\tag{10}
\]

The common factor in (10) is a monomial. Independence of \(U,V\) forces the same relation for each of the three coefficients. The physical two-distance domain has nonempty interior, so treating \(U,V\) as independent indeterminates loses no implication here.

An invertible monomial map acts injectively on exponent vectors in logarithmic ratio coordinates. Nor does the gauge \(s_{12}=1\) merge two monomials of a coefficient: all original exponent vectors have total degree six, so agreement of their first eleven entries forces agreement of the last entry. Multiplication by the common monomial in (10) translates every support without changing its cardinality. Hence (9) rules out such a transformation.

This argument excludes monomial maps satisfying the stated pointwise all-\(r\) density condition. It does not exclude equality of the integrals by an integral identity, a transformation depending on the boundary distances, or a positive rational map involving genuine additions. For the latter, both the polynomial transformation and its projective logarithmic Jacobian remain essential.

## Exact equilateral saddle

One bounded numerical experiment at \(U=V=1\) minimized \(\log(\Phi^2/\prod s_e)\) in the gauge \(s_{12}=1\). It used one zero-logarithmic-scale start per polynomial and took approximately \(0.013\) seconds of optimization time, within the sixty-second bound. It found matching minima and simple algebraic candidate scales. The numerical result, including termination messages and gradients, is retained as exploratory data. The conclusions below instead use exact arithmetic in \(\mathbb Q(\sqrt6)\).

Put

\[
t=\frac{\sqrt6}{3},\qquad p=\frac{9+\sqrt6}{10}.
\]

The exact positive critical points, in the edge orders above, are

\[
s^{31}=(1,t,1,t,p,1,p^{-1},t,p^{-1},p^{-1},t,1),
\]

\[
s^{35}=(1,t,t,1,1,1,1,t^{-1},1,1,t^{-1},1).
\]

At both points, all twelve identities

\[
2s_e\partial_{s_e}\Phi=\Phi
\]

hold exactly. The function \(2\log\Phi(e^y)-\sum_e y_e\) is convex, with Hessian twice the covariance matrix of the forest exponent vectors. Hence these positive stationary points are global minima. Their exact common capacity is

\[
\boxed{\displaystyle
\min_{s>0}\frac{\Phi(s;1,1)^2}{\prod_es_e}
=112896+46080\sqrt6.
}
\tag{11}
\]

The Hessians in the eleven fixed-edge logarithmic coordinates have the same exact determinant,

\[
\boxed{\displaystyle
\det H_{31}=\det H_{35}
=\frac{55}{216}-\frac{2155}{20736}\sqrt6>0.
}
\tag{12}
\]

The inequality follows, for example, by comparing \(5280^2\) with \(6\cdot2155^2\). Thus both critical points are nondegenerate. The complete exact Hessian matrices and their determinant ratio \(1\) are in the record.

For use in boundary-parameter differentiation, the three coefficient values at the source point are

\[
\left(
\frac{192}{5}+\frac{608}{45}\sqrt6,\
\frac{256}{5}+\frac{944}{45}\sqrt6,\
\frac{256}{5}+\frac{944}{45}\sqrt6
\right),
\]

and at the target point they are

\[
(64+24\sqrt6,\ 88+36\sqrt6,\ 88+36\sqrt6).
\]

After division by the respective total \(\Phi(s;1,1)\), both triples become

\[
\left(
\frac23-\frac{\sqrt6}{6},\
\frac16+\frac{\sqrt6}{12},\
\frac16+\frac{\sqrt6}{12}
\right).
\tag{13}
\]

The script reproduces all these exact evaluations from the saved forest supports; it does not rerun the optimizer. The common exponential rate and Gaussian determinant supply additional necessary local agreement for an all-\(r\) exterior identity. They do not establish that identity. No higher asymptotic coefficient or additional saddle search was performed.
