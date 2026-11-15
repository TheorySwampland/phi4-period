# Iterated canonical append

## Recorded result

The new total-chain calculations provide an explicit finite induction for the canonical sequential graphical family over the open external-point locus. The two operations are different and both are retained:

* [Base transport](zigzag-kernel-chain.md) carries the actual triangle parameter-cylinder homotopy through the complete finite chain of grouped Dirichlet kernels.
* [Moving contraction](zigzag-moving-green.md) contracts each remaining kernel using a total logarithmic Green cochain. Its moving central circle is a nonzero relative face, identified with the next word frame. All other relevant boundary slots have zero framed contribution.

This is a new derivation awaiting review. The finite family induction is assembled below. The batch stopped before a complete written compatibility argument between this new total family diagram and the final tangential collision diagram was incorporated here. Therefore this note does **not** yet promote the all-loop canonical zigzag amplitude evaluation or enlarge the recorded stable amplitude algebra. It preserves the precise remaining endpoint assembly instead of assuming that an equality of fiber matrix coefficients specializes automatically.

## Fixed finite diagram

Fix a finite alternating anchor sequence $a_1\cdots a_k$, with $a_i\in\{0,1\}$. Write $z_0,\ldots,z_{k-1}$ for the integrated upper-half-plane points, set $z_k=Z$ with $\operatorname{Im}Z>0$, and write $q_i=\overline z_i$ on the chain. Set

\[
\Omega_i=
\frac{K(z_{i-1},q_{i-1};z_i,q_i)}
{(z_{i-1}-a_i)(q_{i-1}-a_i)}
\,dz_{i-1}\wedge dq_{i-1},
\]

\[
K(w,q;z,s)=
(z-s)(q-w)\int_0^1
\frac{dt}{(w-z)(q-s)+t(z-s)(q-w)}.
\tag{1}
\]

Equation (1) is the specified positive Kummer path. It is not a difference of separately integrated whole-plane logarithms. The actual angular position-space maps, applied to the preceding internal variables at the same time, represent the canonical graph numerator by

\[
\left(-\frac1{\mathbb L^{\mathfrak m}}\right)^k
\left[\int_{\mathbb H^k}
\Omega_1\cdots\Omega_k\,
g_{\varnothing}^{\mathrm{graph}}(z_0,q_0)
\right]^{\mathfrak m}.
\tag{2}
\]

The notation includes the base graph's original parameter and position chains. Every fixed $k$ gives finitely many algebraic variables, divisor components and ordered path factors. It does not require an infinite object indexed by all loop orders.

## Base map inside the complete chain

The base primitive $H$ and its parameter-cylinder form $\theta$ satisfy the actual finite relative identity

\[
d\big(\Omega_1\cdots\Omega_k H\big)
=\Omega_1\cdots\Omega_k\wedge\theta.
\tag{3}
\]

The full degree in all integrated point variables kills their derivative terms. The two nonzero primary slots are the graph base and the specified word cylinder. The other primary slots are algebraic zeros.

The cluster calculation in the base-transport note proves that every added outer boundary slot of (3) vanishes in the framed pairing. For a real-anchor cluster $C$ of $r$ source points, with $m_c(C)$ source denominators at that anchor and $b(C)$ chain edges crossing the cluster boundary, its logarithmic normal degree is

\[
2r-2m_c(C)+b(C)\geq1.
\tag{4}
\]

The strict inequality comes from connectivity to the fixed nonreal target. Infinity is the same calculation after real Möbius inversion. Interior collision clusters have positive normal volume degree. The full auxiliary model of $H$ is regular logarithmic, including its previously nonzero order-zero cylinder transition; it consumes none of the positive cut-kernel factor. The explicit double-infinity and moving-real-diagonal charts are in [zigzag-double-infinity.md](zigzag-double-infinity.md).

Thus (3) replaces the base in (2) by its canonical word numerator $g_{\varnothing}$ on the **total** diagram. No generic-fiber substitution is made.

## Contraction invariant

Let $g_j$ denote the finite word numerator for the prefix $a_1\cdots a_j$, with the empty prefix giving the canonical triangle. The arithmetic input is

\[
-\partial_z\partial_qg_j(z,q)
=\frac{g_{j-1}(z,q)}{(z-a_j)(q-a_j)},
\tag{5}
\]

together with formal single-valuedness, antisymmetry and the regular-singular puncture normalization. These are finite coefficient identities in the word realizations; their motivic arithmetic input is recorded in [zigzag-motivic-coefficient.md](zigzag-motivic-coefficient.md).

The exact prefix match is recorded in [zigzag-assembly-input.md](zigzag-assembly-input.md). For a target loop number $n$, set $k=n-2$, $\epsilon=n\bmod2$, $a_j=\epsilon+j-1\bmod2$, $w_j=a_1\cdots a_j$, and $v_j=\widetilde w_j01w_j$. Use the same coefficient family throughout: $S$ for $\epsilon=0$ and $\widehat S$ for $\epsilon=1$. Then $g_j=(-1)^j(F_{v_j}^{\epsilon}-F_{\widetilde v_j}^{\epsilon})$. The families agree at the common base, and $v_j=a_jv_{j-1}a_j$ gives (5) directly. There is no alternating change of coefficient family between prefixes. All needed prefixes have the formal single-valuedness, antisymmetry and positive puncture behavior required by the moving contraction.

After $j$ contractions, the induction object is the actual remaining chain integral

\[
\left(-\frac1{\mathbb L^{\mathfrak m}}\right)^{k-j}
\left[\int_{\mathbb H^{k-j}}
\Omega_{j+1}\cdots\Omega_k\,
g_j(z_j,q_j)\right]^{\mathfrak m},
\tag{6}
\]

including its finite coefficient system, auxiliary paths, twisted Betti chain and inherited boundary slots. It is not merely the value of that expression in each generic fiber.

For the next contraction, let $v$ represent $g_{j+1}$, put $(w,q)=(z_j,q_j)$ and $(z,s)=(z_{j+1},q_{j+1})$, and use

\[
\widetilde\eta_D=
K(w,q;z,s)\nabla_qv\,dq
+v\,d\log\frac{w-s}{w-z}.
\tag{7}
\]

Wedging (7) with the remaining outer top form gives the total identity

\[
\nabla\big(\Omega_{j+2}\cdots\Omega_k
\wedge\widetilde\eta_D\big)
=\Omega_{j+2}\cdots\Omega_k\,
K(w,q;z,s)\nabla_w\nabla_qv\,dw\wedge dq.
\tag{8}
\]

At $w=z$, write $w=z+\rho u$, $q=s+\rho/u$. The only surviving central-circle form is $-v(z,s)du/u$. The negative hole orientation gives the boundary slot

\[
+\mathbb L^{\mathfrak m}\,
\Omega_{j+2}\cdots\Omega_k\,g_{j+1}(z,s).
\tag{9}
\]

This is the actual diagonal pullback and normal Tate-circle map, with multiplicity one. Combining its sign with (5) cancels exactly one factor $-1/\mathbb L^{\mathfrak m}$ in (6).

The same remaining-chain invariant controls every additional face. An interior cluster containing the central pair and $r-2$ further points has positive degree $2(r-2)$ unless $r=2$, which is precisely the retained face (9). Anchored and infinity clusters have a positive crossing-kernel factor; the total logarithmic primitive in (7) does not remove it. Unrelated clusters use the base-transport cut-degree calculation. A two-point cluster involving $w$ and a nonadjacent source has no Green pole and has positive normal degree. The fixed puncture slots are the zero slots of the coefficient Green theorem. The central face is consequently the only new nonzero slot, and it is itself of the form (6).

Equations (6)–(9), with the stated common cluster model, are the induction invariant and its cochain homotopy. Iterating them $k$ times identifies (2) with $g_k(Z,\overline Z)$. The algebraic formulas remain parameterized by $Z,\overline Z$ on the open external-point locus; every compact subset of its upper-half-plane real slice uses the same boundary calculation.

## First new family

For $a_1a_2=01$, the result identifies the canonical family $f_{201}$ with the finite Brown–Schnetz word expression. With $w=01$, one has

\[
v=\widetilde w\,01\,w=100101,
\qquad\widetilde v=101001,
\]

\[
\boxed{
f_{201}^{\mathrm{can},\mathfrak m}(z,q)
=\frac{F_{100101}^{\mathfrak m}(z,q)
-F_{101001}^{\mathfrak m}(z,q)}{z-q}.}
\tag{10}
\]

The first prefix is the previously identified $f_{20}=F_2$. Thus this calculation carries that actual first-append comparison through a moving further append; it adds the specific total map absent from the earlier fixed-fiber argument.

For each longer alternating prefix the same construction gives the corresponding finite family expression, subject to the formal numerator inputs in (5). No numerical PDE uniqueness theorem is used in this induction.

## Endpoint assembly still to record

The independent [collision diagram](zigzag-collision-route.md) identifies the canonical graph's positive tangential specialization with the desired zigzag amplitude. The [source coefficient calculation](zigzag-source.md) supplies the candidate endpoint

\[
c_n\zeta^{\mathfrak m}(2n-3),
\qquad
c_n=4\frac{(2n-2)!}{n!(n-1)!}
\left(1-\frac{1-(-1)^n}{2^{2n-3}}\right).
\tag{11}
\]

To conclude the canonical amplitude equality from the new induction, retain (3) and every instance of (8) as morphisms/homotopies of the actual geometric realization family over an algebraic punctured external-parameter curve, then apply its tangential nearby-cycle functor. In particular, the section $g_k/(z-q)$ uses its first normal jet at the collision; specializing only the vanishing numerator would lose the desired frame. The comparison must preserve that section and the positive Betti nearby class, or identify their images in the minimal Betti-visible quotient. An equality of numerical functions or separately chosen fiber periods is insufficient.

The new finite-chain maps are explicit candidates for exactly this functorial specialization, and the graph-side positive collision exponents and word-side first-jet coefficient are already recorded. A full written match of those objects is the remaining assembly item at this batch boundary. For $Z_5$, the coefficient target is $441\zeta^{\mathfrak m}(7)/8$; it is not asserted here as an established canonical amplitude value.

The exact endpoint distinction is now recorded in [zigzag-specialization-assembly.md](zigzag-specialization-assembly.md). A specified family-period diagram over the punctured curve $Z=it$, $\overline Z=-it$ specializes functorially, so after that diagram is constructed no second independent comparison of its graph and word vertical components is necessary. The remaining item is to record the common resolutions, coefficient gluing and homotopies over that curve, including the section $g_k/(Z-\overline Z)$. Rational target dependence and separate fixed-target diagrams alone are not being taken as that construction.

The full coaction conjecture for all primitive $\varphi^4$ amplitudes remains open independently of this finite-family advance.

## Evidence

The new rational identities supporting the contraction are checked by [zigzag-moving-green.py](zigzag-moving-green.py), whose [output](zigzag-moving-green.json) has ten passing checks. The explicit joint infinity charts are checked by [zigzag-double-infinity.py](zigzag-double-infinity.py), whose [output](zigzag-double-infinity.json) has eleven passing checks. The relative induction and its scope are the derivation above and the two linked construction notes, not consequences of symbolic testing alone.
