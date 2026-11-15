# Henneberg residue gluing

Date: 2026-11-15. The entry and current status were reread before this batch.

The clean \(A=0\) calculation admits a sharper conclusion than the preceding coefficient analysis: the rank-three Kummer **invariant nearby variation** is not the cohomological tube residue. The latter quotients out its scalar line, leaving constant Tate coefficient directions. On the displayed affine tetrahedron-core chart these directions carry two explicit nonzero logarithmic three-forms, whereas the parent is exact there and is represented by a relative boundary class. This is a chart statement: the subsequent [compact exceptional calculation](henneberg-incidence-route.md) retains a nonzero parent residue and its Čech primitive transition.

This supplies an actual map of transverse cohomology classes and a precise obstruction to the simplest parent reconstruction. It does not determine the global simplex framing or prove the all-graph closure conjecture.

## Clean transverse object

Let \(Z\) be the smooth open part of \(A=0\) on which \(C,p,q,r\) and the pair sums are units. Write

\[
\lambda=q/p,\qquad r=-pq/(p+q)
\]

on \(Z\). The rank-four coefficient variation from the previous note has basis \(e_0,e_p,e_q,e_r\). Put

\[
f_1=e_p-e_r,\qquad f_2=e_q-e_r,\qquad g=e_r.
\]

The nilpotent normal monodromy is

\[
N(g)=-e_0,\qquad N(e_0)=N(f_1)=N(f_2)=0.
\tag{1}
\]

Choose the rational transverse coordinate

\[
\boxed{\tau=\frac{AC}{(p+r)(q+r)}=\frac1{R_r}.} \tag{2}
\]

It is a valid defining function for \(Z\) on this clean open set. The common Kummer factor is then exactly \(R_r=\tau^{-1}\). With the tangential normalization \(\tau=1\), the limiting realization splits as

\[
\psi_\tau\mathcal E=\mathcal K\oplus\mathbb Q(-1)g,
\]

where

\[
\mathcal K=\langle e_0,f_1,f_2\rangle,\qquad
0\to\mathbb Q(0)\to\mathcal K\to\mathbb Q(-1)^2\to0.
\]

Its tangential connection is

\[
\nabla f_1=e_0\alpha,\quad
\nabla f_2=e_0\beta,\quad
\nabla g=0,
\]

\[
\alpha=2\,d\log\frac{1+\lambda}{\lambda},\qquad
\beta=2\,d\log(1+\lambda).
\tag{3}
\]

The common normalization in (2) is important. A different transverse coordinate can produce a tangential term \(\nabla g=e_0\gamma\), but it is unnecessary on this particular clean open.

For the ordinary punctured-normal-neighborhood cohomology, the transverse complex is

\[
\boxed{
\mathcal C=
[\psi_\tau\mathcal E\xrightarrow{N}\psi_\tau\mathcal E(-1)]
}
\tag{4}
\]

in degrees zero and one. The twist records the transverse circle. This is the regular-singular logarithmic de Rham complex, equivalently the stalk complex of the maximal \(j_*\) extension from the punctured normal coordinate. It is not a claim that an intermediate extension has the same boundary object.

Its cohomology is

\[
H^0(\mathcal C)=\mathcal K,\qquad
H^1(\mathcal C)=\mathbb Q(-2)^3.
\tag{5}
\]

Indeed, the image of \(N\) is the unit line in the target, with its target twist. Quotienting removes every tangential connection term.

## Actual class map

The splitting in (2) gives the explicit chain map

\[
\mathcal C\longrightarrow
\mathcal K\oplus\mathbb Q(-2)^3[-1]:
\]

* In degree zero, project \(\mathcal K\oplus\mathbb Q(-1)g\) onto \(\mathcal K\).
* In degree one, quotient by \(e_0'=e_0(-1)\).

Both maps are horizontal and preserve their Tate structures. They induce the identities on the kernel and cokernel in (5), so this is a quasi-isomorphism of realization complexes on the clean open.

Thus there is no nontrivial local Postnikov two-extension that could be blamed for the remaining problem:

\[
\boxed{\mathcal C\simeq
\mathcal K\oplus\mathbb Q(-2)^3[-1].} \tag{6}
\]

The choice of reference sector and transverse normalization matters when comparing this splitting across deleted divisors.

For an explicit de Rham check, use primed symbols for the degree-one copy. Closed representatives of the quotient generators are

\[
f_1'-\alpha g,\qquad f_2'-\beta g,\qquad g'.
\]

The connection term of \(f_i'\) is canceled by the transverse differential of \(-\alpha_i g\). If a different coordinate gives \(\nabla g=e_0\gamma\), the corresponding closed lifts are

\[
f_i'-\alpha_i g-\gamma f_i,\qquad g'-\gamma g.
\]

Their apparent scalar cup-product terms cancel by antisymmetry. In particular, those terms do not establish a nonzero universal two-extension.

The physical leading vector satisfies

\[
v_0=\frac{f_1}{p}+\frac{f_2}{q}.
\]

Consequently its **cohomological tube residue** maps through

\[
\mathcal K(-1)/\mathbb Q(-1)\cong\mathbb Q(-2)^2,
\]

and has scalar form representatives

\[
\boxed{\left(\frac{\nu}{p},\frac{\nu}{q}\right),\qquad
\Omega_K=dA\wedge\nu.} \tag{7}
\]

The earlier binary-entropy formula remains the period of the invariant nearby coefficient \(v_0\). It is not the period of a closed tube with the same unmodified interval functional.

To see the Betti issue directly, the original interval functional satisfies \(\sigma(e_0)=1\), whereas a closed transverse tube functional must annihilate \(\operatorname{im}N\). Thus \(\sigma N\neq0\). Forming a closed tube requires relative filling chains or other boundary corrections. This is an explicit obstruction to treating the coefficient-level binary entropy as an already integrated coaction factor.

## Parent-map obstruction

Even after removing the Kummer extension in the tube quotient, no horizontal map over the same clean base can simply identify its physical scalar frame with the parent residue frame.

The physical plane has frame

\[
f_1'/p+f_2'/q,
\]

while the parent's rational residue coefficient is \(1/(p+q)\). A horizontal map from the constant coefficient plane to a constant line sends \(f_1',f_2'\) to constants \(a,b\). Matching the frames would require

\[
\frac ap+\frac bq=\frac1{p+q}.
\]

With \(\lambda=q/p\), this becomes

\[
a+\frac b\lambda=\frac1{1+\lambda},
\]

which is impossible: the right side has a pole at \(\lambda=-1\) and the left side does not. This obstruction already holds after forgetting Tate weights, so adding the full realization structure cannot remove it.

The ratio is nonconstant on the actual tetrahedron core hypersurface, not merely in an abstract forest model. In the edge notation of the previous note, the rational curve

\[
k=v=s=1,\qquad
u=-\frac3{\lambda+2},\qquad
w=-\frac{3\lambda}{2\lambda+1}
\tag{8}
\]

satisfies \(A=0\) and \(q/p=\lambda\), away from the finite excluded set. Thus the pole obstruction applies on this concrete graph stratum.

This only rules out a fiberwise horizontal coefficient map preserving the stated frames and base. It does not rule out relative Stokes relations, maps changing the base, additional canonical graphs, or global cancellation.

## Tetrahedron hypersurface

The scalar classes (7) can be computed explicitly for \(K=K_4\setminus ab\). Gauge the edge \(cd=k\) to one and retain

\[
ac=u,\quad ad=v,\quad bc=w,\quad bd=s.
\]

Put

\[
B=s+v+sv,\qquad P=B+vw,\qquad A_1=1+s+w.
\]

Then

\[
A=P+w+uA_1,\qquad
u|_Z=-\frac{P+w}{A_1}.
\]

Choose \(\Omega_K=du\wedge ds\wedge dv\wedge dw\). On the smooth chart,

\[
\nu=\frac{ds\wedge dv\wedge dw}{A_1}.
\]

Direct substitution gives

\[
p=-\frac{(P+w)P}{A_1},\quad
q=\frac{wP}{A_1},\quad
r=-\frac{(P+w)w}{A_1},
\quad p+q=-\frac{P^2}{A_1}. \tag{9}
\]

Replace \(s\) by the coordinate \(P=s(1+v)+v(1+w)\). The three relevant forms become

\[
\begin{aligned}
\omega_p=\frac{\nu}{p}
&=-\frac{dP\wedge dv\wedge dw}{(1+v)P(P+w)},\\
\omega_q=\frac{\nu}{q}
&=\frac{dP\wedge dv\wedge dw}{(1+v)wP},\\
\omega_H=\frac{\nu}{p+q}
&=-\frac{dP\wedge dv\wedge dw}{(1+v)P^2}.
\end{aligned} \tag{10}
\]

In particular,

\[
\boxed{
\omega_p=-d\log\frac{P}{P+w}\wedge d\log(1+v)\wedge d\log w,
\qquad
\omega_q=d\log P\wedge d\log(1+v)\wedge d\log w.}
\tag{11}
\]

These are actual scalar cohomology representatives after the tube quotient, rather than logarithmic coefficient functions waiting to be differentiated.

## Nonzero absolute class

Write \(V=1+v\). Choose small product tori in the rational coordinate chart \((P,V,w)\), with fixed orientations \(d\arg P,d\arg V,d\arg w\). They avoid all excluded graph-polynomial divisors when the radii are sufficiently small and distinct.

For \(T_1\), take \(|P|\ll|w|\). For \(T_2\), take \(|w|\ll|P|\). The winding numbers in (11) give

\[
\frac1{(2\pi i)^3}
\begin{pmatrix}
\int_{T_1}\omega_p&\int_{T_1}\omega_q\\
\int_{T_2}\omega_p&\int_{T_2}\omega_q
\end{pmatrix}
=
\begin{pmatrix}-1&1\\0&1\end{pmatrix}. \tag{12}
\]

The determinant is nonzero. Therefore the two scalar classes are linearly independent in absolute de Rham cohomology of this clean open. As logarithmic pullbacks from three-dimensional tori, they exhibit two Tate \(\mathbb Q(-3)\) directions. Together with the transverse coefficient twist \(\mathbb Q(-2)\), the corresponding directions have weight \(\mathbb Q(-5)\), consistent with the top weight of the four-spoke wheel.

These tori are complex auxiliary cycles, not the transported positive graph simplex. Their nonzero periods neither put a new number in \(V\) nor supply a counterexample to the coaction conjecture.

## Parent as a boundary class

The parent behaves differently:

\[
\boxed{\omega_H=d\beta_H,\qquad
\beta_H=\frac{dv\wedge dw}{(1+v)P}.} \tag{13}
\]

Thus its absolute residue class vanishes on the same chart, while its relative class need not.

For a clean inherited boundary \(B_Z\), use the relative de Rham cone

\[
\Omega^\bullet(Z)\oplus\Omega^{\bullet-1}(B_Z),\qquad
D(\omega,\eta)=(d\omega,\omega|_{B_Z}-d\eta).
\]

Equation (13) gives the exact equality of relative classes

\[
\boxed{[(\omega_H,0)]=[(0,-\beta_H|_{B_Z})].} \tag{14}
\]

This is a concrete relative-class map, not a numerical integration-by-parts assertion.

For example, on the inherited edge face \(s=0\), one has \(P=v(1+w)\), so

\[
\boxed{
\beta_H|_{s=0}
=\bigl(d\log v-d\log(1+v)\bigr)\wedge d\log(1+w).}
\tag{15}
\]

This is a nontrivial logarithmic two-form on the clean part of the face. It is a Tate \(\mathbb Q(-2)\) boundary direction; the ordinary parent tube contributes one further Tate twist, giving the expected weight-three direction. The calculation identifies these particular graded pieces, not all weights of the global graph motive.

The relative primitive must be restricted to every inherited face and their intersections before evaluating a global period. Equation (15) is one explicit component of that boundary cochain. Omitting it would incorrectly erase the parent's relative residue.

## Exact remaining object

On a fixed resolved clean pair \((Z,B_Z)\), the remaining scalar gluing is governed by the actual relative object

\[
H^{d-1}(Z,B_Z;\mathbb Q(-2)^2)
\]

for the physical tube plane in (7), together with the invariant nearby part \(\mathcal K\) from degree zero in (6). Here \(d\) is the core dimension. The scalar relative group sits in

\[
\begin{aligned}
0\longrightarrow
\operatorname{coker}\!\left(
H^{d-2}(Z)\to H^{d-2}(B_Z)\right)
\longrightarrow H^{d-1}(Z,B_Z)\\
\longrightarrow
\ker\!\left(H^{d-1}(Z)\to H^{d-1}(B_Z)\right)
\longrightarrow0,
\end{aligned} \tag{16}
\]

with the stated coefficient twists when applied to the tube plane. This exact sequence and the cone in (14) retain the boundary extension that an absolute comparison loses.

For the tetrahedron chart, (11) gives explicit nonzero absolute images for the two Henneberg scalar forms, while (14)–(15) locate the parent's class in the boundary term. Any reconstruction must therefore use the boundary maps or additional graph classes. A pointwise identification with the parent, or a claim that the invariant Kummer coefficient alone is the final residue, misses this distinction.

Across the divisors excluded from \(Z\), the normal coordinate \(\tau\), the rational chart, and the chosen interval splittings may fail. The original fixed-interval pair specifies which extensions and incidence maps are needed there; the local splitting (6) does not determine them automatically. The actual simplex functional also fails the closed-tube condition identified above. Its relative filling and global face assembly remain the unresolved steps.

This is a refinement of the previous research status: a nontrivial universal local two-extension is **not** the obstruction. The concrete remaining data are scalar cohomology on the core graph hypersurface, relative boundary incidence, and the original Betti framing.

## Exact calculation

[henneberg_gluing.py](henneberg_gluing.py) checks the horizontal tube quasi-isomorphism, the simplex-functional obstruction, the constant parent-map obstruction, the quadric forest factorizations, the logarithmic scalar forms, the relative parent primitive, the actual graph ratio curve, and the torus winding matrix.

```sh
uv run --no-project --with sympy==1.14.0 research/phi4-motivic-coaction/work/henneberg_gluing.py
```

The command completed successfully and wrote [henneberg-gluing.json](henneberg-gluing.json). All eight new algebraic checks passed; the earlier nine boundary checks and other unchanged certificates were not rerun. The new cohomological derivation awaits separate review.
