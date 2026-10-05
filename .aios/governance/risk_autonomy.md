# Risk and Autonomy

## Risk Formula

Risk is assessed from:

```text
Impact x Blast Radius x Uncertainty x Irreversibility
```

## Risk Levels

- Low: documentation, isolated tests, formatting, safe cleanup.
- Medium: UI changes, API changes, dependency changes, moderate refactors.
- High: authentication, authorization, tenant isolation, schema changes, migrations, financial logic, infrastructure.
- Critical: destructive production operations, irreversible data operations, security boundary changes, major business policy changes.

## Autonomy Levels

- A0 Manual: approval required before execution.
- A1 Assisted: executor receives guidance and requests approval for meaningful steps.
- A2 Closed Loop: executor may inspect, implement, validate, and report within bounded scope.
- A3 Conditional Autonomy: executor may proceed through bounded remediation under explicit limits and escalation rules.

## Default Policy

- Low risk may use A2.
- Medium risk may use A1 or A2 depending on blast radius.
- High risk normally requires A1 plus stronger validation and review.
- Critical risk requires A0 approval gates and a task-bound approval record
  matching the objective. Any material objective or task-ID change invalidates
  the prior approval; the record is not a cryptographic identity assertion.
