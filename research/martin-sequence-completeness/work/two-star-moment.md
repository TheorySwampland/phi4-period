# Two adjacent cleared star moments

Research date: 2026-11-15. This gives a complete coefficient obstruction for a finite class of two-star combinations. In either configuration below, no nonzero linear combination of the two cleared even moments, with coefficients independent of both integrated vertices, is a multiaffine polynomial in the distances involving those vertices. The assertion remains true on actual four-dimensional configurations, not merely when all distances are treated as formal variables.

The result does not exclude coefficients that depend on the integrated vertices, higher-degree products of moments, or combinations involving additional stars. It also does not classify integrated cancellations that cannot be represented by the stated polynomial numerator identity.

## Cleared numerator and coefficient class

For a star centered at \(x\), let its four neighbors be \(p_1,p_2,p_3,p_4\). Write \(q_{uv}=|u-v|^2\), and set

\[
r_i=q_{p_i p_4},\qquad
d_i=q_{xp_i}-q_{xp_4},\qquad
G_{ij}=\frac{r_i+r_j-q_{p_i p_j}}2
\quad(1\leq i,j\leq3).
\]

The [single-star even moment](ibp-logarithmic.md) has numerator \(N_x\). Put \(D_x=\det G\), and define its cleared polynomial

\[
\boxed{\;
P_x=D_xN_x
=D_xq_{xp_4}
+\frac12d^T\operatorname{adj}(G)(r-d).
\;}
\tag{1}
\]

This formula is independent of the choice of reference neighbor \(p_4\). Each occurrence of a distance has its ordinary squared-distance meaning; (1) is also a polynomial identity in formal distances.

We allow coefficients \(\alpha,\beta\) to be arbitrary scalar functions of the external configuration, where defined, but require them to be independent of \(x,y\). For each fixed external configuration they are constants. A “multiaffine target” \(Q\) means a polynomial of degree at most one in each distance involving \(x\) or \(y\), with arbitrary external-only coefficients. There is no imposed bound on its total degree. Thus the target class is broader than the numerators of admissible unit-edge graphs.

The question is whether

\[
\alpha P_x+\beta P_y=Q
\tag{2}
\]

can hold for all generic positions of \(x,y\), either formally or after imposing the actual \(\mathbb R^4\) distance relations.

## Absolute convergence of the cleared moments

The cleared numerators are legitimate integrable moments of the seven-edge two-star kernel, not formal combinations of divergent individual terms.

For \(P_x\), put its fixed external triangle \(a,b,c\) in a two-plane with circumcenter \(0\) and circumradius \(R_0\). Write

\[
x=(u,z),\qquad y=(v,w),
\qquad u,v\in\mathbb R^2,\quad z,w\in\mathbb R^2,
\]

and set \(t=|w|^2\), \(L=|y|^2-R_0^2\). Elementary projection onto the affine span of \(a,b,c,y\) gives

\[
D_x=\Delta_{abc}t,
\]

and

\[
\boxed{\;
P_x=\Delta_{abc}\left[
t(R_0^2-|u|^2+|z|^2)
-2(z\cdot w)^2+L(z\cdot w)
\right].
\;}
\tag{3}
\]

Thus \(P_x\) is polynomial of degree at most two in \(x\), at most three in \(y\), and at most four jointly. The corresponding bounds for \(P_y\) reverse \(x,y\). The formula applies to the two-common-neighbor case too: \(a,b,c\) are the fixed triangle for the \(x\)-star, while \(a,b,d\) play that role for the \(y\)-star.

Let \(f(x,y)\) be the product of the seven unit propagators of the relevant two-star patch. At finite collisions, multiplying by a polynomial introduces no singularity. The worst shared-boundary collision has the three factors

\[
|x-a|^{-2}|y-a|^{-2}|x-y|^{-2}
\]

in eight integration dimensions and is locally integrable. For example, integrating the last two factors first gives at most a logarithm in \(|x-a|\), which is integrable against \(|x-a|^{-2}d^4x\).

At infinity with only \(x\) large, \(|P_x|f\) has radial bound \(O(r^{-3})\,dr\); with only \(y\) large, its bound is \(O(r^{-2})\,dr\). For both variables large, the three fixed spokes at each vertex and (3) give

\[
|P_x|f\leq
C\left(|x|^{-4}|y|^{-4}+|x|^{-5}|y|^{-3}\right)|x-y|^{-2}.
\tag{4}
\]

These bounds also control unequal scales and the diagonal \(x\approx y\). On \(|x|\leq|y|/2\), integration in \(x\) produces at most a logarithm from the first term and a constant from the second; the remaining \(y\)-integrals are bounded by \(r^{-3}\log r\) and \(r^{-2}\). On the reverse sector, the bounds are again integrable. When the radii are comparable, integration of \(|x-y|^{-2}\) over a ball of radius \(O(|x|)\) gives \(O(|x|^2)\); the remaining radial integral is \(O(r^{-3})\,dr\).

Consequently

\[
\int_{\mathbb R^4\times\mathbb R^4}|P_x(x,y)|f(x,y)\,d^4x\,d^4y<\infty,
\]

and similarly for \(P_y\). Fubini is therefore available. For almost every fixed \(y\), \(D_x\) and the remaining three propagators at \(y\) are constant with respect to \(x\), so the established one-star identity gives

\[
\int P_xf\,d^4x\,d^4y=0,
\qquad
\int P_yf\,d^4x\,d^4y=0.
\tag{5}
\]

The exceptional neighbor configurations have measure zero, and clearing \(D_x\) has removed any Gram denominator. No residues or boundary terms are discarded in (5).

## Three common neighbors

Let

\[
\operatorname{Nbr}(x)=\{y,a,b,c\},\qquad
\operatorname{Nbr}(y)=\{x,a,b,c\},
\]

with \(a,b,c\) noncollinear. Denote their triangle Gram determinant by

\[
\Delta_{abc}
=\det\operatorname{Gram}(b-a,c-a)
=\frac{2q_{ab}q_{ac}+2q_{ab}q_{bc}+2q_{ac}q_{bc}
-q_{ab}^2-q_{ac}^2-q_{bc}^2}{4}>0.
\]

The two shared-spoke-square coefficients in (1) are

\[
[q_{xy}^2]P_x=[q_{xy}^2]P_y
=-\frac12\Delta_{abc}.
\tag{6}
\]

Therefore a multiaffine target forces \(\beta=-\alpha\). The sole remaining candidate is \(P_x-P_y\), but its coefficient of the indicated center-distance monomial is

\[
\boxed{\;
[q_{xa}^{\,2}q_{yb}](P_x-P_y)
=-\frac18q_{bc}\ne0.
\;}
\tag{7}
\]

Here all other distances involving \(x,y\) have exponent zero in the coefficient extraction; the external distances remain coefficients. Equations (6)–(7) follow by expanding the displayed \(3\times3\) cofactor formula (1). The [exact script](two_star_moment.py) retains the symbolic calculation, including the external variables. In particular, (7) is not an inference from one numerical placement of the neighbors.

Thus (2) forces \(\alpha=\beta=0\) in formal distance variables.

There is no four-dimensional Gram loophole in this case. Fixing the external triangle, decompose \(x,y\) into their two tangential coordinates and their two-dimensional normal components \(X,Y\). The tangential coordinates supply four freely varying real parameters. The normal quantities

\[
|X|^2,\qquad |Y|^2,\qquad X\cdot Y
\]

vary in the open positive-definite cone \(|X|^2|Y|^2>(X\cdot Y)^2\), supplying three further parameters. The seven distances involving \(x,y\) are invertible polynomial coordinates in these data, after fixing the external triangle. Their image therefore contains an open subset of \(\mathbb R^7\). They are algebraically independent, so the formal obstruction is also an obstruction for actual four-dimensional positions.

## Two common neighbors and one private neighbor each

Now let

\[
\operatorname{Nbr}(x)=\{y,a,b,c\},\qquad
\operatorname{Nbr}(y)=\{x,a,b,d\},
\]

where \(a,b,c,d\) are affinely independent. The target polynomial may involve all nine distances between \(x,y\) and these external vertices, including the two nonedges \(q_{xd},q_{yc}\).

Formally, the private squared spoke already gives an obstruction:

\[
[q_{xc}^{\,2}]P_x
=-\frac12\Delta_{aby},\qquad
P_y\text{ is independent of }q_{xc}.
\tag{8}
\]

However, six points in four dimensions do satisfy a Gram relation, so this formal observation alone is not the desired result. The following midpoint argument proves the actual geometric statement without assuming independence of all nine distances.

Fix

\[
y=\frac{a+d}{2}.
\]

Then

\[
q_{xy}=\frac{q_{xa}+q_{xd}}2-\frac{q_{ad}}4,
\tag{9}
\]

which does not involve \(q_{xc}\). All distances from \(y\) to the external vertices are now fixed constants. Substituting (9) into any multiaffine \(Q\) leaves its degree in \(q_{xc}\) at most one, and \(P_y\) still has no dependence on \(q_{xc}\).

On the other hand, (8) becomes

\[
[q_{xc}^{\,2}]P_x
=-\frac12\Delta_{ab,(a+d)/2}
=-\frac18\Delta_{abd}\ne0.
\tag{10}
\]

The four distances from \(x\) to the affinely independent neighbors \(a,b,c,d\) are algebraically independent in \(\mathbb R^4\): their three differences determine the tangential projection of \(x\) onto the external three-plane, and the fourth distance determines the squared normal coordinate on an open half-space of distance data. Consequently comparison of the \(q_{xc}^2\) coefficient after the specialization forces \(\alpha=0\).

By symmetry, now specialize \(x=(a+c)/2\). The relation

\[
q_{xy}=\frac{q_{ya}+q_{yc}}2-\frac{q_{ac}}4
\]

contains no \(q_{yd}\), while

\[
[q_{yd}^{\,2}]P_y=-\frac18\Delta_{abc}\ne0.
\]

The same argument forces \(\beta=0\). Thus both moment coefficients vanish even after all actual four-dimensional Gram relations are allowed.

The midpoint configurations do not introduce a singularity in either cleared numerator. For generic remaining \(x\) or \(y\), the four neighbors of each star are still affinely independent. If the proposed identity was initially stated only on a generic open set, polynomial continuity extends it to these specializations. The external-only coefficient condition is essential: a coefficient depending on \(x\) or \(y\) could vanish at the chosen midpoint.

## Equivalent Gram coefficient obstruction

For comparison with an elimination calculation, take

\[
R=\det\operatorname{Gram}(b-a,c-a,d-a,x-a,y-a).
\]

It vanishes on all actual six-point configurations in \(\mathbb R^4\). Its coefficient in the private squared distance is

\[
[q_{xc}^{\,2}]R
=-\frac14\det\operatorname{Gram}(b-a,d-a,y-a).
\tag{11}
\]

At \(y=(a+d)/2\), (11) vanishes while the coefficient (10) of \(P_x\) does not. Thus direct reduction using this Gram relation would require a multiplier with a pole in an integrated-vertex quantity; it cannot produce the stated polynomial multiaffine target with only external coefficients. The midpoint proof above establishes the obstruction directly and does not depend on a choice of Gröbner basis.

The exact certificate includes the frame

\[
a=0,\quad b=e_1,\quad c=e_2,\quad d=e_3,\quad y=\tfrac12e_3,
\]

where the two coefficients in (11) and (10) are respectively \(0\) and \(-1/8\), as well as the symbolic identity (10) for arbitrary external distances.

## Consequence and boundary

Combining the two adjacent-star moments with coefficients depending only on external coordinates cannot remove their numerator-square obstruction in either requested support configuration. In the three-common-neighbor case the shared squared spoke cancels, but a private squared-spoke term remains. In the two-common-neighbor case even the actual Gram relation cannot transfer the private squared term to a multiaffine polynomial without introducing a new integrated-coordinate denominator.

This does not decide whether coefficients depending on integrated distances, controlled combinations at three or more stars, or additive identities with retained weighted terms can ultimately equate admissible periods. It closes the specified two-term, external-coefficient class before any integration-control question arises.

## Reproducible coefficient calculation

The [script](two_star_moment.py) uses exact symbolic arithmetic to construct (1), verify (6) and (7), and record (8), (10), and (11). Its [result](two-star-moment.json) distinguishes the generic symbolic identities from the illustrative coordinate specialization.

    uv run --with sympy research/martin-sequence-completeness/work/two_star_moment.py
