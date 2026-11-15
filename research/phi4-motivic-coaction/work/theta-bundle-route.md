# Theta bundle route

Date: 2026-11-15. Status: candidate alternative derived comparison, developed by the delegated graphical route and preserved without a separate review. The independent [boundary calculation](theta-boundary-route.md) proves the theta realization directly and does not depend on this candidate.

## Candidate comparison

Let Θ be the theta graph with path lengths 2,2,1, and let B₃ be the three-edge banana. Write

\[
x=a_1+a_2,\qquad y=a_3+a_4,\qquad z=a_5,
\qquad q=xy+z(x+y).
\]

Let

\[
B=\operatorname{Bl}_{p_x,p_y,p_z}\mathbb P^2
\setminus\widetilde C,
\qquad C=\{xy+z(x+y)=0\},
\]

with exceptional divisors E_x,E_y,E_z and pulled-back hyperplane class H. Let D_B be its full coordinate and exceptional boundary.

The proposed comparison is

\[
\boxed{
Rf_*\mathbb Q_{(U_\Theta,D_\Theta)}
\simeq\mathbb Q_{(B,D_B)}[-2],
}
\]

where U_Θ=P^Θ∖Y_Θ, D_Θ denotes its relative boundary, and f is the extended sum-coordinate map. Consequently it would give

\[
H^k(U_\Theta,D_\Theta)
\cong H^{k-2}(B,D_B)
\]

as realizations, with the positive Betti class transported through two ordered interval fibers. This is stronger than an equality of ordinary graph-period spaces.

The functor is ordinary Rf_*, not Rf_!. Replacing it by compactly supported pushforward would change the calculation.

## Bundle model

The candidate geometric identification is

\[
U_\Theta\cong\operatorname{Tot}(L_x\oplus L_y)|_B,
\]

where

\[
L_x=\mathcal O(H-E_y-E_z),\qquad
L_y=\mathcal O(H-E_x-E_z).
\]

Away from the projection’s singular line, the linear projection [a]↦[x:y:z] is the rank-two bundle O(1)², with splitting coordinates

\[
a_1=u,\quad a_2=x-u,\quad
a_3=v,\quad a_4=y-v.
\]

The source graph model blows up a point and two disjoint coordinate lines. The following charts describe the surviving exceptional pieces and the modifications of the two fiber coordinates.

### Chart over p_x

Set x=1. The source center has ideal (y,z,v), with u free. On the chart containing every exceptional point that remains outside the strict graph hypersurface, put

\[
t=y+z,\qquad
y=t\eta,\quad z=t(1-\eta),\quad v=tV.
\]

After dividing out the exceptional factor, the graph equation becomes

\[
1+t\eta(1-\eta)=0,
\]

which is the corresponding strict graph equation on the banana base. The two fiber coordinates are u,V. Thus the second line coordinate acquires the exceptional twist at E_x.

### Chart over p_y

The symmetric construction scales u and leaves v free. It gives the exceptional twist of L_x at E_y.

### Chart over p_z

Set z=1. The source center has ideal (x,y,u,v). Put

\[
t=x+y,\qquad
x=t\eta,\quad y=t(1-\eta),\quad
u=tU,\quad v=tV.
\]

The strict graph equation is again 1+tη(1−η)=0. Both fiber coordinates acquire the exceptional twist at E_z.

The proposed coverage argument is that the omitted exceptional directions lie in Y_Θ. The exceptional fibers over the two points where the projection’s singular line meets the source line centers likewise lie entirely in Y_Θ. Thus they do not leave an additional piece of U_Θ outside these charts. This chart coverage and the global gluing of the bundle are part of the candidate derivation, rather than separately reviewed facts.

## Boundary description

Dividing the coordinate sections x,y by their indicated exceptional factors gives sections s_x of L_x and s_y of L_y. Their zero divisors are the strict coordinate divisors D_x,D_y. Under the proposed bundle identification,

\[
D_\Theta=
\{u=0\}\cup\{u=s_x\}\cup
\{v=0\}\cup\{v=s_y\}\cup f^{-1}(T),
\]

where

\[
T=E_x\cup E_y\cup E_z\cup D_z.
\]

Thus the two endpoint pairs coincide precisely over D_x and D_y. The remaining relative boundary is vertical.

## One interval family

Let p:L→B be a line bundle with two ordered sections 0,s, and let Z be their coincidence locus. For the relative pair (L,Γ₀∪Γ_s), the pushed cochain complex has the following explicit representative, in degrees zero, one, and two:

\[
\mathbb Q_B
\xrightarrow{(1,1)}\mathbb Q_B^2
\xrightarrow{(1,-1)|_Z}\mathbb Q_Z.
\]

It follows from the relative cone and closed Mayer–Vietoris for the two sections. The total line bundle is an affine bundle over B; the sections map isomorphically to B; their intersection maps isomorphically to Z. Each term therefore has the stated ordinary direct image and no higher direct image. This argument does not invoke a nonproper base-change theorem for arbitrary boundary supports.

Cancel the diagonal summand of Q_B². The remaining two-term complex is Q_B→Q_Z. Its kernel is j_{B∖Z,!}Q, and its cokernel is zero. Hence

\[
Rp_*\mathbb Q_{(L,\Gamma_0\cup\Gamma_s)}
\simeq j_{B\setminus Z,!}\mathbb Q[-1].
\]

The absence of a Tate twist is essential: this is the ordinary relative interval realization, not the compactly supported cohomology of an affine line.

## Two interval families

Tensor the two endpoint complexes for L_x,L_y and impose the vertical relative boundary T. Term by term, the boundary intersections are affine bundles over B, D_x, D_y, or their intersections with T. The resulting complex is the relative base complex for

\[
D_B=D_x\cup D_y\cup D_z\cup E_x\cup E_y\cup E_z,
\]

shifted by two. This gives the candidate derived comparison displayed at the beginning.

All ingredients are algebraic: bundle homotopy invariance, restriction morphisms, closed Mayer–Vietoris, and relative cohomology. Once the global bundle and boundary description are established, the construction is compatible with Betti and de Rham realization, rather than only with ranks of Betti groups.

A projective-bundle compactification could instead be used, but fiber infinity would require Rj_* in the comparison. Extension by zero at infinity would impose a different support condition and must not be substituted.

## Betti class

Over the positive base interior, the fiber of the positive theta simplex is

\[
0\leq u\leq x,\qquad0\leq v\leq y.
\]

Each ordered interval-pair class is the unit realization Q(0); their product is the two-dimensional relative fiber class. Endpoint collisions occur on D_x or D_y, already included in the relative base boundary. The candidate comparison therefore carries the theta simplex to the banana simplex tensored with the two interval classes, with the orientation fixed by the endpoint order.

## Relationship to the completed calculation

The [direct theta boundary calculation](theta-boundary-route.md) independently proves H⁴(U_Θ,D_Θ)=Q(0), vanishing in every other degree, and the normalized simplex framing. It also computes the corrected global duality term. Those results do not depend on accepting this bundle comparison or the earlier banana candidate.

The present route is retained because its endpoint-complex mechanism could give more systematic comparisons under series operations and under face degeneration. It is not claimed here to work for arbitrary graph subdivisions: the explicit global charts and boundary painting would have to be constructed in each broader setting.
