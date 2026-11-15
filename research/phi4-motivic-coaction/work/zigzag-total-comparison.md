# Total coefficient comparison

## Status

The finite word Green identity in [green-coefficient-theorem.md](green-coefficient-theorem.md) is a coefficient-period statement. Transporting a graph's inner framing through a further integral requires an actual comparison of total relative complexes. Generic fiber equality alone does not supply it.

This note proves an affine criterion when the total boundary comparison is clean, and identifies the additional complex that must be controlled otherwise. A minimal open-immersion example shows that affineness of the generic fibers and base does not make this additional condition automatic.

Thus this note does not close the all-loop graph/word assembly. It replaces the unspecified assembly gap by a particular natural morphism and its cone.

The [first-append calculation](zigzag-first-append.md) now gives an actual framed lift for one specific diagram: the canonical triangle base carried through a single graphical append. Its retained Dirichlet path removes the otherwise nonzero infinity transition coefficient, and its explicit homotopy handles the lift ambiguity. The conditional theorem and counterexample below remain relevant to later append and outer-moment steps; that single calculation does not prove a universal clean-comparison statement.

## Relative family

Let $B$ be a smooth affine variety of complex dimension $b$, let $\Sigma\subset B$ be a divisor, and put

\[
j:U=B\setminus\Sigma\hookrightarrow B.
\]

On $U$, suppose

\[
p_U:(X_U,D_U)\longrightarrow U
\]

is a family of smooth affine varieties of dimension $f$ with a relative normal-crossing boundary divisor $D_U$. Assume its relative cohomology sheaves

\[
E^q=R^q(p_U)_*\mathbb Q_{(X_U,D_U)}
\]

are local systems with regular-singular realization connections. The notation $\mathbb Q_{(X_U,D_U)}$ means the relative cone of the restriction to $D_U$, shifted by $-1$.

Let $\mathscr K_{\mathrm{tot}}$ be the actual derived coefficient complex on $B$ obtained from the resolved total graph or word pair, including the relative faces chosen in that construction. Its restriction to $U$ is identified with the displayed family:

\[
j^*\mathscr K_{\mathrm{tot}}
\cong R(p_U)_*\mathbb Q_{(X_U,D_U)}.
\tag{1}
\]

One can define $\mathscr K_{\mathrm{tot}}$ by a proper compactification of the family followed by extension across polar divisors and the relative cone along boundary divisors. Those operations and their order are part of the actual geometric datum; they cannot be replaced with a generic direct image by convention.

## Clean comparison and its cone

Adjunction supplies a natural morphism

\[
\boxed{
\chi:
j_!R(p_U)_*\mathbb Q_{(X_U,D_U)}
\longrightarrow
\mathscr K_{\mathrm{tot}}.}
\tag{2}
\]

Define the boundary correction

\[
\boxed{\mathscr V_\Sigma=\operatorname{Cone}(\chi).}
\tag{3}
\]

It is supported on $\Sigma$, because (2) is an isomorphism over $U$.

The comparison is called clean here precisely when $\chi$ is a quasi-isomorphism. This is an explicitly stated hypothesis, not a consequence of fiberwise affineness.

In the framed problem one may require less than full cleanness. It is enough to prove that the actual total de Rham class and Betti chain lift compatibly through (2), with zero contribution from the correction complex to their pairing. That requires a calculation in the actual relative diagram. A correction object with nonzero cohomology may still be invisible to the chosen Betti frame; such invisibility has to be proved for the relevant class.

Write $d=f+b$. The exact triangle associated to (3) gives

\[
H^{d-1}(B,\mathscr V_\Sigma)
\longrightarrow
H^d\!\left(B,j_!R(p_U)_*
\mathbb Q_{(X_U,D_U)}\right)
\xrightarrow{H^d(\chi)}
H^d(B,\mathscr K_{\mathrm{tot}})
\longrightarrow
H^d(B,\mathscr V_\Sigma).
\tag{4}
\]

Thus the obstruction and lift ambiguity occur in the two displayed degrees of $\mathscr V_\Sigma$. Showing only that the right-hand image of the de Rham class is zero is insufficient: the left-hand term can affect the choice of lift and its boundary pairing.

## Conditional affine theorem

Assume additionally:

* After resolution, $\Sigma$ is normal crossing and the regular-singular systems $E^q$ have logarithmic extensions computing $j_!E^q$.
* The total comparison (2) is clean.

Then there is a canonical top-degree edge isomorphism

\[
\boxed{
H^{f+b}(B,\mathscr K_{\mathrm{tot}})
\cong H^b(B,j_!E^f).}
\tag{5}
\]

This is an isomorphism of the corresponding realizations, not a chosen splitting of a Leray filtration.

### Fiber bound

For a smooth affine fiber $X_u$ of dimension $f$,

\[
H^q(X_u)=0\qquad(q>f).
\]

The normal-crossing boundary $D_u$ has dimension $f-1$. Its component intersections are closed affine varieties of the expected dimensions. The finite intersection spectral sequence gives

\[
H^q(D_u)=0\qquad(q>f-1).
\]

The relative long exact sequence therefore yields

\[
H^q(X_u,D_u)=0\qquad(q>f),
\]

so $E^q=0$ for $q>f$ on $U$.

### Base bound

Use the logarithmic extension of the regular-singular connection with the residue convention appropriate to extension by zero. Its logarithmic de Rham complex computing $j_!E^q$ has coherent terms in degrees $0,\ldots,b$. On affine $B$, higher coherent cohomology vanishes. Consequently

\[
H^p(B,j_!E^q)=0\qquad(p>b).
\]

The chosen extension matters: a direct-image logarithmic extension need not have the same boundary behavior.

### Edge map

Under cleanness, the Leray/hypercohomology spectral sequence has

\[
E_2^{p,q}=H^p(B,j_!E^q)
\Longrightarrow H^{p+q}(B,\mathscr K_{\mathrm{tot}}).
\]

Its nonzero terms satisfy $p\leq b$ and $q\leq f$. On total degree $f+b$, only $(p,q)=(b,f)$ remains. All incoming and outgoing higher differentials at that corner vanish by the same bounds. There are no other associated-graded pieces in that degree. This proves (5).

If graph and word models satisfy these hypotheses and their $E^f$ classes and twisted Betti coefficients are identified by the actual relative-cochain comparison, then (5) transports that comparison through the outer integral. Unit-interval factors may align the two models' dimensions, since they carry the canonical period $1$.

## Minimal obstruction

Take the open immersion

\[
p=j:\mathbb G_m\hookrightarrow\mathbb A^1,
\qquad \Sigma=\{0\}.
\]

Both source and base are affine. The generic fiber has dimension $f=0$, with cohomology only in degree zero. Nevertheless,

\[
(R^1j_*\mathbb Q)_0\cong\mathbb Q(-1).
\]

The stalk is the cohomology of a punctured small disk. Therefore

\[
H^1(\mathbb G_m)=\mathbb Q(-1)
\]

is contributed by the boundary direct-image row $q=1$, not by the proposed top corner $(p,q)=(b,f)=(1,0)$.

The actual preimage $p^{-1}(\Sigma)$ is empty. Adding that preimage as a relative boundary changes nothing. In contrast,

\[
H^1(\mathbb A^1,j_!\mathbb Q_{\mathbb G_m})=0.
\]

Indeed, in

\[
0\longrightarrow j_!\mathbb Q_{\mathbb G_m}
\longrightarrow\mathbb Q_{\mathbb A^1}
\longrightarrow\mathbb Q_{\{0\}}
\longrightarrow0,
\]

the map on degree-zero cohomology is an isomorphism.

The natural morphism is

\[
j_!\mathbb Q_{\mathbb G_m}
\longrightarrow Rj_*\mathbb Q_{\mathbb G_m},
\]

and its cone is nonzero at $0$. The canonical unit-circle chain paired with $dx/x$ detects the nonzero Tate period. This is a framed obstruction, not merely an unused cohomology summand.

Thus the generic fiber dimension bound does not bound the cohomology sheaves of the actual direct image across a bad base face. Proper compactification alone does not fix this: extension across the removed polar locus and extension by zero across the base boundary need not commute.

## Joint polar and relative face

Suppose a proper compactification has a polar divisor $Y$ and the inverse image of a base boundary $\Sigma$. On a local product chart with distinct normal-crossing polar and relative components, the relevant extension operations commute, so that chart supports the clean comparison.

The difficult charts are those created when a polar component and a base boundary acquire a common exceptional component, or when a fiber boundary degenerates there. A common resolution records these components but does not automatically kill their contribution. This is the geometric source of the cone (3).

An exceptional component not met by a representative chain may be irrelevant in a particular pairing, but set-theoretic disjointness alone does not prove that all residue or linking classes are invisible. The unit-circle example illustrates why actual Betti transport matters.

## Zigzag assembly gate

For a finite zigzag word, the completed Green theorem supplies the word-side Stokes identity and its zero puncture boundary periods. The base triangle route supplies explicit rational maps and a parameter-cylinder cochain identity. To use these recursively on the original position integral, construct (2) for each joint graph/word model and prove the required framed lifting through it.

The needed input is more precise than a numerical decay estimate:

* On a joint graph-collision chart, pull back the full top form and the actual real chain, including parameter-cylinder differentials.
* On the word side, use the finite positive-order logarithm flag coordinates from the Green theorem.
* Compare the induced de Rham and Betti slots of $\mathscr V_\Sigma$, including the lift ambiguity in (4).

A worked first corner supports this calculation without proving the general induction. In the base model, simultaneous scaling $\beta=\rho B$, $z=\rho Z$, $\zeta=\rho Q$ makes the full weighted integral have positive normal order. A parameter primitive can have logarithmic order zero, while its differential one-form regains a factor $\rho$. This is why the full parameter cylinder must be transported, rather than its scalar primitive alone.

No uniform vanishing theorem for all joint zigzag strata is proved here. The exact remaining condition is the framed cleanness of (2), or the explicit vanishing/lifting statement for (3) in the degrees shown in (4).

## Consequence

The conditional affine theorem is valid under its stated clean-comparison hypothesis and gives a way to remove Leray ambiguity. The open-immersion example proves that the hypothesis cannot be omitted.

The finite coefficient Green identity is substantive completed work, but it must not be used to claim the all-loop canonical zigzag formula solely from a fiberwise polylogarithmic equality. The final collision specialization is now treated by the separate framed diagram in [zigzag-collision-route.md](zigzag-collision-route.md); it does not settle the total comparison through earlier outer integrations.
