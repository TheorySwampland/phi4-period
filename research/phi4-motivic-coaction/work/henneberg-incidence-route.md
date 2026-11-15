# Henneberg exceptional incidence

Date: 2026-11-15. The entry and current status were reread before this batch.

This batch computes a compact exceptional face where two inherited boundary components meet. It gives an explicit Čech–de Rham gluing map, including all inherited labels. The relative face has one Tate class, but the direct positive-simplex face is zero in its relative homology. This resolves one incidence component; the full complex filling of the Henneberg simplex is still open.

## Center and form

Continue with the tetrahedron core, edge names \(ac=u,ad=v,bc=w,bd=s,cd=k\), and the hypersurface

\[
Z:\quad A=ks+ku+kv+kw+su+sv+uw+vw=0.
\]

The previous [gluing calculation](henneberg-gluing-route.md) gave the parent residue

\[
\omega_H=d\beta_H,\qquad
\beta_H=\frac{dv\wedge dw}{(1+v)P},
\quad P=s(1+v)+v(1+w)
\]

in the chart \(k=1\). Its two Henneberg scalar companions were

\[
\omega_p=-\frac{ds\wedge dv\wedge dw}{P(P+w)},\qquad
\omega_q=\frac{ds\wedge dv\wedge dw}{wP},
\]

and

\[
\omega_H=-\frac{ds\wedge dv\wedge dw}{P^2}.
\tag{1}
\]

Blow up \(Z\) along the codimension-two center

\[
C=\{s=v=0,\ uk+kw+uw=0\}\subset\mathbb P^4.
\tag{2}
\]

This is a smooth conic in the smooth locus of \(Z\). The two hyperplane equations \(s,v\) are a regular sequence there, so

\[
N_{C/Z}\cong\mathcal O_C(1)^{\oplus2},\qquad
E=\mathbb P(N_{C/Z})\cong C\times\mathbb P^1.
\]

The fact that \(Z\) is singular elsewhere causes no problem for this blowup neighborhood.

## Two chart

In the chart \(s=vt\), put

\[
L=t+1+w+tv,\qquad P=vL.
\]

Then

\[
\begin{aligned}
\omega_H&=\frac{dv}{v}\wedge\frac{dt\wedge dw}{L^2},\\
\omega_p&=\frac{dv\wedge dt\wedge dw}{L(vL+w)},\\
\omega_q&=-\frac{dv\wedge dt\wedge dw}{wL}.
\end{aligned}
\tag{3}
\]

Thus the two Henneberg scalar forms are regular along the generic exceptional face and have zero exceptional residue. The parent has

\[
\boxed{\eta_E=\operatorname{Res}_E\omega_H
=\frac{dt\wedge dw}{(t+1+w)^2}.} \tag{4}
\]

The primitive has logarithmic residue

\[
b_E=\operatorname{Res}_E\beta_H
=\frac{dw}{t+1+w},
\qquad
\eta_E=-d_Eb_E.
\tag{5}
\]

In the other chart \(v=sj\), \(j=1/t\), the same formulas become

\[
\eta_E=-\frac{dj\wedge dw}{(1+j(1+w))^2},
\qquad
b_E=\frac{j\,dw}{1+j(1+w)}.
\]

In particular,

\[
b_E|_{t=0}=d\log(1+w),\qquad b_E|_{t=\infty}=0.
\tag{6}
\]

The first endpoint is exactly the further residue of
\(\beta_H|_{s=0}=(d\log v-d\log(1+v))\wedge d\log(1+w)\);
the second matches \(\beta_H|_{v=0}=0\). Equations (5)–(6) are the local compatibility of the mapping-cone differential with the two boundary incidences.

## Compact polar section

Parameterize the whole conic by \([a:b]\):

\[
[k:u:w]=[b(a+b):-ab:a(a+b)].
\tag{7}
\]

Write \([S:V]\) for the normal direction \([s:v]\). The leading quadratic term of the parent polar polynomial on the center is, up to sign,

\[
(k+u)S^2+2kSV+(k+w)V^2
=\bigl(bS+(a+b)V\bigr)^2.
\tag{8}
\]

Consequently the polar support on \(E\cong\mathbb P^1_{[a:b]}\times\mathbb P^1_{[S:V]}\) is the single section

\[
Y_E:\quad bS+(a+b)V=0.
\]

With \(a/b\) renamed \(a\) and \(t=S/V\), it is \(t=-1-a\).

Equation (8) is necessary for the compact calculation. Keeping the factor \(a+b\) that appears in the affine expression for \(P/v\), without also canceling its denominator in the parent form, would incorrectly remove an extra vertical fiber.

Let

\[
X_E=E\setminus Y_E.
\]

After a projective linear change in the second factor, this is
\((\mathbb P^1\times\mathbb P^1)\setminus\Delta\).

## Inherited boundary

The relative boundary has five irreducible components:

* \(H_s=\{t=0\}\setminus Y_E\).
* \(H_v=\{t=\infty\}\setminus Y_E\).
* \(F_0,F_\infty,F_{-1}\), the fibers over \(a=0,\infty,-1\), with their polar points removed.

Every component is an affine line. The vertical fibers arise from the original edge labels as follows:

| Original label | Component on \(E\) |
| --- | --- |
| \(u=0\) | \(F_0\cup F_\infty\) |
| \(w=0\) | \(F_0\cup F_{-1}\) |
| \(k=0\) | \(F_\infty\cup F_{-1}\) |
| \(s=0\) | \(H_s\) |
| \(v=0\) | \(H_v\) |

The nonempty intersections of irreducible components are

\[
H_s\cap F_0,\quad H_v\cap F_0,\quad
H_s\cap F_\infty,\quad H_v\cap F_{-1}.
\tag{9}
\]

They are single points. The putative intersections \(H_s\cap F_{-1}\) and \(H_v\cap F_\infty\) are polar points and are removed. The resulting incidence graph is a tree.

It is also possible to retain all five **original labels**, rather than prematurely collapsing coincident vertical components. Their Čech \(H^0\) complex has dimensions

\[
\mathbb Q^8\xrightarrow{d_0}\mathbb Q^{11}
\xrightarrow{d_1}\mathbb Q^4,
\qquad
\operatorname{rank}d_0=7,\quad
\operatorname{rank}d_1=4,\quad d_1d_0=0.
\tag{10}
\]

Pair intersections of two original labels can contain a whole affine fiber; the four triple intersections are the points in (9). All these strata have no higher cohomology. The explicit bases and matrices are recorded in [henneberg-incidence.json](henneberg-incidence.json). Therefore

\[
H^0(D_E)=\mathbb Q(0),\qquad H^{j>0}(D_E)=0.
\tag{11}
\]

This checks the codimension-two incidences, including the repeated original labels.

## Relative cohomology

The Gysin sequence for the diagonal complement gives

\[
H^0(X_E)=\mathbb Q(0),\qquad
H^2(X_E)=\mathbb Q(-1),
\]

with all other positive-degree cohomology zero. The diagonal class maps
\(\mathbb Q(-1)\) injectively into
\(H^2(\mathbb P^1\times\mathbb P^1)=\mathbb Q(-1)^2\),
and its top Gysin map is an isomorphism.

Combining this with (11) gives

\[
\boxed{H^2(X_E,D_E)=\mathbb Q(-1),}
\qquad
H^j(X_E,D_E)=0\quad(j\neq2).
\tag{12}
\]

The class of \(\eta_E\) is nonzero. Put \(q=-1-t\), so

\[
\eta_E=\frac{da\wedge dq}{(a-q)^2}.
\]

The compact sphere \(q=-1/\overline a\) avoids the diagonal. With the complex orientation of the \(a\)-sphere,

\[
\int_{q=-1/\overline a}\eta_E
=\int_{\mathbb C}
\frac{da\wedge d\overline a}{(1+|a|^2)^2}
=-2\pi i.
\tag{13}
\]

Thus the exceptional face contains one specific Tate class; it is not a hidden rank-three logarithmic extension.

## Explicit Čech primitive

The global class can be followed between two affine charts.

On \(U_1=\{a\neq-1\}\subset X_E\), set

\[
y=\frac1{1+a},\qquad h=\frac{t}{1+yt}.
\]

This identifies \(U_1\) with \(\mathbb A^2_{y,h}\), and

\[
\eta_E=dy\wedge dh=d\lambda_1,\qquad
\lambda_1=-h\,dy.
\]

Its boundary equations are

\[
h=0,\qquad yh=1,\qquad y=0,\qquad y=1.
\]

The primitive restricts to zero on three of them and to \(-d\log y\) on \(yh=1\).

On \(U_2=\{a\neq\infty\}\), use

\[
b_2=\frac1{t+1+a}.
\]

Then \(U_2\cong\mathbb A^2_{a,b_2}\),

\[
\eta_E=da\wedge db_2=d\lambda_2,\qquad
\lambda_2=-b_2\,da.
\]

The only nonzero horizontal-boundary restriction is
\(\lambda_2|_{t=0}=-da/(1+a)=d\log y\).

On the overlap,

\[
a=\frac1y-1,\qquad b_2=y-y^2h,
\]

and the primitives satisfy the exact transition

\[
\boxed{\lambda_1-\lambda_2=-d\log y.} \tag{14}
\]

Equations (6), (9) and (14) provide the promised finite mapping-cone gluing: the affine parent primitives, their boundary restrictions, and their Čech difference are all explicit rational differential forms. The logarithmic overlap class accounts for the nonzero global Tate class in (12).

In particular, an affine chart can place this class in a boundary term, while the compact pair places it in absolute cohomology. Discarding the overlap would erase the class or assign it to the wrong relative degree.

## Direct simplex incidence

The original positive core chain has nonnegative \(u,v,w,s,k\). On the center \(s=v=0\), the equation

\[
uk+kw+uw=0
\]

forces at most one of \(u,w,k\) to be nonzero. Hence the positive closure meets the conic \(C\) only at its three coordinate vertices:

\[
[k:u:w]=[1:0:0],\quad[0:0:1],\quad[0:1:0].
\]

These are precisely the base points \(a=0,\infty,-1\). Their entire exceptional fibers are already contained in \(D_E\). Therefore

\[
\boxed{\text{the direct exceptional face of the positive core chain is zero in }
C_\bullet(X_E,D_E;\mathbb Q).} \tag{15}
\]

This is a support calculation in the actual inherited coordinates, not an assumed equality of numerical periods. It identifies a specific zero component of the direct physical boundary incidence.

It does not construct the complex relative filling needed to turn the original non-invariant Kummer interval functional into a closed tube. Such a filling may leave the positive coordinate locus. Equation (15) should therefore not be inflated into a statement that the entire graph extension is zero.

The pure face class in (12) also has anti-invariant real Frobenius. Consequently the isolated relative face has no nonzero Frobenius-invariant real Betti two-cycle. This agrees with (15). It does not imply that a nontrivial global extension with this Tate quotient has zero period: the tetrahedron's canonical \(\zeta^{\mathfrak m}(3)\) period already illustrates the distinction.

## Consequence for reconstruction

Three facts now hold in the same compact incidence calculation:

* The parent's residue acquires the nonzero class (4) on the exceptional face.
* The two Henneberg scalar three-forms have zero residue there by (3).
* The direct positive Betti face is relatively zero by (15).

Thus this component cannot supply a missing scalar tube coefficient by merely integrating the parent's primitive on an isolated positive face. Its de Rham class, the inherited label complex, and its physical direct Betti incidence are different pieces of the relative calculation and have now been separated explicitly.

The remaining task is to assemble the complex filling with the other core-polar and coordinate faces. That calculation must retain the Čech transition (14) and the zero direct-face component (15). No all-loop reconstruction or additional coaction-stable family follows from this one component.

## Exact calculation

[henneberg_incidence.py](henneberg_incidence.py) checks the new exceptional residues, both blowup charts, residue/primitive compatibility, the compact polar section, the affine area-form maps, the Čech primitive transition, and the full original-label boundary complex.

```sh
uv run --no-project --with sympy==1.14.0 research/phi4-motivic-coaction/work/henneberg_incidence.py
```

The command completed successfully and wrote [henneberg-incidence.json](henneberg-incidence.json); all eight new algebraic checks passed. Earlier certificates were not rerun. The geometric derivation awaits independent review.
