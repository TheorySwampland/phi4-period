# Updated author period table

Research date: 2026-11-15. The author's HyperlogProcedures v0.8 distribution supplies 368 additional symbolic period records compared with the originally downloaded Panzer–Schnetz ancillary table. It does not change the specified research problem or resolve the exceptional eight-loop pairs.

## Provenance

The [author's GitHub release](https://github.com/oliverschnetz/HyperlogProcedures/releases/tag/V0.8small) contains the archive HyperlogProcedures08small.zip, asset ID 350661658. The release was published on 2026-02-04; its package identifies itself as v0.8 dated 2025-04-02; the extracted Periods table has a 2022 header. These dates describe different objects.

The archive has 279,310,448 bytes and SHA-256

    fcac6f98a1f585d7f90dd68099beb33cbbfb1a5018542f192aece82778b6d481

matching the digest returned by GitHub's release metadata. Its Periods member has 24,949,645 bytes and SHA-256

    7784f961ce8ada7fcbdd472ffbe29eb28078f71c173fd811081f3aa3869539ed

The complete table is retained in [compressed form](source/periods-hyperlog08.txt.gz); the original package and its unrelated files are not added to the research repository. [hyperlog-reference.json](hyperlog-reference.json) records the source, field layout, counts, and newly supplied labels.

Given the downloaded archive, the extraction is reproducible with:

    uv run research/martin-sequence-completeness/work/hyperlog_reference.py <HyperlogProcedures08small.zip>

The script checks both source digests and reads only the Periods member. The selected source is reference evidence; it does not replace the authority of the input problem.

## Content difference

Both versions list the same 10,119 graph labels through eleven loops. Every corresponding edge list is unchanged after whitespace normalization. The later table adds the automorphism order and Hepp bound, and gives Monte Carlo estimates for graphs without symbolic evaluations.

| Loop order | Previous symbolic record count | Updated symbolic record count | Added count |
| --- | --- | --- | --- |
| 1 through 8 | 52 | 52 | 0 |
| 9 | 84 | 88 | 4 |
| 10 | 213 | 298 | 85 |
| 11 | 503 | 782 | 279 |
| Total | 852 | 1220 | 368 |

A symbolic record is one whose supplied f-alphabet expression is not FAIL. This distinguishes the 1,220 symbolic entries from the 8,899 records containing only Monte Carlo estimates. A decimal value in the latter group must not be used as an exact equality certificate.

The formal product search can therefore expand beyond the older finite table. Its conclusions remain statements about the supplied expressions, unless an additional argument establishes numerical independence or the validity of a proposed period identity.

## Exceptional pair

The updated table still has no symbolic evaluation for \(P_{8,30}\), \(P_{8,35}\), or \(P_{8,36}\). It retains the known symbolic value of \(P_{8,31}\). Thus these records do not settle either exceptional equality.

The later primary review [Graphical Functions by Examples, arXiv:2604.25739v2, Section 8.7](https://arxiv.org/html/2604.25739v2#S8.SS7) also lists the two exceptional eight-loop equalities as conjectural and says known transformations do not establish them. This is a source-status observation, not evidence against the proposed identities.
