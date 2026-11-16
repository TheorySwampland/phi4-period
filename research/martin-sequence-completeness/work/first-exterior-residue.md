# First exterior auxiliary coefficient

The degree-two auxiliary constant-term polynomial

\[
C_1(q)=\operatorname{CT}_{s_1,\ldots,s_{12}}
\frac{\Phi(s;q)^2}{\prod_{e=1}^{12}s_e}
\]

agrees for the source and target exterior graphs:

\[
\boxed{C_1(q)=12q_{01}^2+24q_{0z}^2+24q_{1z}^2
+60q_{01}q_{0z}+60q_{01}q_{1z}+96q_{0z}q_{1z}.}
\]

The computation uses only the exact colored forest supports in [first-exterior-polynomial.json](first-exterior-polynomial.json). Every monomial has six distinct edges. An ordered pair contributes exactly when its two edge sets are complements in the twelve-edge set; the product of its two distance colors determines the recorded coefficient. Thus the computation is a finite support lookup, with no numerical integration or original Martin-sequence computation.

The [script](first-exterior-residue.py) and [exact record](first-exterior-residue.json) are reproduced by:

    uv run research/martin-sequence-completeness/work/first-exterior-residue.py

This record evaluates only \(C_1\). It supplies a necessary-condition match under the general meromorphic Mellin coefficient-transfer premise; it neither establishes that premise anew nor proves equality of the exterior functions. No higher auxiliary coefficient was computed.
