# Tasks: Residual category surface, re-exports and release parity

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 001, 002, 003, 004, 005, 006, 007, 008, 009, 010, 011, 012, 013, 014, 015, 016, 017, 018, 019, 020, 021, 022, 023, 024, 025, 026, 027, 028, 029, 030, 031, 032, 033, 034, 035, 036, 037, 038, 039, 040 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Remaining category surface (1/4: all … all_cmdline): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/all.pyi` — excluded/re-export source; validate runtime export (`all.py`)
  - `sage-stubs/all_cmdline.pyi` — excluded/re-export source; validate runtime export (`all_cmdline.py`)

- [ ] T002 [US1] Complete Remaining category surface (2/4: categories/graded_hopf_algebras … categories/tutorial): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/categories/graded_hopf_algebras.pyi` — historical exemption; validate existing exported stub (`categories/graded_hopf_algebras.py`)
  - `sage-stubs/categories/graded_lie_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/graded_lie_algebras_with_basis.py`)
  - `sage-stubs/categories/n_cospherical_objects.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sage-stubs/categories/tutorial.pyi` — historical exemption; validate existing exported stub (`categories/tutorial.py`)

- [ ] T003 [US1] Complete Remaining category surface (3/4: categories/examples/algebras_with_basis … categories/examples/manifolds): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/categories/examples/algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/examples/algebras_with_basis.py`)
  - `sage-stubs/categories/examples/commutative_additive_monoids.pyi` — historical exemption; validate existing exported stub (`categories/examples/commutative_additive_monoids.py`)
  - `sage-stubs/categories/examples/commutative_additive_semigroups.pyi` — historical exemption; validate existing exported stub (`categories/examples/commutative_additive_semigroups.py`)
  - `sage-stubs/categories/examples/coxeter_groups.pyi` — historical exemption; validate existing exported stub (`categories/examples/coxeter_groups.py`)
  - `sage-stubs/categories/examples/crystals.pyi` — historical exemption; validate existing exported stub (`categories/examples/crystals.py`)
  - `sage-stubs/categories/examples/cw_complexes.pyi` — historical exemption; validate existing exported stub (`categories/examples/cw_complexes.py`)
  - `sage-stubs/categories/examples/facade_sets.pyi` — historical exemption; validate existing exported stub (`categories/examples/facade_sets.py`)
  - `sage-stubs/categories/examples/filtered_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/examples/filtered_algebras_with_basis.py`)
  - `sage-stubs/categories/examples/filtered_modules_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/examples/filtered_modules_with_basis.py`)
  - `sage-stubs/categories/examples/finite_coxeter_groups.pyi` — historical exemption; validate existing exported stub (`categories/examples/finite_coxeter_groups.py`)
  - `sage-stubs/categories/examples/finite_dimensional_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/examples/finite_dimensional_algebras_with_basis.py`)
  - `sage-stubs/categories/examples/finite_dimensional_lie_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/examples/finite_dimensional_lie_algebras_with_basis.py`)
  - `sage-stubs/categories/examples/finite_enumerated_sets.pyi` — historical exemption; validate existing exported stub (`categories/examples/finite_enumerated_sets.py`)
  - `sage-stubs/categories/examples/finite_monoids.pyi` — historical exemption; validate existing exported stub (`categories/examples/finite_monoids.py`)
  - `sage-stubs/categories/examples/finite_semigroups.pyi` — historical exemption; validate existing exported stub (`categories/examples/finite_semigroups.py`)
  - `sage-stubs/categories/examples/finite_weyl_groups.pyi` — historical exemption; validate existing exported stub (`categories/examples/finite_weyl_groups.py`)
  - `sage-stubs/categories/examples/graded_connected_hopf_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/examples/graded_connected_hopf_algebras_with_basis.py`)
  - `sage-stubs/categories/examples/graded_modules_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/examples/graded_modules_with_basis.py`)
  - `sage-stubs/categories/examples/graphs.pyi` — historical exemption; validate existing exported stub (`categories/examples/graphs.py`)
  - `sage-stubs/categories/examples/hopf_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/examples/hopf_algebras_with_basis.py`)
  - `sage-stubs/categories/examples/infinite_enumerated_sets.pyi` — historical exemption; validate existing exported stub (`categories/examples/infinite_enumerated_sets.py`)
  - `sage-stubs/categories/examples/lie_algebras.pyi` — historical exemption; validate existing exported stub (`categories/examples/lie_algebras.py`)
  - `sage-stubs/categories/examples/lie_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/examples/lie_algebras_with_basis.py`)
  - `sage-stubs/categories/examples/magmas.pyi` — historical exemption; validate existing exported stub (`categories/examples/magmas.py`)
  - `sage-stubs/categories/examples/manifolds.pyi` — historical exemption; validate existing exported stub (`categories/examples/manifolds.py`)

- [ ] T004 [US1] Complete Remaining category surface (4/4: categories/examples/monoids … categories/examples/with_realizations): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/categories/examples/monoids.pyi` — historical exemption; validate existing exported stub (`categories/examples/monoids.py`)
  - `sage-stubs/categories/examples/posets.pyi` — historical exemption; validate existing exported stub (`categories/examples/posets.py`)
  - `sage-stubs/categories/examples/semigroups.pyi` — historical exemption; validate existing exported stub (`categories/examples/semigroups.py`)
  - `sage-stubs/categories/examples/semigroups_cython.pyi` — historical exemption; validate existing exported stub (`categories/examples/semigroups_cython.pyx`)
  - `sage-stubs/categories/examples/semirings.pyi` — historical exemption; validate existing exported stub (`categories/examples/semirings.py`)
  - `sage-stubs/categories/examples/sets_cat.pyi` — historical exemption; validate existing exported stub (`categories/examples/sets_cat.py`)
  - `sage-stubs/categories/examples/sets_with_grading.pyi` — historical exemption; validate existing exported stub (`categories/examples/sets_with_grading.py`)
  - `sage-stubs/categories/examples/with_realizations.pyi` — historical exemption; validate existing exported stub (`categories/examples/with_realizations.py`)

- [ ] T005 [US1] Verify every historical exemption in `.agents/phases/phase-01-exempt.md`, package initializer/re-export surface, and wheel exports against the pinned source. Restore any Python-facing excluded API to its actual feature owner before closure.

## Phase 2: Feature acceptance

- [ ] T006 Verify complete parity with the pinned Sage develop, all exemptions, source exports and wheel installation. Run `just coverage` and `just check` with the pinned source initialized; require zero missing in-scope public modules, zero unjustified exclusions and all existing full-tree quality gates and mathematical consumer contracts passing.
