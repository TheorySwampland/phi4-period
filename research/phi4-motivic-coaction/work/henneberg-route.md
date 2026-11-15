# Henneberg integration

Date: 2026-11-15.

This route supplies an exact reduction of a canonical Henneberg-expanded graph period to three explicitly framed generalized periods over its smaller core. The reduction uses positive algebraic subdivision and rational substitutions; it does not require injectivity of the numerical period map. The resulting objects are not asserted to be canonical amplitudes of primitive \(\phi^4\) graphs. That is the remaining closure problem.

## Setup

Let \(H\) be a nonexceptional target graph. Choose an edge \(ab\) and a third, trivalent vertex \(c\). A Henneberg II extension deletes \(ab\), adds a new vertex \(v\), and adds edges \(av,bv,cv\). Write the new graph as \(G\), and its unchanged core as \(K=H\setminus ab\). The edge parameters of \(ab,av,bv,cv\) are \(t,x,y,z\), respectively.

The [rigidity reduction](graph-route.md) provides such smaller graphs for the three-connected branch of its induction. Here both \(H\) and \(G\) are assumed to lie in the target graph class.

For a partition of marked vertices, \(\Phi_K^{P}\) denotes the sum of complement monomials over spanning forests whose components correspond exactly to the parts of \(P\). Set

\[
A=\Psi_K,\quad p=\Phi_K^{a|bc},\quad q=\Phi_K^{b|ac},\quad
r=\Phi_K^{c|ab},\quad C=\Phi_K^{a|b|c},\quad D=pq+pr+qr.
\]

All five polynomials are positive when the core parameters are positive. For \(p,q,r\), one can use that \(K\) is two-connected: \(H\setminus ab\) has \(2|V_K|-3\) edges and the proper-subset sparsity inequalities, and a disconnection or articulation would contradict that edge count after summing the bounds on its pieces. Thus \(K-a\), \(K-b\), and \(K-c\) are connected. A spanning tree after deleting one terminal, together with that isolated terminal, contributes positively to its corresponding two-forest polynomial.

Fix the projective gauge on an **unchanged core edge**, \(\alpha_{e_0}=1\). This is essential when all three new parameters are integrated. Write \(\Omega_K\) for the corresponding projective measure, with its positive orientation on the integration cell.

## Polynomial identity

Classifying spanning trees by the number of new spokes they use gives

\[
\boxed{\Psi_G
=A(xy+xz+yz)+(q+r)x+(p+r)y+(p+q)z+C.} \tag{1}
\]

Trees using one spoke contribute the quadratic part. Trees using two spokes correspond to two-forests separating their endpoints, and trees using all three spokes correspond to the three-forest polynomial \(C\). Deletion-contraction on \(ab\) gives

\[
\boxed{\Psi_H=tA+p+q.} \tag{2}
\]

The three-terminal Dodgson identity is

\[
\boxed{AC=pq+pr+qr=D.} \tag{3}
\]

For a short determinant proof, use conductances \(\alpha_e^{-1}\), ground the weighted Laplacian at \(c\), and apply the Desnanot–Jacobi identity at the remaining terminal indices \(a,b\). The all-minors matrix-tree theorem identifies the diagonal minors with \(p+r\) and \(q+r\), and the signed off-diagonal minor with \(r\), after dividing each polynomial by \(\prod_e\alpha_e\). The determinant identity becomes \(AC=(p+r)(q+r)-r^2\). This is the standard forest-polynomial form of Dodgson's identity; see [Vlasev–Yeats, arXiv:1106.2869](https://arxiv.org/abs/1106.2869), and [Chaiken's all-minors theorem](https://doi.org/10.1137/0603033).

In particular, with

\[
P=p/A,\quad Q=q/A,\quad R=r/A,\qquad
X=x+P,\quad Y=y+Q,\quad Z=z+R,
\]

equations (1) and (3) give the exact shifted form

\[
\Psi_G=A(XY+XZ+YZ). \tag{4}
\]

The integration domain is \(X\geq P,\ Y\geq Q,\ Z\geq R\).

## Positive rational subdivision

Subdivide this domain into three regions according to the smallest of \(X/P,Y/Q,Z/R\). Intersections are algebraic boundaries of measure zero. Consider the \(p\)-region

\[
\frac XP\leq\frac YQ,\qquad \frac XP\leq\frac ZR.
\]

Set

\[
s=Y/X,\quad u=Z/X,\quad a=q/p,\quad b=r/p.
\]

Then

\[
X\geq P,\qquad s\geq a,\qquad u\geq b,
\]

and the transformed physical form in the three fiber variables is

\[
\frac{dx\,dy\,dz}{\Psi_G^2}
=\frac1{A^2}\frac{dX}{X^2}
\frac{ds\,du}{(s+u+su)^2}.
\]

Use the rational coordinates

\[
\xi=P/X,\qquad
\eta=\frac{a+(a+1)u}{(1+u)s+u},\qquad
w=\frac{(a+1)(1+u)}{a+(a+1)u}.
\tag{5}
\]

They send the region bijectively, on its interior, to

\[
0<\xi<1,\quad0<\eta<1,\quad1<w<R_p,
\qquad
R_p=\frac{(p+q)(p+r)}{D}=1+\frac{p^2}{D}. \tag{6}
\]

The inverse is rational:

\[
u=\frac{(w-1)^{-1}-a}{a+1},\quad
s=\frac{(w-1)^{-1}/\eta-u}{1+u},\quad
X=P/\xi,\quad Y=Xs,\quad Z=Xu.
\]

The three one-variable Jacobians, with the corresponding endpoint reversals, yield

\[
\boxed{\frac{dx\,dy\,dz}{\Psi_G^2}
\longmapsto \frac{1}{Ap}\,d\xi\,d\eta\,\frac{dw}{w}.} \tag{7}
\]

Terms involving differentials of the core parameters disappear when wedged with the full core form \(\Omega_K\). Cyclically permuting \(p,q,r\) supplies the other two regions.

This proof uses no subtraction of divergent terms. Each region is a positive subdomain of the original absolutely convergent integral, and hence each transformed term converges separately, including after integration over the core.

The new fiber faces are explicit:

| Target face | Source interpretation |
| --- | --- |
| \(\xi=1\) | \(x=0\) |
| \(\eta=1\) | \(X/P=Y/Q\), the common boundary of the \(p\)- and \(q\)-regions |
| \(w=R_p\) | \(X/P=Z/R\), the common boundary of the \(p\)- and \(r\)-regions |
| \(\xi=0,\eta=0,w=1\) | Compactified infinite fiber faces |

The two internal subdivision faces occur with opposite induced orientations in adjacent sectors. Infinite faces are sent to fixed endpoints of the compactified target, so no discarded boundary limit or subtraction of improper integrals is needed. The inherited core boundary is unchanged as a semialgebraic chain; resolve the rational maps and the core boundary together when forming the relative pairs.

## Framed period consequence

For \(u\in\{p,q,r\}\), define \(J_{K,u}^{\mathfrak m}\) as the realization period of the rational form and semialgebraic chain

\[
\frac{\Omega_K}{Au}\wedge\frac{dw}{w},
\qquad
\alpha_e>0,\quad\alpha_{e_0}=1,\quad
1\leq w\leq R_u=1+\frac{u^2}{AC}. \tag{8}
\]

The chain has algebraic boundary. A concrete relative model is obtained over the core projective parameter space by adjoining \(w\in\mathbb P^1\), using \(w=1\) and \(w=R_u\) as boundary sections, and removing the poles of the form and of the rational sections. Include the coordinate boundary of the core and resolve the resulting divisor arrangement. Positivity and convergence were established above; this construction gives the associated element of the ambient realization-period ring \(\mathcal P_{\mathcal H}^{\mathfrak m}\).

The two additional unit intervals in (7), framed by \(d\xi,d\eta\), each contribute the unit period. Finite chain subdivision, rational change of variables, and this product relation are relations of realization periods: subdivided Betti chains add, pullback preserves the de Rham pairing, and algebraic resolutions give morphisms of pairs. Only these relations are required, not any converse asserting that equal numerical values have equal lifts.

For a precise presentation of these formal relations and their map into Brown's realization ring, see [Canonical lift source](canonical-lift-source.md), using Huber–Müller-Stach, [arXiv:1105.0865v5, Definition 0.1](https://arxiv.org/html/1105.0865). The certificate here consists of the three finite subdivisions, the rational maps (5) and their inverses, the exact form identity (7), and the two unit-interval factors. It needs no integration-by-parts identity.

Therefore the calculation gives the identity

\[
\boxed{I_G^{\mathfrak m}
=J_{K,p}^{\mathfrak m}+J_{K,q}^{\mathfrak m}+J_{K,r}^{\mathfrak m}
\quad\text{in }\mathcal P_{\mathcal H}^{\mathfrak m}.} \tag{9}
\]

This statement concerns explicitly framed generalized periods. It does **not** identify entire graph motives. It also does not imply that each summand separately lies in Brown's fixed-simplex graph-period space or that the \(C_{0,0}\) action factors on each summand separately. The sum is the original graph amplitude and has that action; subdivision can introduce additional realization objects term by term.

Equation (9), including its use of the standard realization-period relations, has not been independently reviewed.

## Logarithmic kernel

Taking periods in (9) and evaluating the final one-dimensional integrals yields

\[
\boxed{
\int_0^\infty\!\!\int_0^\infty\!\!\int_0^\infty
\frac{dx\,dy\,dz}{\Psi_G^2}
=\frac1A\left[
\frac1p\log\!\left(1+\frac{p^2}{AC}\right)
+\frac1q\log\!\left(1+\frac{q^2}{AC}\right)
+\frac1r\log\!\left(1+\frac{r^2}{AC}\right)
\right].} \tag{10}
\]

Each logarithm is real and positive on the core cell. By contrast, eliminating the old edge of \(H\) in (2) gives

\[
I_H=\int_{\sigma_K}\frac{\Omega_K}{A(p+q)}. \tag{11}
\]

Thus Henneberg extension inserts explicit logarithmic and forest-polynomial data; it does not simply transport the physical integrand of \(H\).

An additional view of the new divisors follows by integrating \(x,y\) first. With

\[
B_z=Az+q+r,\quad D_z=Az+p+r,\quad E_z=(p+q)z+C,
\]

one obtains

\[
\int_0^\infty\!\!\int_0^\infty
\frac{dx\,dy}{\Psi_G^2}
=\frac{\log(B_zD_z/(AE_z))}{(Az+r)^2},
\qquad AE_z-B_zD_z=-(Az+r)^2.
\tag{12}
\]

The squared resultant explains why this local integration produces logarithms without a new quadratic square root.

The logarithmic branch divisor in the core is supported on \(AC(p+q)(p+r)(q+r)=0\). A convenient open model also removes \(pqr=0\) because of the rational prefactors; these latter poles are removable in the full kernel where \(AC\neq0\), since \(\log(1+u^2/(AC))/u\) vanishes as \(u\to0\). No claim is made that this convenient arrangement is the minimal singular divisor.

## Tetrahedron example

Take \(H=K_4\) on \(a,b,c,d\), delete \(ab\), and use the parameters

\[
ac=u,\quad ad=v,\quad bc=w,\quad bd=s,\quad cd=k.
\]

The Henneberg extension at \(c\) is \(W_4\), with center \(c\) and rim \(a,v_{\mathrm{new}},b,d\). Exact spanning-forest enumeration gives

\[
\begin{aligned}
A&=ks+ku+kv+kw+su+sv+uw+vw,\\
p&=ksu+kuv+suv+uvw,\\
q&=ksw+kvw+suw+svw,\\
r&=kuw,\\
C&=ksuw+kuvw+suvw.
\end{aligned}
\]

At all five core parameters equal to one,

\[
(A,p,q,r,C)=(8,4,4,1,3),\quad AC=D=24.
\]

Equations (1) and (2) then give \(\Psi_{K_4}(1)=16\) and \(\Psi_{W_4}(1)=45\). The example supplies a fully explicit logarithmic relative model for the wheel amplitude. Its remaining core integral is subsequently evaluated canonically in [wheel-four-route.md](wheel-four-route.md); no zeta-value identity is assumed in deriving the Henneberg formula itself.

## Computation

[henneberg_kernel.py](henneberg_kernel.py) constructs the forests directly, verifies (1)–(3), checks the squared elimination resultant, and checks the rational Jacobian and endpoints in (5)–(7). It also differentiates the symmetric logarithmic kernel as an exact algebraic consistency check. The script writes [henneberg-kernel.json](henneberg-kernel.json).

```sh
uv run --no-project --with networkx==3.7 --with sympy==1.14.0 research/phi4-motivic-coaction/work/henneberg_kernel.py
```

The command completed successfully on 2026-11-15. Its scope is the exact symbolic identities; the framed-period consequence rests on the explicit geometric argument above.

## Remaining mechanism

The rigidity theorem and equation (9) reduce the constructive problem to controlling three-terminal forest periods with a moving logarithmic boundary. The graph class is closed under the combinatorial reduction, while the canonical-amplitude class is not visibly closed under this resulting integral operation.

A useful next step is to find relations of framed pairs that express the coaction coefficients of these logarithmic core periods in canonical amplitude spans, allowing same-loop auxiliary graphs. Proving only that the new relative objects have mixed-Tate fibers would not suffice: the base forest arrangement may already carry non-mixed-Tate cohomology, and individual generalized summands need not lie in the target span.
