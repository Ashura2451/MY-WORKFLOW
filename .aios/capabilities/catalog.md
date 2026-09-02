# Engineering Capability Catalog

This catalog adopts useful workflow capabilities while remaining AIOS-native and executor-agnostic.

| Capability | Purpose | Trigger | Inputs | Outputs | Authority | Evidence Required |
|---|---|---|---|---|---|---|
| scope | Bound objective and acceptance criteria | New or unclear objective | Vision, architecture, repo truth | Bounded scope | Architect + Auditor | Explicit included/excluded scope |
| audit | Evaluate evidence and drift | Result returned or high uncertainty | Result Contract, repo truth | Audit decision | Architect + Auditor | Validation, diff, report |
| architect | Decide technical direction | Architectural tradeoff | Truth artifacts, decision context | Decision contract | Architect + Auditor | Options and rationale |
| develop | Modify repository | Approved Task Contract | Task Contract | Repository changes | Executor | Files changed and validation |
| check | Fast static or structural validation | Any meaningful change | Changed files, validation policy | Check results | Executor | Commands and output |
| verify | Runtime proof against acceptance criteria | Built behavior needs proof | Task Contract, running system, acceptance criteria | Verification result | Executor | Real runtime observations |
| test | Behavioral validation | Functional change | Task Contract, test suite | Test evidence | Executor | Commands and results |
| debug | Diagnose failure | Failed validation or runtime issue | Failure evidence | Cause and remediation | Executor | Reproduction and fix evidence |
| document | Keep docs accurate | Changed behavior or architecture | Change evidence | Updated docs | Executor or Architect | Affected docs listed |
| sync | Align truth and state | Completed audited work | Audit outcome | Updated state/truth if authorized | Architect + Auditor | Drift assessment |
| governance | Apply authority and risk policy | Any objective | Objective, risk factors | Autonomy and gates | AIOS Governance | Risk classification |
| AIOS audit | Audit contract compliance | Result Contract received | Contracts, evidence | Pass/remediate/escalate | Architect + Auditor | Contract completeness |
| handoff | Transfer state | Pause, completion, escalation | Current state and evidence | Handoff summary | Executor | Status and next actor |
| convergence | Reduce distance between truth and reality | Drift detected | Truth artifacts, repo truth | Next objective | Architect + Auditor | Drift evidence |
| bounded remediation | Retry safely | Validation failure | Failure evidence, retry budget | Remediation or block | Executor within limits | Attempt count and outcomes |
| capability discovery | Find optional skills, MCPs, tools, or current facts | New tool choice or unstable external dependency | Task Contract, project context, user consent | Candidate list or declined search | Executor or Architect by phase | Sources inspected and decision owner |

## Portability Notes

- These capabilities are inspired by mature AI engineering workflows, including JS Mastery capability names where useful.
- No capability depends on JS Mastery implementation files.
- Capability behavior is defined by AIOS contracts and governance.
Executable routing lives in `aios_control.policy.route_capabilities` and is adaptive: not every task runs every capability.
- Detailed Agent Skills directories should be added only when a capability needs progressive-disclosure instructions, scripts, references, or assets.
- See `agent_skills_compatibility.md` before implementing any capability as an Agent Skill.
