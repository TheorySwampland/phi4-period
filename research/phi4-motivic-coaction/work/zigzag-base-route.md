# Canonical graphical base

## Result

The normalized one-vertex massless position-space triangle has the canonical finite-period formula

\[
f_2^{\mathfrak m}(z,q)
=\frac{
2(\operatorname{Li}_2^{\mathfrak m}(z)
-\operatorname{Li}_2^{\mathfrak m}(q))
+\log^{\mathfrak m}(zq)
\big(\log^{\mathfrak m}(1-z)-\log^{\mathfrak m}(1-q)\big)}
{z-q},
\tag{1}
\]

on the real graphical slice $q=\bar z$ and by the associated period-family continuation. Products and path functions in (1) mean their finite iterated-integral realizations, with compatible branches. Numerically its numerator is $4iD(z)$, but that numerical description is not used to identify the frame.

The proof below uses rational Feynman parameters, finite algebraic quadric moments, and an explicit relative-Stokes primitive. The new derivation awaits later review. It supplies the base of the zigzag graphical recursion; it does not by itself establish the recursive append comparison.

## Canonical parameter integral

Write

\[
U=zq,\qquad V=(1-z)(1-q).
\]

On $q=\bar z$ with $z\notin\{0,1\}$, both $U,V$ are positive. Start with the actual position framing

\[
f_2(z)=\mathbb T^{-1}
\left[\int_{\mathbb R^4}
\frac{d^4x}{|x|^2|x-1|^2|x-z|^2}\right]^{\mathfrak m},
\qquad
\mathbb T=-\frac{(\mathbb L^{\mathfrak m})^2}{4}.
\]

The rational Feynman-parameter simplex map in [position-space-route.md](position-space-route.md) and translation of $x$ give the quadratic fiber

\[
\left(|x-\lambda_2-\lambda_3 z|^2
+Q(\lambda)\right)^{-3},
\]

\[
Q=\lambda_1\lambda_2+
\lambda_1\lambda_3U+\lambda_2\lambda_3V.
\]

The four-dimensional moment is canonically $\mathbb T/(2Q)$. This can be obtained by a positive square-root cover and the substitution $x=\sqrt Q\,y$, whose determinant cancels to $Q^{-1}$ in the total form, followed by four elementary one-variable moments. Their constants are

\[
\frac{3\pi}{8},\qquad\frac43,\qquad\frac{\pi}{2},\qquad2,
\]

whose product is $\pi^2/2$. The odd half-integer moments use $t/\sqrt{1+t^2}$ and rational polynomial intervals; the other two are unit-circle periods with rational trigonometric polynomials. The circle cosine terms are exact and integrate to zero. Thus this calculation consists of finite algebraic substitutions and Tate factors, rather than numerical Gaussian integration.

The parameter-simplex factor $2$ and the normalization $\mathbb T^{-1}$ cancel those constants. In the projective chart $\lambda_3=1$ one obtains

\[
f_2^{\mathfrak m}(z,q)
=\left[
\int_{\alpha,\beta>0}
\frac{d\alpha\,d\beta}
{(1+\alpha+\beta)
(\alpha\beta+\alpha U+\beta V)}
\right]^{\mathfrak m}.
\tag{2}
\]

All algebraic substitutions act on the combined parameter and position chain. The positive square-root sheet and all collision faces are retained on the common proper relative model, as in the existing quadric comparison.

The identity

\[
(\beta+U)(1+\beta)-\beta V
=(\beta+z)(\beta+q)
\]

and the Möbius logarithm path in $\alpha$ give

\[
f_2^{\mathfrak m}(z,q)
=\left[
\int_0^\infty
\frac{d\beta}{(\beta+z)(\beta+q)}
\log\frac{(1+\beta)(\beta+U)}{\beta V}
\right]^{\mathfrak m}.
\tag{3}
\]

For example, the rational coordinate

\[
y=\frac{(\beta+U)\alpha+\beta V}
{(\beta+U)(\alpha+1+\beta)}
\]

has endpoints $\beta V/((\beta+U)(1+\beta))$ and $1$ and transports the $\alpha$-integral to the displayed logarithm. On the real graphical slice the endpoint ratio is positive, and its difference from one is controlled by $|\beta+z|^2$. Equation (3) therefore specifies the path, not just its numerical logarithm.

## Explicit Stokes primitive

Put

\[
R(\beta)=\frac{(1+\beta)(\beta+U)}{\beta V},
\qquad
k(\beta)=\frac1{\beta+q}-\frac1{\beta+z}.
\]

Then $g=(z-q)f_2$ is the framed integral of $k\log R$. The following identity holds before integration:

\[
\frac{\partial}{\partial z}
\big(k(\beta)\log R(\beta)\big)
=\frac{\partial}{\partial\beta}P_z(\beta),
\tag{4}
\]

where

\[
P_z(\beta)=
\frac{\log(1+\beta)}{z-1}
-\frac{\log(\beta+U)}{z(z-1)}
-\frac{\log\beta}{z}
-\frac{\log R(\beta)}{\beta+z}.
\tag{5}
\]

Every logarithm in (4)–(5) is a rational Kummer path. Thus (4) is an equality of rational relative cochains after expanding those paths.

For a direct check, integration by parts leaves the rational identity

\[
\begin{aligned}
&\frac1{\beta+z}
\left(\frac1{\beta+1}+\frac1{\beta+U}-\frac1\beta\right)
+k(\beta)\left(\frac{q}{\beta+U}+\frac1{1-z}\right)\\
&\qquad=
\frac1{(\beta+1)(z-1)}
-\frac1{z(\beta+U)(z-1)}
-\frac1{\beta z}.
\end{aligned}
\]

The endpoint classes of (5) are

\[
P_z(0)=-\frac{\log U}{z-1}+\frac{\log V}{z},
\qquad P_z(\infty)=0.
\tag{6}
\]

The logarithms must be combined as in (5) before taking these endpoint classes. At $\beta=0$, the coefficient of $\log\beta$ is
$-\beta/(z(\beta+z))$, so its restriction is zero. At infinity, put $\epsilon=1/\beta$ and rewrite
$\log(1+\beta)=-\log\epsilon+\log(1+\epsilon)$ and
$\log(\beta+U)=-\log\epsilon+\log(1+U\epsilon)$.
The remaining logarithmic coefficient is a positive power of $\epsilon$.

These zero endpoint terms have a finite relative interpretation. A term $\epsilon\log\epsilon$ is represented by
$-\int_{\epsilon<t<1}\epsilon\,dt/t$; resolving the corner by $\epsilon=rt$ gives the relative form $-r\,dt$, whose restriction on either new endpoint face is zero. Terms with an additional positive power vanish by the same substitution. Thus (6) is a relative boundary calculation, not an appeal to an unproved numerical limiting rule.

Integrating (4) gives the exact period-family differential

\[
\partial_z g
=\frac{\log U}{z-1}-\frac{\log V}{z}.
\tag{7}
\]

Interchanging $z,q$ gives

\[
\partial_q g
=-\frac{\log U}{q-1}+\frac{\log V}{q}.
\tag{8}
\]

## Endpoint normalization

Let

\[
G(z,q)=
2(\operatorname{Li}_2(z)-\operatorname{Li}_2(q))
+\log(zq)\big(\log(1-z)-\log(1-q)\big),
\]

with each function written as its finite rational iterated path. Path differentiation gives exactly (7)–(8). At the algebraic diagonal point $z=q=1/2$, both $G$ and the integral defining $g$ have zero framing: the former cancels term by term, and the latter has the identically zero rational factor $k$.

Integrate (4), (7) and (8) along the finite parameter cylinder

\[
z_\lambda=\tfrac12+\lambda(z-\tfrac12),\qquad
q_\lambda=\tfrac12+\lambda(q-\tfrac12),\qquad0\leq\lambda\leq1,
\]

keeping the $\beta$-path and all logarithm paths as auxiliary chains. On $q=\bar z$ this cylinder stays on the conjugate graphical slice. Its interior avoids the parameter poles for $z$ in the upper half-plane; its starting diagonal has the zero framing already described. Relative Stokes on the cylinder identifies the endpoint frames. Resolve the cylinder together with its polar and endpoint divisors when forming the relative pair. Carrying this particular simultaneous cylinder, rather than only its resulting fiber equality, is required when the comparison is used inside a later outer integration.

This step uses the explicit exact-form relation and an algebraic zero endpoint. It is stronger than saying that two numerical functions solve the same differential equation. It yields $g^{\mathfrak m}=G^{\mathfrak m}$ and proves (1).

## Scope

The graphical base comparison is now expressed as a finite relative-period calculation. The all-loop step still requires applying a coefficient-valued Green–Stokes pairing to the formal single-valued numerators and identifying the collision specialization with the actual graph frame. Those are separate from the one-vertex calculation above.

The exact rational identities in (3)–(5) are checked by [zigzag-base-certificate.py](zigzag-base-certificate.py), with the [retained output](zigzag-base-certificate.json). The categorical and endpoint claims are the explicit argument in this note, not conclusions of the symbolic check.
