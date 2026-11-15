# Five-edge theta cohomology

Date: 2026-11-15. Status: complete calculation of the torus hypersurface and its bare torus-relative cohomology, with exact residue and restriction matrices. This is one term of the non-toric low-weight calculation. It is not identified with Brown's graph motive: [the duality calculation](theta-duality-route.md) exhibits a nonzero boundary exchange defect. The new derivation awaits review.

The subsequent [global boundary calculation](theta-boundary-route.md) computes the original graph realization directly as Q(0) in degree four, determines the global exchange-cone cohomology, and supplies a corrected-dual section that splits the bare H⁴ extension below. The bare pair and the original graph pair remain different objects.

## Graph and coordinate

Let the theta graph have three paths between its two terminals: paths with edge parameters $(a_1,a_2)$ and $(a_3,a_4)$, and the single edge $a_5$. It has five edges and two loops. It is a motic small graph relevant to boundary calculations, although it is not a primitive logarithmic generator of the target span.

Its graph polynomial is

\[
\Psi=(a_1+a_2)(a_3+a_4)+a_5(a_1+a_2+a_3+a_4).
\]

Work in the projective torus $T=(\mathbb G_m)^4$ with $a_5=1$, and let $Y=\{\Psi=0\}\cap T$. Put

\[
\delta=a_1+a_2,\qquad s=a_1,\qquad t=a_3.
\]

The equation gives

\[
a_3+a_4=-\frac{\delta}{1+\delta},
\qquad \delta\ne-1.
\]

Thus $Y$ is the smooth affine threefold with coordinates $(\delta,s,t)$ satisfying

\[
s,t\ne0,\qquad s\ne\delta,\qquad
t\ne-\frac{\delta}{1+\delta},\qquad\delta\ne-1.
\]

Smoothness also follows directly: both derivatives of $\Psi$ with respect to the two path sums could vanish only when those sums are both $-1$, which does not satisfy $\Psi=0$.

## Open and closed stratum

The closed divisor $Z=\{\delta=0\}\subset Y$ is $(\mathbb G_m)^2$, with coordinates $s,t$. On its complement set

\[
u=\frac{s}{\delta},\qquad
v=\frac{t}{-\delta/(1+\delta)}.
\]

This gives the explicit isomorphism

\[
Y^\circ=Y\setminus Z
\cong
(\mathbb P^1\setminus\{0,-1,\infty\})
\times(\mathbb P^1\setminus\{0,1,\infty\})^2.
\]

Use the following six logarithmic one-forms, grouped by the three curve factors:

\[
e_0=d\log\delta,\ e_1=d\log(1+\delta);
\quad e_2=d\log u,\ e_3=d\log(1-u);
\quad e_4=d\log v,\ e_5=d\log(1-v).
\]

The degree-$k$ cohomology of $Y^\circ$ has a basis of wedges selecting at most one form from each factor. It is a direct sum of $\binom3k2^k$ copies of $\mathbb Q(-k)$.

Near $Z$, write $N=d\log\delta$, $S=d\log s$, $R=d\log t$. Normal residues and tangential restrictions are encoded by

\[
e_0\mapsto N,\qquad e_1\mapsto0,\qquad
e_2,e_3\mapsto S-N,\qquad
e_4,e_5\mapsto R-N.
\]

For example, $d\log(1-u)=d\log(\delta-s)-d\log\delta$ has tangential restriction $d\log s$ and normal residue $-1$. Constant signs in logarithm arguments do not affect these differential maps.

Taking the coefficient of $N$ in wedge products computes the residue

\[
\operatorname{Res}:H^k(Y^\circ)\longrightarrow H^{k-1}(Z)(-1).
\]

Its ranks for $k=1,2,3$ are respectively $1,2,1$, so every one of these maps is surjective. For instance, $e_0$, $e_0\wedge e_2$, $e_0\wedge e_4$, and $e_0\wedge e_2\wedge e_4$ already map to bases of the relevant target groups.

## Hypersurface cohomology

The Gysin sequence for the smooth divisor $Z\subset Y$ is

\[
\cdots\longrightarrow H^{k-2}(Z)(-1)
\longrightarrow H^k(Y)
\longrightarrow H^k(Y^\circ)
\xrightarrow{\operatorname{Res}}H^{k-1}(Z)(-1)
\longrightarrow\cdots.
\]

The preceding surjectivity kills each Gysin contribution to $H^k(Y)$ and identifies that group with the corresponding residue kernel. Consequently

\[
\boxed{
H^0(Y)=\mathbb Q,
\quad H^1(Y)=\mathbb Q(-1)^5,
\quad H^2(Y)=\mathbb Q(-2)^{10},
\quad H^3(Y)=\mathbb Q(-3)^7,
}
\]

and all higher groups vanish. These are isomorphisms of realizations, not just Betti-number counts: the kernel maps are morphisms between explicit sums of Tate realizations.

## Restriction from the torus

The four torus coordinate classes restrict to

\[
\begin{aligned}
d\log a_1&=e_0+e_2,&d\log a_2&=e_0+e_3,\\
d\log a_3&=e_0-e_1+e_4,&d\log a_4&=e_0-e_1+e_5.
\end{aligned}
\]

Their exterior powers, with the curve-factor wedge relations imposed, give the restriction maps in every degree. All images have zero normal residue, as required for classes extending over $Z$. Their ranks are

| Degree | $\dim H^k(T)$ | $\dim H^k(Y)$ | Restriction rank |
| --- | ---: | ---: | ---: |
| 0 | 1 | 1 | 1 |
| 1 | 4 | 5 | 4 |
| 2 | 6 | 10 | 6 |
| 3 | 4 | 7 | 4 |
| 4 | 1 | 0 | 0 |

The [exact calculation](theta_cohomology.py) retains every residue and restriction matrix, computes its rational rank, and checks the zero composition of restriction with residue. The output is [theta-cohomology.json](theta-cohomology.json).

## Bare relative pair

The relative sequence now gives

\[
H^2(T,Y)=\mathbb Q(-1),\qquad
H^3(T,Y)=\mathbb Q(-2)^4,
\]

and an exact sequence

\[
\boxed{
0\longrightarrow\mathbb Q(-3)^3
\longrightarrow H^4(T,Y)
\longrightarrow\mathbb Q(-4)
\longrightarrow0.
}
\]

The other relative groups vanish. These matrices determine the last extension's graded pieces, not its splitting. The subsequent [global calculation](theta-boundary-route.md) supplies a canonical section of its map to H⁴(T)=Q(−4), proving H⁴(T,Y)=Q(−3)³⊕Q(−4) in realizations by additional geometric information.

An unqualified application of swapped-pair duality would turn this last sequence into a claim that the ordinary graph motive has only weights zero and two. That inference is invalid for the uncorrected pair. The projective quadric has a singular line inside the coordinate boundary, and the required extension-by-zero/direct-image exchange has a genuine defect there, including a $\mathbb Q(-2)$ contribution. The exact primary-source hypothesis and corrected resolved pair are in [theta-duality-route.md](theta-duality-route.md).

## Research consequence

The non-toric small-graph calculation has an explicit uncorrected term and a nonzero local correction. The [global boundary calculation](theta-boundary-route.md) has now computed the original relative realization and the exchange cone's global hypercohomology for this exact theta. Extending that calculation to an all-graph weight-four bound still requires compatible face incidence and Betti-invisible quotients in larger skeletons. The torus calculation alone cannot discard these contributions.

Ordinary top-degree theta periods can be compared with the three-edge banana using the published subdivision result. That does not identify the full derived relative complex or remove the correction in a skeletal gluing. This is why the cohomology calculation, although elementary and finite, is a separate step in the research problem.

Run:

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/theta_cohomology.py
```

The command completed successfully. No unchanged graph enumeration or previous period certificate was rerun.
