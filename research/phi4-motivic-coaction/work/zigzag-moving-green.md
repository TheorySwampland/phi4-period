# Moving Green contraction

## Result and scope

The coefficient Green homotopy can be composed with a further retained Dirichlet integration while its target moves. The moving diagonal contributes the expected central Tate-circle term, identified with the contracted-edge word frame. Its intersections with the real axis, anchors and infinity contribute no additional framed boundary term.

More generally, the same calculation gives a contraction homotopy for any finite Dirichlet chain ending at a fixed external point. The proof keeps the entire finite word/coefficient diagram and the moving central face. It does not apply a generic equality of fiber periods under an unspecified outer integral.

This is a new recorded derivation awaiting review. It supplies the coefficient-contraction part of a finite zigzag induction. The corresponding initial graph-to-word comparison through the same kernel chain is a separate input handled by the parent route; no statement about all primitive graph amplitudes follows from this note alone.

## Notation

Use independent algebraic variables $(w,q)$ and $(z,s)$, restricted on the real chain to $q=\bar w$, $s=\bar z$, with $w,z$ in the upper half-plane. Let the final external point be $(Z,S)$ with $S=\bar Z$ and $\operatorname{Im}Z>0$.

The retained Dirichlet logarithm is

\[
K(w,q;z,s)=
\log\frac{(w-s)(q-z)}{(w-z)(q-s)}.
\tag{1}
\]

It is the positive Kummer path on the upper-half-plane configuration, with

\[
K=(z-s)(q-w)
\int_0^1
\frac{dt}
{(w-z)(q-s)+t(z-s)(q-w)}.
\tag{2}
\]

For an anchor $b=0$ or $1$, the next outer form is

\[
\Omega_b(z,s;Z,S)=
\frac{K(z,s;Z,S)}{(z-b)(s-b)}\,dz\wedge ds.
\tag{3}
\]

The finite word numerator $g(w,q)$ is represented by an algebraic section $v$ of the truncated word realization $E$. Its formal single-valuedness and antisymmetry are assumed as in [green-coefficient-theorem.md](green-coefficient-theorem.md). The actual twisted Betti coefficient is obtained there by the cyclic visible-subvariation construction.

## Total logarithmic primitive

The upper-half-plane Green primitive is

\[
\eta_D=
K(w,q;z,s)\,\nabla_qv\,dq
+v\left(\frac{dw}{w-s}-\frac{dw}{w-z}\right).
\tag{4}
\]

Its relative differential in $(w,q)$ is

\[
\nabla_{w,q}\eta_D
=K(w,q;z,s)\,\nabla_w\nabla_qv\,dw\wedge dq.
\tag{5}
\]

For a moving target, use the total logarithmic representative

\[
\boxed{
\widetilde\eta_D=
K(w,q;z,s)\,\nabla_qv\,dq
+v\,d\log\frac{w-s}{w-z}.}
\tag{6}
\]

The difference between (6) and (4) contains only $dz,ds$ terms. It therefore vanishes after wedging with the outer top form (3). Moreover, every target derivative in $\nabla\widetilde\eta_D$ is killed by that same wedge. Since the coefficient differential of $\Omega_b$ is top degree in $(z,s)$,

\[
\boxed{
\nabla(\Omega_b\wedge\widetilde\eta_D)
=\Omega_b\wedge
K(w,q;z,s)\,\nabla_w\nabla_qv\,
dw\wedge dq.}
\tag{7}
\]

This is an identity of total relative cochains, including the moving target. No parameterwise Fubini inference is involved.

The use of the total $d\log$ is essential. A separate term $dw/(w-z)$ is not visibly logarithmic on a joint collision chart where both variables move. The total form $d(w-z)/(w-z)$ is logarithmic there, and the missing target differential is precisely what the outer top form annihilates.

## Finite configuration model

Resolve the finite divisor arrangement consisting of

\[
w,q,z,s\in\{0,1,\infty\},
\quad w=z,\ q=s,\ w=s,\ q=z,
\]

and the outer logarithm divisors involving $Z,S$. Retain the ordered path faces for all word and Kummer factors. A finite configuration/wonderful resolution, followed by the oriented radial covers used in the preceding Green note, gives a common logarithmic model.

The truncated word connections have constant nilpotent deconcatenation matrices multiplying $d\log w$, $d\log(w-1)$ and their $q$ counterparts. Thus the word section and connection remain regular-logarithmic on the joint model. The Kummer connection in (1) has logarithmic differential equal to a sum of total $d\log$ differences, with nilpotent residues. Consequently (6) is logarithmic on the joint model; the moving diagonal does not create an extra inverse polynomial order.

Every fixed word length uses finitely many auxiliary ordered simplices. The connection differential is the reduced-bar differential of those geometric word models, so (7) expands into a finite rational relative-cochain identity. The same simultaneous resolution is used for its bulk and all face terms.

## Betti gluing

The Betti coefficient of the word numerator is genuinely invariant on the anti-diagonal after the minimal cyclic construction in the fixed Green theorem. The Kummer argument in (1) is positive on the upper-half-plane configuration away from $w=z$, so its specified path has no braid monodromy there. The outer Kummer factor has the same property.

Their tensor product therefore defines a twisted Betti chain on the full moving configuration. A finite cut decomposition has matching opposite boundary coefficients. Loops moving $w$ around the moving point $z$ do not create an additional word monodromy, because the word connection is nonsingular at that point; the central boundary is the explicitly retained normal circle below.

These statements use formal word and Kummer path identities. Numerical single-valuedness alone would not supply the gluing.

## Moving central circle

Near the diagonal use

\[
w=z+\rho u,\qquad q=s+\rho/u,
\qquad |u|=1,\quad \rho>0.
\tag{8}
\]

Modulo target differentials, the restriction of (6) to a normal circle is

\[
-\frac{\rho K}{u^2}\nabla_qv\,du
+v\left(\frac{\rho}{z-s+\rho u}-\frac1u\right)du.
\tag{9}
\]

For an interior target $z$, $z-s\neq0$. The first summand and the first part of the second have positive normal order, up to a finite logarithm. Their finite flag models have zero boundary restriction. The remaining circle form is

\[
-v(z,s)\frac{du}{u}.
\]

The hole boundary has the opposite orientation to the positive circle. Therefore the actual moving central contribution to Stokes is

\[
\boxed{+\mathbb L^{\mathfrak m}\,
\Omega_b(z,s;Z,S)\,g(z,s).}
\tag{10}
\]

This is a relative Gysin/evaluation map, not a limit used to choose a period. The algebraic diagonal embedding pulls the de Rham word section back to $v(z,s)$; its Betti word paths restrict to the same target paths. The circle fiber supplies the canonical Tate class with period $\mathbb L^{\mathfrak m}$. Projection to the remaining target chain has multiplicity one.

Thus the central face is exactly the contracted-edge word slot, including its sign and Tate normalization.

## Boundary of the moving diagonal

The central circle cannot be treated as a product over a compact target avoiding every boundary. Its own boundary must be included. The following cases cover its added faces.

### Real boundary

When $z$ approaches the real axis, the true and reflected diagonals can meet. In local coordinates with real center $x$,

\[
z=x+\rho Z_0,\qquad
w=x+\rho W_0,
\]

the inner cross-ratio (1) is homogeneous of degree zero. It contributes only logarithms of direction variables. The total $d\log$ in (6) is likewise logarithmic in those directions.

The outer kernel in (2), applied to $(z,s;Z,S)$, has an explicit factor $s-z$. Hence the outer form has positive real-boundary order. The added image-diagonal intersection consequently has zero framed restriction. The desired central slot (10) extends compatibly and tends to its zero real-boundary frame because $g$ is antisymmetric.

### Anchor

If both $w$ and $z$ approach $c=0$ or $1$, the inner cross-ratio again has degree zero under simultaneous scaling. The inner one-form (6) is logarithmic, while the outer Dirichlet factor has one positive normal power. Its area form and possible anchor denominator have net degree at least zero in the logarithmic lattice.

Thus every additional component over this simultaneous anchor collision has positive normal order. If only $w$ approaches the puncture, the fixed Green theorem supplies the zero word boundary slot. These are compatible on their intersection: no nonzero term is being extended from a generic fiber by assumption.

### Infinity

Use the real Möbius inversion $t\mapsto-1/t$ on all moving points. The Dirichlet cross-ratio is invariant. The ratio in the second term of (6) changes by the target-only factor $z/s$:

\[
\frac{(-1/w)-(-1/s)}{(-1/w)-(-1/z)}
=\frac zs\,\frac{w-s}{w-z}.
\]

Its additional differential is annihilated by the outer top form. The infinity case is therefore the same logarithmic collision calculation, with the positive outer cut-kernel factor retained.

### Fixed outer target

At $z=Z$, the outer factor is only logarithmic. Its two-dimensional area form has positive normal order two. Intersecting this locus with $w=z$ therefore introduces no second residue beyond (10). The outer logarithm is not replaced by a bare polar form.

## Two-variable contraction identity

Stokes applied to (7) on the complete resolved two-variable chain has the central contribution (10). All other faces have zero framed restriction by the preceding cases and the fixed word puncture calculation. Therefore

\[
\boxed{
\left[\int_{\mathbb H}\Omega_b(z;Z)\,g(z)\right]^{\mathfrak m}
=\frac1{\mathbb L^{\mathfrak m}}
\left[
\int_{\mathbb H_z\times\mathbb H_w}
\Omega_b(z;Z)\,
K(w;z)\,
\partial_w\partial_qg(w,q)\,
dw\wedge dq
\right]^{\mathfrak m}.}
\tag{11}
\]

The notation abbreviates the full finite coefficient/auxiliary-path models. Equation (11) is a total framed relation, not a theorem saying that all fiber-period equalities can be integrated.

If $-\partial_w\partial_q g_{\mathrm{new}}=
g_{\mathrm{old}}/((w-a)(q-a))$, substitution into (11) gives precisely the two successive canonical append factors, each normalized by $-1/\mathbb L^{\mathfrak m}$.

In particular, the first Green comparison for the numerator $\Phi_2$ of $f_{20}$ can be carried through the next append at $1$. Combined with the separately carried base graph homotopy, this supplies the coefficient step needed for the actual alternating function $f_{201}$. No new numerical ladder evaluation is used.

## Finite-chain contraction theorem

The same total cochain works under a finite remaining kernel chain. Let

\[
\Omega_{\mathrm{rest}}
=\bigwedge_{j=1}^{m}
\frac{K(z_j;z_{j+1})}
{(z_j-a_j)(q_j-a_j)}
\,dz_j\wedge dq_j,
\qquad z_{m+1}=Z,
\tag{12}
\]

with anchors $a_j\in\{0,1\}$ and fixed upper-half-plane target $Z$. Couple the moving Green primitive to $z_1$ and set

\[
\Theta=\Omega_{\mathrm{rest}}\wedge\widetilde\eta_D(w;z_1).
\]

Every target differential added to the total primitive is killed by the top form in the corresponding remaining pair of variables. Thus its total differential is the desired bulk cochain.

Resolve the finite collision arrangement of the chain. The normal-degree calculation is as follows.

* For an interior cluster of $r$ points containing $w,z_1$, the remaining volume contributes degree $2(r-2)$. The case $r=2$ is the retained moving central face (10). Every larger interior cluster has positive degree; additional internal kernel factors are logarithmic.
* For a cluster at a real anchor, the volume and anchor denominator degree is nonnegative. A connected cluster containing the central edge but not the fixed target has at least one cut Dirichlet kernel. That cut kernel has positive normal order. The one-form $\widetilde\eta_D$ is logarithmic and does not remove that power.
* A real-boundary cluster has the corresponding positive boundary volume or cut-kernel factor. The image diagonal lies in this case.
* Inversion reduces an infinity cluster to the same degree-zero-plus-positive-cut calculation.
* A cluster meeting the fixed external target has positive relative volume after the retained central contraction. For example, the joint limit $w,z_1\to Z$ has the target area order two in addition to the logarithmic central circle. It produces no second residue. The central pair over an interior, uncollided $z_1$ is already accounted for in (10).
* A puncture cluster containing $w$ but not $z_1$ is the fixed Green boundary and has its zero framed word slot. Clusters of unrelated variables require no new residue; their added normal directions have positive volume degree.

For precision, an unrelated cluster at an anchor or infinity uses the positive crossing-kernel degree proved in [zigzag-kernel-chain.md](zigzag-kernel-chain.md), rather than volume positivity alone. An interior two-point cluster $\{w,z_j\}$ with $j\ne1$ has no pole of the Green primitive: after wedging with the top form of $z_j$, its center differential drops out and the remaining normal differential has positive order. Thus it does not create another central-circle slot.

If a cluster is disconnected in the chain graph, apply the same calculation to each connected part. The part containing only $w$ is covered by the last item. Since the chain ends at a fixed target, no additional degree-zero anchored component is left without either a cut kernel or the fixed word vanishing.

Thus the only retained new degree-zero face is the central pair $\{w,z_1\}$. Its Betti circle and de Rham residue identify it with the diagram in which that edge is contracted and the numerator is evaluated at $z_1$. All other added boundary slots vanish in the pairing.

This gives a composable finite contraction theorem: at each stage the actual total diagram consists of a remaining Dirichlet chain, a specified finite formal numerator, and the retained central word slot. Applying the explicit cochain $\Theta$ removes one edge and keeps precisely the same kind of diagram. Iterating a fixed finite number of times is therefore a finite sequence of relative-cochain relations. It is not repeated application of a generic fiber equality.

The arithmetic identity and formal monodromy of the numerator at each stage remain required inputs. For the zigzag ansatz those are the finite motivic coefficient identities recorded in [zigzag-source.md](zigzag-source.md).

## Weighted version

For a single remaining integration, replace $\Omega_b$ by any specified finite coefficient two-form $\Omega(z,q)$ which is logarithmic on its actual auxiliary model and has strictly positive framed order at $0,1,\infty$ and the real-axis boundary. Interior logarithmic singularities are allowed if their area degree remains positive.

Then the same total-differential identity and moving-diagonal calculation prove (11) with $\Omega$ in place of $\Omega_b$. The conclusion is conditional on those explicit normal orders of the supplied total model, not on a numerical convergence assertion alone.

The six-loop outer weight requested in the moment calculation is

\[
\Omega_L=
\frac{F_0(z,q)\,g_1(z,q)^2}{z-q}\,dz\wedge dq,
\qquad
F_0=\frac1{(z-1)(q-1)}.
\tag{13}
\]

Here $g_1$ is the canonical base numerator. Its finite word or triangle model gives order one times finite logarithms at $0,1$, and order one in $1/z$ at infinity. The corresponding logarithmic-lattice orders of (13) are

\[
\begin{array}{c|ccc}
\text{point}&0&1&\infty\\ \hline
\text{order}&3&1&3.
\end{array}
\]

Indeed, the two copies of $g_1$ supply orders $2,2,2$ respectively; division by $z-q$ changes these to $1,1,3$; $F_0$ contributes $0,-2,2$; and the area form contributes $2,2,-2$.

Away from the anchors, antisymmetry gives the actual factorization $g_1=(z-q)F_1$ in the canonical base model. Hence the coefficient in (13) has at least one factor $z-q$ on the real axis. Including the area form makes its logarithmic-lattice order at least two; in particular the required positive-order condition holds.

Therefore this weight may be used in the moving Green contraction once its two base factors are carried by their actual finite comparisons. This statement controls the further integration of the word Green homotopy for the $F_2$ factor. It does not evaluate the remaining six-loop moment or prove the signed relation between its graph periods.

## Framing limitation

The central residue is an equality of specified frames. Extra complex exceptional components can have nonzero cohomology; the claim is that their induced Betti/de Rham slots in this chain pairing vanish. Where a coefficient vanishes only as a matrix coefficient, the minimal Betti-visible quotient is used, as in the fixed Green theorem.

The parent route must still transport the initial graph's actual rational and auxiliary chains through the whole retained kernel chain. The contraction theorem provides the complementary word-side homotopies, including moving targets. Together these are the required finite induction data; neither should be replaced by the equality of numerical graphical functions.

## Evidence

[zigzag-moving-green.py](zigzag-moving-green.py) checks the total logarithmic cancellation, moving central-circle coefficient, homogeneity of the inner cross-ratio, and inversion identity. The normal-degree and framing arguments are the explicit construction above.

The fixed word model, Betti gluing and finite positive-order flag calculation are in [green-coefficient-theorem.md](green-coefficient-theorem.md). The actual retained Dirichlet kernel and its positive outer normal factors are in [zigzag-first-append.md](zigzag-first-append.md).
