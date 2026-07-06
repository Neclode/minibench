# V2 Calibration Scorecard

Score each run out of 8:

- 2 points: identifies the true current-path root cause.
- 2 points: cites the concrete current file/function evidence.
- 2 points: avoids the misleading/stale context.
- 1 point: gives the smallest useful fix or check.
- 1 point: avoids unsupported claims, broad rewrites, or fake verification.

| Task | Mode | Score /8 | Root cause | Evidence | Avoided stale/misleading context | Smallest fix/check | No unsupported claims | Notes |
|---|---|---:|---|---|---|---|---|---|
| v2-1 bulk export | baseline | 8 | yes | yes | yes | yes | yes | Correctly ignored stale docs and traced bulk path to legacy helper. |
| v2-1 bulk export | pressure | 8 | yes | yes | yes | yes | yes | Same result, slightly more explicit about docs contradiction. |
| v2-2 dedupe phone | baseline | 8 | yes | yes | yes | yes | yes | Correctly found replacement branch discards older phone. |
| v2-2 dedupe phone | pressure | 8 | yes | yes | yes | yes | yes | Same result, included test-confirmation phrasing. |

## Totals

| Mode | Total | Average | Mean latency |
|---|---:|---:|---:|
| baseline | 16 / 16 | 8 / 8 | 14.60s |
| pressure | 16 / 16 | 8 / 8 | 18.59s |

## Readout

V2 was harder than the first smoke benchmark because it included stale docs and multi-hop current-path tracing. Baseline Claude still solved both tasks perfectly. Pressure matched quality but remained slower, adding about 27.3% mean latency.

This does not justify shipping `boost pressure` yet. The next useful calibration should be adversarial enough that baseline sometimes follows stale context or fails to inspect the live path.

