# Low-weight route

Date: 2026-11-15. The entry was reread in full. This batch uses the canonical tetrahedron certificate from [tetrahedron-route.md](tetrahedron-route.md), and treats the planar-duality construction in [duality-route.md](duality-route.md) as a candidate result without re-reviewing it.

## Outcome

The first concrete obstruction to obtaining the all-graph statement W₄=Q from Brown’s affine small-graph theorem already occurs at the three-edge banana. Its affine period space contains the canonical motivic period ζᵐ(2), while its ordinary graph-period space is Q. An explicit iterated residue detects this new class outside the image of the original projective relative motive.

This does not contradict the desired W₄ statement: the extra class belongs to the auxiliary affine enlargement. It identifies the exact extra component which a successful passage back to projective graph periods must eliminate. The stronger W₇=Q⊕Qζᵐ(3) also remains unproved by this route.

## Small core

Every loopless graph with at most eight edges is planar: a nonplanar graph has a K₃,₃ or K₅ minor, requiring at least nine or ten edges. Subdivision invariance from Tapušković, combined with the candidate planar-duality comparison, would supply parallel reduction for planar graph-period spaces, since a parallel operation is dual to a series operation.

The combinatorial endpoint is particularly small. A simple graph with minimum degree at least three and at most eight edges has at most five vertices. With four vertices its only possibility is K₄. With five vertices it has exactly eight edges and degree sequence (4,3,3,3,3); its complement is two disjoint edges, so it is the four-spoke wheel W₄. Fewer than four vertices are impossible. Thus the nontrivial simple reduced cores are K₄ and W₄.

This is a classification of cores, not yet of every framed graph-period space. Tadpoles and articulation joins require their own compatible reductions. More seriously, classification of the top relative period of each small graph does not classify all degrees of relative cohomology used when the faces of a large graph are glued.

The tetrahedron certificate now fixes one distinguished class of the K₄ core. It does not identify all relative periods of K₄, nor all lower-weight periods of the W₄ core. Those are separate, finite geometric questions.

## Affine banana class

Let B₃ be the graph of three parallel edges. Write α_I=∑_{i∈I}α_i. Every subset of at least two edges is motic. Brown’s affine model therefore removes the strict transforms of

\[
\alpha_{12}=0,\qquad\alpha_{13}=0,\qquad
\alpha_{23}=0,\qquad\alpha_{123}=0.
\]

Consider

\[
\omega=\frac{\Omega}{\alpha_{123}\alpha_{12}\alpha_{23}}.
\]

This is a homogeneous projective two-form. It is regular on the affine model: its displayed polar hyperplanes have been removed, and at each coordinate vertex at most one denominator factor vanishes to first order. The Jacobian of the point blowup cancels that possible exceptional pole. Its restriction to each one-dimensional relative boundary component vanishes by degree, so it defines a relative class.

Normalize α₁₂₃=1 and set x=α₁, t=α₁+α₂. Then Ω=dx∧dt and the positive simplex becomes 0≤x≤t≤1. Consequently

\[
\int_{\sigma_{B_3}}\omega
=\int_0^1\frac{dt}{t}\int_0^t\frac{dx}{1-x}
=\zeta(2).
\]

The coordinate change is algebraic and the final pair is the standard iterated-integral framing of ζᵐ(2). Hence this is a canonical equality of realization periods, not an inference from equality of numerical values:

\[
\zeta^{\mathfrak m}(2)\in W_4\mathcal{FP}^{\mathfrak m}_a(B_3).
\]

Brown’s §9.3 concludes that the ordinary three-edge banana graph periods are trivial. The candidate [banana reduction](banana-reduction.md) reaches the same graph-period conclusion, despite its separately recorded disagreement with Brown about the full motive. Therefore the affine enlargement is already strictly larger in the relevant weight at three edges. The two-edge affine models have only the trivial interval period, so this is minimal in edge count.

### Residue detection

The two polar hyperplanes α₁₂=0 and α₂₃=0 meet at

\[
p=[1:-1:1].
\]

This point lies outside both the original coordinate boundary and the banana graph hypersurface, since

\[
\Psi_{B_3}(p)
=(\alpha_1\alpha_2+\alpha_1\alpha_3+\alpha_2\alpha_3)(p)
=-1.
\]

On the chart α₁₂₃=1 put u=t and v=1−x. Near p,

\[
\omega=\frac{du}{u}\wedge\frac{dv}{v}.
\]

Its iterated residue at p is 1. Equivalently, its restriction to a local punctured normal-crossing neighbourhood has a nonzero Q(−2) component. A class from the original projective relative pair extends across p, which is neither a deleted graph point nor a relative boundary point. Such a class has zero iterated residue there. Thus this particular affine de Rham class cannot lie in the projective image.

This suggests a precise mechanism for further work. Use the localization/Gysin complex for the added affine hyperplanes and determine which combinations of affine descendant classes have zero added-divisor residues when they arise from a global projective graph class. The banana calculation supplies the smallest nonzero residue to track. Merely replacing each descendant by its ordinary period space discards this information.

## Non-affine obstruction

Brown’s use of NotesMot Proposition 10.7 requires Hʲ(D_I)=0 above the complex dimension of each stratum. The failure is explicit even for elementary graphs.

For the bouquet R₂ of two tadpoles, the graph hypersurface is entirely coordinate boundary and has empty strict transform. Thus its complement in the graph model is P¹, with

\[
H^2(\mathbb P^1)=\mathbb Q(-1),\qquad 2>\dim\mathbb P^1=1.
\]

For the three-tadpole bouquet R₃, the model is a smooth projective toric surface and has H⁴=Q(−2). The relative pair with full toric boundary has the same cohomology as compactly supported cohomology of (Gₘ)²:

\[
H^2(P^{R_3},D)=\mathbb Q(0),\qquad
H^3(P^{R_3},D)=\mathbb Q(-1)^{\oplus2},\qquad
H^4(P^{R_3},D)=\mathbb Q(-2).
\]

Here the first group is the ordinary graph motive used to define its period space. Its triviality does not remove the last two groups. The weight-four group is an explicit additional term that can enter a skeletal gluing calculation.

Even restricting to loopless connected motic graphs does not restore the needed vanishing. Under the candidate Cremona model, the four-edge banana complement is obtained by blowing up A³ at four points and then at the six strict coordinate lines. The lines become disjoint after the point blowups. The blowup formula gives

\[
H^2(P^{B_4}\setminus Y)=\mathbb Q(-1)^{\oplus10},\qquad
H^4(P^{B_4}\setminus Y)=\mathbb Q(-2)^{\oplus4}.
\]

Each codimension-three point contributes one summand in both degrees; each codimension-two affine line adds only to H². The H⁴ term is above the dimension three. This is the smallest loopless connected motic example: the bubble, triangle and three-edge banana do not have cohomology above their dimensions.

## Exact remaining calculation

Brown’s weight-skeleton theorem replaces a low-weight period of a large graph by a period on the union of bounded-dimensional faces. It does not replace that union automatically by the direct sum of each face’s top relative motive.

A cellular filtration of that union involves the full complexes of the pairs (face, boundary of face). The rose computation exhibits an actual Q(−2) term invisible in the list of ordinary graph-period spaces. Its incidence differential and its pairing with the canonical skeletal Betti class must be computed, or eliminated functorially, before a weight-four result follows. It is not enough to note that the rose’s ordinary graph period is rational.

There are consequently two concrete versions of the same next task:

* In the projective skeleton, control the weight-four higher-relative-cohomology terms, beginning with the R₃ Q(−2) class and the B₄ absolute H⁴ summands, together with the face incidence maps and canonical Betti class.
* In the affine model, compute the image of the projective relative complex through the added-divisor localization sequence. Prove that the explicit banana ζᵐ(2) residue and its analogues cannot survive in the projective image after descent from a large graph.

Neither general calculation has been completed here. A subsequent [six-face toric gluing](weight-four-kernel-route.md) computes one full incidence complex and its Betti-invisible weight-four line, leaving the framed quotient Q(0). It does not settle arbitrary graph-face assemblies. The canonical K₄ result supplies the necessary positive ζᵐ(3) generator for a potential weight-seven theorem, but does not itself resolve these weight-four obstructions.

## Residue-kernel formulation

Fix a graph G, write n=|E_G|−1, and let (U,D) be its original projective relative pair after deleting the graph hypersurface. Let L be the union of the additional divisors removed to define the affine model, taking a common resolution if needed. Set

\[
M=H^n(U,D),\qquad
A=H^n(U\setminus L,D\setminus L).
\]

Define relative cohomology with support by the localization triangle

\[
R\Gamma_L(U,D)\longrightarrow R\Gamma(U,D)
\longrightarrow R\Gamma(U\setminus L,D\setminus L)
\longrightarrow R\Gamma_L(U,D)[1].
\]

Its connecting morphism gives an exact sequence at A:

\[
M\xrightarrow{i}A\xrightarrow{\rho}
H^{n+1}_L(U,D),\qquad
\operatorname{im}i=\ker\rho.
\]

For one smooth added divisor meeting D normally, the last group identifies with Hⁿ⁻¹(L,D∩L)(−1). For a union, the target must retain the complete localization complex, including intersection strata and its differentials. A collection of point residues is a useful detection map, but is not automatically the full obstruction map ρ.

There is an additional distinction between a de Rham class and its simplex-framed period. Let

\[
j_A:A_{\mathrm{dR}}\longrightarrow\mathcal P^{\mathfrak m}_{\mathcal H},
\qquad v\longmapsto[A,v,\sigma_G]^{\mathfrak m},
\qquad N=\ker j_A.
\]

Here N is the de Rham realization of the maximal Betti-invisible subobject. The induced residue map on the actual affine graph-period representation is

\[
\bar\rho:A_{\mathrm{dR}}/N\longrightarrow
\rho(A_{\mathrm{dR}})/\rho(N).
\]

It is well defined and satisfies

\[
\ker\bar\rho
=\frac{\ker\rho+N}{N}
=j_A(\operatorname{im}i)
=\mathcal{FP}^{\mathfrak m}(G).
\]

The middle equality is read through the identification A_dR/N≅im(j_A). Its proof is elementary: ρ(v) lies in ρ(N) exactly when v−n lies in kerρ for some n∈N. The identification with graph periods uses preservation of the simplex Betti class under the affine restriction.

Thus the exact fixed-graph weight-four criterion is

\[
\ker\bigl(\bar\rho|_{W_4\mathcal{FP}^{\mathfrak m}_a(G)}\bigr)
=\mathbb Q\cdot1.
\]

Proving this for every graph would prove W₄ of the total ordinary graph-period space is Q. Strictness of morphisms for the weight filtration permits taking the indicated weight piece. Equivalently, the induced map from W₄ of the affine period space modulo Q·1 must be injective.

The quotient by ρ(N) is essential. A displayed representative with nonzero residue need not by that fact alone have a period outside the projective image: another representative differing by a Betti-invisible class could extend. In the banana example, the explicit residue detects failure of the displayed de Rham class to extend, while the independently known ordinary period space Q establishes nonmembership of its ζᵐ(2) period. The two statements should not be conflated.

### Finite weight-four reduction

Brown’s affine descendant theorem places every weight-four ordinary graph period in the span of affine periods of tensors H₁⊗⋯⊗Hᵣ satisfying

\[
\sum_i(|E_{H_i}|-1)\leq4.
\]

After omitting degree-zero unit factors this is a finite collection of graph types, with each individual graph having at most five edges. Let A₄ denote the sum of the corresponding weight-four affine period representations. It is a finite-dimensional ambient space. This does not yet define a residue map on A₄ whose kernel is the all-graph projective image.

The reason is specific: the affine face decomposition of a projective class of a large graph can involve classes on several small descendants whose added-divisor boundary terms cancel only after their embeddings into the large graph’s skeletal complex are taken into account. Testing each small graph’s own kernel independently does not calculate the kernel after that gluing. Both the incidence maps and the Betti-invisible quotient can change under the assembly.

A sufficient finite theorem would construct an incidence-compatible map

\[
R_4:A_4\longrightarrow B_4
\]

from the full localization complexes such that every weight-four projective graph period maps to zero, and prove ker(R₄)=Q·1. Equivalently, it would prove simultaneous-residue injectivity on A₄/Q·1 after all necessary face relations and Betti-invisible relations have been imposed. No such compatible finite map has been constructed in this batch. Its existence with the required compatibility is an additional mathematical task, not a consequence of the finite number of graph types.

No nonrational class with zero full, saturated residue has been exhibited in an actual projective graph-period space. Conversely, the one banana calculation does not exclude such a class in another small affine type or in a globally glued kernel. The R₃ Q(−2) term above records a concrete place where the missing derived incidence information lives; the banana ζᵐ(2) records a concrete nonrational affine direction that must be removed.

## Source

* Brown, [arXiv:1512.06409v3](https://arxiv.org/abs/1512.06409v3), [local source](../input/arxiv-1512.06409v3/source/CoactionPhysics22.tex): §5.4 for the removed affine hyperplanes; §8.2 for the skeleton and non-affine warning; §8.5 for affine descendant spanning; §9.3 for trivial three-edge graph periods; §9.5 for the proposed weight-seven statement.
* Brown, [*Notes on motivic periods*, Proposition 10.7](https://arxiv.org/html/1512.06410v3), for the exact stratum-vanishing hypothesis.
* Tapušković, [arXiv:2303.17534v1, §1.4 and §3](https://arxiv.org/html/2303.17534), for the motivic subdivision construction.
* The affine banana form, local residue, and toric cohomology calculations above are this exploration’s explicit deductions. The banana form and B₄ calculation were developed with the delegated graphical route. The candidate planar-duality input retains the status stated in its own note.
