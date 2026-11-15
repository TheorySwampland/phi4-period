# Global six-loop word contour

Date: 2026-11-15. Status: a complete analytic contour identity for the explicitly defined word-ladder model, with uniform control of the joint corner and infinity. The finite truncated contour deformation is a relative Betti identity in the word coefficient system. A canonical identity for the original graph amplitude is not claimed: it still requires the actual graph-to-word comparison, and promoting the limiting formula requires its specified tangential relative extension. The new derivation awaits review.

The [earlier cut calculation](six-loop-kernel.md) supplied a local endpoint correction but left its global contour formula open. This note proves the displayed ordinary integral formula, rather than dropping the endpoint or inferring a motivic identity from it. The separately framed endpoint period is already evaluated in [six-loop-contour-stokes.md](six-loop-contour-stokes.md).

## Explicit model

Use the classical branches, continued together so that the following quotients are single valued on the anti-diagonal $w=\bar z$:

\[
\begin{aligned}
\Phi_1(z,w)&=2(\operatorname{Li}_2(z)-\operatorname{Li}_2(w))
 -\log(zw)(\operatorname{Li}_1(z)-\operatorname{Li}_1(w)),\\
\Phi_2(z,w)&=6(\operatorname{Li}_4(z)-\operatorname{Li}_4(w))
 -3\log(zw)(\operatorname{Li}_3(z)-\operatorname{Li}_3(w))
 +\tfrac12\log^2(zw)(\operatorname{Li}_2(z)-\operatorname{Li}_2(w)).
\end{aligned}
\]

Set $f_i=\Phi_i/(z-w)$ for $i=1,2$ and $f_0=((1-z)(1-w))^{-1}$. The apparent diagonal singularity of $f_1,f_2$ is removable on the coherently continued sheet. Define the ordinary word-model moment by its four-dimensional rotational reduction,

\[
\ell_{\mathrm{word}}
=-\int_0^\infty r\,dr\oint_{|t|=1}\frac{dt}{2\pi i t}
 (rt-r/t)^2 f_0(rt,r/t)f_1(rt,r/t)^2f_2(rt,r/t).
\tag{1}
\]

This is an independently specified integral of the displayed functions. The normalization is that of $d^4z/\pi^2$; the angular formula is four times equation (9) in Schnetz's [1999 paper](https://arxiv.org/html/hep-th/9912149). That paper's no-zero-index restriction does not justify the endpoint manipulation needed here.

Write $0<x<1<y$, $u=\log x$, $v=\log y$, $b_1=u-v$, and $b_2=-uv(u-v)/2$. Let $A,C$ be the real parts of $\Phi_1(x,y+i0),\Phi_2(x,y+i0)$, respectively, and put

\[
\mathcal D(x,y)
=-\frac{b_2(A^2-\pi^2b_1^2)+2ACb_1}
{(x-y)(1-x)(1-y)}.
\]

The endpoint functions are

\[
\begin{aligned}
B(v)&=2\operatorname{Li}_2(e^{-v})-2\zeta(2)-v\log(1-e^{-v}),\\
C_0(v)&=6\operatorname{Li}_4(e^{-v})+3v\operatorname{Li}_3(e^{-v})
 +\tfrac12v^2\operatorname{Li}_2(e^{-v})-3v\zeta(3)
 -\tfrac12\zeta(2)v^2-6\zeta(4),\\
F_0(y)&=C_0(\log y)/(y-1)^2,\\
\mathcal S(x,y)&=\frac{2F_0(y)v[v\log(1-x)+B(v)]}{1-x},\\
\mathcal E(y)&=F_0(y)\left[4(\operatorname{Li}_2(1/y)-\zeta(2))^2-\frac{\pi^2v^2}{3}\right].
\end{aligned}
\]

Then

\[
\boxed{
\ell_{\mathrm{word}}
=\int_1^\infty\left\{
 \int_{1/y}^1(\mathcal D(x,y)-\mathcal S(x,y))\,dx
 +\mathcal E(y)\right\}\,dy.}
\tag{2}
\]

Both terms on the right are absolutely integrable after the subtraction is made as displayed. They cannot be replaced by separately integrated $\mathcal D$ and $\mathcal S$.

## Finite contour

The inversion relation $f_i(1/z,1/w)=zw\,f_i(z,w)$ for $i=0,1,2$ follows from the finite classical polylogarithm inversion identities. It divides (1) into two equal radial halves. Put $R=r^2>1$ and $z=rt$, so that $w=R/z$. Formula (1) becomes

\[
-\int_1^\infty dR\oint_{|z|=\sqrt R}\frac{dz}{2\pi i}
 \frac{\Phi_1(z,R/z)^2\Phi_2(z,R/z)}
 {z(z-R/z)(1-z)(1-R/z)}.
\tag{3}
\]

Fix first $1+\delta\le R\le M$. On this compact interval the angular circle deforms onto the two banks of the inner cut $0<z<1$, together with circles at $z=0,1$. The other cut begins at $z=R$ and stays outside. The apparent diagonal poles $z^2=R$ are removable on the continued word sheet. This is a homotopy of cycles with the finite polylogarithm coefficient system; no value of a graph integral enters it.

On the lower bank $z=x-i0$, $w=y+i0$ and

\[
\Phi_1=A+i\pi b_1,\qquad \Phi_2=C+i\pi b_2.
\]

The lower-minus-upper jump of their product is

\[
2\pi i\,[b_2(A^2-\pi^2b_1^2)+2ACb_1].
\]

In (3), change from $(R,x)$ to $(y,x)$ using $R=xy$, $dR=x\,dy$. The resulting density is exactly $\mathcal D(x,y)$ on $xy>1$. In particular, there is no extra factor two.

The angular rational factor is $z/R^2+O(z^2)$ at zero, while its word coefficient grows only polynomially in $\log z$ and $\log R$. The circle at zero has order $O(\epsilon^2\log^K\epsilon)$ and vanishes uniformly on the compact radial interval.

## Endpoint circle

Near $z=1$, let $h=z-1$. Continue $\log h$ with its cut along the negative real axis. With $v=\log R$,

\[
\Phi_1=v\log h+B(v)+O(h\log h),
\qquad
\Phi_2=C_0(v)+O(h\log h).
\]

The rational angular factor has residue $-(R-1)^{-2}$. Thus its singular one-form is

\[
-F_0(R)[v\log h+B(v)]^2\frac{dh}{h}.
\tag{4}
\]

The minus sign in (3) makes the endpoint contribution

\[
F_0(R)\left[(v\log\epsilon+B(v))^2-\frac{\pi^2v^2}{3}\right]+o(1).
\tag{5}
\]

This is the exact circle average for $-\pi\le\arg h\le\pi$. At fixed $y$, integration of the singular subtraction gives

\[
\int_{1/y}^{1-\epsilon}\mathcal S(x,y)\,dx
=-F_0(y)\left[
 (v\log\epsilon+B(v))^2
 -(v\log(1-1/y)+B(v))^2\right].
\tag{6}
\]

Equations (5) and (6) cancel the cutoff polynomial. Their finite remainder is $\mathcal E(y)$, because

\[
v\log(1-1/y)+B(v)=2(\operatorname{Li}_2(1/y)-\zeta(2)).
\]

Changing from fixed $R$ to fixed $y$ shifts the cutoff relation only by $O(\epsilon)$ on compact radial intervals, and the remaining error is $O(\epsilon\log^K\epsilon)$. Thus it produces no additional finite term. This proves (2) with compact radial truncation, including its boundary truncation curves.

## Uniform joint corner

Set $a=1-x$, $b=y-1$. On the domain $xy>1$,

\[
0<a<\frac{b}{1+b}<b.
\]

For $a,b<1/2$, the exact triangle decomposition is

\[
\begin{aligned}
A&=A_0+\delta A,\qquad A_0=v\log a+B(v),\\
\delta A&=u(\log a-\log b)
 +2(\operatorname{Li}_2(1-a)-\zeta(2)).
\end{aligned}
\]

It gives, for $L=1+|\log a|+|\log b|$,

\[
|A_0|\le CbL,\quad |\delta A|\le CaL,
\quad |C_0|\le Cb,\quad |C-C_0|\le Ca(1+b^2L).
\tag{7}
\]

The last estimate follows directly by subtracting the displayed formula for $\Phi_2$ at $x=1$: the derivatives of $\operatorname{Li}_3$ and $\operatorname{Li}_4$ stay bounded there, and the only logarithmic derivative is multiplied by $(u+v)^2$. These estimates are uniform when $a/b\to0$; fixed-ratio asymptotics alone would not suffice.

Put $k=(v-u)/(a+b)$ and $\delta C=C-C_0$. The potentially singular part has the exact decomposition

\[
\begin{aligned}
\frac{2kAC}{ab}-\frac{2(v/b)A_0C_0}{ab}
=\frac2{ab}\{&k(\delta A C_0+A_0\delta C+\delta A\delta C)\\
&+(k-v/b)A_0C_0\}.
\end{aligned}
\tag{8}
\]

Here $k$ is bounded and

\[
k-v/b=\frac{-bu-av}{b(a+b)}=O(a),
\]

using $-u/a=1+O(a)$ and $v/b=1+O(b)$. Every term in (8) is therefore bounded by a fixed polynomial in $L$. The remaining $b_2$ term is bounded by $Cb^2L^2$, since $b_2=O(ab^2)$. Consequently

\[
|\mathcal D-\mathcal S|\le C L^K
\qquad(0<a<b<1/2)
\tag{9}
\]

for a fixed integer $K$. Its corner integral is $O(\delta^2(1+|\log\delta|)^K)$. The explicit leading term at fixed $a/b$ is

\[
\mathcal D-\mathcal S
\sim-12\zeta(3)(a/b+2)(\log(ab)-2).
\]

Also $\mathcal E(1+b)=O(b(1+|\log b|)^2)$, so its endpoint is integrable. This proves that no residual one-dimensional corner term remains in the analytic contour formula.

The original anti-diagonal integral is locally integrable at the same corner: $f_1=O(1+|\log|z-1||)$, $f_2=O(1)$, and the angular measure contributes $(\operatorname{Im}z)^2$, which cancels the worst $|z-1|^{-2}$ factor from $f_0$. Thus its omitted corner also vanishes. One may take the angular cutoff smaller than $(R-1)/4$, remove it first at fixed radial truncation, and then remove the radial truncation. The established absolute bounds justify the resulting limit.

## Infinity

For $y\ge2$ and $1/y<x<1$, one has $|u|\le v$. Classical inversion formulas give polynomial bounds in $v$ for the polylogarithms at $y$. Split the interval at $x=1/2$.

On $x\le1/2$, $1-x$ stays away from zero and both denominators containing $y$ have order $y$. Thus each displayed density is bounded by $Cy^{-2}(1+v)^K$.

On $x>1/2$, subtract the endpoint values before estimating. Now $u=O(1-x)$, $A-A_0=O((1-x)(1+v+|\log(1-x)|))$, and the corresponding difference for $C$ has the same factor $1-x$ and a polynomial of degree at most four in the logarithms. The rational coefficient minus its endpoint value also has a factor $1-x$. The $b_2$ term has this factor because $u$ does. Therefore

\[
\int_{1/y}^1|\mathcal D-\mathcal S|\,dx
 +|\mathcal E(y)|
\le Cy^{-2}(1+\log y)^8.
\tag{10}
\]

The omitted tail is $O(M^{-1}(1+\log M)^8)$. The original anti-diagonal moment has the same integrability by inversion and the logarithmic bounds at zero. Equations (9) and (10) complete the global analytic justification of (2).

The radial truncation curves also have to be retained during this argument. Under $R=xy$, an upper cutoff $R=M$ becomes $x=M/y$ for $y>M$. Integrating the subtraction to that endpoint gives the explicit primitive value $-F_0(y)[v\log(1-M/y)+B(v)]^2$. The corresponding lower endpoint is $x=(1+\delta)/y$. Relative to the untruncated formula, these primitive terms must be combined before passing to the limit. For the upper curve, rescaling $y=Mt$ bounds their difference by $O(M^{-1}(1+\log M)^8)$; the new $\log(1-1/t)$ has integrable powers at $t=1$. For the lower curve, the same exact primitive and (7) give $O(\delta^2(1+|\log\delta|)^K)$ in the region $0<y-1<2\delta$. In the remaining range, the difference of the two logarithms is $O(\delta/(y-1))$; the endpoint coefficient cancels this denominator and leaves an integrable logarithmic bound times $\delta$. Thus changing the order of radial and cut coordinates does not discard an extra boundary constant.

## Realization boundary

At finite cutoff, the contour equality is an actual relative Betti homotopy for the finite word local system. Its coefficients, monodromy polynomials and Tate circle factors are specified, rather than inferred from numerical agreement. The subtraction is also an exact primitive identity (6).

The bounds above settle the previously missing analytic joint corner and infinity. They do not alone identify a limit of numerical integrals with a canonical framed realization. To obtain that claim one must put the endpoint subtraction and tangential specialization into the same finite relative word diagram, including the cutoff-cylinder class. The positive normal orders after the corner blowup give the needed convergence input, but this note does not silently substitute that input for the diagram.

There is an additional, logically separate obstacle to using (2) for the target amplitudes: the actual total graph-to-word comparison of the ladder factors under the outer integration. The [zigzag total-comparison note](zigzag-total-comparison.md) records why a generic fiber identity does not supply this. Thus neither (2) nor the known endpoint MZV expression proves the canonical six-loop signed relation.

The immediate payoff is a completely normalized, globally convergent ordinary integral target with no unknown analytic endpoint correction. A direct word integration or a transverse primitive may now work on this target, while the remaining realization comparison stays visible.

## Certificate

[eight exact checks](six_loop_global_contour.py) verify the angular Jacobian and residues, circle polynomial, subtraction primitive, uniform-corner algebra, and leading remainder. The [output](six-loop-global-contour.json) explicitly separates these checks from the analytic estimates and the unresolved graph comparison.

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/six_loop_global_contour.py
```
