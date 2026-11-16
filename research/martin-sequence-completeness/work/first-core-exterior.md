# Exterior function of a first-transition core

Research date: 2026-11-15. The remaining \(K_{31,3}/K_{35,1}\) pointwise identity is equivalent, in each fixed integer dimension, to equality of two explicit four-point exterior functions with five integrated vertices. This equivalence is an ordinary positive-integral and Mellin-uniqueness statement. It does not prove that the two functions agree. The relation to all-index Martin equality retains the separate transfer premises recorded elsewhere.

## Exterior and closing kernel

Let \(G\) be a primitive completed simple four-regular graph, remove a vertex \(u\), and order its four neighbors as \(x_1,x_2,x_3,x_4\). Fix an integer dimension \(D\geq2\), put \(r=D/4\), and give every surviving original edge exponent \(r\). Write

\[
g_r(x,y)=|x-y|^{-2r},\qquad
d\mu_D(x)=\pi^{-D/2}d^Dx.
\]

Integrate all vertices other than the four marked neighbors. The resulting exterior is conformally covariant with weight \(3r\) at each marked vertex, since that vertex has lost its edge to \(u\). Set \(x_1=0\), \(x_2=\mathbf e\), \(|\mathbf e|=1\), \(x_3=z\), and send \(x_4\) to infinity with the usual factor \(|x_4|^{6r}\). Denote the result by \(F_{G,u}^{(r)}(z)\). In this normalization one simply deletes the three original edges incident to \(x_4\). An edge between \(0\) and \(\mathbf e\) contributes one.

For the standard first-transition core, the matching pairs \((12,34)\), \((13,24)\), and \((14,23)\) have added exponents \(a,b,c\), respectively, with \(a+b+c=r\). Their finite factors after this normalization are \(1\), \(|z|^{-2b}\), and \(|\mathbf e-z|^{-2c}\). Therefore

\[
\boxed{
P(K_{G,u}(a,b,c))
=\int d\mu_D(z)\,
|z|^{-2b}|\mathbf e-z|^{-2c}F_{G,u}^{(r)}(z),
\qquad a=r-b-c.
}
\tag{1}
\]

This is the ordinary position-space completed-period normalization. All factors are nonnegative. The strict completed-cut criterion gives convergence for \(a,b,c>0\), so Tonelli justifies the order of integration and gives an integrable exterior almost everywhere. The same strict subgraph power-counting inequalities give local continuity away from collisions of marked points: one partitions the internal configuration space into collision sectors, uses the positive strict margins for locally uniform domination, and takes limits in each sector. The almost-everywhere formulation below does not need this last regularity fact.

The original removed vertex can also be restored directly. Define the ordinary three-edge integral

\[
T_r(p,q,t)=\int d\mu_D(y)\,
g_r(p,y)g_r(q,y)g_r(t,y).
\tag{2}
\]

It converges at distinct finite points: every individual exponent is below \(D/2\), and the sum \(3r\) is above \(D/2\). Its fourth conformal leg is at infinity. Restoring the four edges at \(u\) gives

\[
\boxed{
P_D(G)=\int d\mu_D(z)\,
F_{G,u}^{(r)}(z)T_r(0,\mathbf e,z).
}
\tag{3}
\]

Here \(P_D(G)\) means the uniform-exponent \(r=D/4\) completed integral, not an unweighted integral in varying dimension. Thus equality of exteriors proves equality of the original uniform periods in that dimension without a Barnes representation. Equality of the one scalar integral (3) does not conversely identify the exterior.

## Injective two-distance transform

Rotations fixing \(0\) and \(\mathbf e\), including reflections, show that the exterior depends only on

\[
s=|z|^2,\qquad t=|\mathbf e-z|^2.
\]

Their interior domain is

\[
\Omega=\{s,t>0:\Delta(s,t)>0\},\qquad
\Delta(s,t)=4s-(1+s-t)^2.
\]

Writing \(z=(x,y)\), \(\rho=|y|\), gives \(x=(1+s-t)/2\), \(4\rho^2=\Delta\), and \(|\partial(s,t)/\partial(x,\rho)|=4\rho\). Integrating the transverse sphere yields

\[
\int d\mu_D(z)\,f(s,t)
=C_D\int_\Omega f(s,t)\Delta(s,t)^{(D-3)/2}\,ds\,dt,
\qquad
C_D=\frac{2^{2-D}}{\sqrt\pi\,\Gamma((D-1)/2)}.
\tag{4}
\]

In particular, \(C_4=1/(2\pi)\). The density is positive on \(\Omega\), including for \(D=2\).

**Proposition.** For two such exteriors in the same dimension, equality of the first-core periods on any nonempty open subset of \(b>0,c>0,b+c<r\) is equivalent to equality of their exteriors almost everywhere. For their continuous representatives this is pointwise equality away from marked-point collisions.

**Proof.** Choose \((b_0,c_0)\) in the asserted open set. By (1) and (4), each positive finite measure

\[
d\nu_j=C_Ds^{-b_0}t^{-c_0}
\Delta^{(D-3)/2}F_j(s,t)\,ds\,dt
\]

has exponential moments of \((\log s,\log t)\) on a neighborhood of zero. Equality of (1) gives equality of their two-variable Laplace transforms there. Absolute convergence makes these transforms holomorphic on the corresponding tube. Apply the one-variable identity theorem successively in both variables; the transforms agree on the imaginary plane above \((b_0,c_0)\). Uniqueness of Fourier transforms of finite measures then identifies the pushforwards under \((s,t)\mapsto(\log s,\log t)\). This map is injective and the common density factor is positive, so \(F_1=F_2\) almost everywhere. The reverse implication is (1). ∎

There is also an explicit regularized reconstruction. At a continuity point in \(\Omega\), put \(\lambda=(D-3)/2\). Then

\[
\begin{aligned}
F(s,t)
={}&\frac{s^{b_0-1}t^{c_0-1}}{C_D\Delta(s,t)^\lambda}
\lim_{\epsilon\downarrow0}\frac1{(2\pi)^2}
\int_{\mathbb R^2}e^{-\epsilon(\xi^2+\eta^2)}s^{i\xi}t^{i\eta}\\
&\hspace{25mm}\cdot
P\bigl(K(r-b_0-c_0-i\xi-i\eta,b_0+i\xi,c_0+i\eta)\bigr)
\,d\xi\,d\eta.
\end{aligned}
\tag{5}
\]

The Gaussian cutoff is Fourier inversion for an approximate identity in logarithmic coordinates. Its use avoids an unsupported absolute-integrability assumption on the Fourier transform.

## Two explicit five-vertex exteriors

For the remaining source, delete vertex \(3\) from \(P_{8,31}\), and use the ordered boundary \((1,2,6,7)=(0,\mathbf e,z,\infty)\). The integrated vertices are \((4,5,8,9,10)=(X,Y,U,V,W)\). Integrating \(Y,V,W\) first gives the exact expression

\[
\boxed{
F_{31}^{(r)}(z)
=\int d\mu_D(X)d\mu_D(U)\,
g_r(0,X)g_r(\mathbf e,X)g_r(X,U)
T_r(0,z,U)T_r(\mathbf e,z,U)T_r(X,z,U).
}
\tag{6}
\]

For the target, delete vertex \(1\) from \(P_{8,35}\), and use \((2,3,4,5)=(0,\mathbf e,z,\infty)\). The integrated vertices are \((6,7,8,9,10)=(A,B,C,H,E)\). Define

\[
\begin{aligned}
B_r(p,q;t,E)
&=\int d\mu_D(A)d\mu_D(B)\,
g_r(p,A)g_r(q,A)g_r(A,B)g_r(A,E)g_r(t,B)g_r(B,E)\\
&=\int d\mu_D(A)\,
g_r(p,A)g_r(q,A)g_r(A,E)T_r(A,t,E).
\end{aligned}
\tag{7}
\]

Then

\[
\boxed{
F_{35}^{(r)}(z)
=\int d\mu_D(E)\,
B_r(0,z;\mathbf e,E)B_r(\mathbf e,z;0,E).
}
\tag{8}
\]

All omitted edges are either incident to the marked point at infinity or the unit edge \(0\mathbf e\). Each expression has exactly the twelve remaining nonconstant propagators of its labelled exterior. The [structural record](first-core-exterior.json) retains the original labels, source hash, finite edge lists, and the exact factor grouping; the [script](first_core_exterior.py) checks those edge multisets. No Martin values or numerical integrals are evaluated.

Both formulas are visibly invariant under exchanging \(0\) and \(\mathbf e\), explaining their individual \(b\leftrightarrow c\) symmetry in (1). This symmetry does not identify (6) with (8). Nor is \(B_r\) a four-point kernel in isolation: its two-vertex graph also has a leg at infinity, which must be retained in any conformal transformation.

## Remaining identity

The focused analytic target is now equality of (6) and (8) for every \(z\) away from \(0,\mathbf e\), in each \(D=4r\) needed by the homogeneous family. It is a relation between three one-loop kernels joined by two integrations and two two-loop kernels joined by one integration. A valid recoupling must retain all exterior dependence and the implicit legs at infinity.

An identity at \(D=4\) alone proves the original period equality there through (3), but does not establish its full Martin-sequence consequence. An identity throughout the homogeneous dimensions supplies the missing pointwise core identity through (1); the previously recorded transfer or first-transition reconstruction then supplies the all-index consequence. Conversely, a full pointwise first-core period identity cannot be weaker than exterior equality, by the proposition above.

This gives a concrete analytic route alongside the finite graph-move searches. The [transition-transform kernel](transition-transform-kernel.md) explains why the already known outer reconstruction equality cannot, by itself, supply this stronger exterior identity.
