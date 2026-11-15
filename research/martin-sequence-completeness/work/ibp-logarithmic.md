# Low degree local integration by parts at a four star

Research date: 2026-11-15. This gives a new, bounded exclusion for additive four-dimensional identities. For four generic neighbors, all polynomial local integration-by-parts fields of degree at most three that avoid doubled propagator poles are classified. Their only nonzero reflection-even moment is explicit and genuinely dimension-specific, but its distance expansion necessarily contains numerator terms and individually divergent terms. It does not directly equate two admissible unit-edge periods.

The result concerns a single integrated vertex, fixed neighbors, and the stated degree bound. It does not exclude higher-degree fields, rational fields with new poles, multiple integrated vertices, or regulated cancellations with other identities.

## Local setup

Fix four affinely independent points \(a_1,\ldots,a_4\) in Euclidean \(\mathbb R^4\). Their affine span is a three-plane. Translate its circumcenter to the origin and use orthogonal coordinates

\[
x=(u,z)\in\mathbb R^3\times\mathbb R,\qquad
a_i=(v_i,0),\qquad |v_i|^2=R^2.
\]

Set

\[
q_i(x)=|x-a_i|^2,\qquad
f(x)=\frac1{q_1q_2q_3q_4}.
\]

A polynomial vector field \(W\) creates no doubled propagator denominator under differentiation precisely when

\[
q_i\mid W\cdot(x-a_i)\qquad(i=1,2,3,4).
\tag{1}
\]

Indeed, \(\nabla\cdot(Wf)/f=\nabla\cdot W-2\sum_i W\cdot(x-a_i)/q_i\). The quadrics are pairwise relatively prime. If the total expression has no pole at \(q_i=0\), its \(i\)-th numerator must be divisible by \(q_i\). All coefficients in this discussion may depend on the fixed other vertex coordinates; they are constant with respect to \(x\).

## Quadratic classification

**Proposition.** Every field of degree at most two satisfying (1) is a constant multiple of

\[
W_0=2zx+e_4(R^2-|x|^2)
=\bigl(2zu,\ R^2-|u|^2+z^2\bigr).
\tag{2}
\]

In particular,

\[
\nabla\cdot(W_0f)=0
\tag{3}
\]

pointwise.

**Proof.** Write \(W=W_2+Ax+t\), with \(W_2\) homogeneous quadratic. In (1), write the affine quotient as \(\ell_i\cdot x+c_i\). Comparison of the cubic parts gives

\[
W_2\cdot x=(\ell_i\cdot x)|x|^2,
\]

so all \(\ell_i\) equal a common vector \(\ell\).

Subtracting the equations for different centers and using that their differences span the three-plane determines the tangential part of \(W_2\). Evaluation at \(z=0\), followed by the cubic identity, gives

\[
(W_2)_{\parallel}=2(\ell\cdot x)u-\ell_{\parallel}|x|^2.
\]

The same cubic identity then determines the remaining component, because the normal space is one-dimensional. Thus

\[
W_2=2(\ell\cdot x)x-\ell|x|^2.
\]

Expanding (1) about \(x=a_i\), its linear term forces \(W(a_i)=0\), and its quadratic term makes the symmetric part of \(DW(a_i)\) scalar. Hence

\[
W=t+\Omega x+c x+2(\ell\cdot x)x-\ell|x|^2,
\qquad \Omega^T=-\Omega.
\]

This is a conformal Killing field fixing all four centers. Since their pairwise distances are nonzero, the variation of each distance forces

\[
c+2\ell\cdot a_i=0\qquad(i=1,2,3,4).
\]

Their affine independence gives \(\ell=\gamma e_4\) and \(c=0\). The equations \(W(a_i)=0\) imply that \(\Omega\) kills their three-dimensional difference space. A skew matrix in four dimensions with a three-dimensional kernel vanishes. Finally \(t=\gamma R^2e_4\), proving (2).

Directly, \(W_0(q_i)=2zq_i\) and \(\nabla\cdot W_0=8z\), so the four logarithmic derivatives cancel the divergence and give (3). ∎

This extends the earlier constant-coefficient-generator obstruction in [the Gram note](gram-identity.md). A quadratic local field without doubled poles supplies no nonzero integrand identity at all.

## Four cubic fields with zero density divergence

There are unique constants \(b_i\in\mathbb R^3\) and \(\lambda_i\in\mathbb R\) such that

\[
u=\sum_i b_iq_i,\qquad
|x|^2+R^2=\sum_i\lambda_iq_i.
\tag{4}
\]

They satisfy

\[
\sum_i b_i=0,\quad \sum_i\lambda_i=1,\quad
\lambda_i-2v_j\cdot b_i=\delta_{ij}.
\]

Define the polynomial cubic fields

\[
V_i=\left(zq_i b_i,\ \frac{q_i}{2}(\lambda_i-2u\cdot b_i)\right).
\tag{5}
\]

A direct calculation gives

\[
V_i(q_j)=zq_i\delta_{ij},\qquad
\nabla\cdot V_i=z,\qquad
\nabla\cdot(V_if)=0,\qquad
\sum_iV_i=\frac12W_0.
\tag{6}
\]

Thus the additional cubic directions are not by themselves new integral relations: they have identically zero density divergence.

## Complete cubic classification at generic positions

**Proposition.** On a nonempty Zariski-open set of four neighbor configurations, the space of polynomial fields of degree at most three satisfying (1) has dimension eight and is

\[
\operatorname{span}\{V_1,V_2,V_3,V_4,\
u_1W_0,u_2W_0,u_3W_0,zW_0\}.
\tag{7}
\]

Here the only extra genericity assumption beyond affine independence is the nonvanishing polynomial minor specified below. It is material; the claim does not classify exceptional neighbor configurations.

**Odd part.** Decompose the field under \(z\mapsto-z\). For the part with tangential components odd and normal component even, the quotients \(W(q_i)/q_i\) have the form \(z(c_i+\ell_i(u))\), where \(\ell_i\) are linear forms. On \(zq_1q_2q_3q_4\ne0\), equations (6) express this field as

\[
W=\sum_i(c_i+\ell_i(u))V_i.
\]

The degree-four part is

\[
|x|^2\left(z\sum_i\ell_i(u)b_i,\
-u\cdot\sum_i\ell_i(u)b_i\right).
\]

It vanishes precisely when \(\sum_i\ell_i(u)b_i=0\). The \(3\times4\) matrix of \(b_i\) has kernel spanned by \((1,1,1,1)\), so all \(\ell_i\) are the same linear form. Using \(\sum V_i=W_0/2\), the odd part is exactly the seven-dimensional span of the four \(V_i\) and the three \(u_jW_0\).

**Even part.** Restrict the tangential components of the even field to \(z=0\). This gives a degree-at-most-three polynomial vector field in \(\mathbb R^3\) tangent to the four point quadrics \(|u-v_i|^2\). Such a field is generically zero by the exact rank certificate below. Thus all tangential components are divisible by \(z^2\), while the normal component is divisible by \(z\). The whole field has the form \(zW'\), with \(\deg W'\leq2\). Since no \(q_i\) is divisible by \(z\), condition (1) also holds for \(W'\). The quadratic classification gives \(W'=\gamma W_0\), completing (7). ∎

## Exact genericity certificate

For four centers in three dimensions, introduce a general degree-at-most-three field \(U\) and four general degree-at-most-two quotients \(L_i\). Equating coefficients in

\[
U\cdot(u-a_i)-L_i|u-a_i|^2=0
\]

gives a \(140\times100\) matrix whose entries are polynomials in the center coordinates. At the four centers

\[
0,\quad(1,0,0),\quad(0,1,0),\quad(0,0,1),
\]

the explicitly selected \(100\times100\) minor has determinant \(6144\ne0\). Therefore that minor is a nonzero polynomial of the centers, and full column rank holds on its nonempty Zariski-open nonvanishing locus. This proves the generic three-dimensional statement used above; it is stronger than merely observing a numerical rank in several examples.

The [script](ibp_logarithmic.py) builds the coefficient matrix over exact integers and the [certificate](ibp-logarithmic.json) records the monomial order, selected rows, and determinant. It also records the illustrative four-dimensional nullities \(1\) in degree two and \(8\) in degree three; these are consistent with, but do not replace, the classification proof.

    uv run --with sympy research/martin-sequence-completeness/work/ibp_logarithmic.py

## The remaining even moment

By (6), the density divergences of all fields in (7) span only

\[
2zu_1f,\quad2zu_2f,\quad2zu_3f,\quad
N_4f,\qquad N_4=R^2+z^2-|u|^2.
\tag{8}
\]

The first three integrate to zero by the reflection \(z\mapsto-z\). The last gives the nontrivial scalar identity

\[
\boxed{\quad
\int_{\mathbb R^4}
\frac{R^2+z^2-|u|^2}{q_1q_2q_3q_4}\,d^4x=0.
\quad}
\tag{9}
\]

It follows from \(\nabla\cdot(zW_0f)=N_4f\). The boundary flux at infinity decays as \(O(\rho^{-2})\), and small-sphere fluxes around the four centers vanish. The integral itself is absolutely convergent.

This is not simply a scalar homogeneous star identity. In integer dimension \(D=4k\), with propagator powers \(k\), the neighbors still span a three-plane but the normal space has dimension \(D-3\). The same conformal calculation, averaged over normal rotations, gives

\[
\int_{\mathbb R^D}
\left(R^2-|u|^2+
\frac{5-D}{D-3}|x_\perp|^2\right)
\prod_iq_i^{-k}\,d^Dx=0.
\tag{10}
\]

Consequently the fixed four-dimensional numerator instead satisfies

\[
\int_{\mathbb R^D}
\left(R^2-|u|^2+|x_\perp|^2\right)
\prod_iq_i^{-k}\,d^Dx
=\frac{2(D-4)}{D-3}
\int_{\mathbb R^D}|x_\perp|^2\prod_iq_i^{-k}\,d^Dx.
\tag{11}
\]

For \(k>1\) the right side is strictly positive. Thus (9) is a genuine additive feature of four dimensions, even though its construction uses a conformal stabilizer.

## Distance and Gram form

The numerator in (9) has a fully rational expression in squared distances. Let \(r_a=|a_a-a_4|^2\), \(a=1,2,3\), and let

\[
G_{ab}=(a_a-a_4)\cdot(a_b-a_4)
=\frac{r_a+r_b-|a_a-a_b|^2}{2}.
\]

This positive-definite \(3\times3\) matrix is external data. Put \(d_a=q_a-q_4\), and define

\[
\lambda_a=\frac12(G^{-1}r)_a,\qquad
\lambda_4=1-\lambda_1-\lambda_2-\lambda_3.
\]

Then

\[
\boxed{\quad
N_4=\sum_{i=1}^4\lambda_iq_i-\frac12d^TG^{-1}d.
\quad}
\tag{12}
\]

For example, with \(h_a=q_4+r_a-q_a\), the normal squared radius is the Gram Schur complement

\[
|x_\perp|^2
=q_4-\frac14h^TG^{-1}h
=\frac{\det\begin{pmatrix}G&h/2\\h^T/2&q_4\end{pmatrix}}{\det G}.
\]

These formulas identify (9) as a small, explicit Gram-projection moment relation.

Its direct graph expansion has an unavoidable obstruction. The coefficient of \(q_a^2\), \(a=1,2,3\), in (12) is \(-\tfrac12(G^{-1})_{aa}\ne0\), and that of \(q_4^2\) is \(-\tfrac12\mathbf1^TG^{-1}\mathbf1\ne0\). Therefore all four squared-distance monomials occur. After division by \(q_1q_2q_3q_4\), each produces a numerator factor and only three denominator spokes. Those terms are individually logarithmically divergent at infinity; their leading parts cancel in the differences \(q_a-q_4\), making the full moment finite.

For four affinely independent neighbors, the four functions \(q_i(x)\) are algebraically independent: their Jacobian is a nonzero constant times \(z\). Thus no further polynomial identity in these four distances can erase those squared terms. An exterior depending only on the four boundary points cannot cancel a numerator factor involving \(x\), nor restore the missing incident propagators. Multiplying by such an exterior therefore does not turn (9) directly into an equality of two admissible unit-edge insertions.

## Research boundary

The new cubic directions modulo affine multiples of \(W_0\) have zero density divergence. The unique reflection-even residual moment is genuinely four-dimensional, but necessarily retains numerator and multi-term support, with divergent individual graph terms. This excludes a direct primitive-pair identity from the entire stated degree-three, one-vertex, no-doubled-pole class.

A longer regularized combination could still cancel its weighted terms. Another unexamined possibility is a higher-degree logarithmic field whose even numerator factors into a useful set of graph propagators. The [contact cancellation note](contact-cancellation.md) treats the distinct route through six-valent contact vertices.
