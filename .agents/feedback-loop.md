# Feature Specification: Feedback loop of work on sage-stubs

**Created**: 2026-12-16
**Status**: Draft
**Input**: The shared constitution defaults in [dzackgarza/ai `spec-kit/workflows/README.md`](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md) require one specification per Spec Kit setup for the feedback loop of work on the repository: what the focused loop runs, its process bound, how each run records its timing, and the triage of a loop that gets slow. This repository's [constitution](../.specify/memory/constitution.md) governs source fidelity, ownership, ordering, acceptance and the single task queue; it states no test tier, focused bound, logging or timing rule, so the shared defaults apply unchanged. This file is not a queue feature: [`just queue`](../scripts/stub_queue.py) reads only `.agents/specs/NNN-*/` directories, each of which must have `spec.md`, `plan.md` and `tasks.md`, so this specification sits beside [plan.md](plan.md) and owns no tasks or modules.

## Current state (measured at 4456c03)

| Command | What it runs | Bound |
|---|---|---|
| `just test-prepare` (private) | `uv venv --python 3.12 .venv`; `uv pip install mypy==2.0.0 ruff basedpyright semgrep build` | none; never run by a check |
| `just check-file <file>` | `ruff check --select E9,F63,F7,F82` on one `.py` or `.pyi` file; rejects an absent tool with "ask the maintainer to run just test-prepare" | `timeout 60s` |
| `just test-file <file>` | one file of `typing_tests/` or `typing-tests/`: strict `mypy`, then `basedpyright`, against both stub trees; or one `.sage` runtime witness with an already prepared `SAGE_BIN` | `timeout 60s` on each tool, so up to 120 s for a typing contract |
| `just test-commit` (pre-commit, `.githooks/pre-commit` or the shared repo hook) | quality-configuration check; `ruff --fix-only` and `ruff format` on staged `.py`/`.pyi`; `ai-review-ci local-check --scope staged`; `scripts/check_guardrails.py`; `_static`: full-tree strict `mypy` and `basedpyright` over `sage-stubs`, `cypari2-stubs`, `typing_tests`, `typing-tests` of the staged tree; while T900 is open in feature 001's tasks it fails on any diagnostic in a touched file or not present at `HEAD`, and after T900 it fails on any diagnostic and also runs the `check-stubs` and `guardrails` CI gates on the index | none; full-tree reports are cached in `$(git rev-parse --git-path static-diagnostics.json)` keyed by input trees, lockfile, tool versions and `justfile` |
| `just test-push` (pre-push) | `ai-review-ci local-check --scope push`; `_outgoing-contracts`: per outgoing commit, ruff and `scripts/check_stubs.py` on outgoing stubs, strict `mypy` of the outgoing files against the per-file error counts at `8e19151` (owner decision 2026-12-10, constitution IV) | `timeout=120` per subprocess |
| `just test-ci <gate>` | CI gates: `ruff`, `ruff-format`, `check-stubs`, `guardrails`, `compile` (Stub quality), `contracts-mypy`, `contracts-pyright` (Mathematical typing contracts) | GitHub job limits |
| CI: Sage reconciliation | stubtest and runtime checks against `ghcr.io/dzackgarza/sage:develop` (constitution IV), on push and schedule | GitHub job limits |

`_static` prints each tool's elapsed seconds (`mypy: <n>s`) to the hook output; nothing retains them. No command writes a timing record. On `main` at 4456c03, Stub quality and Mathematical typing contracts fail and Sage reconciliation passes; the failing global gates are the repair work of [feature 001](specs/001-categorical-kernel/tasks.md) and T900 under constitution IV.

## User Scenarios & Testing

### User Story 1 - Check one stub or contract in seconds (Priority: P1)

**Acceptance Scenarios**:

1. **Given** an edit to one stub file, **When** the agent runs `just check-file <file>`, **Then** syntax and undefined-name errors appear within 60 seconds. *Current state: met.*
2. **Given** an edit to the declarations a typing contract exercises, **When** the agent runs `just test-file typing_tests/<file>.py`, **Then** strict mypy and basedpyright report on that contract inside one process bound and the elapsed time is recorded. *Current state: partly met; each tool has its own 60 s bound (FR-002), and no time is recorded (FR-005).*

### User Story 2 - Hooks check what is being committed or pushed (Priority: P1)

**Acceptance Scenarios**:

1. **Given** a commit, **When** the pre-commit hook runs, **Then** it checks the staged change and reports the diagnostics that the change introduces or leaves in a touched file. *Current state: met, through a full-tree type analysis of the staged tree (and of `HEAD` while T900 is open) with an input-keyed cache (FR-003).*
2. **Given** a push, **When** the pre-push hook runs, **Then** each outgoing stub has no more strict mypy errors than at `8e19151`. *Current state: met.*

### User Story 3 - A slow loop gets triaged from records (Priority: P2)

**Acceptance Scenarios**:

1. **Given** a hook or contract check that grows slower, **When** the agent triages it, **Then** earlier elapsed times with revision, input trees, tool versions and environment are available and a triage table (operation, cost per call, multiplicative factors, aggregate cost, priority, proposed remedy, remaining measured cost) is kept before optimizing. *Current state: not met (FR-005).*

## Requirements

- **FR-001**: The focused commands MUST check exactly one named file, MUST NOT prepare dependencies, and MUST reject an unprepared tool with the preparation command. *Current state: met (`check-file`, `test-file`).*
- **FR-002**: The focused process MUST be bounded at 60 seconds as a whole (shared default). *Current state: not met for typing contracts; `test-file` bounds mypy and basedpyright separately at 60 s each.*
- **FR-003**: Checkpoint hooks MUST NOT run full suites, builds or installs (shared default). *Current state: not met at commit; `_static` type-checks the full stub trees on each commit whose inputs differ from a cached analysis, and the README's commit row ("stub contracts") does not describe that scope. No source in this repository states the reason for the full-tree commit analysis; the push hook's per-file limit is the owner decision recorded in constitution IV.*
- **FR-004**: CI MUST run the full-tree gates of constitution IV on every push to `main`. *Current state: met; Stub quality and Mathematical typing contracts are red at 4456c03 and remain red until the feature 001 repair tasks and T900 land.*
- **FR-005**: Every focused, hook and CI run MUST keep its log and elapsed time with revision, input trees, tool versions and environment in a location named here. *Current state: not met; `_static` prints per-tool seconds and caches diagnostics but not timings. Whether timing history is kept in the repository or outside Git is [dzackgarza/ai#84](https://github.com/dzackgarza/ai/issues/84).*

## Success Criteria

- **SC-001**: `just check-file` on any stub returns within 60 seconds.
- **SC-002**: `just test-file` on any typing contract returns within one 60-second bound.
- **SC-003**: The elapsed time of each hook and CI gate can be read for a given revision.

## Assumptions

- The constitution's silence on test tiers, logging and timing means the shared defaults apply; this specification adds no repository-specific bound.
- The Sage runtime witness branch of `test-file` was not exercised here (no prepared `SAGE_BIN`).
