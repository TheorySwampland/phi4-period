# Green identity with a finite coefficient system

## Result and scope

This note gives a finite coefficient-valued Green–Stokes identity for the formally single-valued polylogarithmic numerators used in the zigzag proof. It supplies an algebraic one-form primitive, a genuine twisted Betti coefficient on the anti-diagonal, and explicit vanishing of the puncture boundary periods. The argument is new in this exploration and awaits independent review.

Its conclusion concerns the specified finite word/auxiliary-chain model. It does not assert that equality of two fiber matrix coefficients may be inserted into an arbitrary outer integral. To use it for the original graphs, the actual relative-cochain comparisons must be carried through the outer integration; the final section states this remaining assembly requirement precisely.

Write $X=\mathbb P^1\setminus\{0,1,\infty\}$ and regard $w,\xi$ as independent algebraic coordinates on $X\times X$. The real integration chain is the anti-diagonal

\[
\Gamma=\{(w,\xi):\xi=\bar w\}.
\]

For a fixed external point $z\notin\{0,1,\infty\}$, the corresponding second coordinate is denoted $\zeta=\bar z$ on the real parameter region. Algebraically one may keep $z,\zeta$ independent and work over their rational function field, with coefficients extended to $\mathbb Q(i)$ when needed.

Let $g(w,\xi)$ be a finite linear combination of products of iterated integrals in the alphabet $0,1$, with coefficients that are framed constant realizations. Assume:

* The expression is formally single-valued on $\Gamma$: its continuation around each puncture is equal to itself as a realization-period expression, not merely after numerical evaluation.
* It is formally antisymmetric: $g(w,\xi)=-g(\xi,w)$.
* It has no rational prefactors with poles; its local word expansions have regular-singular logarithms and nonnegative local powers at $0,1,\infty$.

Then, for the finite coefficient integral described below,

\[
\boxed{
g(z,\zeta)=
-\frac1{\mathbb L^{\mathfrak m}}
\left[
\int_\Gamma
\log\big((w-z)(\xi-\zeta)\big)\,
\partial_w\partial_\xi g(w,\xi)\,
dw\wedge d\xi
\right]^{\mathfrak m}.}
\tag{1}
\]

The logarithm is the Kummer path whose value on $\Gamma$ is the real logarithm of $|w-z|^2$. The Tate period is retained: $\operatorname{per}(\mathbb L^{\mathfrak m})=2\pi i$. The brackets mean the total coefficient/auxiliary-path realization defined below, rather than a new lift chosen from the numerical integral.

The conclusion also holds with the three assumptions replaced by the more general condition that the formal order-zero puncture expansions of $g$ vanish. Antisymmetry and formal single-valuedness are a useful sufficient criterion for that vanishing.

## Finite word realization

For a fixed word-length bound $N$, use the truncated unipotent word connection with basis $e_v$ indexed by words of length at most $N$. Its matrices are the finite deconcatenation matrices for the forms

\[
\omega_0=\frac{dw}{w},\qquad
\omega_1=\frac{dw}{w-1}.
\]

The tensor product of the $w$- and $\xi$-word systems, together with finitely many constant realizations carrying the coefficients of $g$, is a finite-rank geometric realization variation $E$ on $X\times X$. Thus locally

\[
g=[E,\beta,v]^{\mathfrak m}
\]

for an algebraic de Rham section $v$ and a flat Betti covector $\beta$ on a chosen branch.

This construction is finite at every prescribed zigzag loop order. A concrete geometric model for a convergent word is the ordered path configuration

\[
0<t_1<\cdots<t_k<1,\qquad y_j=w t_j,
\]

with rational top form

\[
\prod_{j=1}^k\frac{w\,dt_j}{w t_j-a_j},
\qquad a_j\in\{0,1\},
\]

on the corresponding configuration pair, retaining the coincidence and endpoint faces. Words requiring a tangential regularization are first decomposed by the finite shuffle identities into powers of $\log w$ and convergent words. The logarithm is itself a rational path integral from $1$ to $w$ on a chosen cut chart. Products are product pairs. Resolving the polar and coincidence divisors gives the usual geometric word realization.

The de Rham connection on this model is the reduced-bar connection: differentiating a moving endpoint produces the deconcatenation term, while the internal ordered-simplex faces are precisely the bar differential. Consequently an identity in the finite connection complex can be expanded into a finite relative-cochain identity on these auxiliary configuration pairs. There is no replacement of a total integral by an unspecified generic fiber value.

Constants such as a motivic multiple zeta value are retained as constant relative objects and their frames. A formal identity among such constants is an identity of matrix coefficients of constant realizations; it remains an identity after tensoring the configuration pairs. No numerical period-map injectivity is used.

## Betti coefficient gluing

A scalar single-valued numerical function would not suffice to produce a twisted cycle. Formal single-valuedness gives the needed stronger statement.

Let $E^v$ denote the subvariation generated by $v$ and its iterated covariant derivatives. One obtains it by taking the cyclic realization subobjects of these sections and their connection-stable closure; finite rank makes the ascending construction finite. Including the derivatives explicitly prevents a merely generic, nonhorizontal subspace from being used. For a loop $\gamma$ in the anti-diagonal, formal single-valuedness says

\[
[E,\beta-\gamma\beta,v]^{\mathfrak m}=0.
\tag{2}
\]

The same formal identity holds with $v$ replaced by every covariant derivative, since monodromy commutes with the connection. Applying the standard cyclic-subobject property to these sections implies

\[
(\beta-\gamma\beta)|_{(E^v)_{\mathrm B}}=0.
\tag{3}
\]

For completeness, this is a statement about functions on the period torsor. If a matrix coefficient is zero, the covector annihilates every image of its de Rham vector under every tensor-compatible comparison isomorphism. These images span the Betti realization of that vector's cyclic subobject. Apply this to $v$ and its derivatives and take their finite connection-stable sum. This proves (3) without applying the numerical period map.

Replace $E$ by $E^v$. Then $\beta$ is an actually monodromy-invariant Betti coefficient along $\Gamma$. One may further quotient by the largest subobject annihilated by $\beta$; this removes invisible classes but is not necessary for the identity below.

It follows that

\[
\Gamma\otimes\beta
\]

is a genuine twisted Betti chain. On a finite cut decomposition its edge coefficients agree, so the opposite cut boundaries cancel as twisted chains. The construction does not assume that a numerical jump with value zero is a zero coefficient.

For the Brown–Schnetz ansatz, the relevant formal monodromy relations are finite coefficient identities involving shuffle, path composition and the motivic Hoffman identities. The source record [zigzag-source.md](zigzag-source.md) identifies that arithmetic input. This gluing step uses those formal identities, not the analytic uniqueness theorem in the numerical paper.

## Kummer coefficient and primitive

On the complement of $w=z$ and $\xi=\zeta$, let $K_z$ be the Kummer variation for

\[
u_z=(w-z)(\xi-\zeta).
\]

Choose de Rham sections $1,\kappa$ with

\[
\nabla\kappa=
\left(\frac{dw}{w-z}+\frac{d\xi}{\xi-\zeta}\right)1.
\]

Its Betti path on $\Gamma$ is the path from $1$ to the positive real number $|w-z|^2$. It is globally single-valued on the punctured anti-diagonal; the windings of the two factors cancel.

In the coefficient connection $E\otimes K_z$, define the algebraic one-form

\[
\boxed{
\eta=
\kappa\,\nabla_\xi v\,d\xi
+v\,\frac{dw}{w-z}.}
\tag{4}
\]

The second term uses the unit section of $K_z$. Flatness of $E$ gives the exact identity

\[
\boxed{
\nabla\eta=
\kappa\,\nabla_w\nabla_\xi v\,
dw\wedge d\xi.}
\tag{5}
\]

Indeed, differentiating the first term produces
$\nabla_\xi v\,dw\wedge d\xi/(w-z)$ in addition to its mixed derivative. Differentiating the second term produces the negative of that extra term. This cancellation is an identity of the algebraic coefficient complex.

After expansion in the finite word model, (5) is a finite rational relative-Stokes identity. It is not a differential equation whose solution is subsequently identified by analytic uniqueness.

## Radial cover and boundary map

At a finite puncture $p$, put $t=w-p$ and $\tau=\xi-\bar p$. Use the algebraic cover

\[
t=\rho u,\qquad \tau=\frac{\rho}{u},
\qquad \rho^2=t\tau.
\tag{6}
\]

The positive real sheet has $\rho>0$ and $|u|=1$. Its projection has multiplicity one on the punctured anti-diagonal. This cover records the oriented boundary circle; it avoids confusing that circle with the unoriented projectivized real direction in an ordinary blowup.

For logarithmic residues $N_t,N_\tau$, the pulled-back connection has normal and angular residues

\[
N_\rho=N_t+N_\tau,\qquad
N_u=N_t-N_\tau.
\]

The boundary object is therefore the finite logarithmic normal complex of this connection over the $u$-circle. Its degree-one Betti frame is $|u|=1$; its de Rham circle frame is $du/u$. Restriction, residue and the relative connecting morphism of this complex are maps of realizations. This is the coefficient version of the same relative Stokes/residue construction used for scalar logarithmic forms.

The finite word path expansion supplies an explicit computation of that boundary map. Near $p=0$ or $1$, change the local variable to $t$. Each letter is a linear combination of $dt/t$ and a form regular at $t=0$. At infinity use $t=1/w$; for example

\[
\frac{dw}{w}=-\frac{dt}{t},
\qquad
\frac{dw}{w-1}=-\frac{dt}{t}-\frac{dt}{1-t}.
\]

Finite path composition and shuffle regularization separate each word into its pure logarithmic part and terms containing a regular letter. Parameterizing the latter short path by $t=\rho u\,s$ supplies an explicit factor $\rho$ in its rational form. The same applies to the $\tau$-word.

Thus the boundary computation uses a finite sum of pure logarithms and rational auxiliary forms with positive powers of $\rho$. It does not require an infinite analytic Taylor series.

## Positive-order logarithm lemma

For clarity, the vanishing rule for the auxiliary boundary can be proved directly. A term of positive order has the form

\[
\rho^d(\log\rho)^j\Theta,\qquad d\geq1,
\]

where $\Theta$ is regular in the normal parameter after the word-path decomposition. Expand the logarithm through the ordered rational paths

\[
(-\log\rho)^j
=j!\int_{\rho<t_1<\cdots<t_j<1}
\frac{dt_1}{t_1}\cdots\frac{dt_j}{t_j}.
\]

Blow up this ordered corner by the explicit flag coordinates

\[
\rho=u_0u_1\cdots u_j,\qquad
t_\ell=u_\ell\cdots u_j.
\tag{7}
\]

The faces above $\rho=0$ are $u_i=0$. On $u_0=0$, the coefficient has the factor $u_0^d$. On $u_i=0$ for $i\geq1$, the pulled-back form contains $u_i^{d-1}du_i$, whose restriction to that face is zero. Every such face consequently has zero relative-form restriction. The argument is finite for each $j$.

This proves vanishing of the actual auxiliary boundary period. It is stronger than the numerical statement $\rho^d\log^j\rho\to0$ and does not invoke it as a period-map implication.

## Why the puncture constant vanishes

The order-zero part of the local finite word expansion is a polynomial

\[
P(\log t,\log\tau)
\]

with framed constant coefficients. Formal single-valuedness makes it invariant under

\[
(\log t,\log\tau)
\longmapsto
(\log t+\mathbb L^{\mathfrak m},
 \log\tau-\mathbb L^{\mathfrak m}).
\]

Since $\mathbb L^{\mathfrak m}$ is invertible and the coefficient ring has characteristic zero, a polynomial invariant under this translation depends only on $\log t+\log\tau$. This can be seen by comparing its highest degree in $\log t-\log\tau$ and descending in degree.

Antisymmetry under $t\leftrightarrow\tau$ then makes that radial polynomial equal to its negative, hence zero. The remaining finite word terms all have positive normal order. The same argument works at infinity in the variables $t=1/w$, $\tau=1/\xi$.

Here “zero” first means zero as a framed realization period. It need not mean that the corresponding de Rham vector in the entire nearby coefficient object is zero. For each finite boundary object $M_p$, one may pass to its smallest quotient visible to the induced Betti boundary frame. The period map from the de Rham fiber of that quotient to its matrix-coefficient space is injective by the minimal-framing construction. The vanishing coefficient therefore has zero image there. Equivalently, retain the full object and keep its nonzero but Betti-invisible boundary vectors: their framed contributions are still zero. No statement that the full nearby cohomology vanishes is needed.

Differentiation in (4) does not destroy the required boundary order. At a finite puncture,

\[
d\xi|_{\rho=\mathrm{const}}
=-\frac{\rho}{u^2}\,du.
\]

The loss of one power from $\nabla_\xi$ is compensated by this factor $\rho$. The logarithmic connection residues act on the finite logarithm polynomial and cannot create an order-zero term from a positive-order remainder. At infinity the identical statement is expressed in $\tau=1/\xi$:
$\nabla_\xi v\,d\xi=\nabla_\tau v\,d\tau$.

The Kummer factor is regular at $0,1$ when $z$ is distinct from them. At infinity it is $-2\log\rho$ plus positive-order terms. Therefore it only increases the finite logarithm degree, and the positive-order lemma still applies.

It follows that the boundary periods of $\eta$ at $0,1,\infty$ are all zero.

## Central circle

At $w=z$, use $t=w-z$, $\tau=\xi-\zeta$ and the cover (6). Here $E$ is nonsingular and

\[
\kappa=2\log\rho
\]

on the specified positive Kummer path. Restricting (4) to a normal circle gives

\[
\eta|_{\rho=\mathrm{const}}
=-\frac{\rho\kappa}{u^2}\nabla_\xi v\,du
+v\,\frac{du}{u}.
\]

The first summand has positive normal order and has zero boundary period by (7). The second restricts to

\[
v(z,\zeta)\,\frac{du}{u}.
\]

Its circle period is exactly

\[
\mathbb L^{\mathfrak m}\,g(z,\zeta).
\]

The small circle is a hole boundary of the punctured integration chain, so its induced orientation is negative. Consequently its contribution to the Stokes relation is

\[
-\mathbb L^{\mathfrak m}\,g(z,\zeta).
\tag{8}
\]

This fixes the sign in (1). No numerical residue is used to select the coefficient: the circle is the canonical Tate cycle, and the fiber coefficient is the restriction of the original realization frame.

## Coefficient Stokes conclusion

Resolve the polar divisors, the auxiliary endpoint and coincidence faces, and the four normal covers together. The closure of the anti-diagonal with its invariant Betti coefficient is a relative twisted chain. The logarithmic normal complexes supply its boundary components.

Additional complex exceptional components that do not meet this lifted chain carry zero Betti coefficient in this pairing. They may have nonzero cohomology. Likewise, cancellation on a component meeting the chain is a statement about its specified boundary matrix coefficient; the minimal visible quotient is used if one wants a literal zero de Rham image. These distinctions are preserved when applying Stokes.

Equation (5), expanded in the finite reduced-bar model, is an identity of relative cochains on this resolved diagram. Applying the boundary/connecting morphism gives the framed Stokes equality

\[
\left[
\int_\Gamma
\kappa\,\nabla_w\nabla_\xi v\,
dw\wedge d\xi
\right]^{\mathfrak m}
=-\mathbb L^{\mathfrak m}\,
[E_{(z,\zeta)},\beta,v(z,\zeta)]^{\mathfrak m}.
\]

The puncture terms vanish by the finite normal calculation, and the central term is (8). This proves (1) for the specified coefficient realization.

If a sequence of formal numerators satisfies

\[
-\partial_w\partial_\xi g_{\mathrm{new}}
=\frac{g_{\mathrm{old}}}{(w-c)(\xi-c)},
\]

then (1) yields

\[
g_{\mathrm{new}}(z,\zeta)
=\frac1{\mathbb L^{\mathfrak m}}
\left[
\int_\Gamma
\frac{g_{\mathrm{old}}(w,\xi)}
{(w-c)(\xi-c)}
\log((w-z)(\xi-\zeta))
\,dw\wedge d\xi
\right]^{\mathfrak m}.
\tag{9}
\]

With $\xi=\bar w$, the numerical image of
$dw\wedge d\xi/\mathbb L^{\mathfrak m}$ is $-d^2w/\pi$.
Thus (9) has exactly the sign and normalization of the canonical angular append kernel already recorded in [zigzag-canonical-route.md](zigzag-canonical-route.md).

This conclusion has been obtained by one explicit algebraic primitive and its relative boundary, rather than by uniqueness of the numerical PDE.

## Total-comparison requirement

The theorem is deliberately stronger than a numerical Green formula but narrower than an unrestricted Fubini assertion about arbitrary motivic functions.

For an incoming graph, one must retain a comparison of its actual relative-cochain diagram with the finite word diagram used above. An equality of generic fiber matrix coefficients alone can omit horizontal or vertical boundary information in a total integral. Such information cannot be discarded merely because it is invisible in a fiber.

There are two valid ways to apply the theorem recursively:

* Carry the finite rational maps, tensor products, chain subdivisions and relative-cochain homotopies from the base graph through each next append integral. Resolve their graph closures jointly with the new outer variables and their boundary strata. The reduced-bar Stokes calculation then operates on that actual total diagram.
* Give geometric good-pair models for the word system and a compatible total comparison, so that the coefficient-complex pushforward is an identified cochain model of the original rational integral.

The first alternative fits the explicit base-triangle route being developed in this batch. The theorem supplies the word-side puncture calculation needed for that assembly. It does not by itself supply the graph-side comparison at every joint collision or the final collision specialization $z\to0$.

Accordingly, the Green–Stokes calculation for the finite formal word model is completed here. A claim of the all-loop canonical zigzag evaluation still requires the total-diagram assembly and the collision comparison. The parent zigzag note should state those requirements rather than treating (9) as permission to integrate any asserted equality of fiber periods.

## Source and proof status

* The finite word connection and its realization interpretation are those of the unipotent fundamental group of $\mathbb P^1\setminus\{0,1,\infty\}$; the source formulas and motivic coefficient identities used by the zigzag ansatz are recorded in [zigzag-source.md](zigzag-source.md).
* Brown's matrix-coefficient and minimal-subobject formalism supplies the gluing lemma; see *Notes on motivic periods*, §2, and the minimal-framing discussion already used in [realization-route.md](realization-route.md).
* Brown–Dupont, [*Single-valued integration and double copy*](https://arxiv.org/abs/1810.07682v3), explains scalar relative Stokes/residue and the twisted-diagonal interpretation. Its text explicitly leaves more general coefficient extensions for further treatment. The coefficient primitive, finite word gluing and normal-boundary calculation above are the derivation supplied in this note, not an attribution of an unstated theorem to that source.
* No injectivity of the numerical period map, numerical uniqueness theorem, or unproved equality of a numerical endpoint with a canonical motivic endpoint enters the coefficient identity.
