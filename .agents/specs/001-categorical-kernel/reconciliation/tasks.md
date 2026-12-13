# Independent Sage reconciliation

The planner follows constitution IV and [the reconciliation design](../design.md#reconciliation-with-the-running-sage-independent-of-the-task-loop). Paths are relative to the parent feature.

### Unit 1: T000r
Paths: .agents/specs/001-categorical-kernel/reconciliation/tasks.md

- [ ] T000r Verify the CI run triggered by T000d. Confirm that one run on main completes and uploads the artifact `reconciliation-report` (the stubtest output and each witness's log).
### Unit 2: T000g
Paths: .agents/specs/001-categorical-kernel/design/stubtest-dispositions.tsv, .agents/specs/001-categorical-kernel/design/stubtest-allowlist-001.txt

- [ ] T000g After the first `reconciliation-report` at the pin, the planner rewrites `design/stubtest-dispositions.tsv` and `design/stubtest-allowlist-001.txt` from it. Acceptance: every finding of the report has a disposition row.
