# Geometry of the exceptional eight-loop pairs

The conjectural pairs \(P_{8,30},P_{8,36}\) and \(P_{8,31},P_{8,35}\) admit small exact local comparisons, but those comparisons do not by themselves prove a Martin-sequence identity. This note records the graph geometry needed to formulate a smaller coefficient identity and one obstruction to turning the local replacement into a universal graph move.

## Source and computation

Vertex labels below are those in the [version-locked Panzer–Schnetz ancillary data](source/periods-1603.04289v2.txt). Each graph has ten vertices and twenty edges. The [script](exceptional-geometry.py) and [exact result](exceptional-geometry.json) enumerate deleted-edge cores, compare them by exact graph isomorphism, and retain explicit relabelings. Degree and triangle signatures are used only to reject impossible isomorphisms; every retained witness uses exact GraphMatcher enumeration.

    uv run --with networkx==3.7 research/martin-sequence-completeness/work/exceptional-geometry.py

No higher Martin prefix for the exceptional pairs is recomputed here.

## Maximum edge overlap

For either pair, the maximum common edge count under a vertex relabeling is exactly seventeen. Exhaustive deletion of two edges on each side gives no isomorphic cores. Deleting three edges gives explicit isomorphic cores. An overlap of nineteen would be impossible for two distinct simple regular graphs: the single removed and single added edge could not preserve all vertex degrees. Thus absence of an eighteen-edge core and existence of a seventeen-edge core prove the asserted maximum.

| Pair | Distinct three-edge replacements in source labels | Minimum number of changed vertices among these replacements | Largest common induced subgraph |
| --- | --- | --- | --- |
| \(P_{8,30},P_{8,36}\) | 6 | 5 | 7 vertices |
| \(P_{8,31},P_{8,35}\) | 2 | 6 | 7 vertices |

The last column comes from exhaustive induced deletion of one, two, and three vertices on both sides. There are no matching cores after one or two deletions, and there are matching seven-vertex cores. The result file distinguishes counts of subset pairs from counts of isomorphisms.

## Five-vertex comparison for the first pair

Starting with the data graph \(P_{8,30}\), remove

\[
\{13,\ 38,\ 9\,10\}
\]

and add

\[
\{18,\ 39,\ 3\,10\}.
\]

The resulting graph is isomorphic to \(P_{8,36}\). An explicit isomorphism from the modified source labels to the target labels is

| Source vertex | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Target vertex | 9 | 3 | 1 | 7 | 10 | 5 | 8 | 6 | 4 | 2 |

Only the five vertices \(\{1,3,8,9,10\}\) change their mutual edges. Vertex \(3\) keeps its two exterior neighbors \(2,6\); its other two incident edges move from the pair \(1,8\) to the pair \(9,10\), while the edge joining the latter pair moves to the former pair. This gives a concrete five-terminal replacement against one fixed seventeen-edge background.

The other five-vertex replacement is the automorphic version

\[
\{24,\ 47,\ 56\}\longmapsto\{27,\ 45,\ 46\}.
\]

The relation is not an ordinary four-vertex twist. In the original labels, \(P_{8,30}\) has one four-vertex cut leaving two components of size at least two, namely \(\{3,4,5,10\}\), whereas \(P_{8,36}\) has none. The known source already records that the exceptional pair is not connected by its established identities; the present calculation supplies a smaller explicit replacement to investigate.

## Six-terminal comparison

A different useful representative for the first pair is

\[
\{12,\ 38,\ 7\,10\}\longmapsto\{18,\ 27,\ 3\,10\}.
\]

The common graph has six boundary vertices \(\{1,2,3,7,8,10\}\), each of degree three, and interior vertices \(\{4,5,6,9\}\), each of degree four. The interior induces the path \(4-9-6-5\). The boundary induces the path \(1-3-2-10-8\), with \(7\) isolated in that induced subgraph.

For the second pair one may use

\[
\{12,\ 56,\ 79\}\longmapsto\{16,\ 27,\ 59\}.
\]

The common boundary is \(\{1,2,5,6,7,9\}\). Its interior \(\{3,4,8,10\}\) consists of an isolated vertex \(3\) and the triangle \(4-8-10-4\). The other optimal replacement exchanges \(6\) and \(7\).

Neither common seventeen-edge graph is planar. No automorphism of a common core can carry its first attachment to its second, because that would give an isomorphism of the completed graphs. Some interior deletions do make the common graph planar: \(4,5,6\) for the first representative, and every interior vertex \(3,4,8,10\) for the second. However, none of these decompleted cores has a plane embedding in which all six boundary vertices lie on one face. This is checked exactly by adjoining an apex joined to the six terminals and testing planarity. Thus a direct six-terminal circular-planar grove identity cannot be applied to these particular cores.

## Failure of a universal five-vertex move

The five-vertex replacement above is not Martin-invariant for arbitrary admissible backgrounds. Take \(C^8_{1,2}\) on vertices \(0,\ldots,7\), with edges joining cyclic differences \(1\) and \(2\). Replace

\[
\{01,\ 06,\ 34\}\longmapsto\{16,\ 03,\ 04\}.
\]

Both source and target are simple, four-regular, and cyclically six-edge-connected. The source has

\[
M(C^8_{1,2})=78,
\]

while the target has

\[
M(G')=86.
\]

These values are obtained by exact enumeration of complementary spanning-tree pairs after deleting vertex \(7\): the respective ordered counts are \(156\) and \(172\), divided by two. The primitive condition is checked by enumerating all nonempty vertex subsets up to size four; every cut of size four isolates one vertex. This is a counterexample to the unrestricted local-move claim, not to the period–Martin conjecture.

Therefore the exceptional relation must use an additional property of its specific common background. A proof based solely on the five changed vertices and their degree balance would be invalid.

## Remaining coefficient target

The first pair can now be treated as two three-edge attachments to one fixed background. The parent exploration develops the corresponding spanning-forest or determinant coefficient expressions. The useful outcome here is the exact support reduction together with limits on a naive symmetry proof: the common core has no sufficient automorphism, no circular-planar six-terminal embedding after the indicated decompletions, and the five-vertex replacement fails on another primitive graph.
