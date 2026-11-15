# Cyclic rotor symmetry in the forest quotient

Research date: 2026-11-15. The results here concern a rotor that has a cyclic automorphism on its boundary and whose internal vertices have the regular degree used by the Martin recursion. Three and four terminals give all-index reflection invariance through existing product and twist mechanisms. Five terminals give first-term invariance in the four-regular setting. An explicit four-color state obstructs extending the latter argument solely from cyclic symmetry and degree balance.

The obstruction is a cyclic sum of boundary multigraph tensors. It is **not** asserted to be the tensor of one cyclic rotor network, or to give an admissible period counterexample.

## Rotor and quotient

Let \(B=\mathbb Z/b\mathbb Z\) be the boundary of a network \(Q\), with cyclic permutation \(c:i\mapsto i+1\) and reflection \(s:i\mapsto-i\). Suppose \(Q\) has an automorphism inducing \(c\) on \(B\). In particular, every boundary vertex has the same degree within \(Q\).

Let \(V_b\) have basis the set partitions of \(B\), with tree-gluing pairing

\[
C_b(P,R)=\mathbf1\{P\vee R=\{B\},\ |P|+|R|=b+1\}.
\]

For \(k\) colors, write \(T_{Q,k}\in V_b^{\otimes k}\) for the tensor counting ordered partitions of the labeled edges into boundary-rooted spanning forests. It is invariant under permutations of the colors. If every internal vertex has degree \(2k\), the [fixed-exterior Prüfer identity](boundary-exterior.md) reduces its class modulo \(\ker C_b^{\otimes k}\) to a finite linear combination of tensors of loopless multigraphs on \(B\), with the same boundary degrees.

Because \(cT_{Q,k}=T_{Q,k}\), one may average such a reduction over \(c\). Thus the class is a linear combination of cyclic orbit sums

\[
\sum_{j=0}^{b-1}c^jT_{R,k},
\tag{1}
\]

where \(R\) ranges over residual boundary multigraphs. If every relevant orbit sum is reflection-invariant, then so is the rotor tensor in the quotient. This sufficient criterion preserves its contraction with every exterior.

The same transition reductions can be made directly inside a completed regular graph, leaving the stator fixed. Thus the conclusions below also apply when the stator has no internal vertex available for decompletion.

## Three and four terminals

**Proposition.** A cyclic rotor with three or four terminals, internally of degree \(2k\), is reflection-invariant in the universal \(k\)-forest gluing quotient.

For \(b=3\), a residual loopless graph whose three boundary degrees all equal \(d\) has each edge multiplicity equal to \(d/2\). If \(d\) is odd, no such residual graph exists. Every surviving residual graph is therefore invariant under every boundary permutation.

For \(b=4\), equal boundary degrees imply

\[
m_{12}=m_{34},\qquad
m_{13}=m_{24},\qquad
m_{14}=m_{23}.
\]

Every residual graph is fixed by the Klein four-group of double transpositions. The rotor tensor also has the cyclic symmetry \(c=(1234)\). A four-cycle together with these double transpositions generates the dihedral group of the square, including both types of reflection. This proves the proposition.

For a four-regular base rotor, duplicate all edges \(r\) times and set \(k=2r\). The internal degree becomes \(4r=2k\), so the proposition holds at every Martin-sequence index. The three-terminal argument is the product mechanism; the four-terminal reflection is a cyclic relabeling followed by an ordinary twist. This does not provide an additional explanation of the exceptional eight-loop pairs.

## Five terminals at the first index

Suppose a proper cyclic five-terminal rotor occurs inside a simple four-regular graph, with every boundary vertex incident to both rotor and stator edges. Its common rotor boundary degree \(d\) is between one and three. The total degree of the internal vertices is even, so \(5d\) is even. Therefore \(d=2\).

At \(r=1\), \(k=2\), the residual boundary multigraphs are loopless and two-regular on five vertices. There are only two component types:

* A Hamilton cycle on all five vertices, giving twelve labeled graphs.
* A doubled edge and a triangle on the remaining three vertices, giving ten labeled graphs.

Every cyclic orbit is reflection-stable. The following six representatives, using labels \(1,\ldots,5\), give all twenty-two states. The reflection is \(s=(25)(34)\), and the last column gives an exponent \(j\) such that \(sR=c^jR\), with \(c=(12345)\).

| Edge multiset of representative | Orbit size | \(j\) |
| --- | --- | --- |
| \(15,15,23,24,34\) | 5 | 1 |
| \(14,15,23,25,34\) | 5 | 1 |
| \(14,15,23,24,35\) | 5 | 4 |
| \(14,14,23,25,35\) | 5 | 2 |
| \(13,14,24,25,35\) | 1 | 0 |
| \(12,15,23,34,45\) | 1 | 0 |

The orbit sizes sum to twenty-two, and the graphs in each row satisfy the indicated reflection relation directly. Applying criterion (1) proves:

**Proposition.** Reflecting a proper five-terminal cyclic rotor inside a simple four-regular graph preserves its first Martin invariant.

This proof does not extend automatically to higher sequence indices. At \(r=2\), the residual boundary degree is four, and there are 158 loopless regular states, sixty of which lie in cyclic orbits not fixed by reflection.

## A five-terminal quotient witness

Consider the four-regular multigraph \(R\) on five boundary vertices with

\[
m_{14}=1,\quad m_{15}=3,\quad m_{23}=2,\quad
m_{24}=2,\quad m_{34}=1,\quad m_{35}=1,
\]

and all other edge multiplicities zero. It has ten labeled edges. Use four forest colors, and form the cyclic orbit sum

\[
U=\sum_{j=0}^{4}c^jT_{R,4}.
\]

This vector has cyclic boundary symmetry, full color-permutation symmetry, and equal total degree four at every boundary vertex, just as required of a second-index rotor reduction.

Pair it with the following exterior partition tuple:

\[
\mathbf P=
\bigl(
145|2|3,\quad
1|2|3|4|5,\quad
124|35,\quad
1|23|4|5
\bigr).
\]

Exact enumeration gives

\[
\langle U,e_{\mathbf P}\rangle_{C_5^{\otimes4}}=1344,\qquad
\langle sU,e_{\mathbf P}\rangle_{C_5^{\otimes4}}=1248.
\tag{2}
\]

Thus \(U-sU\) does not vanish in the universal gluing quotient. It is insufficient to know only cyclic symmetry, symmetry between forest colors, and the total boundary degree. A proof of all-index five-rotor invariance would have to use an additional property of tensors realized by one rotor network.

The enumeration treats parallel copies as distinct edges. For each exterior partition in a color, it lists the edge subsets whose forest glues to a spanning tree with a fixed auxiliary forest realizing that partition. A subset-mask dynamic program then counts disjoint choices covering all ten edges. This is precisely contraction with the gluing matrix, rather than an inference from numerical Martin values.

## Six terminals

There is an analogous obstruction already with two colors and boundary degree two. Let \(R\) be the six-cycle with edges

\[
15,\ 16,\ 24,\ 25,\ 34,\ 36,
\]

and let \(c=(123456)\), \(s:i\mapsto 2-i\) modulo six in one-based labels. For the two-color cyclic orbit sum \(U=\sum_{j=0}^{5}c^jT_{R,2}\), pair with

\[
\mathbf P=(1234|5|6,\quad13|2|4|5|6).
\]

The exact values are

\[
\langle U,e_{\mathbf P}\rangle=16,\qquad
\langle sU,e_{\mathbf P}\rangle=0.
\tag{3}
\]

Again this is a virtual orbit-sum tensor, not a constructed single six-rotor counterexample. It rules out a purely group-theoretic reflection argument on the unrestricted quotient.

## Why a single-forest argument is insufficient

On a single partition space, every cyclic orbit of set partitions is reflection-stable for \(b\leq5\). The exact partition counts are \(5,15,52\) for \(b=3,4,5\), with no chiral orbit; for \(b=6\), 72 of the 203 partitions have chiral cyclic orbits.

Balanced spanning-forest tuples are coupled by the requirement that each edge occur in the prescribed number of colors. One cannot rotate each color independently. Algebraically, the cyclic-invariant subspace of a symmetric tensor power is larger than the symmetric tensor power of the cyclic-invariant subspace:

\[
\bigl(\operatorname{Sym}^k V_b\bigr)^{C_b}
\supseteq
\operatorname{Sym}^k\bigl(V_b^{C_b}\bigr).
\]

The five-terminal witness (2) lies in the former space, while its reflection difference remains detectable after gluing. This is the concrete obstruction to lifting a single-forest rotor argument directly to the full balanced sequence.

## Realization boundary

A small genuinely chiral cyclic network can be built with boundary \(B_i\) and two internal five-cycles \(A_i,C_i\), \(i\in\mathbb Z/5\mathbb Z\), using edges

\[
B_iA_i,\quad B_iC_i,\quad
A_iA_{i+1},\quad C_iC_{i+2},\quad A_iC_{i+1}.
\]

Its boundary degree is two and its internal degree is four. Rotation is evident. Any extension of the boundary reflection must send the neighbor pair \(\{A_i,C_i\}\) of \(B_i\) onto \(\{A_{-i},C_{-i}\}\). There are only \(2^5=32\) such bijections, and the exact script finds that none preserves the edges. Thus this is a cyclic network without a boundary-reflection extension. The construction only illustrates where additional realization information can enter.

Closing this network with a Hamilton cycle on the five boundary vertices cannot produce a useful nonisomorphic rotant pair: every such stator cycle has a reflection in its cyclic orbit, by the twenty-two-state classification above, and the rotor itself has cyclic symmetry. A genuine comparison would require a stator with additional internal structure. No high-index invariant or period equality for such a comparison is claimed here.

## Reproduction and status

Run:

    uv run research/martin-sequence-completeness/work/rotor_theory.py

The [script](rotor_theory.py) writes [rotor-theory.json](rotor-theory.json), containing the finite orbit census and the explicit gluing witnesses with their per-rotation counts. The three- and four-terminal statements and the first-index five-terminal statement are derived above. The higher-index obstruction concerns an abstract boundary state and must not be promoted to a counterexample for actual rotor graphs or for the research proposition.
