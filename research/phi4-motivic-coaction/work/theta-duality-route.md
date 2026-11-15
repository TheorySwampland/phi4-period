# Theta duality route

Date: 2026-11-15. The entry was reread in full. This note addresses the new five-edge theta calculation; it does not independently review the earlier duality arguments.

## Result

The bare torus-relative pair is not automatically dual to Brown’s projective graph pair. For the five-edge theta, the required exchange of extension-by-zero and derived direct image actually fails along a generic point of a singular line in the graph hypersurface. The local defect has nonzero groups Q(−1) in degree two and Q(−2) in degree three.

A valid geometric dual is obtained after resolving the union of the two divisors and assigning every exceptional component lying over the graph hypersurface to the removed side of the original pair. After duality, those exceptional components become part of the relative divisor and remain present in the ambient space. The bare torus model deletes them instead, losing the correction.

The subsequent [global boundary calculation](theta-boundary-route.md) avoids the invalid swap and computes the original theta relative realization directly as Q(0)[−4]. It also determines the exchange cone's global hypercohomology and gives a corrected-dual section splitting the bare H⁴(T,Y_T) extension. It does not classify the defect separately on every supporting stratum.

No global dimension or weight classification of the theta graph motive is inferred from the local defect. Other defect strata, including possible tangencies on exceptional graph faces, must also be considered in a global calculation.

## Exact source condition

[Brown–Dupont, *Single-valued integration and double copy*, arXiv:1810.07682v3](https://arxiv.org/html/1810.07682), §1.1, assumes that X is smooth projective and A,B have no common irreducible component, with A∪B a normal-crossing divisor. Theorem 3.1 gives the perfect mixed-Hodge pairing of complementary relative cohomology groups. Proposition 3.2 proves the necessary exchange of ! and *. The beginning of §3.5 explicitly distinguishes that proof from the asserted rational de Rham compatibility.

For a motivic statement with a somewhat more general geometric hypothesis, use [Dupont–Fresán, *A construction of the polylogarithm motive*, arXiv:2305.00789v2](https://epiga.episciences.org/15277/pdf), Appendix A:

* Definition A.15 requires the triple (X,A,B) to be étale locally a product (X₁×X₂,Z₁×X₂,X₁×Z₂).
* Proposition A.16 proves the !/* exchange in the motivic category under this hypothesis, with X smooth.
* Remark A.17, equation (A.4), gives Poincaré–Verdier duality when X is additionally proper.

A partition of the components of a normal-crossing divisor satisfies this local-product condition. In this setting,

\[
H^k(X\setminus A,B\setminus A)^{\vee}
\cong H^{2n-k}(X\setminus B,A\setminus B)(n).
\]

This sufficient condition permits A or B individually to have several components. It does not permit a component to be assigned simultaneously to both sides.

## Exchange complex

Put U=X∖(A∪B), and write

\[
j_A:X\setminus A\hookrightarrow X,\quad
j_B:X\setminus B\hookrightarrow X,
\]

\[
u_A:U\hookrightarrow X\setminus A,\quad
u_B:U\hookrightarrow X\setminus B.
\]

Use unshifted complexes

\[
F_{A,B}=Rj_{A*}u_{A!}\mathbb Q_U,
\qquad
G_{A,B}=j_{B!}Ru_{B*}\mathbb Q_U.
\]

The first computes H•(X∖A,B∖A). There is a natural exchange morphism

\[
G_{A,B}\longrightarrow F_{A,B}.
\]

It is an isomorphism in the locally-product situation. In general let $C_{A,B}$ denote its cone; this defect is supported on $A\cap B$. With $X$ smooth proper of dimension $n$, Verdier duality identifies the dual of $F_{A,B}$ with $G_{B,A}[2n](n)$. Consequently the correct unqualified sheaf formula is

\[
H^k(X\setminus A,B\setminus A)^{\vee}
\cong \mathbb H^{2n-k}(X,G_{B,A})(n).
\]

Replacing G_{B,A} by F_{B,A}, whose hypercohomology is the bare swapped relative pair, requires controlling C_{B,A}. The existence of a resolution by itself does not justify omitting that cone.

## Theta geometry

The graph has three paths of lengths 2,2,1. Define

\[
x=a_1+a_2,\qquad y=a_3+a_4,\qquad z=a_5.
\]

Its graph polynomial is

\[
q=xy+z(x+y).
\]

The projective quadric has singular locus

\[
S=\{x=y=z=0\}\cong\mathbb P^1.
\]

A generic point has coordinates [s:−s:t:−t:0], with s,t nonzero. It lies on the coordinate divisor D₅ and on no other coordinate divisor. The proper motic cycles are the subsets {1,2,5}, {3,4,5}, and {1,2,3,4}. Their coordinate blowup centers do not meet this generic point, so Brown’s graph blowup does not change its local geometry.

Transversely to S, the local model is

\[
X_{\mathrm{loc}}=\mathbb C^3,
\qquad A=\{xy+z(x+y)=0\},
\qquad B=\{z=0\}.
\]

It is not locally of product type. In a product model with B smooth, the singular locus of A would locally be a product with the B-normal direction; a nonempty singular locus could not be entirely contained in B as it is here. The explicit exchange calculation below is stronger than this failure of a sufficient hypothesis.

## Local defect calculation

At the transverse origin, the stalk of F_{A,B} is the relative cohomology of a small conical neighbourhood:

\[
H^{\bullet}(\mathbb C^3\setminus A,
B\setminus A\cap B).
\]

Homogeneity allows the small-neighbourhood calculation to be made using the displayed global affine cone complement. The quadratic form has rank three: setting X=x+z, Y=y+z, Z=z gives q=XY−Z². Its projectivization is a smooth conic in P². The Gysin sequence shows that P² minus that conic is rationally acyclic; the degree-two map on the relevant Tate group is an isomorphism over Q. The cone complement is a Gₘ-bundle over that complement, giving

\[
H^0(\mathbb C^3\setminus A)=\mathbb Q,
\qquad H^1(\mathbb C^3\setminus A)=\mathbb Q(-1),
\]

with all higher rational cohomology zero. On B,

\[
B\setminus A\cap B=\{(x,y):xy\ne0\}=(\mathbb G_m)^2.
\]

Restriction in degree one sends

\[
d\log q\longmapsto d\log x+d\log y.
\]

It is therefore an injection from Q(−1) into Q(−1)². The relative long exact sequence gives

\[
\mathcal H^2(F_{A,B})_0=\mathbb Q(-1),\qquad
\mathcal H^3(F_{A,B})_0=\mathbb Q(-2),
\]

and no other nonzero stalk groups. In contrast, G_{A,B} has zero stalk at the origin because j_B! is extension by zero across B. Hence the exchange morphism is not an isomorphism, and C_{A,B} has these nonzero local groups.

The line direction along S is a local product factor, so this transverse defect persists at generic points of S. This calculation does not determine its global extension, behaviour at the special points of S, or total hypercohomology. It also does not assert that S is the entire defect support.

For comparison, even a smooth hypersurface can give the same defect: in the local model A={xy+z=0}, B={z=0}, the ambient complement is C²×Gₘ, its degree-one generator again restricts to dlog x+dlog y, and the same two relative groups result. Thus smoothness of Y alone would not settle possible tangency defects on other theta boundary faces.

## Correct exceptional assignment

Start from Brown’s proper graph model P=Pᴳ, with A=Y and B=D. Take an embedded log resolution f:P′→P of Y relative to the already normal-crossing boundary D, with all new centers contained over Y. Define

\[
A'=(f^{-1}Y)_{\mathrm{red}},\qquad
B'=\text{the union of the strict transforms of the components of }D.
\]

Every exceptional divisor over Y is assigned to A′. It is not also assigned as an irreducible component of B′. The resolution is an isomorphism away from Y, so

\[
(P'\setminus A',B'\setminus A')
\cong(P\setminus Y,D\setminus Y).
\]

Once A′∪B′ is normal crossing, the cited theorem applies and the correct geometric dual is

\[
H^{2n-k}(P'\setminus B',A'\setminus B')(n).
\]

Its ambient space includes the exceptional divisors over Y∩D away from B′. They occur in its relative divisor. This differs from deleting all of the inverse image of D to obtain the original projective torus.

### Generic theta resolution

In the transverse model q=XY−Z², blow up the origin. The exceptional divisor E is P². The strict transform of A meets E in the smooth conic XY−Z²=0; the strict transform of B meets E in the line Z=0. The conic and line meet transversely at [1:0:0] and [0:1:0]. Therefore E plus the two strict transforms is normal crossing in this generic local model.

Write Ā and B̄ for the strict transforms. The original pair is represented upstairs by

\[
(\widetilde X\setminus(\bar A\cup E),
\bar B\setminus(\bar A\cup E)).
\]

After swapping the two sides, its corrected dual pair is

\[
(\widetilde X\setminus\bar B,
(\bar A\cup E)\setminus\bar B).
\]

By contrast, the bare downstairs swapped pair pulls back to

\[
(\widetilde X\setminus(\bar B\cup E),
\bar A\setminus(\bar B\cup E)).
\]

The latter removes E instead of retaining it on the relative side. This is the precise local geometric difference. The ordinary cohomological duality statement should be applied on a global proper resolution; this noncompact transverse chart is used only to display the exceptional geometry and stalk defect.

## Consequence for the torus calculation

The calculation of the theta hypersurface inside the projective torus remains a calculation of that explicit variety and its pair. It must be reported as such. Identifying it with the dual graph motive would additionally require either computing the full exchange-defect complex or computing the corrected resolved pair with the indicated exceptional assignment. The local defect above is nonzero, so it cannot be dismissed by a generic normal-crossing argument.

The local cone calculation and resolution geometry were developed with the delegated graphical route. No claim of a complete global resolution or global defect classification is made here.
