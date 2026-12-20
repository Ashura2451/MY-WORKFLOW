# Architecture lens: cross-cutting standards

A shared standard is justified when multiple consumers need consistent behavior, an invariant crosses boundaries, or inconsistent implementations create material risk. Do not standardize a pattern merely because it is possible or because every area could be made uniform.

Inspect a proportionate sample of actual consumers and identify:
- the concrete inconsistency or invariant;
- its observed impact or credible failure mode;
- where the responsibility belongs;
- existing project/runtime conventions worth preserving;
- scope and exceptions that are genuinely different.

Define the smallest shared contract that resolves the problem: behavior, interface, ownership, error/failure semantics, compatibility expectations, and migration guidance. Include examples only when they clarify an otherwise ambiguous rule.

Choose enforcement proportionately. A type or API boundary, automated check, lint rule, tests, or review convention may fit; enforcement need not always be CI or a new dependency. State which existing violations are in scope, how old and new consumers coexist, and how the standard will be verified.

Do not declare every alternative pattern obsolete unless migration is authorized and safe. Preserve exceptions that have a real domain, platform, or performance reason. Avoid a repository-wide migration when a focused boundary solves the problem.
