> **Planning migration — Spec Kit and itree**
>
> Select the work-unit issue with itree. Use Spec Kit to plan and execute the work.
> The issue body and comments hold the current plan, tasks, progress and evidence.
> Earlier instructions that assign this work to vault cards or a separate task list
> identify records to migrate. Match each obligation to its owning issue. Preserve
> task IDs, order, prerequisites, acceptance criteria and evidence. Verify the transfer
> on the issue before retiring the old tracker. An open obligation stays open.

# AGENTS.md — sage-stubs

Use the [shared math container](https://github.com/dzackgarza/ai-review-ci/blob/main/SAGE-CONTAINER.md#use-the-image)
(`ghcr.io/dzackgarza/sage:develop`) for Lean/elan, Sage with mypy, GAP,
Julia/Oscar, Macaulay2, and Singular. The guide covers image pull/run commands,
CI use, and the host launchers.

## What this repo is

PEP 561 stub-only package (`sage-stubs`) providing type stubs for the
SageMath library (10.7). Stubs live under `sage-stubs/` and mirror the
layout of the real `sage` package. Each `.pyi` file must be a valid mypy
stub for the corresponding `sage/**/*.py` source file.

Work on this repo is **agent-led**. Quality is enforced by automated
hooks rather than reviewer vigilance, so the rules below are not
suggestions — every one of them is checked mechanically before a commit
lands. Bypassing the hooks (`--no-verify`) is forbidden without explicit
human authorisation.

## First-clone setup (run once)

```bash
just setup
```

That command:

1. Points git at the tracked hooks in `.githooks/`
   (`git config core.hooksPath .githooks`).
2. Initialises the `sage-src` submodule at the Sage 10.7 source tree.

If `just` is unavailable, the equivalent shell is:

```bash
git config core.hooksPath .githooks
git submodule update --init --depth 1
```

After this, every commit runs `ruff` + `scripts/check_stubs.py` +
`scripts/check_guardrails.py` + `mypy --strict` on the staged `.pyi`
files, checks the staged quality configuration, and prints current coverage
as an informational signal. Full-tree mypy, basedpyright, Semgrep, and
semantic-debt checks run in CI. **Do not skip this step.**

## How to work on the plan

1. **Run `just queue`.** It prints the live worklist from `.agents/plan.md`
   and the in-progress phase cards. That is the only outstanding-work
   queue. Then open the named phase card under `.agents/phases/`.
2. **Pick a claimable task** (`⬜` / `🟡 Partial`, `Depends` satisfied).
   Coverage `--missing` is a file-presence report, not the queue. Missing
   methods and consumer mismatches are derived from source vs stubs and
   from running mypy; do not keep a sidecar gaps ledger.
3. **Mark the task `🟡 In Progress`** in the phase card, and update the
   phase status in `plan.md` if you are the first to start work in it.
   The hooks accept these doc-only edits.
4. **Follow the stub authoring procedure below** (Phases 1–3).
5. **Commit.** Hooks enforce every rule in this document and coverage
   is printed automatically. Mark the task `✅ Done` in the phase card
   as part of the same commit.
6. **Repeat.** Run `just queue` again. If no task remains in the current
   phase, the queue will name the next phase. Within a phase, tasks with
   `Depends: —` can run in parallel — claim by setting an owner annotation
   in the task row.

### Document index

| Document | Purpose |
|----------|---------|
| `AGENTS.md` *(this file)* | Workflow, quality contract, banned patterns |
| `.agents/feature.md` | Full-parity requirements, scope, tooling references |
| `.agents/plan.md` | Master tracking card and outstanding-work queue |
| `.agents/phases/phase-NN-*.md` | One card per phase: tasks, dependencies, risks |
| `.agents/phases/phase-01-exempt.md` | Produced by T01.1: modules excluded from parity denominator |
| `README.md` | User-facing scope description (rewritten at end of Phase 18) |
| `justfile` | Canonical entrypoints (`just queue`, `just check`, `just coverage`) |
| `scripts/stub_queue.py` | Prints claimable tasks from the plan and phase cards |
| `scripts/stub_coverage.py` | Measures stub coverage vs `sage-src` |
| `scripts/check_stubs.py` | AST-level `Any` / `object` ban enforcement |
| `scripts/check_guardrails.py` | Banned patterns, scratch artefacts, protected config |
| `.githooks/pre-commit` | Auto-enforces all of the above on staged files |
| `.githooks/post-commit` | Reports coverage delta after each commit |

## Sage source reference

The actual SageMath source is at `sage-src/` (a git submodule,
initialised by `just setup`). The full source for any module you are
stubbing is at `sage-src/src/sage/<module>/<file>.py`.

**You must read the source before writing any stub.** Do not infer
signatures from memory or guesswork. `mypy.stubgen` may be used to
*enumerate* the public surface — see `.agents/feature.md` for the
workflow — but its output is never the final stub, because it emits
`Any` and the hook will reject the commit.

## Stub authoring procedure

Work in three phases. Do not write any stub code until Phase 2 is
complete.

**Phase 1 — Enumerate.** Read the source file. List every public method
defined directly on the target class (not inherited), with its source
line number. Output this list explicitly before proceeding.
`mypy.stubgen` may produce the initial list; verify against the source
AST `cls.body` (not `ast.walk`) — stubgen does not distinguish direct
from inherited methods for Cython classes.

**Phase 2 — Resolve types.** For each method in your list, read the
implementation and docstring. State the concrete return type and
parameter types. Cite the source line that justifies each type decision.

**Phase 3 — Write.** Every method from Phase 1 must appear. Every type
must match Phase 2. Only then write the `.pyi` file.

## Type annotation quality contract (non-negotiable)

`Any` is banned. Not "banned unless justified." Banned. The
`scripts/check_stubs.py` AST checker rejects:

- `Any` as a return type.
- `Any` as a named parameter type (except in the listed protocol
  dunders).
- `object` as a return type (except `__new__`).

When a type is complex, use `Union[A, B]`, `TypeVar`, `@overload`, or
`object`. There is always a more precise type than `Any`.

Variadic signatures are not an exception. Use `*args: object` /
`**kwargs: object` when the forwarded values are genuinely opaque at
the call site.

`object` is honest opacity, not an escape hatch. It is acceptable only
when the source accepts arbitrary Python objects, forwards genuinely
opaque callback values, or exposes foreign runtime values whose type is
not represented by existing Sage stubs. Named domain parameters must
still be resolved.

**Named parameters must be resolved to domain types:**

- `precision` — is a number. Use `int` or the appropriate Sage numeric type.
- `degree` — is an integer. Use `int`.
- `prec` — is an integer. Use `int`.
- `n`, `p`, `k`, `m` — are integers unless the source says otherwise. Use `int`.
- `ring`, `base_ring` — use the actual base class (`Ring`, `CommutativeRing`, etc.).
- `other` on arithmetic methods — use `Self` or the operand type, not `Any`.
- `variable` — if the docstring says "a variable or integer", write `int | Variable`, not `Any`.
- `names` — if used for polynomial variable names, write `str | tuple[str, ...]`, not `Any`.

**Return types must be resolved:**

- If the source returns `P.element_class(P, ...)` where `P =
  self.parent()`, the return type is `Self` or the class itself.
- If the source returns `self`, the return type is `Self`.
- If the return type depends on the input type, use `@overload` to
  express the distinct signatures.

**The following rationalisations are not acceptable and will be
rejected:**

- *"The library allows coercion from other types."* — Coercion is
  runtime behaviour. Annotate the intended type.
- *"I don't have that type imported."* — Add the import or use a
  string forward reference. Missing imports are not a license for `Any`.
- *"The parameter is polymorphic."* — If you can describe the types in
  words, write them as a `Union`. If you wrote a plain-English
  description and then typed `Any`, that is dishonesty, not uncertainty.
- *"The return type depends on runtime input."* — Use `@overload`.
- *"I described the type correctly but wrote `Any` anyway."* — Not
  acceptable under any circumstance.

**Only stub public methods defined directly on the class.** Nested
helper functions (e.g. `def coefficient(n)` defined inside `__call__`)
are not class methods. Inherited aliases are not direct definitions.
Check `cls.body` in the AST, not the full `ast.walk` output.

Retain directly defined `__str__` and `__repr__` methods as part of source
parity. Ruff's `PYI029` redundancy preference is not applicable to this
contract and is excluded from the rule selection; strict type checks and
all other selected rules remain enabled.

## Banned output patterns

These patterns are rejected by `scripts/check_guardrails.py`, which
runs automatically in the pre-commit hook.

- **No `TYPE_CHECKING` blocks in stubs.** A `.pyi` file is already an
  annotation surface. Import annotation types directly at top level. If
  that import exposes a missing dependency, add the minimal
  source-grounded stub for the dependency or use a quoted forward
  reference only for genuinely recursive definitions.
- **No local suppressions.** `# type: ignore`, `# noqa`, `cast(...)`,
  and similar lint or type-checking suppressions are banned in stub
  files. Fix the signature, import, or supporting stub instead.
- **No lint or type-check relaxation.** Stub tasks must not edit
  `pyproject.toml` to weaken Ruff, mypy, hook, or validation settings.
  The only permitted `pyproject.toml` change for ordinary stub work is
  appending a real package registration to the existing
  `[tool.setuptools] packages` or `[tool.setuptools.packages.find] include`
  list. The hook compares the staged TOML with `HEAD`: all other values
  in the setuptools, Ruff, mypy and build-system tables (including nested
  tables) must be unchanged.
- **No scratch artefacts in the repo.** Do not commit helper scripts,
  extraction scripts, inventories, plans, temporary tests, or generated
  notes such as `plan.md` (at repo root), `test_*.py`, `generate_*.py`,
  `fix_*.py`, or one-off method-list files. Put throwaway work in
  `/tmp`. The hook rejects these by filename pattern.
- **No nested `sage-stubs/sage/...` layout.**
  `sage-src/src/sage/structure/foo.py` maps to
  `sage-stubs/structure/foo.pyi`, not
  `sage-stubs/sage/structure/foo.pyi`.
- **No destructive narrowing.** Existing stubs are part of the sidecar
  surface. Do not replace an existing file with a smaller partial stub,
  delete existing public definitions, or narrow existing signatures
  unless source review proves the existing stub is wrong. The hook
  warns on top-level definitions removed vs `HEAD`; override with
  `--allow-narrow` only after explicit source citation in the commit
  message.
- **No inherited-method inflation.** If a requested method is inherited
  rather than defined directly on the target class, report that fact.
  Do not add inherited methods as direct methods.
- **No prompt-driven invention.** A method name appearing in a prompt
  is not evidence that the method belongs in the stub. Every method and
  signature must be justified by the direct Sage source body or by a
  documented alias in the source.
- **No verbose builtins.** Use `object`, `type`, `list[T]`, and
  `dict[K, V]`, not `builtins.object`, `builtins.type`, `typing.List`,
  or `typing.Dict`.

## Class hierarchy

Preserve the class hierarchy exactly as in the source. Do not flatten
inheritance.

## Package registration

When adding a stub for a new module path, add the corresponding package
to the existing `pyproject.toml` registration list (`[tool.setuptools]`
`packages` or `[tool.setuptools.packages.find]` `include`) if not already
present. Append the entry without removing or replacing existing entries.
This is the **only** permitted edit to `pyproject.toml` for stub tasks.

## Measuring progress

Coverage is reported by `scripts/stub_coverage.py` and printed at the
end of every successful pre-commit run. To query it yourself:

```bash
just queue                                         # outstanding-work queue
just coverage                                      # summary table
just coverage -- --subpackage rings --missing      # list missing rings/ files
just coverage -- --threshold 0.95                  # CI gate
```

Baseline at plan kickoff: ~12.7 % (349 / 2745 in-scope modules).

## Verification

The pre-commit hook runs all of the following on staged files. They can
also be invoked manually:

```bash
just queue       # outstanding-work queue (plan frontier + claimable tasks)
just check       # ruff + check_stubs + check_guardrails + mypy --strict
just lint        # ruff + check_stubs only (no mypy)
just guardrails  # check_guardrails on staged set
python3 tests/guardrails_regression.py  # package registration / real hook regression
just coverage    # current parity report
```

If you ever bypass the hook (`--no-verify`), the next contributor's
hook will catch the violation on their next commit and your file will
block their work. Don't.

## Legacy backlog

A subset of existing `.pyi` files in `sage-stubs/` predate this
contract and contain `TYPE_CHECKING`, `# noqa`, or `Any` patterns. They
were captured in the initial 402-stub baseline. `just check` will print
these under the `check_guardrails --all` section but will not block.
The hook only fails on *new or staged* violations, so the backlog is
cleaned up progressively as agents touch each file.
