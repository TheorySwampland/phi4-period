# Five-loop zigzag rectangle insertion

## Status

This route gives an exact canonical reduction of the five-loop zigzag amplitude to the four-spoke wheel integral with the same positive rectangle kernel that occurred in the successful four-loop calculation. It does not yet evaluate that decorated wheel period as $441\zeta^{\mathfrak m}(7)/8$. The result is a finite rational correspondence with an explicit transformed form, chain, and boundary.

The reduction also supplies a reusable insertion rule: a specific one-loop graph extension is represented by multiplication of a lower-loop physical integrand by a two-dimensional rational rectangle period. It retains the canonical frame instead of using a known numerical evaluation.

## Graph and parameter

Use vertices $a,b,c,d,e,n$ and the following ten edges:

\[
\begin{array}{c|cccccccccc}
\text{edge}&ac&bc&an&bn&cn&ae&cd&ed&be&bd\\
\text{parameter}&u&w&x&y&z&v&t&\ell&k&s.
\end{array}
\]

This graph is isomorphic to the decompletion at one vertex of the seven-vertex circulant with steps $1,2$, hence is the five-loop zigzag $Z_5$. It has six vertices and ten edges. The vertices $a,d,e,n$ are trivalent and $b,c$ are four-valent.

The triangle on $e,d,b$ has parameters $\ell,k,s$. Replace it by a star centered at a new vertex $o$, with branches to $e,b,d$ respectively given by

\[
A=\frac{k\ell}{L},\qquad
B=\frac{ks}{L},\qquad
C=\frac{\ell s}{L},
\qquad L=k+\ell+s.
\tag{1}
\]

The two vertices $e,d$ now have degree two. Merge their series pairs:

\[
\alpha=v+A,\qquad \beta=B,\qquad \gamma=t+C.
\tag{2}
\]

The remaining graph has vertices $a,b,c,n,o$ and edges

\[
ac=u,\ bc=w,\ an=x,\ bn=y,\ cn=z,\ ao=\alpha,\ bo=\beta,\ co=\gamma.
\]

It is $W_4$, with center $c$ and rim $a,n,b,o$. Fix the projective gauge on the unchanged edge $u=1$, so all variables appearing in (1)–(2) remain free.

## Rational form

Put

\[
D=AB+AC+BC.
\]

The inverse of (1) and the total triangle parameter are

\[
\ell=\frac DB,\qquad k=\frac DC,\qquad s=\frac DA,
\qquad L=\frac{D^2}{ABC}.
\tag{3}
\]

The triangle-star graph-polynomial identity, followed by the exact series substitution, is

\[
\Psi_{Z_5}=L\,\Psi_{W_4}(\alpha,\beta,\gamma,u,w,x,y,z).
\tag{4}
\]

The positive Jacobian of (3) is

\[
\det\frac{\partial(\ell,k,s)}{\partial(A,B,C)}
=\frac{D^3}{A^2B^2C^2}.
\]

Consequently,

\[
\frac{d\ell\,dk\,ds}{L^2}
=\frac{dA\,dB\,dC}{AB+AC+BC}.
\tag{5}
\]

The series-coordinate transformation $(v,t,A,B,C)\mapsto(\alpha,\gamma,A,B,C)$ has unit Jacobian. Thus the complete physical form transforms to

\[
\boxed{
\frac{\Omega_{Z_5}}{\Psi_{Z_5}^2}
\longmapsto
\frac{\Omega_{W_4}}{\Psi_{W_4}^2}
\frac{dA\,dC}{A\beta+AC+\beta C}.}
\tag{6}
\]

The equality is understood with the fiber differentials wedged with the full core form. Terms differentiating core-dependent substitutions disappear in that top wedge, as in the earlier Henneberg calculation.

## Positive chain and canonical consequence

The map (1) is a bijection of positive octants. After (2), the original inequalities $v,t>0$ become

\[
0<A<\alpha,\qquad 0<C<\gamma,\qquad \beta>0,
\]

while all other wheel parameters remain positive. Therefore (6) gives

\[
\boxed{
I_{Z_5}^{\mathfrak m}
=\left[
\int_{\sigma_{W_4}}
\frac{\Omega_{W_4}}{\Psi_{W_4}^2}
\int_0^\alpha\int_0^\gamma
\frac{dA\,dC}{A\beta+AC+\beta C}
\right]^{\mathfrak m}.}
\tag{7}
\]

The expression in brackets means the realization period of the displayed rational form and semialgebraic chain. Rescale $A=\beta r$, $C=\beta q$ to recognize the previously used kernel

\[
F(X,Y)=\int_0^X\int_0^Y\frac{dr\,dq}{r+q+rq}.
\]

Equation (7) can therefore be abbreviated as

\[
\boxed{
I_{Z_5}^{\mathfrak m}
=\left[
\int_{\sigma_{W_4}}
\frac{\Omega_{W_4}}{\Psi_{W_4}^2}
F\!\left(\frac{\alpha}{\beta},\frac{\gamma}{\beta}\right)
\right]^{\mathfrak m}.}
\tag{8}
\]

This is an identity of the specified framed periods, not a product of two constant periods. The rectangle varies with the wheel parameters.

The new finite fiber faces $A=\alpha$ and $C=\gamma$ are exactly the original faces $v=0$ and $t=0$. The faces $A=0,C=0$ and the remaining infinite or collapsed faces are transported by the rational triangle-star map on a common proper resolution. Taking the closure of its positive graph chain gives multiplicity-one pushforwards to both models. The polar and relative divisors are retained; none is discarded by a limit. Equation (6) identifies the top forms there. This is the same formal-period mechanism as the [star-triangle](star-triangle-route.md) and [Henneberg](henneberg-route.md) comparisons.

Convergence follows from the original primitive zigzag integral and positivity of the full transformed integrand. The rectangle itself has only the integrable corner singularity at $A=C=0$ when $\beta>0$. Thus no divergent splitting is introduced.

## Nested Henneberg kernel

The insertion can be combined with the existing wheel reduction. Use the Henneberg decomposition of $W_4$ at $n$, so the rectangle weight in (8) belongs entirely to its unchanged core. Gauge $\gamma=1$ only after obtaining the projective identity (8). Write the other two branches of $o$ as $\alpha,\beta$ and set

\[
B_0=\alpha+\beta+\alpha\beta,\quad
X=\alpha+\frac{B_0}{w},\quad
Y=\beta+\frac{B_0}{u},\quad
T=XY+X+Y.
\]

The same inverse and Jacobian as in [wheel-four-integral.md](wheel-four-integral.md) give the new rectangle kernel

\[
\mathcal F(X,Y)=
\int_0^X\int_0^Y
\frac{d\alpha\,d\beta}{\alpha+\beta+\alpha\beta}
F\!\left(\frac{\alpha}{\beta},\frac1\beta\right).
\tag{9}
\]

Consequently,

\[
\begin{aligned}
I_{Z_5}^{\mathfrak m}
=\Bigg[
\int_{X,Y>0}\frac{dX\,dY}{T}\,
\mathcal F(X,Y)
\bigg\{
&\frac1X\log\left(1+\frac{X^2}{T}\right)
+\frac1Y\log\left(1+\frac{Y^2}{T}\right)\\
&+\log\left(1+\frac1T\right)
\bigg\}
\Bigg]^{\mathfrak m}.
\end{aligned}
\tag{10}
\]

Each logarithm is the specified positive rational path from the Henneberg construction, so (10) is shorthand for a finite rational integral. It is the direct analogue of the wheel formula with $F$ replaced by the nested kernel $\mathcal F$.

Unlike the previous $F$, the kernel $\mathcal F$ is not visibly symmetric in $X,Y$. Interchanging the two trivalent rim neighbors at $o$ gives the corresponding alternative insertion with $\alpha,\beta$ exchanged, but this does not simply make every sector of (10) equal. The outstanding calculation is a finite iterated-integral reduction of this nested kernel against the three logarithmic kernels.

## Reusable insertion rule

The same construction is local. Start with a graph containing a trivalent vertex $o$ with incident parameters $\alpha,\beta,\gamma$. Subdivide the $\alpha$ and $\gamma$ edges, then replace the resulting star at $o$ by a triangle. Whenever the initial and resulting physical periods converge, the resulting graph period equals the initial physical integral with the insertion

\[
F(\alpha/\beta,\gamma/\beta).
\]

The operation adds two edges and one vertex, hence increases the loop number by one while preserving the logarithmic equality $N=2h$. Its valence effect must still be checked: the neighbor on the unsubdivided $\beta$ branch gains one degree. In the present construction that neighbor is trivalent in $W_4$, so the resulting graph remains in the target $\phi^4$ class. Choosing the central neighbor instead produces the five-spoke wheel, whose center has degree five and which is outside the target class.

This local rule is a framed rational insertion formula. It neither proves that all such insertions remain physical nor establishes coaction closure.

## Reproduction

The [script](zigzag-five-certificate.py) constructs the two Kirchhoff polynomials by spanning-tree enumeration, verifies (3)–(6) exactly, and checks the graph identifications against the seven-vertex circulant decompletion and $W_4$. It writes [zigzag-five-certificate.json](zigzag-five-certificate.json).

~~~sh
uv run --no-project --with sympy --with networkx python research/phi4-motivic-coaction/work/zigzag-five-certificate.py
~~~

The rational insertion is the substantive result of this note. The final $\zeta^{\mathfrak m}(7)$ evaluation is still an explicit remaining task.
