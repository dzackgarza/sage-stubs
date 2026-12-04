# Feature Specification: Hecke, Steenrod and remaining specialized algebras

**Feature**: 023-specialized-algebras
**Created**: 2026-12-04
**Depends on**: 018, 020, 021, 022
**Prerequisite contracts**: [018 Algebra, coalgebra and Hopf structures; basic constructions](../018-algebra-categories-and-core/spec.md), [020 Root systems, Weyl and Coxeter groups](../020-root-systems/spec.md), [021 Symmetric and quasisymmetric functions, species and combinatorial algebras](../021-symmetric-functions/spec.md), [022 Lie, conformal, Kac–Moody and quantum algebras](../022-lie-and-quantum/spec.md)

## User Scenarios & Testing

### User Story 1 — Use the mathematical interface without type erasure (Priority: P1)

As a Sage user, I can consume this entire mathematical interface with strict static typing and retain the actual mathematical domain and result type.

**Independent test**: Test Hecke generator and basis operations, Steenrod elements, specialized algebra product and representation results.

**Acceptance scenarios**

1. Given a source-supported construction with typed inputs, when it is checked by strict mypy and basedpyright, then its parent, element and result types are inferred as supported by the source.
2. Given inputs from distinct mathematical domains, when a supported coercion or change of owner occurs, then its actual result family is preserved; unsupported signatures are not accepted merely by broad fallback annotations.
3. Given an existing or missing stub in the literal ownership list, when its complete public source surface is reviewed, then all directly defined methods, aliases, public classes, functions and constants are represented with correct signatures, or a source-proven exemption is recorded.

## Requirements

- **FR-001**: Resolve specialized algebra constructors, basis and module parameters, multiplication, algebra maps, and coefficient extensions without erasing the core algebra contract.
- **FR-002**: Complete all 30 in-scope source modules and review 0 additional existing stub modules (including historical exemptions or export/source-less candidates) assigned in [tasks.md](tasks.md); 0 in-scope modules lacked a stub at the planning baseline. Coverage alone does not satisfy this requirement.
- **FR-003**: Follow source enumeration → type resolution → implementation, including native declarations and documented runtime aliases. Reconcile the actual public method ownership and inherited category surface. No speculative signatures or checker-driven weakening.
- **FR-004**: Exercise the consumer scenarios with positive inference and negative cases where relevant. Reuse existing tests and add source-backed contract tests under typing_tests/ or typing-tests/ as appropriate.
- **FR-005**: Respect exclusive file ownership and prerequisite contracts. Source-proven cross-feature interface repairs belong to the owning feature before dependent completion.

## Success Criteria

- **SC-001**: Every module assigned to this feature has verified source parity or a justified existing/new exemption; all implementation tasks are checked with evidence in the landing changes.
- **SC-002**: Feature consumer contracts and native runtime witnesses pass; changed files satisfy the existing quality gates, and no previously accepted consumer relationship regresses.
- **SC-003**: Feature-wide closure verifies its complete owned interface and prerequisites; final release requires the unchanged full-tree quality pipeline and package parity.
