# Canonical balanced twist

Date: 2026-11-15. Status: an explicit rational change-of-variables proof for a balanced four-port twist of position-space periods. Via the canonical [parametric-to-position comparison](position-space-route.md), it gives the corresponding identity of Brown's canonical amplitudes. The new derivation awaits review. Both completed graphs are assumed primitive; no coaction-closure statement is inferred.

## Graph and balance

Let $\widehat G$ be a completed four-regular graph. Suppose its edges and vertices separate into two pieces meeting only at four distinct ports, labeled $0,\infty,1,z$. Write $A$ for the internal vertices of one piece, with $m=|A|>0$, and put every edge with both endpoints among the ports into the other piece. Thus the transformed piece consists of its internal edges and the edges from $A$ to the ports.

Let $E_A$ be the number of internal edges of $A$ and let $a_s$ count the edges from $A$ to port $s$. Every internal vertex has degree four, so

\[
2E_A+a_0+a_\infty+a_1+a_z=4m. \tag{1}
\]

Define $\widehat G^\tau$ by changing the attachments of this piece by

\[
\tau=(0\;\infty)(1\;z),
\]

while keeping its internal edges and the entire other piece unchanged. The balance conditions are

\[
\boxed{a_0=a_\infty,\qquad a_1=a_z.} \tag{2}
\]

These conditions say exactly that the port degrees remain four after the twist: the unchanged other piece supplies the same port degrees before and after, while the transformed contributions are permuted. Assume $\widehat G$ and $\widehat G^\tau$ are both completed primitive graphs. Their decompletions at $\infty$ then have the same loop order and meet the target graph conditions.

The claimed canonical identity is

\[
\boxed{
I_{\widehat G\setminus\infty}^{\mathfrak m}
=I_{\widehat G^\tau\setminus\infty}^{\mathfrak m}.
} \tag{3}
\]

The proof does not assert that the twist preserves primitivity in a larger graph class. That hypothesis is part of the statement.

## Quaternion map

Identify $\mathbb R^4$ with the real quaternions, with $1=(1,0,0,0)$ and norm

\[
N(x)=x\bar x=x_0^2+x_1^2+x_2^2+x_3^2.
\]

Quaternion multiplication, conjugation and inversion are rational in real coordinates. In position space fix the indicated ports at $0,1,\infty$, and retain $z$ as the fourth port coordinate. It can be one of the integrated coordinates of the unchanged piece.

For every $v\in A$, make the change

\[
x_v=y_v^{-1}z,\qquad
y_v=z x_v^{-1}. \tag{4}
\]

For $z\neq0$, this is an algebraic isomorphism on suitable dense opens and a bijection between the corresponding real configuration interiors. The order of quaternion multiplication is fixed as written; no commutativity is used.

Quaternion inversion combines ordinary radial inversion with quaternion conjugation. Each has negative real determinant in four dimensions, so their composition is orientation preserving. Right multiplication by $z$ has determinant $N(z)^2$. Hence

\[
\det\frac{\partial x_v}{\partial y_v}
=\frac{N(z)^2}{N(y_v)^4}>0. \tag{5}
\]

If $z$ is integrated, the full change of variables is still block triangular: all coordinates of the other piece, including $z$, are unchanged. Its Jacobian is therefore the product of (5). Equivalently, terms containing differentials of $z$ in an internal differential wedge disappear after wedging with the unchanged top form.

## Propagator transformation

Norm multiplicativity gives the following exact identities:

\[
\begin{aligned}
N(x_u-x_v)
&=\frac{N(z)N(y_u-y_v)}{N(y_u)N(y_v)},
&&u,v\in A,\\
N(x_v)
&=\frac{N(z)}{N(y_v)},\\
N(x_v-1)
&=\frac{N(y_v-z)}{N(y_v)},\\
N(x_v-z)
&=\frac{N(z)N(y_v-1)}{N(y_v)}.
\end{aligned} \tag{6}
\]

For example, $y_u^{-1}-y_v^{-1}=y_u^{-1}(y_v-y_u)y_v^{-1}$, so the first formula does not require commuting $y_u$ and $y_v$. Edges to $\infty$ have propagator one and do not appear in the original denominator.

The factors of $N(y_v)$ from propagators cancel the Jacobian $N(y_v)^{-4}$ except for the number of original edges from $v$ to $\infty$. Those leftover inverse powers are exactly the new propagators from $v$ to $0$. Original edges to $0$ disappear at $\infty$; original edges to $1$ become edges to $z$, and conversely. Thus the transformed denominator has precisely the incidence pattern of $\widehat G^\tau$.

The only remaining global factor is

\[
N(z)^\kappa,
\qquad
\kappa=2m-E_A-a_0-a_z
=\frac{a_1+a_\infty-a_0-a_z}{2}, \tag{7}
\]

where (1) gives the second expression. By (2), $\kappa=0$. Consequently (4) preserves the complete oriented rational position-space top form, with the prescribed twisted graph on the target side. There is no scalar factor, extra Tate power, or unevaluated normalization.

## Canonical framing

The comparison is between the actual configuration-space forms and their real integration chains. Away from the algebraic loci where a coordinate or $z$ vanishes, (4) is a rational isomorphism and maps the real integration domains bijectively with positive orientation. It fixes all coordinates in the other piece. Its inverse is the second formula in (4).

To treat the omitted loci and infinity, use compatible semialgebraic chain subdivision and a common resolution of the graph of (4), including the original propagator divisors and the auxiliary loci needed by the rational map. These operations retain the dense real configuration interiors and their fundamental chains. The canonical position-space comparison supplies compact resolved chains for the primitive amplitudes. On the common model, the pullbacks of the complete rational top forms agree by (5)–(7), and each projection pushes the lifted chain to the corresponding original one. Added lower-dimensional boundaries carry zero restriction of the top form, as in the [relative-period comparison](product-route.md).

Functoriality and chain linearity therefore give an equality of the framed position-space realization periods. The step is not an inference from numerical equality: the form, rational map, chain image, Jacobian, and relative-boundary procedure are specified.

The parametric-to-position comparison multiplies each side by the same Tate normalization, because both decompletions have the same number of vertices and the same loop order. This converts the position-space identity to (3). Completion invariance itself is not needed as an extra assumption when the common deleted vertex is $\infty$; it is enough to use the comparison for these two fixed decompletions.

## Scope

The proof applies to the balanced port swap (2), with all propagator powers equal to one and internal valence four. If balance fails, the explicit factor (7) remains and the port degrees can change; this note makes no canonical primitive-amplitude identity in that case.

The construction does not identify arbitrary relative de Rham classes of the two graphs. It transports their distinguished physical forms and real chains. It can therefore be used as a canonical amplitude relation in a spanning argument, while the existence of enough such relations to prove coaction closure remains open.

The proof uses the [position-space bridge](position-space-route.md), the formal-period framework in [canonical-lift-source.md](canonical-lift-source.md), and the explicit quaternion calculation above. No independent review or novelty claim is attached to this exploratory record.
