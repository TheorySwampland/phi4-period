# Rose incidence route

Date: 2026-11-15. The entry was reread in full. This computes higher weight-four face maps, rather than another middle-degree period count. It uses only the split toric geometry of rose graphs and does not depend on candidate graph duality or subdivision comparisons.

## Exterior coefficient rule

Let X be a smooth proper split toric variety of dimension d, with full toric boundary D and torus T. Write M=Hom(T,Gₘ) and N=Hom(Gₘ,T) for the character and cocharacter lattices. Properness and torus duality give

\[
H^{d+r}(X,D)=H_c^{d+r}(T)
\cong\bigwedge^{d-r}N_{\mathbb Q}\otimes\mathbb Q(-r).
\]

Indeed, H^{d−r}(T)=∧^{d−r}M_Q⊗Q(−d+r), and compact-support duality gives the displayed formula. In particular the weight-four coefficient is

\[
\boxed{H^{d+2}(X,D)
\cong\bigwedge^{d-2}N_{\mathbb Q}\otimes\mathbb Q(-2).}
\]

Let F be the boundary divisor indexed by a primitive ray v∈N. Its torus has cocharacter lattice N_F=N/Zv. The partial boundary map in this weight is

\[
\partial_F:
\bigwedge^{d-3}(N_F)_{\mathbb Q}\otimes\mathbb Q(-2)
\longrightarrow
\bigwedge^{d-2}N_{\mathbb Q}\otimes\mathbb Q(-2),
\]

\[
\boxed{\partial_F(\eta)=v\wedge\widetilde\eta.}
\]

The formula is independent of the choice of lift. It follows by dualizing the logarithmic residue of a character: Res_F(dlog χᵐ)=⟨m,v⟩. All maps are algebraic realization maps. We use the orientation convention fixed by this residue formula; a different uniform boundary convention introduces the corresponding incidence signs.

For two incident divisors, successive insertions anticommute. Thus this is a coefficient system compatible with flags of faces, not merely a collection of isomorphic Tate vector spaces. Products of rose faces obey the same rule by Künneth and the direct-sum decomposition of their torus lattices.

## Four-edge rose

For the rose R₄ with four tadpoles, Brown’s graph model is the three-dimensional permutohedral variety. Its lattice is

\[
N_4=\mathbb Z^4/\mathbb Z(1,1,1,1).
\]

The fourteen boundary divisors correspond to nonempty proper subsets I of {1,2,3,4}; the primitive ray is

\[
v_I=\sum_{i\in I}e_i.
\]

Each divisor is a product of rose models of total dimension two. Its top compactly supported torus class is Q(−2), in relative degree four. Eight divisors, with |I|=1 or 3, have an R₃ factor; the other six have two R₂ factors.

The partial boundary maps assemble as

\[
\boxed{
\mathbb Q(-2)^{14}\longrightarrow
H^5(P^{R_4},D)=N_{4,\mathbb Q}\otimes\mathbb Q(-2),
\qquad e_I\longmapsto v_I.
}
\]

In the coordinates dual to the character basis e_i*−e_4*, the column is

\[
(\mathbf1_{1\in I}-\mathbf1_{4\in I},
\mathbf1_{2\in I}-\mathbf1_{4\in I},
\mathbf1_{3\in I}-\mathbf1_{4\in I})^t.
\]

The matrix has rank three and kernel dimension eleven. A complete explicit relation set is

\[
e_I-\sum_{i\in I}e_{\{i\}}quad(2\leq|I|\leq3),
\qquad
\sum_{i=1}^{4}e_{\{i\}}.
\]

There are ten relations of the first kind and one of the second. They are independent and span the kernel. In particular this relates the higher class from an R₃ face to classes from products of R₂ faces. It is a relation between derived face classes, not a claim about products of physical amplitudes.

## Five-edge rose

The four-dimensional model P^{R₅} has thirty ray facets and 150 two-dimensional faces. A two-dimensional face corresponds to a nested flag I⊊J of nonempty proper subsets of {1,…,5}. Its torus has dimension two and contributes one Q(−2) in relative degree four.

Put N=N₅. The weight-four orbit-filtration row is

\[
\boxed{
C_2=\mathbb Q(-2)^{150}
\xrightarrow{d_2}
C_3=\bigoplus_I(N/\mathbb Qv_I)\otimes\mathbb Q(-2)
\xrightarrow{d_3}
C_4=\bigwedge^2N_{\mathbb Q}\otimes\mathbb Q(-2).
}
\]

The dimensions are 150,90,6. With the primitive complex orientation, the column for I⊊J has entries [v_J] in the I summand and [v_I] in the J summand. The next map is

\[
d_3((w_I)_I)=\sum_Iv_I\wedge\widetilde w_I.
\]

Therefore d₃d₂=0 directly: the two terms for a flag are v_I∧v_J and v_J∧v_I. Individual two-step partial boundary maps need not vanish; their incidence sum vanishes.

The exact matrices give

\[
\operatorname{rank}d_2=84,\qquad
\operatorname{rank}d_3=6,
\qquad
H^\bullet(C_\bullet)=(\mathbb Q(-2)^{66},0,0).
\]

These ranks give a finite, compatible system of all weight-four partial boundary maps among the relevant R₃ and product faces, R₄-type facets, and the R₅ body.

## Which class survives where

The interpretation depends on the ambient complex. In the toric orbit filtration of the proper variety P^{R₅}, the displayed row computes its weight-four absolute cohomology. Purity of each torus term prevents higher differentials from mixing it with another weight. Thus the 66-dimensional left kernel is H⁴(P^{R₅})=Q(−2)⁶⁶.

For the boundary alone, omit C₄. Then the cokernel of d₂ has dimension six. It is the weight-four part of H⁵(D), and the partial boundary map identifies it with

\[
H^6(P^{R_5},D)=\bigwedge^2N_{\mathbb Q}\otimes\mathbb Q(-2).
\]

Thus higher Q(−2) classes survive in relative degree six. They are not middle-degree rose graph periods. The ordinary graph motive is H⁴(P^{R₅},D)=Q(0), normalized by the simplex.

The 66-dimensional absolute H⁴ injects into H⁴(D): its kernel would be the image of Q(0)=H⁴(P^{R₅},D), which is zero by weights. This displays both phenomena needed in the broader skeleton calculation: an ambient Tate subspace excluded from the middle relative graph motive, and higher relative Tate classes propagated by explicit face maps.

## Relevance to a finite residue kernel

This supplies the weight-four coefficient system for every monomial/rose factor appearing among small graph faces. One can now identify its face maps by lattice vectors and exterior insertion, rather than discarding all such faces because their middle-degree periods are rational. The finite matrices also retain the relations among different embeddings of those factors.

To construct the all-graph residue kernel, these toric coefficients still have to be coupled to the nonmonomial complements, such as banana and theta faces, with the actual restriction and localization maps. The completed theta calculation handles one such assembly in weight two. No claim is made that the toric subsystem alone excludes ζᵐ(2) from every projective graph-period space.

## Calculation artifact

[rose_incidence.py](rose_incidence.py) constructs the primitive rays, quotient lattices, both nested-flag maps, and their exact ranks. The output [rose-incidence.json](rose-incidence.json) retains the 3-by-14 matrix and the full 90-by-150 and 6-by-90 matrices with their indices. It was run using

```sh
uv run --no-project --with sympy==1.14.0 python research/phi4-motivic-coaction/work/rose_incidence.py
```

The result is rank three and kernel eleven for R₄; dimensions 150,90,6, ranks 84,6, and zero composition for R₅. The geometric interpretation and functoriality come from the character-residue derivation above, rather than from the rank checks alone.
