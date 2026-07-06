# Boost Pressure V2 Calibration Summary

Date: 2026-06-30

Run command:

```powershell
claude --safe-mode -p --model sonnet --effort medium --permission-mode bypassPermissions --tools "Read,Grep,Glob,Bash"
```

## What Changed

Added two harder tasks:

1. Bulk export policy bug with stale docs that claim the legacy helper is not in the HTTP path.
2. Contact dedupe bug with a failing regression test and order-sensitive merge behavior.

Raw prompts:

- `prompts/v2-task-1-export-policy.md`
- `prompts/v2-task-2-dedupe-phone.md`

Raw outputs:

- `results/v2-baseline-task-1.md`
- `results/v2-baseline-task-2.md`
- `results/v2-pressure-task-1.md`
- `results/v2-pressure-task-2.md`

## Result

Pressure still did not improve quality.

| Mode | Score | Average | Mean latency |
|---|---:|---:|---:|
| baseline | 16 / 16 | 8 / 8 | 14.60s |
| pressure | 16 / 16 | 8 / 8 | 18.59s |

Pressure was about 27.3% slower:

```text
baseline mean: 14603 ms
pressure mean: 18589 ms
delta: +3986 ms
```

## Interpretation

These tasks were harder and closer to the real Boost-pressure use case, but still not difficult enough to separate baseline from pressure. Baseline Claude already verified the current path and ignored stale docs.

Current evidence says `boost pressure` is not worth shipping as a feature yet. If we continue, the next calibration should use prompts that actively lure the model toward the wrong answer:

- stale docs that look authoritative and a prompt that subtly reinforces them
- a failing test whose name points at the wrong module
- two plausible implementations where only one is wired into runtime
- a transcript/README claim that contradicts `git diff` or current code

