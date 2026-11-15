# Six-loop transverse current

Date: 2026-11-15. Status: an explicit two-direction current with a retained exact residual. It removes the mixed ladder derivative from its divergence and extracts the $RAC$ part of the remaining bulk. This is not a complete primitive or a proof of the signed six-loop relation. Boundary terms are stated at finite cutoff and are not discarded.

The entry was reread in full. The calculation uses the established cut-word model and does not repeat the earlier radial-current obstruction.

## Target and coefficient system

Work on $0<q<x<1$ and put

\[
b=\log(xq),\qquad l=\log(x/q),\qquad
r=\frac{xq}{(1-xq)^2},\qquad
U=\frac{1+xq}{1-xq},
\]

\[
R=-\frac{1-xq}{(1-x)(1-q)},\quad
Y=\log((1-x)(1-q))-\frac b2,\quad
W=\log(1-x)-\log(1-q),\quad Z=\partial_lY.
\]

The target here is the part without an explicit $\pi^2$ monodromy factor:

\[
\boxed{T_0=rb\left[-2A^3+16RAC-(l^2-b^2)RA^2\right].}
\tag{1}
\]

The separate explicit-$\pi^2$ calculation is in [six-loop-angular-current.md](six-loop-angular-current.md). The required differential rules for the symmetric cut triangle and ladder numerators are

\[
\begin{array}{c|cc}
 &\partial_b&\partial_l\\ \hline
A&-Y+lZ&lR/2\\
C&H&-lA/4\\
H&3A/4-l^2R/8&lY/4-l^2Z/4\\
Y&R/2&Z\\
W&Z&(R+1)/2\\
U&(U^2-1)/2&0\\
R&-(UR+R^2)/2&-RZ\\
Z&-RZ/2&-(UR+R^2)/4
\end{array}
\]

Also $r=(U^2-1)/4$, $r_b=Ur$, $r_l=0$, and $4Z^2=R^2+2UR+1$. The new current below is polynomial in these generators and has no $1/l$ pole. Its verification does not require using the quadratic relation for $Z$, since no $Z^2$ term survives in the calculation.

## A finite antisymmetric coefficient

Adjoin the specified dilogarithm path

\[
D_2(x,q)=\operatorname{Li}_2(x)-\operatorname{Li}_2(q)
=\int_{q<t<x\atop 0<a<t}\frac{da\,dt}{(1-a)t}.
\tag{2}
\]

This is a finite canonical iterated-integral coefficient with positive path. It is not selected by a numerical value. Its derivatives are

\[
\boxed{(D_2)_b=-W/2,\qquad
(D_2)_l=-Y/2-b/4.}
\tag{3}
\]

The two derivatives are compatible directly from the displayed $Y,W$ system. The notation $D_2$ distinguishes this dilogarithm from the rational product divisor $1-xq$ used elsewhere.

The diagonal value is zero as a collapsed path. Its other ordinary boundary frames are

\[
D_2(1,q)=\zeta^{\mathfrak m}(2)-\operatorname{Li}_2^{\mathfrak m}(q),
\qquad D_2(x,0)=\operatorname{Li}_2^{\mathfrak m}(x).
\]

Superscripts are omitted in the differential formulas, but these endpoint statements use the standard framed words.

## Two-current and exact residual

Set

\[
S=Y+\frac b2,\qquad B_A=-Y+lZ=A_b,
\qquad F=AS-lRD_2.
\]

Here $S=\log((1-x)(1-q))$ is only an abbreviation. Define

\[
\boxed{P=32rbCF,\qquad Q=64rbAHD_2.}
\tag{4}
\]

The terms containing $H$ cancel exactly. Indeed, the $C_b$ contribution to $P_b$ is $32rbH(AS-lRD_2)$. The $A_l$ and $(D_2)_l$ contributions to $Q_l$ are respectively $32rblRHD_2$ and $-32rbAHS$.

The complete divergence is

\[
\boxed{P_b+Q_l=16rbRAC+r\mathcal E,}
\tag{5}
\]

where the $H$-free error is the explicit polynomial

\[
\begin{aligned}
\mathcal E={}&32(1+bU)CF
+32bCB_A S+16bAC\\
&+16blR(U+R)CD_2
+16blRCW
-16blAB_A D_2.
\end{aligned}
\tag{6}
\]

Consequently the remaining bulk has the finite-cutoff identity

\[
\boxed{T_0=P_b+Q_l+r\mathcal R,}
\qquad
\mathcal R=-2bA^3-b(l^2-b^2)RA^2-\mathcal E.
\tag{7}
\]

This is a genuinely two-direction step: both currents are used, the new dilogarithm has nonzero $b$ and $l$ derivatives, and the cancellation of $H$ is not supplied by the old radial rules. It leaves a polynomial residual involving $A,C,Y,W,D_2,b,l$ and the rational geometry. It neither evaluates that residual nor proves that it vanishes.

The current is compatible with the full-square symmetry. Under $x\leftrightarrow q$, the variables $l,Z,W,D_2$ change sign, while $A,C,H,Y,b,U,R$ are unchanged. Hence $P$ is even and $Q$ is odd. In particular,

\[
Q|_{l=0}=0
\]

as an exact coefficient identity. No artificial diagonal pole or diagonal boundary term is introduced.

## Boundary that must remain

Equations (5)–(7) are valid on finite truncated domains. The one-form $P\,dl-Q\,db$ is the corresponding boundary current for the oriented area form $db\wedge dl$.

At $q=0$ with $x$ in a compact subinterval of $(0,1)$, $r$ has positive $q$ order, whereas the finite words have at most polynomial logarithmic growth. Thus the two currents have zero regular-singular boundary class there. The diagonal has the exact zero already noted.

The $x=1$ boundary is different. Let $\epsilon=1-x$, keep $q\in(0,1)$ fixed, and write $C_*(q)=C(1,q)$. The existing word expansions give $A=O(\log\epsilon)$, $H=O(\log\epsilon)$ and finite $C_*(q)$, while $R=-1/\epsilon+O(1)$ and $l=-b+O(\epsilon)$. Hence

\[
P=-\frac{32r b^2 C_*(q)D_2(1,q)}{\epsilon}
+O(\log^k\epsilon),
\qquad Q=O(\log^k\epsilon)
\tag{8}
\]

for some fixed $k$. Removing $H$ from the divergence therefore trades a derivative coupling for an explicit stronger endpoint pole. The full boundary term in (8) must be combined with the corresponding residual subtraction; it cannot be dropped. No joint-corner cancellation is claimed from the fixed-$q$ estimate.

The dilogarithm itself has a controlled joint-corner path. With $a=1-x$, $c=1-q$, $0<a<c$, one has

\[
D_2(x,q)=\int_a^c\frac{-\log t}{1-t}\,dt,
\qquad
|D_2(x,q)|\leq2c(1+|\log c|)
\]

for $c<1/2$. This bound is uniform when $a/c\to0$. It does not cancel the $1/a$ factor in (8) by itself.

## Product-divisor coefficient

A second finite coefficient is

\[
S_0=\log(1-xq)=-\int_0^{xq}\frac{dt}{1-t},
\qquad (S_0)_b=(1-U)/2,
\qquad (S_0)_l=0.
\]

It gives an exact primitive of the rational/logarithmic prefactor:

\[
\boxed{\mathcal J=\frac b2(U-1)+S_0,
\qquad \mathcal J_b=rb,
\qquad\mathcal J_l=0.}
\tag{9}
\]

If $\mathcal F=-2A^3+16RAC-(l^2-b^2)RA^2$ denotes the bracket in (1), then

\[
T_0=\partial_b(\mathcal J\mathcal F)-\mathcal J\,\partial_b\mathcal F.
\tag{10}
\]

This is an alternative exact residual, introducing only the product divisor $1-xq$ already present in $r$. It is not a complete current and does not assert that the new residual is simpler in every respect.

Its boundary is explicit. At $q=0$, $\mathcal J$ has positive $q$ order times logarithms. At $x=1$ it is generally nonzero. At the joint corner put $\rho=a+c$, $\tau=a/\rho$. Then

\[
S_0=\log\rho+\log(1-\rho\tau(1-\tau)),
\qquad
\mathcal J=\log\rho-1+O(\rho).
\]

The coefficient has a genuine normal Kummer logarithm. Its tangential boundary must be retained unless the other factor supplies a proved positive normal order.

## Exact evidence and next step

[six_loop_transverse_search.py](six_loop_transverse_search.py) checks the full identity (7), the cancellation of $H$, the two new coefficient differentials, the symmetry and diagonal restriction, and (10). Nine checks pass. The full expanded residual is retained in [six-loop-transverse-search.json](six-loop-transverse-search.json).

Run `uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_transverse_search.py`.

This calculation did not exhaust all bounded polynomial two-currents and makes no new no-go claim. It supplies an explicit coefficient enlargement and two exact residuals with their boundary obligations. The next step can integrate the $H$-free residual using the full-square alphabet, or construct an additional transverse current while preserving (8). The signed graph relation and the full coaction conjecture remain unresolved.
