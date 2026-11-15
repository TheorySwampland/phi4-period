# Series endpoint route

Date: 2026-11-15. This proves an abstract relative-complex mechanism and its face compatibility. Its application to a general graph subdivision requires the geometric identification addressed separately in [series-bundle-route.md](series-bundle-route.md); that identification retains its own status. The special theta candidate is recorded in [theta-bundle-route.md](theta-bundle-route.md).

## Relative interval theorem

Let B be a smooth variety over Q, let L→B be a line bundle, and let s be a section with reduced zero divisor Z. Let T⊂B be a closed divisor such that Z∪T is normal crossing. Write E=Tot(L), p:E→B, and set

\[
D_E=\Gamma_0\cup\Gamma_s\cup p^{-1}T.
\]

There is a natural comparison of derived Betti–de Rham realizations

\[
\boxed{
R\Gamma(E,D_E)\simeq R\Gamma(B,Z\cup T)[-1].
}
\]

It is an ordinary relative-cohomology comparison, with no Tate twist. The construction respects base restrictions, relative connecting maps, and the incidence maps of the displayed boundary components.

## Explicit complex

First omit T. Closed Mayer–Vietoris for the two sections, together with the relative cochain cone, gives the following representative for the ordinary derived pushforward:

\[
Rp_*\mathbb Q_{(E,\Gamma_0\cup\Gamma_s)}
\simeq
\left[
\mathbb Q_B\xrightarrow{(1,1)}\mathbb Q_B^2
\xrightarrow{(1,-1)|_Z}\mathbb Q_Z
\right].
\]

The terms are in degrees zero, one, and two. The line bundle pushes to Q_B with no higher cohomology; each section maps isomorphically to B; their intersection is Z. Thus the displayed expression does not require a general nonproper base-change assertion about the relative complex.

Cancel the diagonal summand. Sending a pair (a,b) to b−a identifies the remaining degree-one term with Q_B and the degree-two differential with minus restriction to Z. This is exactly the shifted relative complex

\[
\left[\mathbb Q_B\longrightarrow\mathbb Q_Z\right][-1].
\]

Equivalently, it is j_{B∖Z,!}Q[−1]. The same cancellation is algebraic: it uses restriction, Mayer–Vietoris and affine-bundle homotopy invariance, so it respects rational de Rham realization and comparison, rather than only topological cohomology.

Reinsert T by taking the relative cone of the same endpoint complex restricted to T. Its total complex is the shifted relative complex for Z∪T, proving the theorem. The argument applies term by term to a normal-crossing boundary decomposition, including its intersections.

The functor is Rp_*. Using Rp_! would instead introduce compact-support behavior at fiber infinity and would not prove this statement.

## Endpoint face

The relative pair on either endpoint section is canonically (B,Z∪T). Its partial boundary map increases degree by one:

\[
H^k(B,Z\cup T)\longrightarrow H^{k+1}(E,D_E).
\]

Under the comparison, the section Γ_s induces +id and Γ₀ induces −id when the fiber interval is oriented from 0 to s. This follows directly from the quotient (a,b)↦b−a in the displayed complex. With the positive-boundary normalization used for graph face maps, the corresponding sign is absorbed into the orientation of the face.

This holds in every degree and weight, not only for a middle-degree unit.

## Collision face

The two sections meet over Z. The term Q_Z in degree two retains this intersection even though the pushed relative complex has zero stalk on Z after taking its cohomology sheaf. It must not be discarded when computing partial boundary maps.

More precisely, the ordered double-face morphism from (Z,Z∩T) corresponds, under the interval comparison, to the ordinary connecting map

\[
H^k(Z,Z\cap T)\xrightarrow{\delta_Z}
H^{k+1}(B,Z\cup T),
\]

followed by the interval degree shift. The two endpoint orders have opposite incidence signs. This is visible before passing to cohomology: inclusion of the Q_Z term in degree two maps to the boundary term of the shifted base relative complex.

In a graph subdivision, this is the mechanism needed for contracting both newly introduced edges. The fact that a degenerate interval has trivial ordinary relative cohomology at a single base point does not imply that its global connecting morphism vanishes.

## Vertical face

For a component S of T, the relative pair on p⁻¹S has the same endpoint construction over S. The comparison commutes with the partial boundary morphism from that pair into (E,D_E), and with the corresponding morphism from the base face into (B,Z∪T), with the usual degree-shift sign.

The reason is explicit: both maps are inclusions between the same closed Mayer–Vietoris terms before cancellation of the diagonal. The cancellation is natural for restriction to every base stratum. Consequently iterated vertical-face maps and their intersections with endpoint or collision faces are compatible as well.

This gives a functorial interval coefficient system that can retain higher Q(−1) and Q(−2) face classes. It does not replace them by their numerical periods.

## Positive Betti class

Suppose a real relative chain σ in B has s>0 in a local real trivialization over its interior, with the prescribed endpoints globally ordered. Its interval lift is the chain 0≤u≤s over σ. Dividing u by s on the interior identifies the fiber class with H¹(A¹,{0,1})=Q(0), whose normalized period is 1.

The endpoint-complex construction extends this comparison over Z and the relative boundary T. Thus the lifted chain maps to σ tensored with the ordered unit interval class. This is the framing statement needed when the geometric bundle comes from a graph subdivision.

## Graph application boundary

For a nonbridge edge e, the proposed graph model is a line bundle whose section is the coordinate a_e divided by the exceptional factors from motic subgraphs containing e. If e is not a tadpole, the zero divisor is the strict coordinate face D_e. The other graph boundary components are vertical. If e is a tadpole, its singleton motic divisor must be included among those exceptional factors and in the vertical boundary; the normalized section then has no strict-coordinate zero there.

Once a compatible global graph-model identification is established, the theorem proves a full relative-complex shift under subdivision and gives all three kinds of face compatibility above. The endpoint theorem itself is proved here; the existence and persistence of the proposed line-bundle chart through the complete graph blowup sequence must be established separately. It is not inferred from the successful theta example.
