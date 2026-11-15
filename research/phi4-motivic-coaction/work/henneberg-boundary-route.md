# Henneberg boundary diagram

Date: 2026-11-15. The entry and current status were reread before this batch.

This calculation resolves an actual positive boundary of the Henneberg pencil and constructs the coupling between its three sectors. The exceptional relative fiber is the unit motive. Its first normal coefficient matches the physical density of the smaller parent graph. This local match does not make the parent amplitude a coaction coefficient: the normal direction and global relative boundary maps must be retained.

## Terminal edge

Use the notation of [Henneberg coefficient mechanism](henneberg-coaction-route.md). Suppose that the core \(K\) contains the edge \(ac\), with parameter \(u\), and choose the projective gauge on another core edge. The other edge parameters are spectators.

The forest definitions and contraction-deletion imply the exact expansions

\[
\begin{aligned}
p&=uP,&r&=uR,&C&=uQ_0,\\
q&=Q_0+uQ_1,&A&=A_0+uA_1,&A_0&=P+R.
\end{aligned} \tag{1}
\]

All displayed coefficients are independent of \(u\). A forest separating \(a\) from \(c\) must omit the edge \(ac\), giving the factors in \(p,r,C\). Contracting \(ac\) gives \(q|_{u=0}=C/u=Q_0\). Finally, identifying \(a,c\) makes \(ac\) a loop, so \(p+r=\Psi_{K/(a=c)}=u\Psi_{K/ac}=uA_0\).

The next coefficient in \(AC=pq+pr+qr\) gives

\[
A_1Q_0=(P+R)Q_1+PR. \tag{2}
\]

On the positive interior of this edge face, \(A_0,Q_0,P,R\) are positive. The calculation below is made on an open part of the face where they are units; intersections with further faces require additional charts.

The three fixed-interval forms, with the spectator measure suppressed, are

\[
\kappa_i=\frac{i\,du\wedge ds_i}{A(AC+s_i i^2)},
\qquad 0\leq s_i\leq1,\quad i=p,q,r.
\tag{3}
\]

The \(p,r\) intervals collapse in the original moving-boundary description, while the \(q\)-interval develops an escaping endpoint:

\[
R_p=1+O(u),\qquad R_r=1+O(u),\qquad
R_q\sim \frac{Q_0}{uA_0}.
\]

## Blowup chart

The \(q\)-sector has its corner at \(u=s_q=0\):

\[
\kappa_q=
\frac{q\,du\wedge ds_q}
{A(uAQ_0+s_qq^2)}.
\]

Blow up this corner. The usual charts are:

| Chart | Pulled-back form |
| --- | --- |
| \(s_q=ut\) | \(\displaystyle \frac{q\,du\wedge dt}{A(AQ_0+tq^2)}\) |
| \(u=s_qv\) | \(\displaystyle \frac{q\,dv\wedge ds_q}{A(vAQ_0+q^2)}\) |

Both are regular along the exceptional divisor away from the strict transform of the polar hypersurface. On the exceptional \(\mathbb P^1_t\), that transform is the single point

\[
t_*=-A_0/Q_0.
\]

The strict transforms of the two original boundary faces meet the exceptional divisor at \(t=0,\infty\).

For the positive chart it is useful to write the blowup in an exact rational normal form. Set

\[
B(u)=\frac{q(u)^2}{A(u)Q_0},\qquad
\rho=u+s_qB(u),\qquad
z=\frac{s_qB(u)}{\rho}.
\tag{4}
\]

Its inverse is

\[
u=\rho(1-z),\qquad s_q=\frac{\rho z}{B(\rho(1-z))}.
\]

The Jacobian is

\[
\frac{\partial(\rho,z)}{\partial(u,s_q)}=\frac{B(u)}{\rho},
\]

and therefore

\[
\boxed{\kappa_q=
\frac{d\rho\wedge dz}{A(\rho(1-z))q(\rho(1-z))}.} \tag{5}
\]

This formula is exact, not an asymptotic cancellation. Differentials of spectator parameters disappear after wedging with the full spectator measure.

The exceptional divisor is \(\rho=0\). The coordinate \(z\) sends \(t=0,\infty,t_*\) to \(0,1,\infty\), respectively. Hence its relative fiber is

\[
\boxed{(E\setminus Y,\ B_E)\cong(\mathbb A^1_z,\{0,1\}).} \tag{6}
\]

For sufficiently small positive \(\rho\), the whole interval \(0\leq z\leq1\) lies in the original domain \(0\leq s_q\leq1\).

## Surviving face class

The long exact sequence for \((\mathbb A^1,\{0,1\})\) gives

\[
H^1(\mathbb A^1,\{0,1\})
\cong \operatorname{coker}\bigl(\mathbb Q\to\mathbb Q^2\bigr)
\cong\mathbb Q(0).
\]

Its canonical frame is

\[
\left[H^1(\mathbb A^1,\{0,1\}),[0,1],dz\right]^{\mathfrak m}=1.
\tag{7}
\]

Thus the exceptional fiber contributes a unit class, already represented in \(V\) by the two-edge bubble. It does not contribute an independent Kummer logarithm or a Lefschetz period.

The physical form (5) is regular in \(\rho\), so its Poincaré residue along \(E\) is **zero**. Its first normal jet is nevertheless nonzero:

\[
\kappa_q\equiv
\frac{d\rho\wedge dz}{A_0Q_0}\pmod{\rho}.
\tag{8}
\]

Integrating the fiber class (7) gives the normal coefficient

\[
\frac{d\rho}{A_0Q_0}.
\]

This distinction is essential: the nonzero normal jet is not a logarithmic residue of the physical top form.

One can see the same fact directly after integrating over a small resolved corner. Suppressing the spectators and taking a small positive constant \(\epsilon\),

\[
\int_0^\epsilon d\rho\int_0^1
\frac{dz}{A(\rho(1-z))q(\rho(1-z))}
=
\int_0^\epsilon\frac{d\rho}{\rho}
\int_0^\rho\frac{du}{A(u)q(u)}.
\tag{9}
\]

The expression is analytic at \(\epsilon=0\), with leading term \(\epsilon/(A_0Q_0)\). The logarithm visible when one integrates the \(s_q\)-fiber first is therefore not a pole residue of the resolved two-form.

## Coupled sector map

The other two forms are already regular after their endpoint straightening:

\[
\begin{aligned}
\kappa_p&=\frac{P\,du\wedge ds_p}{A(AQ_0+s_puP^2)},\\
\kappa_r&=\frac{R\,du\wedge ds_r}{A(AQ_0+s_ruR^2)}.
\end{aligned}
\]

Their first normal jets are

\[
\frac{P}{A_0^2Q_0}\,du\wedge ds_p,\qquad
\frac{R}{A_0^2Q_0}\,du\wedge ds_r.
\]

Since \(P+R=A_0\), their fiber integrals sum to the same coefficient as (8):

\[
\boxed{\frac{P+R}{A_0^2Q_0}=\frac1{A_0Q_0}.} \tag{10}
\]

This equality is induced by an explicit map of framed intervals. Put

\[
\theta=\frac{P}{P+R}\in(0,1).
\]

Send the \(p\)-interval to \(z=\theta s_p\), and the \(r\)-interval to

\[
z=\theta+(1-\theta)s_r.
\]

The maps send the two intervals to \([0,\theta]\) and \([\theta,1]\), with

\[
dz=\theta\,ds_p,\qquad dz=(1-\theta)\,ds_r.
\]

After identifying the chosen normal trivializations \(du,d\rho\), they pull back the common first-normal form \(d\rho\wedge dz/(A_0Q_0)\) to the two sector jets exactly.

The relative-homology diagram must keep the middle point:

\[
\begin{array}{ccc}
H_1(\mathbb A^1,\{0,1\})_p\oplus
H_1(\mathbb A^1,\{0,1\})_r
&\longrightarrow&
H_1(\mathbb A^1,\{0,\theta,1\})\\
&&\uparrow\\[-2pt]
&&H_1(\mathbb A^1,\{0,1\}).
\end{array} \tag{11}
\]

The horizontal maps are induced by the two affine substitutions. The upward arrow is induced by inclusion of the smaller boundary set. Both the image of the summed input chain and the image of \([0,1]\) are \([0,\theta]+[\theta,1]\); their middle endpoints cancel. Dual pullback of \(dz\) gives the stated normal-form coefficients.

Thus (10) is a relation of framed unit fibers, not merely an equality of their numerical limits. It is not an identity \(J_p+J_r=J_q\): the statement concerns the coupled first normal data on this resolved face.

## Parent graph interpretation

The smaller graph \(H=K+ab\) has \(\Psi_H=tA+p+q\). Eliminating its edge parameter \(t\) gives its physical density

\[
\frac{\Omega_K}{A(p+q)}.
\]

At \(u=0\), \(p=0\) and \(q=Q_0\). Its first normal density is therefore

\[
\boxed{\frac{du\wedge\Omega_{\rm spectator}}{A_0Q_0},} \tag{12}
\]

exactly the result of integrating the exceptional unit fiber in (8). The local reconstruction therefore has a physical parent interpretation.

The normal differential in (12) cannot be dropped. Without it, the remaining expression is not projectively homogeneous as a scalar period on the contracted edge face. In particular, it is not the amplitude of \(H/ac\): that contracted graph has the wrong log-divergent edge count. Equation (12) is a normal-jet match to the original parent amplitude.

For the \(K_4\to W_4\) example, using the edge names from the earlier note,

\[
\begin{aligned}
A_0&=ks+kv+kw+sv+vw,\\
Q_0&=w(ks+kv+sv),\\
P&=ks+kv+sv+vw,\qquad R=kw.
\end{aligned}
\]

The diagram therefore realizes the first normal parent density of the tetrahedron using only the canonical unit fiber and rational maps. It does not by itself produce \(I_{K_4}^{\mathfrak m}\) as a right tensor factor of \(\Delta I_{W_4}^{\mathfrak m}\).

In fact the independently developed finite [wheel certificate](wheel-four-route.md) already gives the full integrated coaction

\[
\Delta_LI_{W_4}^{\mathfrak m}
=(\mathbb L^{dR})^5\otimes I_{W_4}^{\mathfrak m}
+20\zeta^{dR}(5)\otimes1.
\]

For this concrete graph, the surviving scalar right factor after the complete integration is the unit. The parent normal-jet contribution cannot be interpreted as an additional \(\zeta^{\mathfrak m}(3)\) conjugate. The local calculation explains where that tempting but incorrect extraction loses the normal and relative-boundary data.

## Other nearby divisor

The local monodromy of the rank-four coefficient variation can also be computed exactly. These operators are geometric monodromy over the auxiliary core parameter space; they are not being identified with elements of the constant cosmic Galois group.

Use the basis \((e_0,e_p,e_q,e_r)\) with \(\nabla e_i=e_0d\log R_i\), and put

\[
v=e_p/p+e_q/q+e_r/r.
\]

At a generic point of \(p+q=0\),

\[
N_{p+q}=
\begin{pmatrix}0&1&1&0\\0&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
\quad
\ker N=\langle e_0,e_p-e_q,e_r\rangle,
\quad
\operatorname{im}N=\langle e_0\rangle.
\]

The residue has rank one and square zero, and

\[
N_{p+q}(v)=\frac{p+q}{pq}e_0.
\]

The specialized physical frame is invariant. Its residual logarithmic function is, with continued branch choices,

\[
\frac1p\log\frac{p+r}{r-p}
+\frac1r\log\left(1-\frac{r^2}{p^2}\right).
\tag{13}
\]

The residual connection still contains two independent logarithms and the scalar unit. Vanishing of this transverse coefficient does not annihilate all boundary extension data.

At a generic point of \(D=AC=0\), with \(pqr\) and the pair sums nonzero,

\[
N_D=
\begin{pmatrix}0&-1&-1&-1\\0&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
\quad
\ker N=\langle e_0,e_p-e_r,e_q-e_r\rangle,
\]

and \(N_D(v)=-D e_0/(pqr)\). The physical prefactor separates two cases:

\[
\boxed{N_D(v/A)=-\frac{C}{pqr}e_0.} \tag{14}
\]

It vanishes at generic \(C=0\) with \(A\) a unit, but survives as a local coefficient at generic \(A=0\) with \(C\) a unit.

On \(D=0\), put \(k=q/p\) and \(r=-pk/(1+k)\). The invariant boundary function is

\[
F_0=\frac2p\left[\left(1+\frac1k\right)\log(1+k)-\log k\right],
\tag{15}
\]

up to the Tate constants determined by path continuation. Its rank-three coefficient variation is generated by \(1,\log k,\log(1+k)\), and hence is pulled back from a three-punctured projective line.

If \(\Omega_K=dA\wedge\nu\), the pole residue of the physical form at \(A=0\) is

\[
\operatorname{Res}_{A=0}\left(\frac{\Omega_K}{A}v\right)
=\nu|_{A=0}\,v_0\in\ker N_D.
\]

Its monodromy difference is the form \(-2\pi i\,C\Omega_K/(pqr)\), which is regular in \(A\) and therefore has zero logarithmic residue there. A nonzero scalar coefficient in this local meromorphic module does not yet prove a nonzero integrated scalar period. Its global face maps and transported simplex still have to be computed.

The subsequent [residue-gluing calculation](henneberg-gluing-route.md) makes an additional distinction: the vector \(v_0\in\ker N\) above is invariant nearby **coefficient** data. The cohomological transverse residue lies in \(\operatorname{coker}N\), and the physical invariant plane maps through \(\ker N/\operatorname{im}N\). Its scalar line is therefore removed. The rank-three Kummer specialization should not be identified with the already-quotiented tube residue.

### Residual path

The invariant pole coefficient has an explicit relative-path representative. With \(x=1/p,y=1/q\), equation (15) is

\[
F_0=
2\bigl[(x+y)\log(x+y)-x\log x-y\log y\bigr]
=2\left[
\frac1p\log\left(1+\frac pq\right)
+\frac1q\log\left(1+\frac qp\right)\right].
\tag{16}
\]

On the positive \(p,q\) chart, its framed interpretation is the sum of the two rational logarithm paths from \(1\) to \(1+p/q\) and from \(1\) to \(1+q/p\), with the displayed prefactors. Equivalently, it is the positive rectangle integral

\[
\boxed{F_0=2\int_0^x\int_0^y\frac{da\,db}{a+b}.} \tag{17}
\]

The corner is integrable. A blowup of \(a=b=0\) makes the form regular in the radial coordinate. These formulas specify the relative extension, rather than only its rank. Comparing this chosen positive rectangle with a path transported from the original graph cell still requires the Betti continuation; their possible difference consists of the corresponding rational-coefficient Tate terms. No such difference is silently set to zero here.

There is also an exact relation with the parent's pole residue:

\[
\boxed{
\frac12(x\partial_x)(y\partial_y)F_0
=\frac{xy}{x+y}
=\frac1{p+q}.} \tag{18}
\]

The right side is precisely the rational coefficient in
\(\operatorname{Res}_{A=0}(\Omega_K/[A(p+q)])\).
Thus two universal coefficient derivatives of the surviving Kummer extension recover the parent residue coefficient. This statement differentiates the universal coefficient function; it does not claim that the same operator acts on the complete graph cohomology without differentiating the spectator form and its boundary data.

## Remaining geometric step

The positive terminal-edge face is now explicit: two blowup charts, the exceptional relative pair, its unit period, the sector-coupling maps, and the parent normal density are all identified. The generic pair-sum and \(AC\) divisors also have explicit nearby-cycle matrices.

What remains is the incidence map coupling these local objects across higher-codimension intersections and into the original Betti-framed global class. For a general core, the invariant \(A=0\) specialization in (15) supplies logarithmic coefficient data over a core graph hypersurface. Its further passage through the transverse cohomology quotient is worked out in [Henneberg residue gluing](henneberg-gluing-route.md), where the remaining scalar and relative boundary classes are separated. No global reconstruction or new counterexample follows from this local calculation.

## Exact calculation

[henneberg_boundary.py](henneberg_boundary.py) checks the exact blowup Jacobian and form transport, both standard charts, exceptional endpoints, the framed interval partition, nearby-cycle nilpotence, physical invariant specializations, the tetrahedron parent normal jet, and the binary-entropy parent-residue identity. It reads the earlier polynomial data without rerunning the unchanged kernel certificate.

```sh
uv run --no-project --with sympy==1.14.0 research/phi4-motivic-coaction/work/henneberg_boundary.py
```

The command completed successfully and wrote [henneberg-boundary.json](henneberg-boundary.json); all nine new algebraic checks passed. The local geometric derivation has not received a separate independent review.
