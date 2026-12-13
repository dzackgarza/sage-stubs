# Feature Specification: Categorical kernel: parents, elements, maps and coercion

**Feature**: 001-categorical-kernel
**Created**: 2026-12-04
**Depends on**: —
**Prerequisite contracts**: None
**Source**: the `sage-src` gitlink 9860d3b46694f9a9cda1ea750fb36b9f9bcde89e (dzackgarza/sage develop merged with upstream sagemath/sage develop 8c9249af, Sage 11.0.rc0; `sage-src/src/sage/`)
**Design**: [design.md](design.md), the product design accepted in Spec Kit run 0bcdd181, with its evidence in [design/](design/)
**Prerequisite for new interfaces**: T900 in [tasks.md](tasks.md) must pass first.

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
- **FR-008**: Repair existing typing and lint failures before extending coverage. Check the entire staged tree at each task boundary. During repair, require clean assigned files and reject new diagnostics anywhere in the tree. At T900 and every subsequent task, require zero mypy and basedpyright errors, including static consumer contracts, and clean Ruff, formatting, stub and guardrail checks. Preserve the public interfaces and derive repairs from source. A diagnostic in another feature belongs to its source owner, even when a change in 001 exposed it.

- **FR-009**: 001 restores none of the 52 non-001 stub files that checkpoint 573ead7 changed ([design/573ead7-outside-001.txt](design/573ead7-outside-001.txt)); at 8e19151, 30 of them carry 287 strict mypy errors. Each owning feature's module task rewrites such a file from its source and re-derives any signature 573ead7 widened; the planner marks those tasks.
- **FR-010**: Reconciliation with the running Sage is outside the task loop (constitution IV 1.1.0): a CI job runs stubtest with [design/stubtest-allowlist-001.txt](design/stubtest-allowlist-001.txt) and the runtime witnesses against `ghcr.io/dzackgarza/sage:develop` on each push and each new image, never blocking a task. The planner triages its findings into repair tasks and writes new runtime witnesses with the job. [design/stubtest-dispositions.tsv](design/stubtest-dispositions.tsv) (measured at 11.0.beta5) is implementer input, not a gate; the planner rewrites both from the job's first report at the pin.

### Task feedback under FR-008

The implementer submits through Spec Kit and gets all blocking diagnostics before commit. A correction goes through the same checks. Each task pushes immediately, so deferring analysis to push would still delay the next task. Run mypy and basedpyright [concurrently](https://docs.python.org/3.12/library/concurrent.futures.html#threadpoolexecutor-example) on the same staged snapshot. Keep diagnostic order and [omit mypy cache writes](https://mypy.readthedocs.io/en/stable/command_line.html#cmdoption-mypy-cache-dir) in disposable directories.

Reuse a complete report only when the checked trees, configurations, recipe and analyzer environment match. Always apply the current task's acceptance rules, including when T900 changes the required result to zero.

## Success Criteria

- **SC-001**: Every module assigned to this feature has verified source parity or a justified existing/new exemption; all implementation tasks are checked with evidence in the landing changes.
- **SC-002**: Every static consumer contract passes both analyzers and FR-008 holds across the repository.

- **SC-003**: Feature-wide closure verifies its complete owned interface and prerequisites; final release requires the unchanged full-tree quality pipeline and package parity.
- **SC-004**: For the same representative stub change under comparable conditions, the commit hook must return the same diagnostics sooner than the previous recipe. Compare full reports and elapsed hook times. A submission with identical analysis inputs must reuse the report and enforce the current acceptance rules.
