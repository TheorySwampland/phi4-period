# Canonical product under a marked edge two-sum

Status: a complete argument for a restricted canonical motivic product identity, using standard resolution of singularities and functoriality of relative cohomology. The argument is newly recorded here and awaits independent review. It does not settle the full coaction conjecture.

Prepared 2026-11-15. The question was suggested by the graph-rigidity route; this note concentrates on the canonical framing and boundary issue.

## Result

Let $H_1,H_2$ be connected primitive logarithmically divergent graphs, and choose an edge $e_i$ of each. Identify the two endpoints of $e_1$ with those of $e_2$, then delete both selected edges. Denote the resulting graph by $G=H_1\mathbin{\oplus_2}H_2$. Then, for Brown's canonical relative-cohomology amplitudes,

$$
I_G^{\mathfrak m}=I_{H_1}^{\mathfrak m}I_{H_2}^{\mathfrak m}.
\tag{1}
$$

Here the two-sum is formed on otherwise disjoint graphs, with distinct endpoints for the chosen edges. Primitivity excludes bridges and tadpoles, so the polynomial coefficients used below are nonzero. The graph $G$ is again primitive logarithmically divergent. If the chosen edge has trivalent endpoints in each $H_i$, and both graphs have maximum degree four, then $G$ also has maximum degree four. Thus (1) is an actual product identity inside the target graph class for this marked family.

The equality is in the ring of $\mathcal H$-periods; it does not assume injectivity of the numerical period map, identification with MZVs, or a motivic version of a position-space completion identity.

## Relative-period lemma

The following statement supplies the boundary argument needed for (1).

Let $X_1,X_2$ be smooth algebraic varieties over $\mathbb Q$ of the same dimension $n$, each equipped with a relative boundary $D_i$, a regular algebraic top form $\omega_i$, and a compact oriented semialgebraic integration chain $\Sigma_i\subset X_i(\mathbb R)$ with boundary in $D_i$. Assume the relative de Rham framings are the global-form framings. Suppose there are dense Zariski opens $U_i\subset X_i\setminus D_i$ and an algebraic isomorphism

$$
f:U_1\longrightarrow U_2
$$

which restricts to an orientation-preserving diffeomorphism between the interiors of the two chains and satisfies $f^*\omega_2=\omega_1$. Assume each chain is the closure of its interior. Then their framed realization periods are equal.

The isomorphism need only exist on dense opens. It is not necessary that the original rational map extend to a morphism of Brown's graph pairs.

### Boundary enlargement

First suppose $D\subset T$ are unions of components of a normal crossing divisor on a smooth $n$-fold $X$. A regular top form defines the relative cocycle $(\omega,0,\ldots)$ for both pairs: its restriction to every lower-dimensional intersection stratum is zero. The natural morphism

$$
H^n(X,T)\longrightarrow H^n(X,D)
$$

sends the former cocycle to the latter. Dually, the same chain defines its image in $H_n(X,T)$. The defining functoriality relation for motivic matrix coefficients consequently gives

$$
[H^n(X,D),[\Sigma],[\omega]]^{\mathfrak m}
=
[H^n(X,T),[\Sigma],[\omega]]^{\mathfrak m}.
\tag{2}
$$

One may arrange this normal crossing condition by log resolution. Indeed, set $T=X\setminus U$ for the open used in the lemma, include $D$, and resolve this boundary outside $U$. The pullback of $\omega$ stays regular. The closure of the lifted chain interior is compact, and its boundary maps into the original boundary $D$ because the interior lies in $U$. It therefore defines a relative cycle for the reduced inverse image of $D$. The proper morphism to $X$ sends this cycle to the original one and sends its de Rham framing to the pullback framing, so ordinary pair functoriality preserves the original motivic period. Both the inverse image of $D$ and the full resolved boundary are now normal crossing divisors, and (2) applies. This avoids assigning an unspecified relative lift across a singular added divisor.

### Common resolution

After this preparation, write again $X_i,D_i,T_i$ for the resolved spaces, with $T_i=X_i\setminus U_i$ and $D_i\subset T_i$. Replace the relative boundary by $T_i$ using (2).

Choose projective compactifications and resolve the closure of the graph of $f$, with centers outside the common open $U=U_1\cong U_2$. Let $\overline Z$ be the resulting smooth common model, with projections $p_i$ to the two compactifications. Set

$$
Z=p_1^{-1}(X_1)\cap p_2^{-1}(X_2),
\qquad T=Z\setminus U.
$$

Further resolve $T$ outside $U$ if needed. Then $p_i^{-1}(U_i)=U$, so $p_i(T)\subset T_i$. Consequently the projections are genuine morphisms of pairs

$$
(Z,T)\longrightarrow(X_i,T_i).
$$

Let $\Gamma$ be the closure in $\overline Z(\mathbb R)$ of the common positive chain interior. It is compact. Under either projection its image lies in the corresponding compact chain $\Sigma_i$, because that chain is closed and contains the image of the interior. Hence $\Gamma\subset Z$: it cannot acquire a point over a polar divisor removed from either $X_i$.

Compatible semialgebraic triangulation makes $\Gamma$ an oriented relative $n$-cycle whose frontier is contained in $T$. Each projection is a diffeomorphism on the interiors, with degree one and the prescribed orientation. Thus

$$
(p_i)_*[\Gamma]=[\Sigma_i]\quad\text{in }H_n(X_i,T_i).
$$

The pullbacks $p_i^*\omega_i$ are regular on $Z$ and agree on its dense open $U$, hence agree globally. Their global-form relative cocycles therefore agree in $H^n(Z,T)$. Applying the matrix-coefficient functoriality relation to the two morphisms of pairs proves the lemma.

This proof is stronger than an assertion that two numerical integrals agree. It exhibits a common realization object and the maps carrying both framings. The critical boundary steps are enlargement with a specified relative top-form cocycle, and compactness of the lifted chain away from both polar sets.

## Application to the graph product

Write $h_i=h(H_i)$ and $N_i=2h_i$, and put

$$
\Psi_{H_i}=s_iA_i+B_i,
\qquad s_i=\alpha_{e_i}.
$$

Here $A_i,B_i$ depend only on the remaining $m_i=N_i-1=2h_i-1$ edge parameters. They are homogeneous of degree $h_i-1$ and $h_i$ respectively. They are strictly positive on positive parameters.

Normalize the sum of those remaining parameters to one, obtaining simplex coordinates $x$ for side 1 and $y$ for side 2. Denote the oriented simplex volume forms by $\eta_1,\eta_2$. In these rational projective gauges,

$$
\omega_{H_i}=\frac{\eta_i\wedge ds_i}{(s_iA_i+B_i)^2},
$$

with a consistent choice of orientation. The elementary rational substitution

$$
u_i=\frac{s_iA_i}{s_iA_i+B_i}
\quad\Longleftrightarrow\quad
s_i=\frac{B_i u_i}{A_i(1-u_i)}
$$

maps $s_i\in(0,\infty)$ to $u_i\in(0,1)$. In the top form, derivatives of $A_i,B_i$ wedge to zero against $\eta_i$, so

$$
\omega_{H_i}=\frac{\eta_i\wedge du_i}{A_iB_i}.
\tag{3}
$$

For the two-sum graph, use edge coordinates $(tx,y)$ with $t>0$. Its polynomial is

$$
\Psi_G(tx,y)
=t^{h_1-1}\big(A_1B_2+tB_1A_2\big).
$$

The projective volume form contributes $t^{m_1-1}=t^{2h_1-2}$, cancelling the same power from $\Psi_G^2$. Thus, up to the fixed consistent orientation,

$$
\omega_G
=\frac{\eta_1\wedge\eta_2\wedge dt}
{(A_1B_2+tB_1A_2)^2}.
$$

Set

$$
u=\frac{tB_1A_2}{A_1B_2+tB_1A_2}.
$$

The same top-form calculation gives

$$
\omega_G
=\frac{\eta_1\wedge\eta_2\wedge du}
{A_1B_1A_2B_2}.
\tag{4}
$$

The graph $G$ has $N_1+N_2-2$ edges, so its projective integration dimension is one less than the dimension for $H_1\times H_2$. Append a unit interval $v\in[0,1]$ to $G$. Compare (3) for both factors with (4) times $dv$, taking $u_1=u$ and $u_2=v$. This gives a birational map over $\mathbb Q$ between the two spaces of the same dimension, preserving the oriented top forms. Explicitly,

$$
s_1=\frac{tB_1^2A_2}{A_1^2B_2},
\qquad
s_2=\frac{B_2v}{A_2(1-v)}.
$$

Its inverse is rational, and positivity gives a bijection of the entire positive interiors. All gauges and denominators are nonzero there. They therefore define dense Zariski opens meeting the hypotheses of the relative-period lemma.

Take $X_1$ to be Brown's graph-hypersurface complement for $G$ times $\mathbb A^1_v$, with relative boundary given by the graph boundary and $v=0,1$. Take $X_2$ to be the product of Brown's corresponding complements for $H_1,H_2$, with product relative boundary. The original forms are regular on these spaces by the primitive convergence criterion, and Brown's lifted simplices are compact and avoid the strict graph hypersurfaces. Hence the lemma applies to the actual canonical framings.

Finally,

$$
[H^1(\mathbb A^1,\{0,1\}),[0,1],[dv]]^{\mathfrak m}=1.
$$

For example, the relative class is the connecting class of the endpoint function with difference one, and $H^1(\mathbb A^1,\{0,1\})\cong\mathbb Q(0)$. Künneth functoriality identifies the framed period on each product with the product of its framed periods. Cancelling the interval factor yields (1). There is no passage from equality of numerical periods to equality of motivic periods.

## Graph condition

For completeness, the two-sum has

$$
N_G=N_1+N_2-2=2(h_1+h_2-1)=2h_G.
$$

Let $F=F_1\cup F_2$ be a nonempty proper edge subgraph of $G$, with $F_i\subset E(H_i)\setminus\{e_i\}$. Put $q_i=|F_i|-2h(F_i)$. If $F_i\ne\varnothing$, primitivity of $H_i$ gives $q_i\geq1$. The cycle rank satisfies

$$
h_G(F)=h(F_1)+h(F_2)+\varepsilon,
$$

where $\varepsilon=1$ exactly when both $F_i$ connect the two marked endpoints, and is zero otherwise.

If $\varepsilon=0$, then $|F|-2h_G(F)=q_1+q_2>0$. If $\varepsilon=1$, both sides are nonempty. Whenever $F_i$ is not the whole remaining edge set, $F_i\cup\{e_i\}$ is a proper subgraph of $H_i$ with one additional cycle, so primitivity gives $q_i\geq2$. For the whole remaining edge set $q_i=1$. Since $F$ is proper, at least one side is not whole, giving $q_1+q_2\geq3$. Hence $|F|-2h_G(F)=q_1+q_2-2>0$. This proves primitivity.

At an identified endpoint the new degree is $\deg_{H_1}(v_1)+\deg_{H_2}(v_2)-2$. Trivalent endpoints therefore become four-valent. The rest of the degrees do not change.

## Consequence for a marked family

Call a graph doubly marked if it has two vertex-disjoint edges whose endpoints are trivalent. Given two such graphs, use one marked edge from each for the two-sum. Their unused marked edges remain vertex-disjoint and trivalent in the result. Thus doubly marked primitive $\phi^4$ graphs are closed under this product construction.

Both the tetrahedron $K_4$ and the four-spoke wheel $W_4$ have two vertex-disjoint admissible edges. Iterating (1) therefore realizes every nonconstant monomial

$$
(I_{K_4}^{\mathfrak m})^a(I_{W_4}^{\mathfrak m})^b,
\qquad a,b\geq0,\ a+b>0,
$$

as the canonical amplitude of a primitive $\phi^4$ graph. The constant monomial is supplied by the one-loop double-edge graph. Consequently

$$
\mathbb Q[I_{K_4}^{\mathfrak m},I_{W_4}^{\mathfrak m}]\subseteq V.
$$

This is an inclusion of the polynomially generated subalgebra; algebraic independence of the two generators is neither claimed nor needed. The product argument itself does not evaluate either generator. Subsequent [tetrahedron](tetrahedron-route.md) and [wheel](wheel-four-route.md) certificates identify $I_{K_4}^{\mathfrak m}=6\zeta^{\mathfrak m}(3)$ and $I_{W_4}^{\mathfrak m}=20\zeta^{\mathfrak m}(5)$, giving a full-coaction-stable subalgebra inside $V$. These new derivations await review.

The construction does not apply directly to $K_{3,4}$, whose trivalent vertices form an independent set. This graph is the decompletion of $P_{6,4}$, not $P_{6,3}$. A subsequent source-based construction in [the marked product route](marked-product-route.md) supplies an eligible edge for a fixed $P_{6,3}$ decompletion and therefore realizes the $P_3P_{6,3}$ product occurring in [the finite MZV certificate](period-route.md). Canonical MZV evaluation remains a separate requirement.

Nor does (1) alone reduce the global coaction conjecture to a class of indecomposable graphs. Conjugates of the factors may involve amplitudes without admissible marks, and closure of products of those amplitudes inside $V$ is not established here. A reduction of that kind would require a suitable stable marked family or a broader product-span theorem.

## Source and proof status

The canonical graph objects, regular global forms, compact lifted simplex and matrix-coefficient functoriality used here are those of Brown, [*Feynman amplitudes and cosmic Galois group*](https://arxiv.org/abs/1512.06409v3), §§6–7 and 9.1; see the [local source](../input/arxiv-1512.06409v3/source/CoactionPhysics22.tex), especially `defnmotG`, `thmsigmaGavoidsY`, `defnsigmaGclass`, and the definition of motivic amplitude. General realization-period functoriality is developed in Brown, [*Notes on motivic periods*](https://arxiv.org/abs/1512.06410), §§2 and 10.

The exact birational substitution and the relative-period lemma above form the proof of this restricted product result. Standard characteristic-zero log resolution and semialgebraic triangulation are used as established tools. No novelty claim is made for the identity; a dedicated literature comparison and independent review have not been performed. The result is substantially narrower than the original coaction proposition, which remains unresolved in this route.
