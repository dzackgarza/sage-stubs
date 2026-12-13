# Tasks: Modules, free modules and generic matrices

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 003, 005, 002 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Module category and generic interfaces: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/bimodules.py`
  - `categories/filtered_modules.py`
  - `sage-stubs/categories/filtered_modules_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/filtered_modules_with_basis.py`)
  - `categories/finite_dimensional_modules_with_basis.py`
  - `categories/graded_modules.py`
  - `sage-stubs/categories/graded_modules_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/graded_modules_with_basis.py`)
  - `categories/left_modules.py`
  - `categories/modules.py`
  - `categories/modules_with_basis.py`
  - `sage-stubs/categories/modules_with_several_realizations.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `sage-stubs/categories/ore_modules.pyi` — historical exemption; validate existing exported stub (`categories/ore_modules.py`)
  - `categories/right_modules.py`
  - `categories/super_modules.py`
  - `categories/super_modules_with_basis.py`
  - `categories/vector_spaces.py`
  - `modules/free_module.py`
  - `modules/free_module_element.pyx`
  - `modules/free_module_homspace.py`
  - `modules/free_module_morphism.py`
  - `modules/matrix_morphism.py`
  - `modules/module.pyx`
  - `modules/module_functors.py`
  - `modules/quotient_module.py` — 573ead7 changed `sage-stubs/modules/quotient_module.pyi`. Re-derive widened signatures from the pinned source.
  - `modules/submodule.py`
  - `modules/submodule_helper.py`
  - `modules/vector_space_homspace.py`
  - `modules/vector_space_morphism.py`

- [ ] T002 [US1] Complete Matrix base classes and constructor: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `matrix/action.pyx`
  - `matrix/args.pyx`
  - `matrix/change_ring.pyx`
  - `matrix/constructor.pyx`
  - `sage-stubs/matrix/matrix.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `matrix/matrix0.pyx`
  - `matrix/matrix1.pyx`
  - `matrix/matrix2.pyx`
  - `matrix/matrix_dense.pyx`
  - `matrix/matrix_generic_dense.pyx`
  - `matrix/matrix_generic_sparse.pyx`
  - `matrix/matrix_space.py`
  - `matrix/matrix_sparse.pyx`
  - `matrix/matrix_window.pyx`

- [ ] T003 [US1] Complete Indexed and based module owners: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `combinat/family.py`
  - `combinat/free_module.py`
  - `modules/with_basis/cell_module.py` — 573ead7 changed `sage-stubs/modules/with_basis/cell_module.pyi`. Re-derive widened signatures from the pinned source.
  - `modules/with_basis/indexed_element.pyx` — 573ead7 changed `sage-stubs/modules/with_basis/indexed_element.pyi`. Re-derive widened signatures from the pinned source.
  - `modules/with_basis/invariant.py`
  - `modules/with_basis/morphism.py`
  - `modules/with_basis/representation.py`
  - `modules/with_basis/subquotient.py`
  - `structure/indexed_generators.py`

## Phase 2: Feature acceptance

- [ ] T004 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Reuse scripts/check_free_module_kernel.py, typing_tests/free_module_kernel/scalars_and_vectors.py and typing-tests/matrix_owner_dispatch_*, matrix_inverse_result_*, matrix_polynomial_dispatch_*. Test change_ring, row/column vectors, matrix multiplication, inverse over nonfields, morphism endpoints and incompatible scalars. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
