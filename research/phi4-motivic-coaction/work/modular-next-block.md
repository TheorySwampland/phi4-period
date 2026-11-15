# Fifth-edge transport of the modular framing

Status: the full three-sector framing is carried through the fifth ordered edge as a finite length-at-most-three iterated-integral model. An explicit triangular system has rank at most twelve along this edge. A naive sixth-edge alphabet obstruction is identified and shown to cancel at the relevant word level; the generic sixth-edge transport remains unfinished.

The subsequent [sixth-edge calculation](modular-sixth-transport.md) closes the complete grouped variation, including all initial lower-length terms, in a 27-state integrated presentation with 17 affine factors. It retains the inherited graph endpoint separately from the normalized tangential word endpoint. That later note supersedes the alphabet-only diagnostic here; it does not supply the full constant coaction orbit.

Prepared 2026-11-15 after rereading `ENTRY.md`, `STATUS.md` and [the first-block certificate](modular-simplex-route.md). The retained forest monomials were reused; no spanning-tree enumeration was repeated.

## Full fibre after four edges

Continue with

$$
m=q+r,\qquad D=ak_0=mp_0+qr.
$$

The three fixed-square integrals in the preceding note can be represented as

$$
\frac{B_p}{qr},\qquad \frac{B_q}{qm},\qquad\frac{B_r}{rm},
\tag{1}
$$

where

$$
\begin{aligned}
B_p={}&\log\frac qm\log\frac rm
-\operatorname{Li}_2\!\left(\frac{mp_0}{D}\right)
+\operatorname{Li}_2\!\left(\frac{qp_0}{D}\right)
+\operatorname{Li}_2\!\left(\frac{rp_0}{D}\right),\\
B_q={}&-\operatorname{Li}_2(-q^2/D),\\
B_r={}&-\operatorname{Li}_2(-r^2/D).
\end{aligned}
\tag{2}
$$

The p-sector identity is derived by an explicit rational interval substitution in [modular-p-sector.md](modular-p-sector.md). It retains the grouped Kummer path, and then uses standard iterated-integral path and shuffle relations. The q- and r-sector expressions are the defining dilogarithm integrals of their already constructed fixed squares. These formulas represent the actual relative fibres; they do not substitute unknown numerical evaluations for canonical graph framings.

## Eight affine letters

Let $s=\alpha_5$, the parameter of edge $27$. Every member of

$$
\mathcal L=\{a,k_0,p_0,q,r,m,p_0+q,p_0+r\}
\tag{3}
$$

is affine in $s$. Write $\ell(s)=\ell_1s+\ell_0$. The sparse coefficient lists are in [modular-next-block.json](modular-next-block.json). Their values with every other core parameter set to one are:

| Letter | $\ell_0$ | $\ell_1$ |
| --- | --- | --- |
| $a$ | 184 | 101 |
| $k_0$ | 94 | 196 |
| $p_0$ | 23 | 122 |
| $q$ | 132 | 48 |
| $r$ | 92 | 82 |
| $m$ | 224 | 130 |
| $p_0+q$ | 155 | 170 |
| $p_0+r$ | 115 | 204 |

Each coefficient polynomial has nonnegative coefficients and a nonempty support. Hence all $\ell_0,\ell_1$ are strictly positive on the remaining positive core cell.

The identities

$$
\begin{aligned}
1-\frac{mp_0}{D}&=\frac{qr}{D},&
1-\frac{qp_0}{D}&=\frac{r(p_0+q)}{D},&
1-\frac{rp_0}{D}&=\frac{q(p_0+r)}{D},\\
1+\frac{q^2}{D}&=\frac{m(p_0+q)}{D},&
1+\frac{r^2}{D}&=\frac{m(p_0+r)}{D}
\end{aligned}
\tag{4}
$$

show that the derivatives of all three $B_j$ use only rational logarithmic forms in (3). No quadratic root is required for the fifth-edge model.

For later formulas, record each term as $\epsilon\log H\,d\log F$:

| Sector | $\epsilon$ | $H$ | $F$ |
| --- | --- | --- | --- |
| $p$ | $+1$ | $r/m$ | $q/m$ |
| $p$ | $+1$ | $q/m$ | $r/m$ |
| $p$ | $+1$ | $qr/D$ | $mp_0/D$ |
| $p$ | $-1$ | $r(p_0+q)/D$ | $qp_0/D$ |
| $p$ | $-1$ | $q(p_0+r)/D$ | $rp_0/D$ |
| $q$ | $+1$ | $m(p_0+q)/D$ | $q^2/D$ |
| $r$ | $+1$ | $m(p_0+r)/D$ | $r^2/D$ |

Thus $dB_j$ is the sum of its rows. This keeps the rational prefactor separate; for example $d(B_p/(qr))=dB_p/(qr)-(B_p/(qr))d\log(qr)$.

## Compact fifth-edge path

Use the rational coordinate

$$
\tau=\frac{s}{1+s},\qquad 0\leq\tau\leq1,
$$

and define

$$
\bar\ell(\tau)=\ell_0(1-\tau)+\ell_1\tau.
$$

Then $\ell(s)=\bar\ell(\tau)/(1-\tau)$. Every $H,F$ in the table is a balanced monomial ratio of the letters, so it is obtained simply by replacing each letter by its barred version. All these ratios are positive and finite on the closed interval for a fixed positive point of the remaining core. Their logarithms use the real branch, with no tangential endpoint prescription.

The three rational outer forms become

$$
C_p=\frac{d\tau}{\bar q\bar r},\qquad
C_q=\frac{d\tau}{\bar q\bar m},\qquad
C_r=\frac{d\tau}{\bar r\bar m}.
\tag{5}
$$

They are also regular on the closed positive interval. Keeping them in this form avoids division by a resultant and remains valid if two affine roots coincide away from the integration path.

Define iterated integrals by the order convention

$$
I(\omega_1,\ldots,\omega_n)
=\int_{0<t_1<\cdots<t_n<1}
\omega_1(t_1)\cdots\omega_n(t_n).
$$

The complete fifth-edge fibre of sector $j$ is exactly

$$
\boxed{
\mathcal F_j
=B_j(0)I(C_j)
+\sum_{(\epsilon,H,F)\in j}\epsilon\left[
\log H(0)I(d\log F,C_j)
+I(d\log H,d\log F,C_j)
\right].}
\tag{6}
$$

Indeed, integrate $dB_j=\sum\epsilon\log H\,d\log F$ from 0 to $\tau$, expand $\log H(\tau)=\log H(0)+\int_0^\tau d\log H$, and then integrate against $C_j$. The resulting finite simplex decomposition gives (6). At the realization level this is the ordinary path-composition/Stokes identity for the already specified dilogarithm fibres, followed by finite subdivision of the iterated-integration domain. All arguments stay on nonsingular real paths. The initial values $B_j(0)$ retain their length-two relative framing; they are not replaced by bare rational numbers.

Let $\Omega_5$ denote the gauge-fixed measure in the remaining parameters $\alpha_6,\ldots,\alpha_{15}$. The transported canonical amplitude is therefore the core pairing with the grouped fibre

$$
I_{G_8}^{\mathfrak m}
=\left[\int_{\alpha_6,\ldots,\alpha_{15}>0}
\Omega_5\,(\mathcal F_p+\mathcal F_q+\mathcal F_r)\right]^{\mathfrak m},
\tag{7}
$$

where the bracket means the explicit relative iterated-integral construction (6), not an appeal to numerical period injectivity. Individual summands after expanding (6) need not be integrable over every core boundary separately. They must be retained as the grouped relative object inherited from the convergent fixed-square model.

Thus one more graph variable has been moved into a controlled unipotent fibre. The remaining graph core has eleven edges. This is a reduction of the base dimension, not a claim that the entire integration chain has become three-dimensional.

## Explicit relative system

Choose $m$ as reference letter. The seven logarithms

$$
L_\ell=\log(\bar\ell/\bar m),\qquad\ell\in\mathcal L\setminus\{m\},
$$

together with $1$, the three functions $B_p,B_q,B_r$, and an accumulated function $Y$ form a triangular differential system along $\tau$:

$$
\begin{aligned}
dL_\ell&=d\log(\bar\ell/\bar m),\\
dB_j&=\sum_{(\epsilon,H,F)\in j}
\epsilon\left(\sum_\ell h_\ell L_\ell\right)d\log F,\\
dY&=C_pB_p+C_qB_q+C_rB_r,\qquad Y(0)=0.
\end{aligned}
\tag{8}
$$

Here $H=\prod\bar\ell^{h_\ell}$ and $\sum h_\ell=0$, so the displayed linear expression is exactly $\log H$. The levels have sizes $1,7,3,1$, giving a rank bound of twelve and nilpotent length at most three. Its endpoint $Y(1)$ is the full fibre in (7).

This is a relative one-variable system, with coefficients and initial periods varying over the remaining core. It is not yet the complete Gauss–Manin system in every base variable, nor a computation of the $C_{0,0}$ coaction on the constant physical amplitude.

## Relation to the fifth denominator

Write $q=q_1s+q_0$, $r=r_1s+r_0$ and

$$
\rho=r_1q_0-q_1r_0.
$$

The bare denominator rule sends $D_4=rm$ to $D_5=\pm\rho$. On $\rho\ne0$, the outer forms can be normalized as

$$
\begin{aligned}
\rho C_p&=d\log(\bar r/\bar q),\\
\rho C_q&=d\log(\bar m/\bar q),\\
\rho C_r&=d\log(\bar r/\bar m).
\end{aligned}
\tag{9}
$$

This identifies exactly where $D_5$ appears in the retained framing: it is the normalization factor for the outer logarithmic form, while the endpoint dilogarithms and the length-two/three paths remain. Formula (6) does not divide by $\rho$, so no extra pole is introduced when the normalized description degenerates.

## Sixth-edge complexity control

Blindly taking every pairwise resultant of the eight letters is too large. With $s=\alpha_5,t=\alpha_6$ and $\alpha_7=\cdots=\alpha_{16}=1$, the letters are

$$
\begin{aligned}
a&=101s+101t+83,&
p_0&=101st+21s+20t+3,\\
q&=48s+84t+48,&
r&=82s+46t+46,\\
k_0&=130st+66s+64t+30,&m&=q+r.
\end{aligned}
$$

For example,

$$
\operatorname{Res}_s(a,k_0)
=-2(6565t^2+5496t+1224),
\tag{10}
$$

whose discriminant is $-7744896$. This exact specialization disproves generic splitting of this resultant over the rational parameter field: a polynomial square discriminant could not specialize to a negative rational number. But it is not an obstruction to the physical framed reduction, because this collision pair cancels in the grouped word expression.

To see the cancellation, work on $\rho\ne0$ only for the algebraic word calculation. Multiply the length-three part of (6) by $\rho$, insert (9), and expand the table's logarithmic exponent vectors. The resulting ordered-word combination has 50 nonzero words. At either adjacent position, compare a word with the word obtained by swapping those adjacent letters. The antisymmetric coefficients for the pair $(a,k_0)$ vanish exactly. Several other pairs which produce nonsplit specialized quadratics are likewise absent from this antisymmetric adjacency set.

The exact word list and adjacency sets are in [modular-next-block.json](modular-next-block.json). At the same fixed positive specialization, every pair remaining in those sets has a resultant that splits into linear factors in $t$. This latter statement is only a diagnostic specialization; it does not prove generic splitting or complete the sixth-edge transport. The exact cancellation does prove that the early quadratic in (10) cannot be treated as an obstruction merely because it appears in an unrestricted all-pairs alphabet.

The next efficient computation is therefore the generic compatible alphabet of the grouped system, including endpoint data and coefficient variation, rather than a full factorization of every pair of forest polynomials. It should carry (8) through $\alpha_6$ while preserving its grouped initial values. This route has not yet reached $D_{11}$.

## Reproducibility

[modular_next_block.py](modular_next_block.py) reads the retained forest monomials and records their source hash. It splits only affine coefficients, constructs the differential table and the 50-word combination, checks (9), and computes the explicitly labelled sixth-edge specialization. It does not repeat the old spanning-tree calculation or the $D_{11}$ algebra. Run `uv run research/phi4-motivic-coaction/work/modular_next_block.py`.

The new exact content is the p-fibre reduction, the common affine alphabet, the compact path and formula (6), the system (8), and the word cancellation. No numerical nonmembership statement, canonical non-Tate orbit, or solution of the full coaction conjecture is claimed.
