# Bounded continuation of alternating exposure

Research date: 2026-11-15. The retained two-exposure frontier grows without reaching a new nine-vertex core or a fixed/permuted gamma-one target. The continuation stops at exactly 150,000 total records, with 1,015 eleven-vertex reduction jobs retained. It does not establish exhaustion of this component.

## Preserved move class

The run resumes [the 40,000-record checkpoint](alternating-star-exposure-40000.json.gz), preserving its 38 marked seeds and both exposure stages:

* Stage 1 twists across a separator containing exactly one marked center.
* Stage 2 twists across a separator containing the other center; the first may also belong to it.
* Subsequent reduction contracts positive three-stars first, applies safe four-star reflections, and allows signed compensated twists only at ten or fewer vertices.

No new insertion or exposure stage is added. The retained 5,750 known reduction states and all previously processed new states are reused. The 1,116 first-stage states and 1,008 second-stage twist outputs do not change during this continuation. The [earlier note](alternating-star-exposure.md) records the construction of those stages.

The script now supports stopping at the first new reduced core, with its parent chain and cut readback. It also supports a hard total-record limit. If that limit interrupts a job, the job remains explicitly queued; a future resume can repeat its unfinished move enumeration while canonical graph/gamma deduplication retains already accepted outputs.

## Terminal result

| Quantity | At the resumed checkpoint | At the final checkpoint |
| --- | ---: | ---: |
| New search records, excluding 5,750 known anchors | 40,001 | 144,250 |
| New weighted graphs, forgetting role records | 39,783 | 144,014 |
| Processed jobs | 28,485 | 143,235 |
| Pending jobs | 11,516 | 1,015 |
| New ten-vertex states | 510 | 3,073 |
| New nine-vertex cores | 0 | 0 |

The continuation adds 104,249 records and completes 114,750 jobs. It adds 2,563 ten-vertex states; all 3,073 lower states are processed at the final checkpoint. They carry 14 distinct gamma counters, recorded exactly in the compact summary. There is no gamma conflict and no target hit. No endpoint certificate is produced.

The final pending jobs are all eleven-vertex reduction jobs. The partially processed job `[2, 0, 148428, "reduction"]` is requeued explicitly. Its accepted outputs remain in the state list, so the hard stop does not lose its unexamined continuation.

The cumulative move counts are 72,305 contraction attempts, 869,612 safe reflection outputs, and 87,698 lower-vertex signed twist outputs, in addition to the unchanged exposure stages. The continuation itself accounts for 51,241 contractions, 692,942 safe reflections, and 73,184 lower twists. These are generated-move counts, including outputs already known canonically.

## Bound and remaining scope

The first continuation segment reaches 140,000 new records in 141.70 seconds. Using only the remaining headroom of the same authorized bound, a second resume reaches the hard total of 150,000 records in another 30.51 seconds. The combined search timers are 172.22 seconds, below the 180-second cumulative bound. The archive's `total_elapsed_seconds` also includes 43.37 seconds from older runs; it is not the time spent in this continuation.

The exact unresolved work is the saved eleven-vertex reflection/contraction frontier and any lower states it subsequently generates under the same rules. The component is finite in principle by the signed edge-coefficient bound, but this run does not supply a useful upper bound on its remaining size. It makes no claim about a third exposure stage, additional insertions, other marked seeds, rational/chamber-dependent profiles, or unrestricted eleven-vertex twists.

The added ten-vertex states do not invalidate the [one-auxiliary reduced-core obstruction](one-saturated-closure.md), which intentionally omits inert graph families. They remain valid possible seeds for later two-auxiliary constructions, outside this fixed continuation.

## Record

* [Final checkpoint](alternating-star-exposure-144250.json.gz) and [compact summary](alternating-star-exposure-144250-summary.json).
* [Intermediate checkpoint](alternating-star-exposure-140000.json.gz) and [its summary](alternating-star-exposure-140000-summary.json).
* [Search script](alternating_star_exposure.py).
* [Gamma charge diagnostic](gamma-charge-diagnostic.md), recording complementary-pair antisymmetry and the vertex-count first moment without rechecking the earlier analytic theorem.

Both checkpoints retain exact weighted edges, gamma counters, parent moves, role records, queues, source hashes, and bounds. The original 40,000-record checkpoint is preserved.
