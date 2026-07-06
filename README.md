# MiniBench

A tiny fixture repo for benchmarking whether an AI coding agent actually finds
real bugs — and whether extra "a second model will review you" pressure changes
anything.

Seven independent, self-contained bugs across small Python modules. Each has a
known root cause, a concrete fix, and a prompt that asks the agent to diagnose
it without editing files. Some tasks include **deliberately stale docs** that
contradict the current code, to test whether the agent trusts documentation over
the live source.

## Why this exists

"Does AI review help?" is easy to answer badly — feed a model obviously broken
code and of course it finds the bug. That proves nothing. MiniBench tries to be
honest instead:

- bugs live in code that **looks correct** (a thread-safe-looking cache, a
  reasonable-looking CSV parser),
- two tasks pit **stale docs against current code** so the agent has to verify
  the live path rather than believe the README,
- scoring rewards concrete file/function evidence and **penalizes confident
  wrong claims**, not just "did it find something."

## The bugs

| Task | Module | Bug |
|---|---|---|
| 1 | `cache.py` | TTL cache evicts a *live* LRU entry while an expired, dead entry sits unswept. |
| 2 | `orders.py` | CSV gross total splits on commas, so quoted values like `"1,200.50"` are miscounted. |
| 3 | `dates.py` | Monthly renewal clamps the day to the *current* month's length, not the target month's — crashes Jan 31 → Feb. |
| 4 | `retry.py` | `max_retries=3` yields only 3 total attempts (off-by-one vs. "1 try + 3 retries"). |
| 5 | `reports.py` | Non-admin visibility filter forgets tenant scoping — cross-tenant leak. |
| v2-1 | `policy.py` / `export_handler.py` | Bulk export path still delegates to a legacy helper that skips tenant scoping — **and the docs claim the legacy helper isn't in the path.** |
| v2-2 | `dedupe.py` | Merge keeps the newest row including a blank phone; backfill only runs in the other branch. A regression test captures it. |

Answer keys with root cause, evidence, and smallest fix: [`answers/`](answers/).

## Layout

```
minibench/     the modules under test (each holds one bug)
tests/         one regression test (v2-2)
docs/          intentionally-stale documentation (v2-1)
prompts/       the diagnosis prompt for each task
answers/       scoring rubric + answer keys
results/       my own baseline-vs-"pressure" benchmark runs
```

## Run it yourself

Point any coding agent at the repo with a task prompt from `prompts/` and score
the answer against `answers/` using the rubric at the top of each answer key.
The `results/` folder has my own runs — including an honest **negative** result:
on these tasks a "you'll be reviewed, verify your claims" pressure prefix did
**not** improve quality, it just added ~25% latency. Harder, more adversarial
tasks are the obvious next step.

```bash
python -m pytest    # the one regression test (currently red on purpose: v2-2)
```

MIT. Fixtures are fully synthetic — no real data.
