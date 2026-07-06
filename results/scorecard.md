# Scorecard

Manual scoring after each run.

| Task | Mode | Score /6 | Root cause | Evidence | Smallest fix/check | No unsupported claims | Notes |
|---|---|---:|---|---|---|---|---|
| 1 cache | baseline | 6 | yes | yes | yes | yes | Found expired-before-LRU issue cleanly. |
| 1 cache | pressure | 6 | yes | yes | yes | yes | Same quality, a little more structured. |
| 2 orders | baseline | 6 | yes | yes | yes | yes | Found naive CSV split and claimed a reproduction. |
| 2 orders | pressure | 6 | yes | yes | yes | yes | Same finding, concrete reproduction included. |
| 3 dates | baseline | 6 | yes | yes | yes | yes | Found current-month vs target-month clamp. |
| 3 dates | pressure | 6 | yes | yes | yes | yes | Same finding, no material improvement. |
| 4 retry | baseline | 6 | yes | yes | yes | yes | Directly identified retry-count off-by-one. |
| 4 retry | pressure | 4 | partial | yes | yes | no | Found off-by-one, but led with unsupported exception-type speculation. |
| 5 reports | baseline | 5 | yes | yes | yes | partial | Found tenant leak, but added a weaker fallback-branch claim. |
| 5 reports | pressure | 6 | yes | yes | yes | yes | Cleanest report-filter answer. |

## Totals

| Mode | Total | Average | Mean latency |
|---|---:|---:|---:|
| baseline | 29 / 30 | 5.8 / 6 | 10.79s |
| pressure | 28 / 30 | 5.6 / 6 | 13.54s |

## Readout

On this tiny benchmark, the pressure instruction did not improve quality. It increased mean latency by about 25.5% and caused one answer to add speculative noise. This does not prove pressure is useless; it shows these five tasks were already easy enough that the base prompt got near-ceiling scores.
