# Theta boundary route

Date: 2026-11-15. The entry was reread in full. This is a new direct calculation of the original relative graph realization of the theta with path lengths 2,2,1. It does not identify the bare torus pair with its dual and does not use subdivision invariance or the candidate planar-duality theorem. The new derivation awaits review.

## Result

Let P=Pᴳ be Brown’s projective motic blowup, Y the strict graph hypersurface, and D the full coordinate boundary. Put U=P∖Y and D_U=D∖Y. Then

\[
\boxed{H^k(U,D_U)=0\ (k\ne4),\qquad H^4(U,D_U)\cong\mathbb Q(0).}
\]

These are statements about the full Betti–de Rham realizations. The associated derived realization is therefore quasi-isomorphic to Q(0)[−4]. No claim about conservativity of a realization functor on an abstract motivic category is needed.

The isomorphism is normalized by the canonical positive simplex: the natural unit class from H⁴(P,D) maps isomorphically onto H⁴(U,D_U), and its pairing with the simplex is 1. Consequently the entire ordinary graph-period space of this nonprimitive benchmark is Q.

The same calculation also determines the global hypercohomology of the exchange defect relative to [the bare torus computation](theta-cohomology-route.md), without purporting to classify every individual supporting stratum.

## Original graph model

Use

\[
x=a_1+a_2,\qquad y=a_3+a_4,\qquad z=a_5,
\qquad q=xy+z(x+y).
\]

The three proper motic cycles have edge sets {1,2,3,4}, {3,4,5}, and {1,2,5}. Their coordinate centers are respectively

\[
p=[0:0:0:0:1],\qquad
L_X=\{a_3=a_4=a_5=0\},\qquad
L_Y=\{a_1=a_2=a_5=0\}.
\]

These centers are pairwise disjoint. Thus P is the blowup of P⁴ at this point and these two lines. Denote the exceptional divisors by E_P,E_X,E_Y, and the pullback hyperplane class by H. The eight components of D are the five strict coordinate divisors D₁,…,D₅ and the three exceptional divisors.

Along each center q has generic order one, so

\[
[Y]=2H-E_P-E_X-E_Y.
\]

The singular points contained in the line centers do not alter that generic divisor multiplicity.

## Ambient complement

Projection by [a]↦[x:y:z] makes P⁴∖{q=0} an affine-plane bundle over P² minus a smooth conic. The latter has only H⁰=Q rationally, by the conic Gysin sequence. Hence the unblown complement is rationally acyclic.

The three exceptional pieces inside U are each A³:

* Over p, the leading term is x+y in the normal P³, so the complement is P³ minus a hyperplane.
* Over L_X, the exceptional divisor is P¹×P². The restricted strict transform has equation x(y+z)=0 in the base and normal directions. Removing the base point x=0 and the normal hyperplane y+z=0 gives A¹×A².
* The L_Y case is symmetric.

These pieces are disjoint smooth closed divisors in U. Their Gysin sequence therefore gives

\[
H^0(U)=\mathbb Q,
\qquad H^2(U)=\mathbb Q(-1)^{\oplus3},
\qquad H^k(U)=0\quad(k\ne0,2).
\]

The degree-two group is explicitly

\[
V=\frac{\mathbb Q\langle H,E_P,E_X,E_Y\rangle}
{\langle2H-E_P-E_X-E_Y\rangle}.
\]

All generators and relations are algebraic divisor classes, so this description holds in realizations as well as in rational Betti cohomology.

## Boundary component

Every nonempty boundary intersection is connected. The absolute cohomology groups of the components and intersections occur only in degrees zero and two. The following geometry gives both this assertion and the degree-two spaces needed below.

For i=1,2,3,4, D_i∖Y is the complement of a rank-three quadric in P³ after blowing up two points and one disjoint line. The unblown complement is an affine-line bundle over P² minus a smooth conic and is rationally acyclic. Each of its three surviving exceptional divisors is A². The same Gysin argument gives H²=Q(−1)³ and no other positive cohomology. Its Picard quotient is V.

The component D₅ is P³ blown up at the two skew lines L_X,L_Y. Its removed hypersurface is the union of the strict transforms of x=0 and y=0. The unblown complement has H⁰=Q and H¹=Q(−1). The two exceptional pieces are A². The residue of dlog(x/y) at them is (1,−1), so the Gysin sequence gives H²(D₅∖Y)=Q(−1), H¹=0, and no higher cohomology. In ambient Picard coordinates the relations are

\[
E_P=0,\qquad E_X=H,\qquad E_Y=H.
\]

The three exceptional components of D_U themselves are A³ and contribute no positive cohomology.

### Pair intersection

Only intersections of two strict coordinate divisors have nonzero H². The exceptional-coordinate intersections are affine spaces or products of affine spaces; intersections of distinct exceptional components are empty.

| Pair | Geometry after removing Y | H² dimension | Relations in H,E_P,E_X,E_Y |
| --- | --- | ---: | --- |
| 12 | P² blown up at p, minus a strict line through p | 1 | E_X=0, E_Y=H, E_P=H |
| 34 | Symmetric to 12 | 1 | E_Y=0, E_X=H, E_P=H |
| 13,14,23,24 | P² blown up at its three coordinate vertices, minus the strict smooth conic through them | 3 | 2H=E_P+E_X+E_Y |
| 15,25,35,45 | P² blown up at one point, minus a strict line through it | 1 | E_P=0, E_X=H, E_Y=H |

For the one-point line complements, the unblown A² and the added A¹ give only H⁰ and H². For the conic complements, the three added A¹ pieces give H² of rank three. Thus there are no hidden higher cohomology rows in this table.

### Triple intersection

Among triples of strict coordinate divisors, 125 and 345 have empty intersection after the corresponding line blowup. The other eight intersections are complete P¹: the zeros of the restricted quadratic have been removed from its strict transform by the coordinate blowups. They each contribute Q(−1) in degree two. Triple intersections involving an exceptional component are affine or empty and contribute no H². Zero-dimensional intersections have only H⁰.

For a nonempty coordinate triple I, let J={1,…,5}∖I be its remaining pair of edge labels. Restriction to that P¹ is the linear functional

\[
(H,E_P,E_X,E_Y)\longmapsto
\bigl(1,\mathbf1_{5\in J},
\mathbf1_{J\cap\{1,2\}\ne\varnothing},
\mathbf1_{J\cap\{3,4\}\ne\varnothing}\bigr).
\]

For example, if J={4,5}, the degrees are (1,1,0,1); if J={2,4}, they are (1,0,1,1). These functionals annihilate the preceding Picard relations whenever the relevant pair is contained in I.

## Restriction complex

The normal-crossing boundary spectral sequence is

\[
E_1^{p,q}=\bigoplus_{|I|=p+1}H^q(D_I\setminus Y)
\Longrightarrow H^{p+q}(D_U).
\]

The q=0 row is the incidence cochain complex of the boundary of the Feynman polytope. Its nerve is S³, so it contributes Q in total degrees zero and three. Removing Y does not change this row: each nonempty stratum remains nonempty and connected.

The entire q=2 row is the explicit complex

\[
\boxed{
\mathbb Q(-1)^{13}\xrightarrow{d_0}
\mathbb Q(-1)^{18}\xrightarrow{d_1}
\mathbb Q(-1)^8.
}
\]

The maps are alternating restrictions between the Picard quotients displayed above. The exact matrix calculation gives

\[
\operatorname{rank}d_0=10,\qquad
\operatorname{rank}d_1=8,
\qquad H^\bullet(E_1^{\bullet,2})
=(\mathbb Q(-1)^3,0,0).
\]

The global restriction V→E₁⁰,² is a rank-three map whose image is exactly ker(d₀). This is established by the retained matrices, not only by matching dimensions: the script checks the zero composition and each restriction’s compatibility with the quotient relations.

There are no other rows. Higher spectral-sequence differentials between the q=2 and q=0 rows vanish by weights. We obtain

\[
H^0(D_U)=\mathbb Q,
\qquad H^2(D_U)=\mathbb Q(-1)^3,
\qquad H^3(D_U)=\mathbb Q(0),
\]

with all other groups zero. The restriction H²(U)→H²(D_U) is an isomorphism, as is the degree-zero restriction.

## Relative realization and simplex

The long exact sequence of (U,D_U) now gives the claimed concentration:

\[
H^4(U,D_U)\cong H^3(D_U)\cong\mathbb Q(0),
\]

and all other relative groups vanish.

The unit normalization is also explicit. Since P is proper and P∖D is the projective torus T=(Gₘ)⁴,

\[
H^4(P,D)=H_c^4(T)=\mathbb Q(0).
\]

The inclusion (U,D_U)→(P,D) induces a map from this group to H⁴(U,D_U). On the q=0 boundary incidence complex it preserves the oriented generator of H³(S³), so it is an isomorphism. Equivalently, the canonical positive simplex in U maps to the same positive relative simplex in P, which has nonzero degree one under the moment-map comparison with the standard polytope.

Choose the rational de Rham generator of H⁴(P,D) whose oriented simplex pairing is 1. Its image is the normalized de Rham unit class of the theta pair. Both frames are transported by an algebraic morphism of pairs. Therefore the normalized framed period is 1 in the realization ring, and every other de Rham class gives a rational multiple of it.

The theta is not logarithmic: it has five edges and two loops. There is no claim here that Ω/Ψ² is its distinguished projective physical integrand. The calculation concerns Brown’s canonical simplex Betti frame and every admissible relative de Rham class of this benchmark.

## Global exchange correction

Use F_{A,B},G_{A,B},C_{A,B} from [theta-duality-route.md](theta-duality-route.md), with A=Y, B=D, and n=4. The original graph realization is RΓ(P,F_{A,B}). Its corrected dual is RΓ(P,G_{B,A})(4)[8]. The direct result above implies

\[
\mathbb H^k(P,G_{B,A})=
\begin{cases}
\mathbb Q(-4),&k=4,\\
0,&k\ne4.
\end{cases}
\]

The natural composition

\[
\mathbb H^4(P,G_{B,A})\longrightarrow
H^4(T,Y_T)\longrightarrow H^4(T)
\]

is an isomorphism. Indeed, it is the dual, with the degree and Tate shift, of the unit comparison H⁴(P,D)→H⁴(U,D_U) just proved. Naturality of the exchange morphism gives the displayed factorization through the bare relative pair.

It follows that the previously undetermined extension in the bare torus calculation has a canonical section of its map to H⁴(T)=Q(−4). Thus

\[
\boxed{H^4(T,Y_T)\cong\mathbb Q(-3)^3\oplus\mathbb Q(-4)}
\]

in realizations, using this global graph-pair calculation. This splitting was not implied by the earlier exterior-algebra rank calculation alone.

The exchange triangle

\[
G_{B,A}\longrightarrow F_{B,A}\longrightarrow C_{B,A}
\longrightarrow G_{B,A}[1]
\]

now determines the global correction cohomology:

\[
\boxed{
\mathbb H^2(P,C_{B,A})=\mathbb Q(-1),\quad
\mathbb H^3(P,C_{B,A})=\mathbb Q(-2)^4,\quad
\mathbb H^4(P,C_{B,A})=\mathbb Q(-3)^3,
}
\]

and the other hypercohomology groups vanish. This accounts globally for the extra groups of the bare torus pair. It does not specify a direct-sum decomposition of the defect complex into individual supporting strata, nor assume that the generic singular-line defect is its only local contribution.

## Calculation artifact

[theta_boundary.py](theta_boundary.py) constructs each Picard quotient from the four ambient classes, then forms the signed restriction matrices. The exact [output](theta-boundary.json) retains the quotients, both differentials, and the ambient restriction map. The command was

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/theta_boundary.py
```

It returned dimensions 13,18,8, ranks 10,8, and cohomology dimensions 3,0,0. It also verifies d₁d₀=0 and equality of the rank-three ambient image with ker(d₀).

The computation covers the finite restriction calculation. The preceding geometric description establishes why these matrices are the correct ones for Brown’s original pair and why no additional cohomology rows occur.

## Scope

This settles the original five-edge theta benchmark at the full derived-realization level and transports its canonical simplex. It supplies an explicit non-toric example in which the extra groups in a bare torus-relative model are removed by the global exchange correction. It does not by itself settle arbitrary low-weight skeleton gluings: higher relative groups of other descendant graph types and the actual face morphisms still have to be included.
