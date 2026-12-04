# Feature Specification: Modules, free modules and generic matrices

**Feature**: 006-module-matrix-kernel
**Created**: 2026-12-04
**Depends on**: 003, 005, 002
**Prerequisite contracts**: [003 Ring, field, ideal and scalar kernel](../003-ring-kernel/spec.md), [005 Polynomial parent, element, ideal and constructor kernel](../005-polynomial-kernel/spec.md), [002 Sets, enumeration and elementary algebraic categories](../002-sets-and-algebraic-categories/spec.md)

## User Scenarios & Testing

### User Story 1 — Use the mathematical interface without type erasure (Priority: P1)

As a Sage user, I can consume this entire mathematical interface with strict static typing and retain the actual mathematical domain and result type.

**Independent test**: Reuse scripts/check_free_module_kernel.py, typing_tests/free_module_kernel/scalars_and_vectors.py and typing-tests/matrix_owner_dispatch_*, matrix_inverse_result_*, matrix_polynomial_dispatch_*. Test change_ring, row/column vectors, matrix multiplication, inverse over nonfields, morphism endpoints and incompatible scalars.

**Acceptance scenarios**

1. Given a source-supported construction with typed inputs, when it is checked by strict mypy and basedpyright, then its parent, element and result types are inferred as supported by the source.
2. Given inputs from distinct mathematical domains, when a supported coercion or change of owner occurs, then its actual result family is preserved; unsupported signatures are not accepted merely by broad fallback annotations.
3. Given an existing or missing stub in the literal ownership list, when its complete public source surface is reviewed, then all directly defined methods, aliases, public classes, functions and constants are represented with correct signatures, or a source-proven exemption is recorded.

## Requirements

- **FR-001**: Jointly stabilize the cyclic generic vector/matrix/module boundary, including module category membership distinct from nominal implementation classes, scalar and element parameters, matrix-space owners, linear maps, kernels, images and base change. Native implementations must refine these contracts rather than force a change to the generic interface.
- **FR-002**: Complete all 45 in-scope source modules and review 5 additional existing stub modules (including historical exemptions or export/source-less candidates) assigned in [tasks.md](tasks.md); 0 in-scope modules lacked a stub at the planning baseline. Coverage alone does not satisfy this requirement.
- **FR-003**: Follow source enumeration → type resolution → implementation, including native declarations and documented runtime aliases. Reconcile the actual public method ownership and inherited category surface. No speculative signatures or checker-driven weakening.
- **FR-004**: Exercise the consumer scenarios with positive inference and negative cases where relevant. Reuse existing tests and add source-backed contract tests under typing_tests/ or typing-tests/ as appropriate.
- **FR-005**: Respect exclusive file ownership and prerequisite contracts. Source-proven cross-feature interface repairs belong to the owning feature before dependent completion.

## Success Criteria

- **SC-001**: Every module assigned to this feature has verified source parity or a justified existing/new exemption; all implementation tasks are checked with evidence in the landing changes.
- **SC-002**: Feature consumer contracts and native runtime witnesses pass; changed files satisfy the existing quality gates, and no previously accepted consumer relationship regresses.
- **SC-003**: Feature-wide closure verifies its complete owned interface and prerequisites; final release requires the unchanged full-tree quality pipeline and package parity.
