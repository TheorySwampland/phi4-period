# Theta face route

Date: 2026-11-15. This continues the direct [five-edge theta boundary calculation](theta-boundary-route.md), computing its adjacent face realizations and a higher-degree face map. No subdivision or candidate duality is used.

## Result

Write Θ₅ for the theta with path lengths 2,2,1, Θ₄ for the theta with path lengths 2,1,1, F₄ for two double-edge cycles meeting at one vertex, and F₃ for a double-edge cycle with a tadpole at one vertex. Their ordinary relative realizations are:

| Graph | Nonzero relative cohomology |
| --- | --- |
| Θ₅ | H⁴=Q(0) |
| Θ₄ | H³=Q(0) |
| F₄ | H³=Q(0), H⁴=Q(−1) |
| F₃ | H²=Q(0), H³=Q(−1) |

Every top-degree unit is normalized by its positive simplex. Thus the middle-degree face maps from Θ₄ or F₄ to Θ₅ send 1 to 1, with the canonical positive-face orientation convention.

There is also a genuine higher-degree face channel

\[
H^3(F_3)=\mathbb Q(-1)
\xrightarrow{\ \sim\ }
H^4(F_4)=\mathbb Q(-1)
\longrightarrow H^5(\Theta_5)=0.
\]

The first map is nonzero, up to the incidence orientation sign; the second vanishes. This explicitly illustrates cancellation of higher relative face cohomology in the non-toric Θ₅ assembly. Replacing every face by its middle-degree unit would conceal the first arrow.

## Four-edge theta

Label its length-two path by b₁,b₂ and the direct edges by b₃,b₄. Its graph model is P³ blown up at two coordinate points and the disjoint coordinate line of the length-two path. Use ambient divisor classes H,E_X,E_Y,E_Z, where E_X is the line exceptional divisor and the other two correspond to the direct-edge coordinate points.

The same explicit complement stratification used in the Θ₅ calculation gives

\[
H^0(U_{\Theta_4})=\mathbb Q,
\quad H^2(U_{\Theta_4})=
\frac{\mathbb Q\langle H,E_X,E_Y,E_Z\rangle}
{\langle2H-E_X-E_Y-E_Z\rangle}
\cong\mathbb Q(-1)^3,
\]

and no other cohomology. The unblown rank-three quadric complement is rationally acyclic; the three exceptional pieces are A².

Among the four strict coordinate boundary components, the first two have H² of rank three, with the displayed ambient quotient. The third has relations E_Y=0 and E_X=E_Z=H; the fourth has E_Z=0 and E_X=E_Y=H. Each of these last two spaces has rank one. The exceptional boundary components are acyclic.

There are five nonempty intersections of pairs of strict coordinate divisors; pair 34 is removed by the line blowup. Each of the other five intersections is P¹ and contributes Q(−1). Restrictions in the ambient basis are

\[
12:(1,0,1,1),\qquad
13,23:(1,1,0,1),\qquad
14,24:(1,1,1,0).
\]

All intersections involving exceptional components are acyclic. Therefore the q=2 boundary row is

\[
\mathbb Q(-1)^8\longrightarrow\mathbb Q(-1)^5.
\]

Its exact rank is five, and its three-dimensional kernel is the ambient H² image. The q=0 nerve is S². The relative long exact sequence consequently gives H³(U,D_U)=Q(0) and no other relative group.

In Θ₅, contraction of any of a₁,a₂,a₃,a₄ yields this Θ₄ graph. The isomorphism of relative units is therefore available for all four such coordinate face maps.

## Figure-eight face

Contracting a₅ in Θ₅ gives F₄. Let its two cycle edge sets be {1,2} and {3,4}. Its graph model is P³ blown up at the two skew coordinate lines corresponding to these cycles. The removed hypersurface is the union of the strict transforms of the two planes a₁+a₂=0 and a₃+a₄=0.

As in the Θ₅ boundary calculation, its ambient complement has H⁰=Q and H²=Q(−1), with no other cohomology. The two exceptional pieces are A², and the residue map from the unblown complement’s H¹ sends dlog((a₁+a₂)/(a₃+a₄)) to (1,−1).

Each of the four strict coordinate boundary components is an F₃ complement and has H²=Q(−1). The only pair intersections contributing H² are 13,14,23,24, all complete P¹. Their signed restriction matrix is the vertex-to-edge incidence matrix of K₂,₂, of rank three. Explicitly, with edge order 13,14,23,24,

\[
d=
\begin{pmatrix}
-1&0&1&0\\
-1&0&0&1\\
0&-1&1&0\\
0&-1&0&1
\end{pmatrix}.
\]

Its kernel is the diagonal ambient class. Its cokernel has dimension one and is detected by the functional

\[
\ell=(1,-1,-1,1),\qquad \ell d=0.
\]

The q=0 nerve is S². Therefore H² of the boundary is Q(0)⊕Q(−1), and H³ of the boundary is Q(−1). The ambient H² maps isomorphically onto the weight-two summand. The relative groups are exactly

\[
H^3(F_4)=\mathbb Q(0),\qquad
H^4(F_4)=\mathbb Q(-1).
\]

## Bubble with tadpole

For F₃, the graph model is P² blown up at the coordinate point corresponding to the bubble. The tadpole coordinate factor has empty strict transform; the remaining removed hypersurface is the strict line through the blowup point given by the sum of the bubble coordinates.

The ambient complement has H⁰=Q and H²=Q(−1). Its relative boundary has two complete P¹ components and two A¹ components. Thus H¹ of the boundary is Q(0), and H² is Q(−1)². The ambient divisor restricts to the two complete lines by the diagonal map

\[
\mathbb Q(-1)\xrightarrow{(1,1)}\mathbb Q(-1)^2.
\]

The relative sequence gives H²(F₃)=Q(0) and H³(F₃)=Q(−1), as stated. The higher group is a cokernel, not part of the ordinary middle-degree graph motive.

## Face compatibility

The four F₃ components of F₄ meet according to the K₂,₂ incidence matrix. A higher relative class on one component is represented by one of its two boundary P¹ classes modulo their diagonal. The partial boundary morphism embeds this pair into the two incident edges of the global matrix. The diagonal maps to a column of d, so the map is well defined on the quotient.

Because every coefficient of the cokernel functional ℓ is nonzero, the class of either incident edge maps nontrivially to coker(d). Both source and target are one-dimensional Q(−1), proving the first arrow in the displayed higher-degree channel. With integral divisor generators the coefficient is ±1 according to the orientation convention.

The inclusion of F₄ as the a₅-face of Θ₅ gives the next partial boundary morphism. Its higher target is H⁵(Θ₅)=0 by the completed direct calculation, so the composite higher channel vanishes. Its middle-degree target is H⁴(Θ₅)=Q(0), and the canonical Betti face relation sends the normalized unit to the normalized unit.

The three exceptional Θ₅ faces are products of one-loop cycle and one-edge/bubble graph pairs. Their top relative class is likewise the unit in degree three. Thus all eight middle-degree facet maps of Θ₅ are explicitly compatible with the unit framing, while the F₄ facet additionally carries the higher class just analyzed.

This is a finite face-compatible benchmark, not a statement that every possible graph-face map has been classified.

## Calculation artifact

[theta_face.py](theta_face.py) constructs the Θ₄ Picard restriction matrix, the ambient image, and the K₂,₂ matrix with its cokernel functional. The exact output is [theta-face.json](theta-face.json). It was executed with

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/theta_face.py
```

The ranks are five for the Θ₄ differential, three for its ambient image, and three for the F₄ incidence differential. The geometric calculations above identify the relevant cohomology groups and frames; the matrices alone are not used to infer them.
