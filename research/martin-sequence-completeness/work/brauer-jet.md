# First derivative of the Brauer pairing

Research date: 2026-11-15. This note gives a proposed representation-theoretic reduction of Martin identities, with an explicit five-vertex tensor target for \(P_{8,30},P_{8,36}\). It does not prove that target. A critical-dimension pairing relation cannot simply be set to zero: the Martin invariant measures its first derivative.

## Pairing matrix

Let \(\mathcal P_L\) be the perfect matchings of \(2L\) labeled ports. Define the symmetric polynomial matrix

\[
\mathcal G_L(N)_{\pi,\sigma}
=N^{\ell(\pi,\sigma)},
\]

where \(\ell(\pi,\sigma)\) counts the loops obtained by superposing the two matchings. The pairing representation of the symmetric group has a decomposition, independent of \(N\), with projectors \(P_{2\lambda}\) indexed by \(\lambda\vdash L\), and

\[
\mathcal G_L(N)=\sum_{\lambda\vdash L}
c_\lambda(N)P_{2\lambda},
\qquad
c_\lambda(N)=\prod_{(i,j)\in\lambda}(N+2j-i-1).
\tag{1}
\]

This is the standard orthogonal Weingarten Gram decomposition; see [Banica, Theorem 6.1](https://arxiv.org/html/0906.4694v2#S6) and its Collins–Matsumoto source. The formula is initially obtained for generic positive dimension and is a polynomial identity, so it applies at negative integers as well.

For a \(4r\)-regular graph, put \(t=2r\) and

\[
N_0=2-4r=-2(t-1).
\]

A factor in (1) vanishes precisely at a box with

\[
i=2j-2t+1.
\]

The first possible box is \((1,t)\); the second is \((3,t+1)\). A partition containing the second box has at least \(3(t+1)\) boxes. Consequently, when

\[
L<3(t+1)=6r+3,
\tag{2}
\]

every zero eigenvalue of \(\mathcal G_L(N_0)\) is a simple zero in \(N\). On

\[
\mathcal R_{L,r}=\ker\mathcal G_L(N_0),
\]

the derivative form

\[
\beta_{L,r}(u,v)=u^T\mathcal G_L'(N_0)v
\tag{3}
\]

is nondegenerate: in each radical summand, its eigenvalue is \(c_\lambda'(N_0)\ne0\).

At the smallest boundary \(L=t\), the radical is one-dimensional, spanned by the sum \(u\) of all pairings. Directly,

\[
\mathcal G_t(N)u=\rho_t(N)u,\qquad
\rho_t(N)=N(N+2)\cdots(N+2t-2).
\tag{4}
\]

The row-sum formula follows by adjoining one pair at a time. Its zero at \(N_0\) is simple, with

\[
\rho_t'(N_0)=(-2)^{t-1}(t-1)!\ne0.
\]

Thus the Pfaffian-type radical relation is exactly a direction that contributes to the first derivative, rather than one that can be discarded in a Martin calculation.

## Universal first-order relation

Under (2), let \(v(N)=v_0+(N-N_0)v_1+O((N-N_0)^2)\) be a polynomial or analytic pairing vector. Then

\[
\mathcal G_L(N)v(N)=O((N-N_0)^2)
\]

if and only if

\[
v_0=0,\qquad v_1\in\mathcal R_{L,r}.
\tag{5}
\]

Indeed, the constant coefficient says \(v_0\in\mathcal R_{L,r}\). Projecting the linear coefficient onto the radical gives \(\mathcal G_L'(N_0)v_0=0\), so nondegeneracy forces \(v_0=0\). The remaining equation is \(\mathcal G_L(N_0)v_1=0\).

In particular there is no nonzero, \(N\)-independent pairing vector whose closure against every matching vanishes to second order in this boundary range. This is a statement about unrestricted Brauer closures. It does not assert that primitive graph exteriors span all matching closures, or that \(N\)-dependent network identities are impossible.

## Open circuit response

Cut a loopless \(4r\)-regular graph along an edge cut with \(2L\) ports, obtaining two patches \(A,B\). At each vertex of a patch, retain its full degree, counting dangling ports. Sum over its transition systems. Each state consists of closed circuits and paths pairing the ports. Define

\[
b_A(N)_\pi
=\sum_{\substack{\text{transition systems on }A\\
\text{induced port pairing }\pi}}
N^{\text{number of closed circuits}}.
\]

The full circuit polynomial is

\[
J_G(N)=b_A(N)^T\mathcal G_L(N)b_B(N).
\tag{6}
\]

If a patch contains a vertex, closing it by any matching produces an even graph with a vertex of degree \(4r\). Its circuit polynomial is divisible by \(\rho_{2r}(N)\), by the supplied Martin-polynomial recursion. Therefore

\[
b_A(N_0),b_B(N_0)\in\mathcal R_{L,r}.
\]

Differentiating (6), both derivatives of the response vectors drop out:

\[
J_G'(N_0)
=\beta_{L,r}\bigl(b_A(N_0),b_B(N_0)\bigr).
\tag{7}
\]

The source normalization gives

\[
M(G)=
-\frac{2}{(2r-1)!(4r)!}\,J_G'(N_0).
\tag{8}
\]

Equations (7)–(8) are a derivative-level formulation that retains the critical radical instead of quotienting it away.

For comparison, cutting out just one vertex gives \(J_G=\rho_{2r}\sum_\pi b_\pi\), and hence the simpler formula

\[
M(G)=\frac{2^{2r}}{(4r)!}\sum_\pi b_\pi(2-4r).
\]

## The exceptional unicyclic cut

In the labels of the source table, take

\[
A=\{1,3,8,9,10\},\qquad B=\{2,4,5,6,7\}.
\]

In \(P_{8,30}\), the \(A\)-patch is a triangle \(8,9,10\) with tail \(1-3-8\). The \(B\)-patch is another triangle \(5,6,7\) with tail \(2-4-7\). Each has five internal edges. The ten cut edges are

\[
12,\ 14,\ 15,\ 23,\ 2\,10,\ 36,\ 49,\ 58,\ 69,\ 7\,10.
\]

The known local slide replaces the first patch by the four-cycle \(3-9-8-10-3\) with leaf \(1-8\), while leaving the other patch and the cut edges fixed. The result is isomorphic to \(P_{8,36}\).

After duplication the boundary has \(10r\) ports, so \(L=5r<6r+3\). Thus its radical derivative form is nondegenerate for every index. Let \(a_r,c_r,w_r\) denote the specialized responses of the triangle-tail, square-leaf, and unchanged exterior respectively. The exceptional identity is equivalent to

\[
\beta_{5r,r}(a_r-c_r,w_r)=0.
\tag{9}
\]

This is orthogonality against one specific exterior response, not a universal radical relation.

At \(r=1\), exact enumeration of \(3^5\) transitions in each patch gives 135, 183, and 135 supported port pairings respectively. The difference \(a_1-c_1\) has 201 nonzero coordinates and Euclidean squared norm 300, yet

\[
\beta_{5,1}(a_1-c_1,w_1)=0,\qquad
\beta_{5,1}(a_1,w_1)=-7224=-12\cdot602.
\]

The nonzero difference shows that specialized response equality is already too strong. The computation illustrates (9) at the first index; it is not evidence for an uncomputed all-index vanishing.

## A five-variable formula for each response

The small patches give an explicit coefficient problem independent of the full ten-vertex graph size. For a patch \(Q\), let \(X_Q\) be its symmetric weighted adjacency matrix with one variable \(x_e\) on each of its five internal edges, and put

\[
D_Q=\det(I-X_Q),\qquad C_Q=(I-X_Q)^{-1}.
\]

Give every internal edge \(r\) labeled copies, and label the \(10r\) cut ports individually. If \(v(a)\) is the vertex incident to port \(a\), then for a port matching \(\pi\),

\[
b_{Q,r}(N)_\pi
=(r!)^5[x_1^r\cdots x_5^r]\,
D_Q^{-N/2}\prod_{(a,b)\in\pi}(C_Q)_{v(a),v(b)}.
\tag{10}
\]

To derive (10), introduce Gaussian vectors \(\phi_i\) at the five vertices and external sources. The generating function is

\[
\mathbb E\exp\!\left(\sum_{ij\in E(Q)}x_{ij}\phi_i\!\cdot\!\phi_j+
\sum_i z_i\!\cdot\!\phi_i\right)
=D_Q^{-N/2}
\exp\!\left(\frac12\sum_{i,j}(C_Q)_{ij}z_i\!\cdot\!z_j\right).
\]

Wick expansion at each vertex gives the transition response. Extracting each internal edge variable to degree \(r\) introduces the factor \((r!)^5\); labeled boundary sources give one factor of \(C_Q\) for each pair without an additional factorial. Coefficientwise the identity is polynomial in the positive integer dimension \(N\), hence extends to the critical negative value.

At \(N=N_0\), (10) becomes

\[
b_{Q,r}(N_0)_\pi
=(r!)^5[x_1^r\cdots x_5^r]\,
D_Q^{-3r-1}
\prod_{(a,b)\in\pi}
\operatorname{adj}(I-X_Q)_{v(a),v(b)}.
\tag{11}
\]

For triangle-tail edges \(13=a,38=b,89=c,8\,10=d,9\,10=e\),

\[
D_T=(1-a^2)(1-c^2-d^2-e^2-2cde)-b^2(1-e^2).
\]

For square-leaf edges \(18=u,39=v,3\,10=w,89=x,8\,10=y\),

\[
D_S=(1-v^2-w^2)(1-u^2-x^2-y^2)-(vx+wy)^2.
\]

The full adjugates are retained in [rotor-symmetry.json](rotor-symmetry.json). Thus (9) has explicit five-variable coefficient inputs. An all-index orthogonality or recoupling identity between those inputs is still missing.

## Contracting the repeated port types

The labeled \(10r\)-port space need not be built. The left port multiplicities, in vertex order \(1,3,8,9,10\), are

\[
(3r,2r,r,2r,2r),
\]

and the right multiplicities, in order \(2,4,5,6,7\), are \((3r,2r,2r,2r,r)\). Form the sparse cross-edge matrix

\[
Y=\begin{pmatrix}
y_{12}&y_{14}&y_{15}&0&0\\
y_{23}&0&0&y_{36}&0\\
0&0&y_{58}&0&0\\
0&y_{49}&0&y_{69}&0\\
y_{2,10}&0&0&0&y_{7,10}
\end{pmatrix}.
\tag{12}
\]

Let \(D_A,D_B\) and \(C_A,C_B\) be the two patch determinants and covariances in these vertex orders, and put

\[
P=D_A D_B,\qquad T=C_A Y C_B Y^T,\qquad
Z(z)=\det(I-zT).
\]

The block determinant identity gives the full graph determinant as \(PZ(1)\). If \(\mathbf x\) denotes the twenty original edge variables, Gaussian Wick expansion gives

\[
J_{G^{[r]}}(N)
=(r!)^{20}[\mathbf x^r]\bigl(PZ(1)\bigr)^{-N/2}.
\]

Differentiation at \(N_0\), followed by (8), yields

\[
M(G^{[r]})
=\frac{(r!)^{20}}{(2r-1)!(4r)!}
[\mathbf x^r]\,
P^{2r-1}Z(1)^{2r-1}\log Z(1).
\tag{13}
\]

The possible \(\log D_A\) and \(\log D_B\) terms vanish under this coefficient extraction. Every monomial of a determinant has incident degree at most two at each vertex, so \(PZ(1)\) raised to \(2r-1\) has incident degree at most \(4r-2\). A logarithm depending only on the \(A\)-edges cannot supply the missing incident degree at any \(B\)-vertex, and conversely. The target monomial has incident degree \(4r\) at every vertex.

Formula (13) is a fixed-size covariance contraction; it has twenty coefficient variables but no factorial-size list of labeled boundary matchings.

For a finite hypergeometric form, let \(e_j(T)\) be the elementary symmetric polynomial in the five eigenvalues and define

\[
E_j=P\,e_j(T),\qquad j=1,\ldots,5.
\]

Each \(E_j\) is polynomial: Cauchy–Binet expresses it using minors of \(C_A,C_B\), and Jacobi's inverse-minor identity gives one denominator \(D_A D_B\), canceled by \(P\). Then

\[
Z(z)=1+\frac1P\sum_{j=1}^5(-1)^jE_jz^j.
\]

Set \(q=2r-1\), \(M=m_1+\cdots+m_5\), and

\[
d_M(q)=\left.\frac{d}{du}u(u-1)\cdots(u-M+1)\right|_{u=q}.
\]

The cross-edge degree forces \(\sum_{j=1}^5j m_j=5r\), giving the exact finite expression

\[
M(G^{[r]})
=\frac{(-1)^r(r!)^{20}}{q!(4r)!}
[\mathbf x^r]
\sum_{\substack{m_1,\ldots,m_5\geq0\\
\sum j m_j=5r}}
\frac{d_M(q)}{\prod_jm_j!}\,
P^{q-M}\prod_{j=1}^5E_j^{m_j}.
\tag{14}
\]

The coefficient is interpreted in the formal power series at zero, where \(P(0)=1\). Its scalar kernel is explicit:

\[
d_M(q)=
\begin{cases}
\dfrac{q!}{(q-M)!}(H_q-H_{q-M}),&1\leq M\leq q,\\[6pt]
(-1)^{M-q-1}q!(M-q-1)!,&M>q.
\end{cases}
\]

There are \(O(r^4)\) summation tuples. The highest numerator simplifies to

\[
E_5=(\det Y)^2
=y_{58}^2y_{7,10}^2
\bigl(y_{12}y_{36}y_{49}+y_{14}y_{23}y_{69}\bigr)^2.
\]

For the exceptional comparison, \(Y\) and the right triangle-tail patch are identical on both sides; only the left covariance changes from the triangle-tail to the square-leaf. Equality of the two coefficient sums (14) is the remaining exact target. No transformation between those sums is presently established.

## Why the fixed exterior matters

Even the exact two five-vertex patches cannot be exchanged against an arbitrary exterior. Let \(Q_T\) be the triangle-tail on \(\{1,3,8,9,10\}\), with edges

\[
\{13,38,89,8\,10,9\,10\},
\]

and \(Q_S\) the square-leaf with edges

\[
\{18,39,3\,10,89,8\,10\}.
\]

Close both patches with the same five extra edges

\[
E=\{18,19,1\,10,39,3\,10\}.
\]

Then \(Q_T+E=K_5\), whose Martin invariant is \(6\). The other closure has doubled edges \(18,39,3\,10\) and a four-edge cut around \(\{3,9\}\). The regular-edge-cut product formula gives

\[
M(Q_S+E)=2\cdot1\cdot2=4.
\]

The factors are the doubled triangle and the four-vertex graph with opposite multiplicities \(2,1,1\), respectively. The latter has Martin value \(2\) by the elementary four-vertex transition formula.

Thus a universal equality of the two open responses would be false. This example is not an admissible period counterexample, because its second closure has a nontrivial four-edge cut. For the exceptional pair, any proof must use the specific triangle-tail exterior and cross-edge attachment in (12), rather than discard that information.

## Scope

The Gram spectrum in (1) is a sourced representation-theoretic result; the critical threshold, jet criterion, response normalization, and Gaussian coefficient reduction are deductions here. None of them identifies the required orthogonality for every \(r\). They explain why a full circuit-count involution is too strong and a zeroth-order symplectic quotient is too weak, while retaining a concrete derivative-level target.
