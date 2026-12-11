# AGENTS.md — sage-stubs

[Architecture map](ARCHITECTURE.md) — implemented subsystems, source references, diagrams and machine-readable model.

Use the [shared math container](https://github.com/dzackgarza/ai-review-ci/blob/main/SAGE-CONTAINER.md#use-the-image)
(`ghcr.io/dzackgarza/sage:develop`) for Lean/elan, Sage with mypy, GAP,
Julia/Oscar, Macaulay2, and Singular. The guide covers image pull/run commands,
CI use, and the host launchers.

## What this repo is

PEP 561 stub-only package (`sage-stubs`) providing type stubs for the
SageMath library (the pinned develop, currently 11.0.rc0). Stubs live under `sage-stubs/` and mirror the
layout of the real `sage` package. Each `.pyi` file must be a valid mypy
stub for the corresponding `sage/**/*.py` source file.

Work on this repo is **agent-led**. Quality is enforced by automated
hooks rather than reviewer vigilance, so the rules below are not
suggestions — every one of them is checked mechanically before a commit
lands. Bypassing the hooks (`--no-verify`) is forbidden without explicit
human authorisation.

## First-clone setup (maintainer, once)

`just setup` prepares Python 3.12 checking tools, configures the tracked
hooks, and initializes the pinned Sage source submodule. Static stub
development does not need an installed Sage runtime. A runtime witness
requires an already prepared, compatible Sage executable in `SAGE_BIN`.

See [Development feedback](README.md#development-feedback) for the public
edit-loop interface and the automatic commit, push and CI gates.

## How to work on the plan

The Spec Kit constitution at `.specify/memory/constitution.md` and the
dependency-ordered [feature index](.agents/plan.md) govern the parity work.

1. Use the dependency-ordered feature index to pick the earliest ready
   feature and its first unchecked task. The private `queue` recipe is available to maintainers. Read the feature's `spec.md`, `plan.md`, and `tasks.md` under
   `.agents/specs/NNN-name/`. Each task gives its literal source/stub scope.
2. Claim that task using an owner annotation on its unchecked checkbox. Keep
   it unchecked until implementation and acceptance are complete. Do not
   race a claimed task. Disjoint ready features can proceed concurrently.
3. For Spec Kit commands, set `SPECIFY_FEATURE_DIRECTORY=.agents/specs/NNN-name`.
   The repository uses this supported override to keep durable plans under
   `.agents/` rather than violate the scratch-file guardrail.
4. Follow the source-first authoring procedure below. Complete the owning
   prerequisite contract before a dependent feature; reconcile true cyclic
   interfaces together rather than introducing a placeholder or widening
   a foundational type. Update dependencies if the source proves a change
   is required.
5. Commit the complete task, tests and checked checkbox together. A feature
   completes only after all its tasks and final feature acceptance are done.
   The existing strict gates and no-narrowing contract remain unchanged.
6. Repeat. Coverage is file presence, not semantic completion. The historical
   phase cards and sweep queue are provenance only; do not claim work there.
   No sidecar gap ledger.

### Document index

| Document | Purpose |
|----------|---------|
| `AGENTS.md` | Source-first authoring and quality contract |
| `.specify/memory/constitution.md` | Mathematical ownership and dependency-first closure |
| `.agents/plan.md` | Ordered feature index, scope baseline and dependencies |
| `.agents/specs/NNN-*/{spec,plan,tasks}.md` | Spec Kit feature requirements, plan, literal work and acceptance |
| `.agents/phases/phase-01-exempt.md` | Existing coverage exemptions; revalidate at release |
| `.agents/feature.md`, `.agents/phases/`, `.agents/sweep-queue.md` | Historical planning/source-review evidence, not active queue |
| `CATEGORY_TYPES.md` | Category-provided mathematical types and method ownership |
| `justfile` | Canonical entrypoints (`just queue`, `just check`, `just coverage`) |
| `scripts/stub_queue.py` | Ready Spec Kit tasks and prerequisite enforcement |
| `scripts/stub_coverage.py` | File-presence coverage vs pinned Sage source |
| `scripts/check_stubs.py`, `scripts/check_guardrails.py`, `.githooks/` | Unchanged quality gates |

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
  adding a real package path under `[tool.setuptools] packages`. The
  hook checks the protected sections (`[tool.ruff`, `[tool.mypy`,
  `[build-system`) against `HEAD` and rejects any edit.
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
to `pyproject.toml` under `[tool.setuptools] packages` if not already
present. This is the **only** permitted edit to `pyproject.toml` for
stub tasks.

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

After an edit, invoke one focused public recipe on the relevant file:

```sh
just check-file sage-stubs/structure/element.pyi
just test-file typing_tests/category_kernel/homset.py
```

Do not run private recipes or their commands by hand in the agent edit
loop. Commit and push with hooks enabled. The commit gate checks staged
syntax, stub bans and guardrails; the push gate checks outgoing committed
syntax and strict typing/lint for changed stubs and contracts. CI owns
the full-tree checks and retained diagnostic reports. Broader quality
checks are never removed or substituted by the focused result.

## Legacy backlog

A subset of existing `.pyi` files in `sage-stubs/` predate this
contract and contain `TYPE_CHECKING`, `# noqa`, or `Any` patterns. They
were captured in the initial 402-stub baseline. `just check` will print
these under the `check_guardrails --all` section but will not block.
Commit checks staged violations, push checks outgoing changes, and CI enforces the full tree without a debt baseline.
