# Canonical collision specialization

## Result and scope

This note gives a framed specialization argument for the collision used at the end of the zigzag graphical-function calculation. The conclusion is a statement about nearby-cycle matrix coefficients, not an inference from a numerical limit:

\[
\boxed{\operatorname{sp}_{+0}
P_{G(t)}^{\mathrm{pos},\mathfrak m}
=P_H^{\mathrm{pos},\mathfrak m}.}
\tag{1}
\]

Here $H$ is a primitive logarithmic graph with two fixed position vertices $0,1$, and $G(t)$ is obtained by splitting the fixed vertex $0$ into $0$ and $z=t\nu$, partitioning its incident edges. There is no new edge between $0$ and $z$. The vector $\nu\in\mathbb Q^4$ is nonzero, and $t$ tends to zero along its positive rational tangent. The internal vertices and their integration variables are unchanged.

The statement holds independently of a valence-four restriction on $H$. This matters because the sequential graph obtained from the zigzag graphical function is the planar dual of a zigzag decompletion. The added fixed edge $01$ has propagator one and changes neither position form nor chain.

The proof uses the standard logarithmic nearby-cycle comparison for a semistable algebraic family, together with an explicit positive-order calculation on the new vertical collision components meeting the lifted positive chain. Other complex exceptional components can remain in the full limiting cohomology; the argument concerns their contribution to the specified framing. It is a new recorded argument in this exploration and awaits review. It closes the collision comparison for this anchor-splitting setup; it does not by itself identify a canonical graph integral with the Brown–Schnetz single-valued polylogarithmic solution.

## Family and specialization

Write $r=|V_H|-2$ for the number of integrated vertices and $m=4r$ for the integration dimension. For each edge $ij$, use the propagator $N(x_i-x_j)^{-1}$ with $N(x)=x_1^2+\cdots+x_4^2$. Assign $x_0=0$, $x_1=(1,0,0,0)$, and, in the split graph, $x_z=t\nu$.

The unnormalized relative top form is

\[
\omega_t=
\frac{\bigwedge_{i=1}^{r}d^4x_i}
{\prod_{e\in E_{G(t)}}N(x_{s(e)}-x_{t(e)})}.
\tag{2}
\]

Edges between fixed anchors contribute regular algebraic factors near $t=0$; an edge between $0,z$ is excluded because it would produce an external collision pole. Restricting (2) away from collision loci at $t=0$ gives exactly $\omega_H$.

By $\operatorname{sp}_{+0}$ we mean the tangential specialization of the actual variation of Betti–de Rham realizations, using its logarithmic extension after a finite unipotent base change if necessary. The positive tangent specifies the Betti nearby class. It is not defined by declaring that two expressions with equal limiting numerical values have equal motivic lifts.

The normalized statement follows from (1) by multiplying both sides by the same constant Tate period $\mathbb T^{-r}$ used in [position-space-route.md](position-space-route.md). The number of integrated vertices does not change in the collision.

## Resolved total pair

Use the compact position-space pair from the earlier comparison and resolve the family over a small algebraic neighborhood of $t=0$. Locally in the finite position charts, all real collision centers are intersections of the linear equations

\[
x_i=x_j,\qquad x_i=0,\qquad x_i=t\nu,\qquad t=0.
\]

Blowing up their intersection arrangement gives nested collision coordinates. Include the central fiber and the existing relative boundary in the arrangement. A further toroidal subdivision, and a finite base change if needed, makes the central fiber a reduced normal-crossing divisor. The construction is over $\mathbb Q$ because $\nu$ is rational.

The strict polar quadrics do not meet the lifted real chain. At the first nonzero relative displacement of a pair in a nested real chart, the leading norm is the norm of a nonzero real four-vector, hence is positive. A further resolution of the complex divisor arrangement can therefore be taken away from the real chain wherever it concerns those strict polar loci.

The central fiber has a distinguished component $Y$, the strict transform of $t=0$. Write $E$ for the additional vertical collision components relevant to the closure of the positive chain. The former carries a refinement of the resolved position pair for $H$; the latter represent clusters that follow the colliding anchors on a scale comparable to a positive power of $t$. Extra complex components disjoint from that closure are not included in this assertion. They may be omitted from the framed open model, or retained and passed through the quotient visible to the chosen Betti functional. Neither operation asserts that their de Rham cohomology vanishes. Horizontal collision components and the pre-existing boundary at infinity are denoted by $B$.

The closure of the real family chain is compact on this model. On the open part of $Y$ away from the collision boundary, its specialization is the original $\mathbb R^{4r}$ position cell with multiplicity one. Further limiting pieces can lie on $E$ or on their intersections. The argument below retains these pieces and proves vanishing of the logarithmic cocycle on the corresponding relevant strata. For complex strata not reached by this Betti chain, the conclusion needed is that their framed matrix coefficients are zero, not that their de Rham sections are zero.

## Vertical exponent

A new vertical cluster contains the two fixed labels $0,z$ and a set of $k$ integrated vertices. Let $e_S$ be the number of propagators whose endpoints are both in this cluster. After merging $0,z$, it becomes a vertex subset of $H$ containing $k+1$ vertices and not containing the fixed vertex $1$.

Primitivity of $H$ gives the induced-subgraph inequality

\[
e_S\leq2(k+1)-3=2k-1.
\tag{3}
\]

For $k=0$, there are no internal propagators because the edge $0z$ was excluded; this is just the parameter face, with no position bubble. For $k\geq1$, put

\[
\delta_S=4k-2e_S.
\]

Equation (3) gives the strict bound

\[
\boxed{\delta_S\geq2.}
\tag{4}
\]

In the chart where the base parameter is the leading cluster scale, put $x_i=t y_i$ for the clustered internal vertices. Every internal cluster propagator contributes $t^{-2}$ and the fiber volume contributes $t^{4k}$, so

\[
\omega_t=t^{\delta_S}
\frac{\bigwedge_i d^4y_i\wedge(\text{outer volume})}
{\prod_{\text{cluster}}N(y_i-y_j)\prod_{\text{outer}}Q_e(t,y)}.
\tag{5}
\]

This is a vanishing factor in the de Rham framing itself.

The same statement in a general blowup chart is best expressed logarithmically. Suppose a displacement coordinate is the scale $\rho$ and $t=\rho\tau$. The total form $(dt/t)\wedge\omega_t$ has, up to a regular unit, the local expression

\[
\rho^{\delta_S}\,
d\log\rho\wedge d\log\tau
\wedge(\text{shape and outer differentials}).
\]

Modulo the base form $d\log t=d\log\rho+d\log\tau$, the relative logarithmic cocycle consequently has a factor $\rho^{\delta_S}$. On the relevant collision model its restriction to $\rho=0$ is literally zero, as are the residue components computed from this cocycle on its intersection strata. This local section statement is not extended to unrelated complex exceptional components of a larger compactification.

This calculation also explains the distinction between ordinary and logarithmic order: the ordinary relative expression can contain $\rho^{\delta_S-1}d\rho$, while the logarithmic coefficient is $\rho^{\delta_S}$. The latter is the coefficient used by the nearby-cycle complex.

## Nested cluster and infinity

For an unanchored cluster of $k$ integrated vertices, the number of scaling coordinates is $4(k-1)$ and the analogous exponent is

\[
4(k-1)-2e_S\geq2.
\]

For a cluster containing exactly one fixed anchor and $k$ integrated vertices, it is again $4k-2e_S\geq2$. Thus the existing horizontal collision strata are also harmless for the position framing.

Nested coordinates apply these calculations one cluster at a time. The pulled-back logarithmic form has the product of the corresponding scale powers. New vertical components correspond to clusters containing both colliding anchors; every such scale has the strictly positive exponent (4).

Toroidal refinement replaces scale coordinates by monomials. The valuation on a new exceptional prime is a nonnegative integral combination of the old logarithmic valuations. Any new vertical component meeting the lifted chain and lying over a genuine collision uses at least one positive collision valuation, so it still has positive order. This also covers a refinement mixing the main central component with a horizontal collision component. Components created entirely away from the limiting real chain are irrelevant to its Betti frame and can be omitted from the framed open model.

The behavior at infinity is uniform in the bounded parameter $t\nu$. It is already part of the compact position model. Alternatively, for a set of $k$ integrated vertices going to infinity, the complement contains both fixed anchors. Since $N_H=2(|V_H|-1)$, applying (3) to that complement gives at least $2k+1$ propagators incident to the escaping set. The scaling degree is therefore strictly convergent. Splitting a bounded anchor does not change this count. No new vertical component at infinity is created by the anchor collision.

These are finite scale calculations on the algebraic resolution. Their use does not require exchanging a limit with a numerical integral.

## Framed nearby-cycle comparison

We now use the standard logarithmic model of nearby cohomology. After semistable reduction, the relative logarithmic de Rham complex restricted to the central fiber, with its restriction and residue maps on component intersections, computes the de Rham realization of the limiting object. Its Betti counterpart is the nearby-cycle complex with the chosen positive tangent. For a relative pair one applies the same construction to its finite relative cone; the comparison maps commute with restriction, residue and boundary.

Work on the framed open model just specified, or pass to its minimal quotient visible to the limiting Betti functional. Let $M_{\lim}$ denote that nearby realization in degree $m$. Treat the relevant vertical components $E$ as additional relative boundary in the central fiber and set

\[
N=H^m(X_0\setminus A_0,\,
(B_0\cup E)\setminus A_0),
\tag{6}
\]

where $A_0$ denotes the strict polar locus. Relative excision identifies this with

\[
H^m(Y\setminus A_Y,\,
Y\cap(B_0\cup E)\setminus A_Y).
\]

There are natural realization morphisms in this framed model, followed by the indicated Betti-visible quotients if those are used:

\[
N\longrightarrow M_H,
\qquad
N\longrightarrow M_{\lim}.
\tag{7}
\]

The first is the comparison with the refined central graph pair, followed by forgetting the added collision boundary. The second is central-to-nearby specialization for the total pair with the vertical divisor adjoined to its relative boundary; on the generic fiber that added divisor is empty.

The logarithmic calculation (4)–(5) identifies the limiting de Rham framing in this model with the image of the global-form class $\omega_N$ supported on $Y$: its restrictions to $E$ and the associated residue components are zero. The restriction to $Y$ is precisely the pullback of $\omega_H$. Thus both maps in (7) carry the required de Rham frames after passage to the visible quotient. A class supported on an additional complex component may survive before that quotient; only its matrix coefficient against the chosen Betti frame is asserted to disappear.

On Betti homology, the specialized real chain has the main component with multiplicity one and possible pieces supported on $E$. The latter become zero in the relative pair (6). The boundary of the main component lies in the indicated relative divisor. Consequently the pullbacks to $N$ of the limiting and central Betti functionals agree.

Applying matrix-coefficient functoriality to the two maps in (7) proves (1). The same comparison shows that the amplitude has no order-zero logarithmic term: its limiting framed class comes from the central relative object. Logarithmic terms accompanied by positive powers of $t$ may still occur and are not claimed to vanish as functions.

The argument concerns the framed class only. It does not assert that the full nearby graph motive is isomorphic to the central graph motive or that its other vanishing cycles are zero.

## Why strict order matters

Convergence of both a varying integral and a naively restricted central integral is not enough. The elementary family

\[
J(t)=\int_0^1\frac{t\,dx}{(x+t)^2}
=\frac1{1+t}
\]

has a rational period with tangential specialization $1$, whereas its integrand restricts to zero on the open central fiber $x\ne0$. In the collision chart $x=ty$, the form becomes $dy/(1+y)^2$: the vertical component has order zero and contributes the unit period.

This is already a finite rational counterexample to a specialization rule based only on numerical convergence. The primitive-graph bound (4) excludes exactly this mechanism: its vertical logarithmic coefficient has order at least two, not zero.

## Application to the zigzag endpoint

The sequential graphical function of a word beginning with $2$ is formed from a chain of integrated vertices, each connected to anchor $0$, anchor $1$, or both according to its letter, followed by an edge to the free point $z$. If the last letter is $1$, identifying $z$ with $0$ makes the last letter $2$.

For the alternating words in Brown–Schnetz, the resulting sequential period graph, with the constant fixed edge $01$ adjoined, is the planar dual of $Z_n$. This is a combinatorial identification of rational position integrands; it does not use uniqueness of a polylogarithmic solution. The relevant graph is primitive logarithmic, although its anchor valences need not be at most four.

For completeness, primitive logarithmic convergence is preserved by this planar duality independently of valence. If $G$ has $N=2h_G$, its graphic-matroid rank is $r_G(E)=N/2$. For a nonempty proper edge subset $A$ of the dual,

\[
2r_{G^\vee}(A)-|A|
=2r_G(E\setminus A)-|E\setminus A|>0.
\]

This is exactly the primitive inequality for $G^\vee$. The canonical amplitude comparison by reciprocal Cremona uses this convergence and $N=2h$, not the degree-four condition imposed when selecting the target graphs in the finite census. The same distinguished-form and positive-chain correspondence therefore applies to this intermediate sequential graph. No stronger identity of arbitrary graph-period spaces is needed.

The family is exactly the anchor-splitting setup above: only the propagator from the last integrated chain vertex to the split copy $z$ moves. Therefore

\[
\boxed{
\operatorname{sp}_{+0}
f_{2w}^{\mathrm{can},\mathfrak m}(t\nu)
=I_{Z_n}^{\mathfrak m}.}
\tag{8}
\]

Here the right side uses the canonical position comparison and canonical amplitude planar-duality correspondence already recorded in the unit. The common normalization is $\mathbb T^{-(n-1)}$; the constant $01$ propagator is one.

Equation (8) closes the collision part of the proposed single-valued route. It does not identify $f_{2w}^{\mathrm{can},\mathfrak m}$ with the formal Brown–Schnetz polylogarithmic ansatz. That coefficient-valued Green–Stokes comparison remains a separate requirement. Once it is supplied, the source's finite endpoint coefficient extraction may be taken in the same nearby realization and combined with (8).

## Source

* The position framing and compact collision model are those in [position-space-route.md](position-space-route.md). The new ingredient here is the vertical exponent and the central-to-nearby framed diagram.
* The logarithmic nearby-cycle model is the semistable comparison of Steenbrink, [*Limits of Hodge structures*](https://doi.org/10.1007/BF01403146); the relative-pair version is obtained by the relative cone and its compatible comparison maps. This standard framework is used to interpret the explicit vanishing of the graph cocycle, rather than to infer a framing from a numerical limit.
* Schnetz's [version-locked graphical-function source](source/arxiv-1302.6445v1/gf.tex), the definitions of sequential graphs/functions and the displayed zigzag dual graph, supplies the endpoint graph identification. Brown–Schnetz's [version-locked source](source/arxiv-1208.1890v2/ZigZagv2.tex), §5, supplies the alternating words. Their analytic endpoint calculation is not used as a substitute for (7).
