# Fully distinct auxiliary-core probe

Research date: 2026-11-15. The remaining candidate \(K_{31,3}\) versus \(K_{35,1}\) passes every fixed-parameter comparison on the six permutations of \((3,2,1)\). The six-term \(S_3\) sums agree as well. This first fully distinct positive integer triple therefore leaves the pointwise candidate viable; it does not prove a parameter identity or an original Martin-sequence identity.

The [standalone probe](telescoping_core_distinct.py) uses the existing `Martin` recurrence and `specialized_matrix` from [symmetrized_core.py](symmetrized_core.py), at regular degree \(4(3+2+1)=24\). It evaluates the left and right cores consecutively for each parameter triple, with one shared cache. Neither the proved \(30/36\) pair nor any original-sequence prefix is evaluated. The older [\((2,1,1)\) record](telescoping-core-probe.json) and its script remain unchanged; their hashes are retained in the new [exact result](telescoping-core-distinct.json).

## Exact comparison

Let

\[
C=639080123221009207916494848000000000000.
\]

For each displayed parameter assignment, the two raw Martin values agree and equal \(C\) times the entry below:

| Parameter assignments | Common value divided by \(C\) |
| --- | ---: |
| \((3,2,1),(3,1,2)\) | \(1265967567158281853139\) |
| \((2,3,1),(2,1,3)\) | \(2769158456245874984399\) |
| \((1,3,2),(1,2,3)\) | \(4694880869242408513913\) |

All six assignments are distinct, so their permutation multiplicity is one. Both symmetrized sums are exactly

\[
C\cdot17460013785293130702902
=11158347761345653377564402376371856077714301648896000000000000.
\]

The result also compares every fixed parameter frame \(\pi\in S_3\), testing the six values of

\[
M\bigl(K_{31,3}(a,b,c)\bigr)
-M\bigl(K_{35,1}((a,b,c)_\pi)\bigr).
\]

The identity frame and the exchange \(b\leftrightarrow c\) give zero at all six tested points. Each of the other four frames fails at a completed comparison. This is a statement about the tested orbit and its resulting necessary conditions, not a proof that either surviving frame works for all parameters.

## Budget and retained record

The single run completed all twelve evaluations in 15.35 seconds, using 21,136 cached states, 443,187 recurrence calls, and 1,008 cut factorizations. It stayed below the prescribed 200,000-state and 120-second limits. No follow-up run occurred.

The probe checkpoints each completed side, enforces the cache cap at insertion, and uses a wall-clock alarm in addition to the recurrence's existing time checks. If interrupted, it retains finalized cache entries and the active parameter/side; this run completed and needed no cache checkpoint. The JSON retains every exact integer value, all fixed-frame differences, the full summed comparison, timing, cache statistics, and the implementation hash.

Reproduction command:

    uv run --with networkx --with pynauty research/martin-sequence-completeness/work/telescoping_core_distinct.py
