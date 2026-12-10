# Feature Specification: Categorical kernel: parents, elements, maps and coercion

**Feature**: 001-categorical-kernel
**Created**: 2026-12-04
**Depends on**: —
**Prerequisite contracts**: None
**Source**: the `sage-src` gitlink 9860d3b46694f9a9cda1ea750fb36b9f9bcde89e (dzackgarza/sage develop merged with upstream sagemath/sage develop 8c9249af, Sage 11.0.rc0; `sage-src/src/sage/`)
**Design**: [design.md](design.md), the product design accepted in Spec Kit run 0bcdd181, with its evidence in [design/](design/)
**Regression baseline**: repository revision 8e19151, the last revision before this feature's implementation (distinct from the planning baseline c2c1ac7 of `.agents/plan.md`). Its full-tree counts, from the mypy and basedpyright reports of CI run 47362311932: mypy 2046 errors, 1249 of them `[override]`; basedpyright 8059.

## User Scenarios & Testing

### User Story 1 — Use the mathematical interface without type erasure (Priority: P1)

As a Sage user, I can consume this entire mathematical interface with strict static typing and retain the actual mathematical domain and result type.

**Independent test**: Check Parent[E](input) → E, E.parent() with the correct owner, Hom(A,B) and Map[A,B] composition/call/domain/codomain, category axioms and dynamic classes, distinct domain/codomain examples, and native coercion/factory dispatch. Reuse typing_tests/category_kernel/homset.py, scripts/check_category_kernel.py, typing-tests/element_ownership.py and typing-tests/unique_representation_types.py.

**Relationships the scenarios check** (source at the gitlink). The inputs are annotated parents `A: Parent[Integer]`, `B: Parent[Rational]` (`C` either of them) and `ZZ` (`IntegerRing`, elements `Integer`); the `QQ` cases are 003's:

| Relationship | Expected type | Source |
|---|---|---|
| `P(x)` for `P: Parent[E]` | `E` | `structure/parent.pyx` `Parent.__call__` |
| `e.parent()` for `e: E` | `Parent[E]` | `structure/element.pyx:769` |
| `B.coerce_map_from(A)` | `Morphism[Integer, Rational] \| None` | `structure/parent.pyx:2095` |
| `Hom(ZZ, ZZ)` | `Homset[Map[Integer, Integer], Integer, Integer]` | `categories/homset.py:89` |
| `f(y)` for `f: Map[Integer, Rational]`, `y: Integer` | `Rational` | `categories/map.pyx` `Map.__call__` |
| `g * f` for `f: Map[Integer, Rational]`, `g: Map[Rational, Integer]` | `Map[Integer, Integer]` | `categories/map.pyx:868` |
| `f.post_compose(g)` for `f: Map[Integer, Rational]`, `g: Map[Rational, Integer]` | `Map[Integer, Integer]` | `categories/map.pyx:1104` |
| `C.parent_class`, `C.element_class` for a category `C` | `type` | `categories/category.py:1670`, `:1720` |
| `dynamic_class(name, bases, cls)` | `type` | `structure/dynamic_class.py:128` |
| `F(*args)` for a `UniqueFactory` `F` | `_Product` of `F: UniqueFactory[_Key, _Product, ...]` (identity for equal keys is checked by the reconciliation job) | `structure/factory.pyx:340` |
| `isinstance(x, Element)` | type-checks and narrows `x` to `Element` | `structure/element.pyx:368` `cdef class Element(SageObject)` |
| `n * m` for `m: Morphism[Integer, Rational]`, `n: Map[Rational, Integer]` | `Map[Integer, Integer]` | `categories/map.pyx:868` |
| `C().m()` for a user class `C` whose method `m -> int` is decorated with `@cached_method`, under strict mode with `disallow_any_expr` | `int`, no diagnostic | `misc/cachefunc.pyx` `cached_method` |
| `a + b`, `a * b` for `a, b: Integer` | `Integer` | `structure/element.pyx:1163` |
| `x + 1`, `1 + x`, `1 - x`, `2 * x` for a ring element `x: R` | `R` | `structure/element.pyx:1163`, `RingElement` |
| `x / 2` for `x: R`, a ring element | `Element` | `structure/element.pyx:2753` |
| `y / 2` for `y: F`, a field element | `F` | `FieldElement` |
| `u + v` for elements of two unrelated parents | `Element` | coercion model, `structure/element.pyx:1163` |
| `ZZ(3) / ZZ(4)` | `Element` (`Rational` once 003 adds `Integer`'s overload) | `structure/element.pyx:2753` |

The group contract files named in [tasks.md](tasks.md) hold these as `assert_type` cases on annotated parents (`A: Parent[Integer]`, `B: Parent[Rational]`, `f: Map[Integer, Rational]`) and on `ZZ`; the `QQ` cases belong to 003. Their negative cases, as lines that must fail: a composition `g * f` whose domain and codomain do not match, including `m * m` for `m: Morphism[Integer, Rational]`; `ZZ(3).no_such_method` and `ZZ.no_such_method` (`attr-defined`); `x.parent().zero()` for `x: Integer` (`attr-defined` until 003 narrows `Integer.parent()`); `x + 0.5` for a generic ring element; a construction from an unsupported input type; use of the result of `coerce_map_from` as a `Map` without a `None` check.

**Acceptance scenarios**

1. Given a source-supported construction with typed inputs, when it is checked by strict mypy and basedpyright, then its parent, element and result types are inferred as supported by the source.
2. Given inputs from distinct mathematical domains, when a supported coercion or change of owner occurs, then its actual result family is preserved; unsupported signatures are not accepted merely by broad fallback annotations.
3. Given an existing or missing stub in the literal ownership list, when its complete public source surface is reviewed, then all directly defined methods, aliases, public classes, functions and constants are represented with correct signatures, or a source-proven exemption is recorded.

## Requirements

- **FR-001**: The Parent/Element construction and ownership relationship, category membership, category-provided method ownership, map and homset endpoints, composition, coercion and action dispatch must agree across the entire mutually dependent kernel. Keep actual runtime ancestry distinct from category-provider edges; distinguish construction from coercion and ordinary maps from morphisms. Do not put methods on bare Parent merely because a concrete category supplies them.
- **FR-002**: Complete every source module that [tasks.md](tasks.md) lists at the pin (one task each), review each historical-exemption stub it lists under FR-006, and remove `cpython/atexit.pyi`, which has no source module at the pin (T036). Coverage alone does not satisfy this requirement.
- **FR-003**: Follow source enumeration → type resolution → implementation, including native declarations and documented runtime aliases. Reconcile the actual public method ownership and inherited category surface. No speculative signatures or checker-driven weakening.
- **FR-004**: Exercise the consumer scenarios with positive inference and negative cases where relevant. Reuse existing tests and add source-backed contract tests under typing_tests/ or typing-tests/ as appropriate.
- **FR-005**: Respect exclusive file ownership and prerequisite contracts. Source-proven cross-feature interface repairs belong to the owning feature before dependent completion, with the one exception of FR-008.
- **FR-006**: An exemption applies only to a source module that has no consumer API (a demo, timing or doctest harness). It is recorded as one bullet with its reason in the exemption sections of `.agents/phases/phase-01-exempt.md`. A stub with no module at the gitlink is removed, since the orphan gate rejects every such stub.
- **FR-007**: Upstream Sage's own annotations and `.pyi` files at the pin (for example `Homset[DomainElementT: Parent, CodomainElementT: Parent]` in `categories/homset.py:587`, `categories/map.pyi`) are a reference, not the specification (owner, 2026-12-10). The stubs implement decisions 1 to 8 of [design.md](design.md#decisions), including their stated limits: Map and Homset parameterised by element types; construction input `ElementConstructorInput`; no `__getattr__` on `Element` or `CategoryObject`; `cached_method` with `key: Callable[Concatenate[Owner, P], Hashable] | None`; `UniqueFactory` keeps its generic; the 20 element bases nominal with their source bases (`Vector`, `Matrix` `Generic[_Scalar]`); the arithmetic overload ladders of decision 8. Scope: 001 delivers the mechanism; each concrete parent's element type belongs to the feature that owns that parent (ZZ, QQ: 003).
- **FR-008**: No new error, one rule at every boundary. The commit and push hooks pass each stub a commit touches through ruff and `check_stubs.py`, and reject it when it has more strict mypy errors than at 8e19151 (owner decision 2026-12-10; the hook previously required zero). Each group acceptance task checks the full tree: mypy per-file error counts against 8e19151 over every file, and basedpyright against its baseline file written at 8e19151 and kept outside the default path (`--baselinefile`). After a group's module tasks land, the planner runs the per-file comparison once and writes repair tasks with literal file lists, one per owning feature; this applies the pre-change plan rule that both owners are reconciled before completion. A repair resolves only the conflict 001 caused, from the module's own source, and re-derives any 573ead7 widening in the signatures it touches; widening to `Element`, `object` or a broader union is not a resolution.
- **FR-009**: 001 restores none of the 52 non-001 stub files that checkpoint 573ead7 changed ([design/573ead7-outside-001.txt](design/573ead7-outside-001.txt)); at 8e19151, 30 of them carry 287 strict mypy errors. Each owning feature's module task rewrites such a file from its source and re-derives any signature 573ead7 widened; the planner marks those tasks.
- **FR-010**: Reconciliation with the running Sage is outside the task loop (constitution IV 1.1.0): a CI job runs stubtest with [design/stubtest-allowlist-001.txt](design/stubtest-allowlist-001.txt) and the runtime witnesses against `ghcr.io/dzackgarza/sage:develop` on each push and each new image, never blocking a task. The planner triages its findings into repair tasks and writes new runtime witnesses with the job. [design/stubtest-dispositions.tsv](design/stubtest-dispositions.tsv) (measured at 11.0.beta5) is implementer input, not a gate; the planner rewrites both from the job's first report at the pin.

## Success Criteria

- **SC-001**: Every module assigned to this feature has verified source parity or a justified existing/new exemption; all implementation tasks are checked with evidence in the landing changes.
- **SC-002**: Feature consumer contracts pass in both analyzers; changed files satisfy the existing quality gates, and no previously accepted consumer relationship regresses: every static contract file (`.py`) in `typing_tests/` and `typing-tests/` that passed at the baseline still passes, and FR-008 holds.
- **SC-003**: Feature-wide closure verifies its complete owned interface and prerequisites; final release requires the unchanged full-tree quality pipeline and package parity.
