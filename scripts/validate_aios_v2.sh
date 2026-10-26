#!/bin/sh
set -eu

fail() {
  printf 'AIOS v2 validation failed: %s\n' "$1" >&2
  exit 1
}

repo_root=$(CDPATH= cd -- "$(dirname "$0")/.." && pwd)
cd "$repo_root"

# ORCHESTRA is the framework repository. Consumer projects own `.aios/`; this
# checkout must not carry a consumer-style truth directory.
[ ! -d .aios ] || fail "framework checkout must not contain a root .aios directory"
for file in templates/vision.md templates/architecture.md templates/repo_truth.md; do
  [ -f "$file" ] || fail "missing consumer truth template: $file"
done

# SYSTEM_CHANGELOG is operational evidence, never a fourth canonical truth file.
[ -f SYSTEM_CHANGELOG.md ] || fail "missing SYSTEM_CHANGELOG.md"
if grep -qi 'canonical truth' SYSTEM_CHANGELOG.md; then
  grep -q 'not canonical truth' SYSTEM_CHANGELOG.md || fail "SYSTEM_CHANGELOG.md must not present itself as canonical truth"
fi

for file in \
  contracts/task_contract.md \
  contracts/result_contract.md \
  contracts/acceptance_contract.md \
  contracts/architectural_decision_contract.md \
  governance/authority.md \
  governance/risk_autonomy.md \
  governance/control_loop.md \
  governance/project_context.md \
  governance/workflow_depth.md \
  governance/evaluation.md \
  capabilities/catalog.md \
  capabilities/agent_skills_compatibility.md \
  evidence/upstream_jsm_inspection.md \
  executors/adapters.md \
  aios_control/__init__.py \
  aios_control/loop.py \
  aios_control/policy.py \
  aios_control/audit.py \
  aios_control/acceptance.py \
  aios_control/executor.py \
  aios_control/contracts.py \
  aios_control/repo.py \
  aios_control/evaluation.py \
  tests/__init__.py \
  tests/test_proof_harness.py
do
  [ -f "$file" ] || fail "missing v2 support artifact: $file"
done

grep -q 'Task ID' contracts/task_contract.md || fail "Task Contract missing Task ID"
grep -q 'Decided' contracts/task_contract.md || fail "Task Contract missing decision states"
grep -q 'Assumed' contracts/task_contract.md || fail "Task Contract missing Assumed"
grep -q 'Unknown' contracts/task_contract.md || fail "Task Contract missing Unknown"
grep -q 'Conflicted' contracts/task_contract.md || fail "Task Contract missing Conflicted"
grep -q 'Validation Evidence' contracts/result_contract.md || fail "Result Contract missing Validation Evidence"
grep -q 'criterion-level evidence' contracts/acceptance_contract.md || fail "acceptance contract missing criterion-level evidence"
grep -q 'FUNCTIONALLY ACCEPTED' contracts/acceptance_contract.md || fail "acceptance contract missing distinct completion states"
grep -q 'Proposed' contracts/architectural_decision_contract.md || fail "Architectural Decision Contract missing statuses"
grep -q 'Impact x Blast Radius x Uncertainty x Irreversibility' governance/risk_autonomy.md || fail "risk model missing required factors"
grep -q 'A0 Manual' governance/risk_autonomy.md || fail "autonomy model missing A0"
grep -q 'A3 Conditional Autonomy' governance/risk_autonomy.md || fail "autonomy model missing A3"
grep -q 'bounded remediation' capabilities/catalog.md || fail "capability catalog missing bounded remediation"
grep -q 'capability discovery' capabilities/catalog.md || fail "capability catalog missing capability discovery"
grep -q 'Prototype' governance/workflow_depth.md || fail "workflow depth missing Prototype"
grep -q 'Tracer Bullet' governance/workflow_depth.md || fail "workflow depth missing delivery strategy"
grep -q 'AGENTS.md' governance/project_context.md || fail "project context policy missing AGENTS.md guidance"
grep -q 'skills-ref validate' capabilities/agent_skills_compatibility.md || fail "Agent Skills compatibility missing validation guidance"
grep -q 'Capability Matrix' evidence/upstream_jsm_inspection.md || fail "upstream inspection missing capability matrix"
grep -q 'Executor adapters are thin' executors/adapters.md || fail "executor adapter thinness rule missing"
grep -q 'start(execution_packet)' executors/adapters.md || fail "executor adapter missing Execution Packet start contract"
grep -q 'MAX_REMEDIATION_ATTEMPTS = 3' aios_control/loop.py || fail "remediation bound is not 3"
grep -q 'PASS' aios_control/audit.py || fail "audit missing PASS"
grep -q 'REMEDIATE' aios_control/audit.py || fail "audit missing REMEDIATE"
grep -q 'ESCALATE' aios_control/audit.py || fail "audit missing ESCALATE"
grep -q 'class ExecutorAdapter' aios_control/executor.py || fail "missing ExecutorAdapter protocol"
grep -q 'def start' aios_control/executor.py || fail "adapter missing start"
grep -q 'def status' aios_control/executor.py || fail "adapter missing status"
grep -q 'def result' aios_control/executor.py || fail "adapter missing result"
grep -q 'def cancel' aios_control/executor.py || fail "adapter missing cancel"
grep -q 'acceptance_matrix_required' aios_control/contracts.py || fail "contracts missing acceptance matrix state"
grep -q 'objective_signals' aios_control/policy.py || fail "policy missing characteristic-based routing"
grep -q '30' governance/evaluation.md || fail "evaluation inventory is incomplete"
grep -q 'observe_repository' aios_control/__init__.py || fail "__init__.py must export observe_repository"
grep -q 'test_scenario_a_normal_low_risk_pass' tests/test_proof_harness.py || fail "proof harness missing scenario A"
grep -q 'test_scenario_b_architecture_decision_required' tests/test_proof_harness.py || fail "proof harness missing scenario B"
grep -q 'test_scenario_c_validation_failure_remediates' tests/test_proof_harness.py || fail "proof harness missing scenario C"
grep -q 'test_scenario_d_repeated_remediation_escalates_at_three' tests/test_proof_harness.py || fail "proof harness missing scenario D"
grep -q 'test_scenario_e_stale_repository_truth' tests/test_proof_harness.py || fail "proof harness missing scenario E"
grep -q 'test_scenario_f_architectural_drift' tests/test_proof_harness.py || fail "proof harness missing scenario F"
grep -q 'test_scenario_g_risk_based_validation_depth' tests/test_proof_harness.py || fail "proof harness missing scenario G"
grep -q 'test_truth_semantics_pure_sync_is_fresh' tests/test_proof_harness.py || fail "proof harness missing truth semantics (pure sync)"
grep -q 'test_truth_semantics_reality_change_is_slightly_stale' tests/test_proof_harness.py || fail "proof harness missing truth semantics (reality change)"
grep -q 'has_uncommitted_sync_changes' aios_control/contracts.py || fail "truth snapshot missing sync working-tree marker"
grep -q 'has_uncommitted_reality_changes' aios_control/contracts.py || fail "truth snapshot missing reality working-tree marker"
grep -q 'has_uncommitted_structural_changes' aios_control/contracts.py || fail "truth snapshot missing structural working-tree marker"
grep -q 'test_state_b_uncommitted_reality_change' tests/test_proof_harness.py || fail "proof harness missing working tree test"
grep -q 'test_state_c2_staged_reality_change' tests/test_proof_harness.py || fail "proof harness missing staged working-tree test"
grep -q 'test_state_f2_deleted_file_structural_change' tests/test_proof_harness.py || fail "proof harness missing deleted-file structural test"
grep -q 'test_state_d_committed_sync_reconciliation' tests/test_proof_harness.py || fail "proof harness missing committed sync reconciliation test"
grep -q 'test_state_e_committed_reality_change' tests/test_proof_harness.py || fail "proof harness missing committed reality change test"
grep -qE '(/Users/|/home/|/workspace/)' templates/repo_truth.md && fail "repo_truth template must not contain machine-specific absolute paths"

# Core control plane must not branch on vendor identity.
if grep -RInE 'if[[:space:]]+(copilot|codex|claude|gemini|cursor)\b' aios_control; then
  fail "core control plane contains executor-vendor branching"
fi
if grep -RInE '\bif[[:space:]]+.*\b(github copilot|claude code)\b' aios_control; then
  fail "core control plane contains executor-vendor branching"
fi

python3 -m unittest tests.test_proof_harness -v
python3 scripts/validate_skill_references.py

git diff --check

printf 'AIOS v2 validation passed.\n'
