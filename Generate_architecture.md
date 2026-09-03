# Generate `.aios/architecture.md`

> Compatibility entrypoint. The canonical architecture is `.aios/architecture.md`; this prompt is not a second truth source.

You are working inside a repository with workspace access.

Task: generate or refresh `.aios/architecture.md` using the MY-WORKFLOW v2 architecture model.

`.aios/architecture.md` is canonical architectural truth. It defines intended domains, ownership, runtime boundaries, dependency rules, governance relationship, contracts, executor abstraction, and evolution strategy.

Inspect repository reality before writing. Distinguish intended architecture from observed repository reality. If architecture is inconsistent or uncertain, document the uncertainty instead of resolving it silently.

Return:

1. completed `.aios/architecture.md`
2. architectural uncertainties
3. suspected technical debt
4. confidence level
