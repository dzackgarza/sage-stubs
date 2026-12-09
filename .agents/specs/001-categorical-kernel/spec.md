# Feature Specification: Categorical kernel: parents, elements, maps and coercion

**Feature**: 001-categorical-kernel
**Created**: 2026-12-04
**Depends on**: —
**Prerequisite contracts**: None
**Source**: the `sage-src` gitlink 6152ff51090be37e6bf503cc062bc9d7e1ca0f6c (Sage 11.0.beta5, the research container's Sage; `sage-src/src/sage/`)
**Regression baseline**: repository revision 8e19151, the last revision before this feature's implementation (distinct from the planning baseline c2c1ac7 of `.agents/plan.md`). Its full-tree counts, from the mypy and basedpyright reports of CI run 47362311932: mypy 2046 errors, 1249 of them `[override]`; basedpyright 8059.

## User Scenarios & Testing

### User Story 1 — Use the mathematical interface without type erasure (Priority: P1)

As a Sage user, I can consume this entire mathematical interface with strict static typing and retain the actual mathematical domain and result type.

**Independent test**: Check Parent[E](input) → E, E.parent() with the correct owner, Hom(A,B) and Map[A,B] composition/call/domain/codomain, category axioms and dynamic classes, distinct domain/codomain examples, and native coercion/factory dispatch. Reuse typing_tests/category_kernel/homset.py, scripts/check_category_kernel.py, typing-tests/element_ownership.py and unique_representation_*.

**Relationships the scenarios check** (source at the gitlink). The concrete inputs are `ZZ` (`IntegerRing`, elements `Integer`) and `QQ` (`RationalField`, elements `Rational`); `A`, `B`, `C` range over them:

| Relationship | Expected type | Source |
|---|---|---|
| `P(x)` for `P: Parent[E]` | `E` | `structure/parent.pyx` `Parent.__call__` |
| `e.parent()` for an element of `P` | the parent type of `e` | `structure/element.pyx:769` |
| `P.coerce_map_from(S)` | `Map` from `S` to `P`, or `None` | `structure/parent.pyx:2095` |
| `Hom(A, B)` | `Homset` with domain `A` and codomain `B` | `categories/homset.py:89` |
| `f(a)` for `f: Map[A, B]` | element of `B` | `categories/map.pyx` `Map.__call__` |
| `g * f` for `f: Map[A, B]`, `g: Map[B, C]` | `Map[A, C]`; a codomain/domain mismatch raises `TypeError` | `categories/map.pyx:868` |
| `f.post_compose(g)` for `f: Map[A, B]`, `g: Map[B, C]` | `Map[A, C]` | `categories/map.pyx:1104` |
| `C.parent_class`, `C.element_class` for a category `C` | a class (built by `dynamic_class`) | `categories/category.py:1670`, `:1720` |
| `dynamic_class(name, bases, cls)` | a class whose bases are `bases` | `structure/dynamic_class.py:128` |
| `F(*args)` for a `UniqueFactory` `F` | the object `F.create_object` returns, the same object for equal keys | `structure/factory.pyx:340` |

The group contract files named in [tasks.md](tasks.md) hold these as `assert_type` cases on `ZZ` and `QQ`. Their negative cases, as lines that must fail: a composition `g * f` whose domain and codomain do not match; a construction from an unsupported input type; use of the result of `coerce_map_from` as a `Map` without a `None` check. The runtime witnesses add that `ZZ.coerce(QQ(1/2))` raises `TypeError` and that a mismatched composition raises `TypeError`.

**Acceptance scenarios**

1. Given a source-supported construction with typed inputs, when it is checked by strict mypy and basedpyright, then its parent, element and result types are inferred as supported by the source.
2. Given inputs from distinct mathematical domains, when a supported coercion or change of owner occurs, then its actual result family is preserved; unsupported signatures are not accepted merely by broad fallback annotations.
3. Given an existing or missing stub in the literal ownership list, when its complete public source surface is reviewed, then all directly defined methods, aliases, public classes, functions and constants are represented with correct signatures, or a source-proven exemption is recorded.

## Requirements

- **FR-001**: The Parent/Element construction and ownership relationship, category membership, category-provided method ownership, map and homset endpoints, composition, coercion and action dispatch must agree across the entire mutually dependent kernel. Keep actual runtime ancestry distinct from category-provider edges; distinguish construction from coercion and ordinary maps from morphisms. Do not put methods on bare Parent merely because a concrete category supplies them.
- **FR-002**: Complete all 54 in-scope source modules and review 18 additional existing stub modules (including historical exemptions or export/source-less candidates) assigned in [tasks.md](tasks.md); 0 in-scope modules lacked a stub at the planning baseline. Coverage alone does not satisfy this requirement.
- **FR-003**: Follow source enumeration → type resolution → implementation, including native declarations and documented runtime aliases. Reconcile the actual public method ownership and inherited category surface. No speculative signatures or checker-driven weakening.
- **FR-004**: Exercise the consumer scenarios with positive inference and negative cases where relevant. Reuse existing tests and add source-backed contract tests under typing_tests/ or typing-tests/ as appropriate.
- **FR-006**: An exemption applies only to a source module that has no consumer API (a demo, timing or doctest harness). It is recorded as one bullet with its reason in the exemption sections of `.agents/phases/phase-01-exempt.md`. A stub with no module at the gitlink is removed, since the orphan gate rejects every such stub.
- **FR-005**: Respect exclusive file ownership and prerequisite contracts. Source-proven cross-feature interface repairs belong to the owning feature before dependent completion.

## Success Criteria

- **SC-001**: Every module assigned to this feature has verified source parity or a justified existing/new exemption; all implementation tasks are checked with evidence in the landing changes.
- **SC-002**: Feature consumer contracts and native runtime witnesses pass; changed files satisfy the existing quality gates, and no previously accepted consumer relationship regresses: every file in `typing_tests/` and `typing-tests/` that passed at the baseline still passes, and the full-tree error counts do not exceed the baseline's.
- **SC-003**: Feature-wide closure verifies its complete owned interface and prerequisites; final release requires the unchanged full-tree quality pipeline and package parity.
