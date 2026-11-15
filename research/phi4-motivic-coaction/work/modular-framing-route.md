# Modular framing route

Status: explicit reduced differential, residue, and positive-fibre transport obtained for the first modular graph. The [actual-simplex calculation](modular-simplex-route.md) handles the first four edges, and the [fifth-edge model](modular-next-block.md) retains the grouped framing as iterated integrals. The subsequent [sixth-edge system](modular-sixth-transport.md) has 27 states and 17 affine factors, with its original graph endpoint retained; independent canonical tangential endpoint comparison remains open. Five further ordered variables separate that system from this $D_{11}$ model. No full canonical orbit or counterexample is claimed.

Prepared 2026-11-15 after rereading `ENTRY.md` and `STATUS.md`. Existing cohomology results are used as inputs, without repeating their proofs.

## Concrete result

The known $P_{8,37}$ denominator-reduced form has an exact rational description as a Kummer interval over the complement of the K3 quartic. The scalar kernel, after one positive fibre integration, is

$$
\frac{da\wedge db\wedge dc}{J(a,b,c)}
\log\!\left(1+\frac{J(a,b,c)}{D(a,b,c)}\right),
\tag{1}
$$

up to orientation, where

$$
\begin{aligned}
J&=b(a+c)(ac+b)-a(b+c)(c+1),\\
D&=ac(b-1)\bigl[b(a+c)-c-1\bigr].
\end{aligned}
$$

The precise domain of this fibre calculation is $a>1,b>1,c>0$. Both $J$ and $D$ are positive there. Formula (1) keeps the logarithmic factor supplied by the positive interval. Near a generic point of $J=0$ with $D\ne0$, that factor cancels the apparent simple pole: $\log(1+J/D)/J\to1/D$. A logarithmic monodromy instead adds a multiple of $2\pi i/J$, whose residue is the K3 holomorphic two-form.

Thus the reduced differential supplies a concrete extension mechanism, not an equality of the physical amplitude with a pure K3 period. The calculation also pinpoints a missing Betti step: the residue used in the published absolute-cohomology reduction is taken around a divisor outside the positive fibre. A positive simplex cannot simply be replaced by that residue cycle.

## Source and graph

The versioned sources used here are Brown–Schnetz, [*A K3 in $\phi^4$*, 1006.4064v5](https://arxiv.org/abs/1006.4064v5), and Brown–Doryn, [*Framings for graph hypersurfaces*, 1301.3056v1](https://arxiv.org/abs/1301.3056v1). Modest full author-source copies and SHA-256 provenance are retained in [source/modular-provenance.json](source/modular-provenance.json).

Brown–Schnetz §6.2 specifies the ordered edges of $G_8$:

$$
34,14,13,12,27,25,58,78,89,59,49,47,35,36,67,69.
\tag{2}
$$

It identifies this nine-vertex, sixteen-edge graph with the decompletion of census $P_{8,37}$ at vertex 3 or 5. This route uses that explicit representative. The separately recorded [canonical completion comparison](position-space-route.md), awaiting review, can transport its amplitude to other decompletions; it does not supply the missing transport through denominator reduction.

The inputs from the papers are the reduction to $D_{11}$, the identification of the minimal resolution $Y$ of the quartic with a K3 surface of Picard rank 20, and Brown–Doryn's nonvanishing theorem for the $(13,11)$ Hodge-graded class of the absolute graph-complement differential. The present calculation starts from their explicit $D_{11}$ determinant and develops its differential and positive-fibre meaning.

## Exact reduced form

On the affine chart $\alpha_{16}=1$, set

$$
x=\alpha_{12},\quad y=\alpha_{13},\quad u=\alpha_{14},\quad z=\alpha_{15},
\qquad \gamma=(z+1)u+z.
$$

Choose the sign $F=-D_{11}$ that is positive on the positive orthant. Brown–Schnetz's four displayed minors, in the equation labelled `detequations`, give

$$
F=y^2z(\gamma+x+ux)
+x(\gamma+y)(\gamma+xy+x+ux+zy+uy).
\tag{3}
$$

Under the rational change of variables

$$
x_{\mathrm{old}}=\gamma x,\qquad
y_{\mathrm{old}}=\gamma y,
$$

the polynomial becomes $\gamma^3R$, while the top-form Jacobian contributes $\gamma^2$. Here

$$
R=r_1u+r_0,
$$

with

$$
\begin{aligned}
r_0&=(1+x)\bigl[x(1+y)+zy(x+y+xy)\bigr],\\
r_1&=x\bigl[1+(z+1)y\bigr](x+y+xy).
\end{aligned}
\tag{4}
$$

Consequently the actual pulled-back differential is

$$
\frac{dx_{\mathrm{old}}\wedge dy_{\mathrm{old}}\wedge du\wedge dz}{F}
=\frac{dx\wedge dy\wedge du\wedge dz}{\gamma R}.
\tag{5}
$$

The factor $\gamma$ must be retained in the differential, even though a point-counting reduction can separately discard or analyze its zero locus.

The resultant with respect to $u$ is

$$
P=(z+1)r_0-zr_1
\tag{6}
$$

and expands to

$$
\begin{aligned}
P={}&x+xz+x^2+x^2y+xy+xyz+xyz^2\\
&+y^2z+y^2z^2+xy^2z+xy^2z^2.
\end{aligned}
\tag{7}
$$

All coefficients are positive, so $P>0$ for $x,y,z>0$.

Taking the residue of (5) along $\gamma=0$ gives

$$
\operatorname{Res}_{\gamma=0}
\frac{dx\wedge dy\wedge du\wedge dz}{\gamma R}
=\frac{dx\wedge dy\wedge dz}{P},
\tag{8}
$$

up to the convention for ordering the residue factor. Indeed $u=-z/(z+1)$ and $\partial\gamma/\partial u=z+1$, so the denominator on the residue is exactly $(z+1)R|_{\gamma=0}=P$.

## Positive fibre and its relative class

For fixed $x,y,z>0$, all of $r_0,r_1,\gamma,R$ are positive on $u>0$. Define

$$
t=\frac{r_0\gamma}{zR},\qquad
L=\frac{(z+1)r_0}{zr_1}.
$$

Then

$$
\frac{dt}{t}=\frac{P\,du}{\gamma R},
\qquad t(0)=1,\qquad t(\infty)=L>1.
\tag{9}
$$

This is an invertible rational change of the fibre coordinate for $P\ne0$, not an appeal to an unspecified motivic integration rule. The positive interval maps to $[1,L]$. Over the base where all displayed denominators and $P$ are nonzero, it identifies the fibre framing with the relative Kummer object

$$
H^1\bigl(\mathbb G_m,\{1,L\}\bigr),
\quad [dt/t],\quad [1,L].
$$

In particular,

$$
\int_0^\infty\frac{du}{\gamma R}
=\frac{\log L}{P}.
\tag{10}
$$

This establishes an algebraic relative-family description of the positive fibre of the $D_{11}$ form. It does not establish convergence of an integral over the entire remaining positive base, nor does it identify such a base integral with the original graph period. No such global identification is used here.

Now set

$$
a=1+(z+1)y,\qquad b=1+x,\qquad c=z.
\tag{11}
$$

The exact identities are

$$
\begin{aligned}
(c+1)P\left(b-1,\frac{a-1}{c+1},c\right)&=J(a,b,c),\\
\frac{dx\wedge dy\wedge dz}{P}&=-\frac{da\wedge db\wedge dc}{J},\\
L&=1+\frac{J}{D}.
\end{aligned}
\tag{12}
$$

Equations (10)–(12) prove (1) with its stated orientation. On $a,b>1,c>0$, one has $b(a+c)-c-1>(a+c)-c-1=a-1>0$, proving $D>0$. Positivity of $J$ follows from (7) and (12).

## Explicit K3 residue

The quartic compactification is

$$
T=b(a+c)(ac+bd)-ad(b+c)(c+d),\qquad J=T|_{d=1}.
$$

On the smooth affine surface $J=0$, write

$$
J=A b^2+B b+C,
$$

where

$$
A=a+c,\qquad
B=a(ac+c^2-c-1),\qquad
C=-ac(c+1).
$$

With $w=2Ab+B$, the surface is birational on $A\ne0$ to

$$
w^2=\Delta(a,c),\qquad
\Delta=a^2(ac+c^2-c-1)^2+4ac(c+1)(a+c).
\tag{13}
$$

The holomorphic residue is, up to orientation,

$$
\omega_Y=\frac{da\wedge dc}{w}
=\frac{da\wedge dc}{\partial J/\partial b}.
\tag{14}
$$

The standard residue of the quartic form extends over the minimal resolution because the known singularities are du Val. Brown–Schnetz gives twenty rational divisor classes with intersection matrix $C_{\mathrm{NS}}$ of determinant $-7$. Using that matrix, the pure transcendental projection is explicitly

$$
q_T(v)=v-\sum_{i,j}(v\cdot\ell_i)
(C_{\mathrm{NS}}^{-1})_{ij}\,\ell_j.
\tag{15}
$$

Thus $T(Y)=\ker(v\mapsto(v\cdot\ell_i)_i)$ is a concrete rational rank-two Hodge realization, and $q_T(\omega_Y)=\omega_Y$. This supplies the pure target and its de Rham generator, rather than only an abstract rank criterion. The residue from the complement has target $T(Y)(-1)$; recovering the corresponding graph-weight twist requires the earlier reduction sequence.

There is also a sharp real-domain statement. For $a>1,c>0$,

$$
J(a,0,c)=-ac(c+1)<0,
\qquad J(a,1,c)=c(a-1)^2>0.
$$

Since the quadratic has negative constant term and positive leading coefficient, it has one negative and one positive root. The latter satisfies

$$
0<b_+(a,c)<1.
\tag{16}
$$

The positive parameter domain obtained from (11) has $b>1$ and therefore does not meet the K3 divisor. Similarly, the earlier residue divisor $\gamma=0$ sits at $u=-z/(z+1)<0$. A Leray tube about either divisor is a different Betti chain from the positive integration interval. The residue construction gives its dual map, but has not expressed the physical simplex as that tube.

## Literal source discrepancy

For this calculation, the full Brown–Schnetz polynomial (7) and substitution $y\mapsto y/(z+1)$ are needed. Brown–Doryn v1's display labelled `c43.5` omits the term $xy^2z^2$, and the following printed change of variables is incompatible with its stated quartic. Its displayed $\beta_2$ also suppresses the extra $\gamma$ factor which appears in the exact top-form pullback (5). These are localized formula discrepancies relevant to executing the reduction; the published nonvanishing theorem is used as an input and is not being independently re-audited.

The exact identities (3)–(14) are implemented in [modular_framing.py](modular_framing.py), with output in [modular-framing.json](modular-framing.json). Run `uv run research/phi4-motivic-coaction/work/modular_framing.py`. Its residuals are identically zero for the determinant rescaling, resultant, Kummer differential, quartic substitution, Jacobian, logarithm argument, quadratic model and endpoint identity. These are symbolic rational identities; the program does not test a canonical motivic orbit or a numerical nonmembership claim.

## Remaining framed map

The end of the construction is now explicit: a localized residue takes the reduced rational differential to (14), and (15) projects it to the rank-two transcendental realization. The positive-fibre version carries a relative Kummer interval and the logarithm in (1). Brown–Doryn's earlier denominator steps establish nonvanishing implications on specified absolute Hodge-graded pieces, using residues, localization and Mayer–Vietoris maps. They do not provide the transport of Brown's blown-up relative simplex through those steps.

The [first-four-edge transport](modular-simplex-route.md) supplies three convergent fixed-square models beginning with the actual canonical simplex. The [fifth-edge model](modular-next-block.md) turns their grouped framing into length-at-most-three paths with retained initial periods. The remaining task is to continue through six further reductions while preserving endpoint and exceptional-divisor data. Successive absolute residues have dual Leray-tube maps, whereas the physical Betti framing is a relative positive simplex. One must identify its relevant extension or boundary class and its pairing with the two-dimensional pure target. Substituting an absolute residue chain for that framing would discard precisely the distinguishing information.

No conclusion about the rank of the actual Betti-visible K3 component, the value of $P_{8,37}$, or membership of any conjugate in the all-loop span $V$ follows without that step. The new formulas provide a concrete local model for performing it: a rational Kummer family with explicitly identified collision divisor, tube residue, real domain and pure de Rham generator.
