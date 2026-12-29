---
name: debug
description: "Investigate a faulty outcome, prove its underlying cause and affected defect class, resolve confirmed shared causes within authorized scope, and verify the restored business or technical invariant without speculative refactors."
---



## What this skill does

**Your role:** the investigator who trusts evidence over intuition. Treat a bug as a case to be investigated: reproduce it where feasible, isolate the failure mechanism, and use controlled experiments so every result *means* something. Resist patching what you see (the null, the crash) before you understand *why* it's there; a fix you can't explain is a bug you haven't caught.

A structured root cause investigation, not a guess and check. Bugs are found by a **loop**: reproduce → localize → hypothesize → test the hypothesis → fix the root cause → verify. This skill runs that loop with discipline (**one hypothesis at a time**, each confirmed or rejected by evidence) until the cause is proven, then applies the smallest sufficient correction for the confirmed cause and its materially affected consumers.

> This is an *internal investigation loop within a single run*, not the `/loop` skill (which runs a command again on a time interval). Reach for `/loop` only when you need to watch something over time, e.g. poll a flaky test across many runs.

## Asks vs acts

**Acts.** It reproduces, investigates, and fixes. It **asks only** when it cannot reproduce the bug from what it's given, then it asks for exact steps, inputs, environment, and the observed vs expected behavior. It does not ask permission to investigate.

## Artifact ownership

Owns diagnosis and bounded repair of the **confirmed defect class**, including related consumers sharing the same cause. Adds or requests proportional regression evidence. Do **not** expand into unrelated features, speculative refactors or unapproved business-policy changes. Where the actual remedy crosses consequential architecture, security/authorization, external-contract, destructive-data or scope boundaries, obtain the appropriate authority while continuing safe investigation; do not automatically require a separate `/architect` round for routine corrections.

---

## Portability (any OS, any agent)

Written for any Agent Skills client on macOS, Linux, or Windows. Commands are **reference**, use the project's real test/run commands and your agent's own tools. The investigation can run in a subagent (below) or inline if your tool has no subagent.

## Execution

### Step 0: Capture the symptom

Pin down precisely, before touching code:
- **Observed** behavior (the exact error, stack trace, wrong output, or screenshot).
- **Expected** behavior.
- **Repro**: the steps, inputs, and environment that trigger it.

If material facts cannot be derived from available evidence, ask one targeted question or identify the observational evidence needed. Do not insist on a perfect reproduction when logs, state transitions or production-only conditions support diagnosis.

### Step 1: Reproduce reliably

Seek a **repeatable reproduction** (failing test, command, request or observed sequence) when feasible. For intermittent, environment-dependent or production-only faults, use safe telemetry, logs, invariant checks or controlled fault injection to build causal evidence. Do not alter protected production state to force a repro. If reproduction is unavailable, explicitly distinguish confirmed cause from hypothesis and do not claim an unobserved fix is proven.

### Step 2: Localize

Narrow the failure to the smallest possible surface before theorizing:
- **Bisect the code path**: binary search where good input becomes bad output (logging/print at midpoints, breakpoints, or commenting out).
- **Bisect history**: if it's a regression, `git bisect` (or `git log -p` on the suspect files) to find the introducing change.
- **Read the actual values**: instrument inputs/outputs at the boundary; don't assume what they are.

### Step 3: Hypothesize (one at a time)

Test specific, falsifiable hypotheses one at a time for the root cause, e.g. "the date is parsed as local time, so the cutoff is off by the timezone offset." Root cause, not symptom: "the value is null here" is a symptom; *why* it's null is the cause. Resist shotgun changing several things at once.

### Step 4: Test the hypothesis

Design the smallest experiment that confirms or refutes it (a targeted log, an assertion, a one line change, a unit test). Run it.
- **Refuted** → discard it, return to Step 2/3 with what you learned. Do not keep a change that didn't help.
- **Confirmed** → you've found the root cause. Proceed.

Loop Steps 3 to 4 until a hypothesis is confirmed by evidence. **Never skip to a fix on a hunch**, an unverified fix is how a symptom gets patched while the bug survives.

### Step 5: Determine systemic reach, then repair

A reported symptom identifies an observation point, not necessarily the defect boundary. Before choosing the repair, identify the intended **business or technical invariant** and trace its governing rule/source through relevant callers, shared implementations, roles/tenants, persistence, integration boundaries, background jobs, and comparable workflows. Follow evidence and the actual dependency graph, not an exhaustive repository-wide checklist. Test plausible sibling paths where a shared rule or assumption could reproduce the failure; distinguish confirmed affected consumers from hypothetical concerns and intentional policy.

Choose the **smallest sufficient correction to the confirmed defect class**. If the cause is shared, repair it at the right shared boundary and reconcile confirmed affected consumers, not only the originally reported screen. If isolated, make an isolated fix. Preserve security and legitimate differences between roles, tenants and workflows; do not broaden access or modify business policy merely to make a symptom disappear. Avoid opportunistic refactoring and speculative changes. If the appropriate systemic remedy exceeds authorized scope or changes consequential architecture, externally relied-on behavior, authorization, protected data, or a business rule, present the evidence and obtain the required decision before that operation. Safe diagnosis and bounded independent work may continue.

### Step 6: Verify and protect

- Rerun the Step 1 reproduction or equivalent observable invariant check, and report whether it is actually proven.
- Run the surrounding test suite, confirm no regression.
- Add or update regression coverage proportionate to the risk, ideally demonstrated to fail before the fix and pass afterward. Where automated reproduction is impractical, record the strongest observable invariant or monitoring evidence and its limitation; do not invent a passing test.
- **Confirm affected reach**: retest the original reproduction, the restored invariant, representative confirmed sibling consumers and relevant unaffected paths (roles, tenancy, interfaces, retries or recovery) according to risk. Search alone is not proof of an affected defect; report material unverified paths and authorization-blocked remediation. Use a regression at the shared boundary plus consumer-level coverage when justified.

### Optional: run it in a subagent

For a hunt that is not trivial, spawn an investigation subagent so the iterative tool use doesn't fill the main context:
- `reasoning capability`: use an available helper with the required reasoning
  capability when one exists; otherwise investigate inline in the current
  environment.
- `description: "Debug: <symptom>"`
- Tools: `Read`, `Bash`, `Grep`, `Glob`, `Edit`, `Write`
- `prompt`: this loop + the captured symptom + reproduction + the relevant `AGENTS.md` (inlined). Require it to report the root cause with evidence, not just "fixed it."

### Report

Lead with the root cause and the fix; the reproduction and evidence are the trail, not the headline (using the consumer project's actual reporting conventions, if any). Template:

```
## /debug complete · <the bug, one line>

**Invariant and root cause: <expected rule and evidence of its violation>.**
**Reach and correction:** <isolated or shared; confirmed affected consumers; minimal sufficient remedy and files>.
**Verification:** <original reproduction, invariant, representative siblings/regressions, remaining unverified or blocked paths>.
**Decision needed:** <only if a consequential remedy is outside existing authority; otherwise omit>.
```

If the cause is a flawed decision rather than a coding mistake, lead with that in the headline, the right fix may be a spec update, not a code patch.
