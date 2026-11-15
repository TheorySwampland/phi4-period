# Recovering the sequence from Mellin poles

Research date: 2026-11-15. Status: a proposed complete proof, pending independent review. This advances the converse between the **whole Mellin family** and the constant-term sequence; it does not infer that family from a single physical period.

For a positive Laurent polynomial with the origin inside its Newton polytope, the highest-order Laurent coefficient of its Mellin integral at each nonpositive integer recovers the corresponding constant term. Consequently, equality of all positive integer Mellin values already implies equality of the entire constant-term sequence. The exponent-difference lattice need not be full for this direction.

## Statement

Let

$$
F(x)=\sum_{\alpha\in A}c_\alpha x^\alpha,
\qquad A\subset\mathbb Z^d\text{ finite},\qquad c_\alpha>0,
$$

with \(0\) in the interior of the full-dimensional Newton polytope \(P=\operatorname{conv}A\). Set

$$
I_F(s)=\int_{\mathbb R^d}F(e^y)^{-s}\,dy,
\qquad
a_r=\operatorname{CT}F^r,
\qquad
H_F=\int_{\mathbb R^d}e^{-\sigma_P(y)}\,dy,
$$

where \(\sigma_P(y)=\max_{\alpha\in A}\alpha\cdot y\).

The integral \(I_F\), initially defined for \(\operatorname{Re}s>0\), extends meromorphically to the whole complex plane, with poles of order at most \(d\). At every integer \(r\geq0\),

$$
\boxed{\lim_{s\to-r}(s+r)^d I_F(s)=H_F\,a_r.}
\tag{1}
$$

In particular, because \(a_0=1\) and \(H_F>0\),

$$
\boxed{
a_r=
\frac{\displaystyle\lim_{s\to-r}(s+r)^d I_F(s)}
{\displaystyle\lim_{s\to0}s^d I_F(s)}.
}
\tag{2}
$$

If \(a_r=0\), the first limit is zero and the pole at \(-r\) may have smaller order. No limiting path convention is needed: the products extend holomorphically across the indicated point.

## Cone decomposition

The normal cones of the vertices of \(P\) cover \(\mathbb R^d\), up to their common boundaries of measure zero. Subdivide these rational polyhedral cones into finitely many full-dimensional simplicial cones. For one such cone choose linearly independent integer generating vectors \(v_1,\ldots,v_d\), and write

$$
V=(v_1\ \cdots\ v_d),
\qquad C=\{Vu:u_i\geq0\}.
$$

Choose a vertex \(\alpha_0\) whose monomial is maximal throughout this cone, and define

$$
h_i=\alpha_0\cdot v_i=\sigma_P(v_i)>0.
$$

These are positive integers. Positivity follows from \(0\in\operatorname{int}P\), which makes the support function strictly positive on every nonzero vector. For every \(\alpha\in A\), all entries of

$$
b(\alpha)=V^T(\alpha_0-\alpha)
$$

are nonnegative integers.

With \(t_i=e^{-u_i}\), define the ordinary polynomial

$$
Q_C(t)=\sum_{\alpha\in A}c_\alpha\,t^{b(\alpha)}.
$$

It has constant coefficient \(c_{\alpha_0}>0\): since \(V\) is invertible, \(b(\alpha)=0\) implies \(\alpha=\alpha_0\). Thus \(Q_C\) is positive on the entire closed cube \([0,1]^d\). On the cone,

$$
F(e^{Vu})=t^{-h}Q_C(t),
$$

so its contribution to \(I_F\) is

$$
J_C(s)=|\det V|\int_{[0,1]^d}
\prod_{i=1}^d t_i^{h_i s-1}\,
Q_C(t)^{-s}\,dt_1\cdots dt_d.
\tag{3}
$$

This formula holds for \(\operatorname{Re}s>0\). Summing over the finitely many cones gives \(I_F(s)=\sum_CJ_C(s)\).

## Meromorphic continuation by coordinate Taylor subtraction

For a polynomial \(Q\) positive on \([0,1]^d\), compactness gives a complex neighborhood of the cube on which \(\operatorname{Re}Q>0\). Hence

$$
f(t,s)=Q(t)^{-s}=\exp(-s\log Q(t))
$$

is holomorphic in \(t\) there and entire in \(s\).

Fix an arbitrary compact set of \(s\)-values. For each coordinate choose an integer \(N_i\) so large that

$$
\operatorname{Re}(h_i s)+N_i>0
$$

throughout a neighborhood of that compact set. Let \(T_i\) denote Taylor truncation in \(t_i\) at zero through degree \(N_i-1\), treating the other coordinates and \(s\) as parameters, and put \(R_i=1-T_i\). These operators commute in different coordinates. Expanding

$$
f=\prod_{i=1}^d(T_i+R_i)f
$$

decomposes the integrand into \(2^d\) terms. Whenever \(R_i\) occurs, the resulting term vanishes to order \(N_i\) in \(t_i\), uniformly on the remaining cube and on compact \(s\)-sets. Integration in that coordinate is therefore holomorphic on the chosen \(s\)-neighborhood. Whenever \(T_i\) occurs, its monomials integrate to the explicit meromorphic factors

$$
\int_0^1t_i^{h_i s+k_i-1}\,dt_i=\frac1{h_i s+k_i}.
$$

This proves meromorphic continuation locally at every complex \(s\). The continued expressions agree on overlaps because they agree on the initial right half-plane, or directly because they arise by the same subtraction identities. Each term contains at most \(d\) simple denominator factors, so the pole order is at most \(d\).

More precisely, fix \(s=-r\) with \(r\geq0\) integer and choose \(N_i>rh_i\). Any term containing a remainder \(R_i\) has at most \(d-1\) denominator factors and cannot contribute to the coefficient of \((s+r)^{-d}\). The term with every \(T_i\) is a finite sum

$$
\sum_{0\leq k_i<N_i}
[t^k]Q(t)^{-s}\prod_{i=1}^d\frac1{h_i s+k_i}.
$$

Only \(k_i=rh_i\) for all \(i\) makes all \(d\) factors singular at \(-r\). Thus (3) gives

$$
\lim_{s\to-r}(s+r)^dJ_C(s)
=\frac{|\det V|}{\prod_i h_i}\,[t^{rh}]Q_C(t)^r.
\tag{4}
$$

## The maximal pole is the constant term

By the definition of \(Q_C\), a product of \(r\) monomials indexed by \(\alpha_1,\ldots,\alpha_r\) contributes exponent

$$
rh-V^T(\alpha_1+\cdots+\alpha_r)
$$

to \(Q_C^r\). Since \(V^T\) is invertible, this exponent equals \(rh\) if and only if \(\alpha_1+\cdots+\alpha_r=0\). Therefore

$$
[t^{rh}]Q_C(t)^r=\operatorname{CT}F^r=a_r.
\tag{5}
$$

This value is independent of the chosen cone. Meanwhile,

$$
\int_Ce^{-\sigma_P(y)}\,dy
=|\det V|\int_{\mathbb R_{\geq0}^d}e^{-h\cdot u}\,du
=\frac{|\det V|}{\prod_i h_i}.
\tag{6}
$$

Summing (4)–(6) over the cone decomposition proves (1), with

$$
H_F=\sum_C\frac{|\det V|}{\prod_i h_i}.
$$

This is finite and positive. Subdivision choices do not matter because the sum equals the integral in the statement.

## Integer Mellin samples suffice

**Proposition.** Let \(F_1,F_2\) satisfy the hypotheses above, possibly initially in different dimensions. If

$$
I_{F_1}(k)=I_{F_2}(k)\qquad(k=1,2,3,\ldots),
$$

then their full positive Mellin families agree, their dimensions agree, and their constant-term sequences agree.

**Proof.** For each \(F\), push the finite measure \(F(e^y)^{-1}dy\) forward by

$$
t=F(e^y)^{-1}.
$$

The resulting measure \(\mu_F\) is supported in the compact interval \([0,\lambda_F^{-1}]\), where \(\lambda_F=\min F(e^y)>0\). It has no atom at zero, since the inverse image of zero is empty. Its moments are

$$
\int t^j\,d\mu_F(t)=I_F(j+1)\qquad(j\geq0).
$$

Place both measures in a shared compact interval \([0,R]\). Equality of all their moments implies equality of their integrals against every polynomial. Polynomial uniform approximation of continuous functions then implies equality of the finite measures. For every complex \(s\) with \(\operatorname{Re}s>0\),

$$
I_F(s)=\int_{(0,R]}t^{s-1}\,d\mu_F(t).
$$

This integral converges absolutely by the original positive Mellin convergence. Equality of measures thus proves equality of the Mellin families. Their meromorphic continuations agree by uniqueness. The exact order of the pole at zero is \(d\), because its leading coefficient \(H_F\) is positive; hence their dimensions agree. Formula (2) then identifies all constant terms. \(\square\)

This argument requires equality of all positive integer values, not merely a finite prefix. It uses the elementary compact moment uniqueness argument and does not require choosing an analytic interpolation from integer samples.

## Graph consequence

For the graph Laurent polynomial

$$
F_H(x)=\frac{\Psi_H(x_1,\ldots,x_d,1)^2}{x_1\cdots x_d},
\qquad d=2n-5,\quad m=d+1,
$$

the [graph bridge](graph-bridge.md) supplies the required positivity and Newton-interior conditions. Let

$$
L_r(H)=\lim_{s\to-r}(s+r)^d I_H(s).
$$

Then the raw Martin invariant is

$$
\boxed{
M(G^{[r]})
=\frac{(r!)^m}{(2r)!}\frac{L_r(H)}{L_0(H)}.
}
$$

The graph coefficient \(a_r\) is positive for every \(r\geq0\), so \(I_H\) has a pole of exact order \(d\) at every nonpositive integer. If two graph Mellin families, or all their positive integer samples, agree, their vertex counts agree because \(d=2n-5\), and their raw Martin sequences agree.

Together with the proposed forward argument in [recovery](recovery.md), this gives the proposed equivalence

$$
\text{equal raw Martin sequences}
\quad\Longleftrightarrow\quad
\text{equal full positive Mellin families}
\quad\Longleftrightarrow\quad
\text{equal positive integer Mellin samples}.
$$

The still-unresolved original converse asks whether equality of the single value \(I_H(1)\) forces these stronger equivalent conditions for the graph family.

## Interpolation of the raw Martin sequence

For an admissible graph, \(m=2n-4\) is even and \(d=m-1\). Define the meromorphic function

$$
J_H(s)=\frac{\Gamma(2s)}{\Gamma(s)^m}I_H(s).
$$

It is holomorphic at every nonpositive integer and satisfies

$$
\boxed{
J_H(-r)=\frac{H_H}{2}M(G^{[r]})\quad(r\geq1),
\qquad
J_H(0)=\frac{H_H}{2}.
}
$$

Consequently,

$$
\boxed{M(G^{[r]})=\frac{J_H(-r)}{J_H(0)}.}
$$

To derive this, write \(s=-r+\varepsilon\). The elementary gamma expansions are

$$
\Gamma(-r+\varepsilon)
=\frac{(-1)^r}{r!\,\varepsilon}+O(1),
\qquad
\Gamma(-2r+2\varepsilon)
=\frac1{2(2r)!\,\varepsilon}+O(1).
$$

Evenness of \(m\) therefore gives

$$
\frac{\Gamma(2s)}{\Gamma(s)^m}
=\frac{(r!)^m}{2(2r)!}\,
\varepsilon^{m-1}\bigl(1+O(\varepsilon)\bigr).
$$

This zero of order \(m-1=d\) cancels the pole of \(I_H\). Formula (1) then gives

$$
J_H(-r)=
\frac{(r!)^m}{2(2r)!}H_H\,a_r
=\frac{H_H}{2}M(G^{[r]}).
$$

The same calculation at \(r=0\), using \(a_0=1\), proves \(J_H(0)=H_H/2\). This is a removable-singularity statement at the specified integers, not a claim that \(J_H\) is entire. At the physical point, \(J_H(1)=I_H(1)=P(H)\).

This interpolation retains the graph-size-dependent gamma normalization and provides a direct bridge from dimensionally normalized position integrals to the raw sequence. The dimensional application is developed separately by the research lead.

## Prefactor identity

The pole formula also tracks normalization in dimensional identities. Suppose two polynomials of the same dimension satisfy

$$
I_{F_1}(s)=R(s)I_{F_2}(s)
$$

as meromorphic functions, and \(R\) is holomorphic at \(0\) and \(-r\), with \(R(0)\ne0\). Then

$$
H_{F_1}=R(0)H_{F_2},\qquad
a_{1,r}=\frac{R(-r)}{R(0)}a_{2,r}.
$$

In particular, proportional Mellin families have identical constant-term sequences. Equal nonzero graph coefficients force the relevant prefactors to be finite and nonzero at nonpositive integers whenever their pole orders match. Gamma prefactors must therefore be retained until their values or cancellations at these points have been determined.

## Scope

The meromorphic continuation and highest-pole calculation above are direct derivations. They do not use conjectural period independence, a recurrence guessed from finite data, a global contour rotation, or a full-lattice hypothesis. The formula removes the possible exponentially-small ambiguity left by comparing only saddle expansions. Its application to a single four-dimensional period still requires an additional identity or rigidity theorem.
