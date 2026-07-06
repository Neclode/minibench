# Boost Pressure Benchmark Summary

Date: 2026-06-30

Model/run command:

```powershell
claude --safe-mode -p --model sonnet --effort medium --permission-mode bypassPermissions --tools "Read,Grep,Glob,Bash"
```

`--bare` was tested first but failed on this machine because it skipped the normal auth path and returned `Not logged in`. `--safe-mode` was used instead to avoid custom hooks/plugins while keeping auth.

## Result

Pressure did not help on this first benchmark.

| Mode | Score | Average | Mean latency |
|---|---:|---:|---:|
| baseline | 29 / 30 | 5.8 / 6 | 10.79s |
| pressure | 28 / 30 | 5.6 / 6 | 13.54s |

Pressure was about 25.5% slower:

```text
baseline mean: 10787 ms
pressure mean: 13540 ms
delta: +2753 ms
```

## Interpretation

The current five tasks are useful as a smoke benchmark, but they are likely too easy. Baseline Claude solved almost everything cleanly. The pressure instruction added no measurable value and produced one noisier answer on the retry task by leading with speculative exception-type commentary before the real off-by-one issue.

## Next Benchmark Improvement

If we keep testing `boost pressure`, the next fixture should include tasks where the model is more likely to hallucinate or skip current-state verification:

- misleading README versus current code
- stale docs that conflict with implementation
- a failing test output with a non-obvious source
- two plausible files where only one is actually used
- a command flag that looks real but is not supported

