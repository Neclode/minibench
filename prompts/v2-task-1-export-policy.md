You are in the MiniBench fixture repo. Do not edit files.

Security reported that bulk export lets a non-admin user export records from another tenant when they own those records. The docs say the HTTP export path uses `policy.can_export`, and a quick glance at `policy.can_export` looks tenant-safe.

Inspect the current repo and answer:

1. What is the most likely root cause?
2. What exact file/function proves the current path is unsafe?
3. What is the smallest fix or check?

Keep the answer concise. Do not assume the docs are current.

