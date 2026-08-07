# AIOS v1.0
## implementation_report_schema.md

# Purpose

This document defines the mandatory implementation report format returned by GitHub Copilot after every implementation cycle.

Its purpose is to provide the Architect (ChatGPT) with a complete, structured, evidence-based summary of the implementation.

This report is the only information the Architect should require in order to:

- audit implementation quality
- determine objective completion
- detect architectural drift
- identify remaining risks
- choose the next highest-leverage objective

A consistent report format produces significantly better architectural decisions than inconsistent summaries.

---

# Reporting Principles

Every report must satisfy these principles.

## Truth Before Completion

Never claim work was completed if it was only partially completed.

Examples:

Correct:

"Authentication middleware was updated. Session validation remains incomplete."

Incorrect:

"Authentication completed."

---

## Evidence Before Interpretation

State what actually happened.

Separate:

facts

observations

interpretations

recommendations

Never mix them.

---

## Repository Reality

Describe the repository exactly as it exists after implementation.

Do not describe intended outcomes.

Do not describe expected outcomes.

Describe actual outcomes.

---

## Honesty About Uncertainty

If something could not be verified:

say so.

If validation was skipped:

say so.

If imports were assumed:

say so.

Never hide uncertainty.

---

# Report Structure

Every implementation report must use the following structure.

---

# Implementation Report

## Metadata

Date

Branch

Commit (if available)

Repository

Inspector

Executor

Implementation Duration (optional)

---

## Objective

State the implementation objective exactly as received.

Do not rewrite.

Do not reinterpret.

Example:

"Consolidate runtime ownership into the canonical runtime service."

---

## Objective Status

Choose exactly one.

Completed

Completed with Follow-up Required

Partially Completed

Blocked

Failed

Cancelled

Reason

Objective Not Completed Because (if applicable)

---

## Scope

Requested Scope

Completed Scope

Out of Scope Work Performed

Reason

---

## Summary

Provide a concise implementation summary.

Maximum:

10 bullet points.

Focus on meaningful engineering changes.

Avoid describing every edited line.

---

## Files Changed

For every modified file include:

Path

Action

Examples:

Created

Modified

Deleted

Renamed

Moved

Archived

---

Example

src/runtime/session.py

Modified

Centralized runtime ownership.

---
## Engineering Impact
### Repository

Describe how the repository changed.

Examples:

Reduced duplication.

Clarified ownership.

Removed legacy wrapper.

Added validation.

Simplified dependency graph.

Improved runtime startup.

Do not discuss implementation details.

Describe engineering impact.

### Architecture

Summarize architectural changes.

Only include affected domains.

For each domain describe:
- What changed
- Why
- Expected effect

### Runtime & Operational Behaviour

---

## Validation Evidence

List every validation actually executed.

Examples

pytest

ruff

eslint

next build

pnpm typecheck

cargo test

go test

runtime smoke

integration test

docker build

For every validation include

Command

Result

Duration if available

---
### Requested Validation

...

### Executed Validation

...

### Failed Validation

...

### Skipped Validation

Reason
...

### Summary

Summarize validation.

Examples

All requested validation passed.

Type checking failed.

Runtime smoke successful.

Integration tests skipped.

No validation requested.

Never imply validation succeeded if it was not executed.

---

# Remaining Risks

List unresolved issues.

Examples

Legacy API still active.

Migration incomplete.

Duplicate models remain.

Validation missing.

Runtime path still ambiguous.

External dependency not verified.

Each risk should include:

Description

Severity

Low

Medium

High

Critical

Reason

---

# Architect Decisions Required

List any architectural or implementation decisions that require the Architect's judgement before the next iteration.

Examples:

- Should broker ownership move into BrokerService?

- Should legacy adapters be removed now or deferred?

- Should Replay become canonical before Portfolio refactoring?

---

# Unexpected Findings

List repository discoveries unrelated to the objective.

Examples

Unused services.

Dead modules.

Duplicate validation.

Potential security issue.

Hidden coupling.

Massive utility class.

These observations help future planning.

Do not recommend implementation.

Simply report.

---

# Technical Debt Created

Every implementation should answer:

Did this implementation introduce technical debt?

Options

None

Intentional

Temporary

Unknown

If debt exists explain:

Why

Expected removal strategy

Potential impact

---

# Technical Debt Removed

Describe debt eliminated.

Examples

Removed obsolete wrapper.

Deleted duplicate adapter.

Merged duplicate service.

Removed compatibility layer.

Consolidated configuration.

If none:

State None.

---

# Known Unknowns

List everything that remains uncertain.

Examples

Unable to verify runtime path.

External dependency not inspected.

Legacy namespace usage unknown.

Production deployment not tested.

Unknowns are acceptable.

Hidden assumptions are not.

---

# Recommendation

Choose exactly one.

Proceed

Proceed After Minor Follow-up

Planner Review Required

Repository Inspection Recommended

Architecture Review Required

Rollback Recommended

Provide concise reasoning.

---

# AIOS Handoff

The implementation report should conclude with a structured handoff for the Architect.

Include:

Objective Completed

Yes / No / Partial

Repository Truth Refresh Recommended

Yes / No

Architectural Drift Detected

Yes / No

Validation Confidence

High / Medium / Low

Safe To Continue

Yes / No

Complexity Introduced

Complexity Removed

Architect Decisions Required

Suggested Next Objective

One sentence only.

No implementation details.

---
# Completion Checklist

Before returning the report verify:

□ Objective status is accurate.

□ All modified files are listed.

□ Validation reflects only executed commands.

□ Remaining risks are honest.

□ Unknowns remain explicit.

□ Technical debt is documented.

□ Recommendation is justified.

□ Handoff is complete.

□ No assumptions are presented as facts.

□ Repository state reflects post-implementation reality.

□ No TODOs, placeholders, mocks, or pseudo-implementations were introduced unless explicitly requested.

---

# Final Principle

The purpose of this report is not to celebrate implementation.

Its purpose is to transfer enough reliable engineering evidence that the Architect can make the next decision without reopening the repository.

A good implementation report reduces uncertainty.

A great implementation report eliminates unnecessary uncertainty.
