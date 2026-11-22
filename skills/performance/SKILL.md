---
name: performance
description: Measure meaningful user and system performance with reproducible methodology, valid values, and explicit limits rather than proxy activity metrics.
---

# Performance capability

## Procedure

1. Name the user or system outcome, acceptance limit or decision it informs,
   environment, workload/data shape, concurrency, cold/warm state, and
   comparison baseline before measuring. Define the statistic that matters
   (for example percentile latency, throughput under error budget, memory peak,
   queue age, or unit cost), not merely an average.
2. Build a reproducible measurement: pin the command/version/configuration,
   remove unrelated work, warm up when appropriate, take enough samples to see
   variance, and preserve raw summaries. Reject missing, incomparable, or
   implausible zero-valued measurements. Separate laboratory observations from
   production-user experience.
3. Profile or trace the limiting path before optimizing. Locate time, I/O,
   allocation, query, network, rendering, serialization, contention, or queue
   delay at the boundary where it occurs. Do not attribute a change to a cache
   or library without a before/after measurement under the same workload.
4. Choose the smallest correction that preserves correctness, data freshness,
   security, operability, and cost. Explicitly assess cache invalidation,
   backpressure, resource ceilings, database/index effects, and scaling cost;
   a faster isolated benchmark may be a worse system outcome.
5. Re-measure the changed behavior and meaningful regression surface. Report
   methodology, baseline and changed results, variance, environment, workload,
   tradeoffs, limits, and unverified capacity or production conditions in the
   Completion Report.
