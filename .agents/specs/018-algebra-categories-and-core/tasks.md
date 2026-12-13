# Tasks: Algebra, coalgebra and Hopf structures; basic constructions

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 006, 005, 016 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Algebra and coalgebra categories (1/2: categories/algebra_functor … categories/graded_bialgebras): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/algebra_functor.py`
  - `sage-stubs/categories/algebra_ideals.pyi` — historical exemption; validate existing exported stub (`categories/algebra_ideals.py`)
  - `sage-stubs/categories/algebra_modules.pyi` — historical exemption; validate existing exported stub (`categories/algebra_modules.py`)
  - `categories/algebras.py`
  - `categories/algebras_with_basis.py`
  - `sage-stubs/categories/algebras_with_several_realizations.pyi` — no matching .py/.pyx at pin; investigate runtime-generated/exported surface before correcting
  - `categories/associative_algebras.py`
  - `categories/bialgebras.py`
  - `sage-stubs/categories/bialgebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/bialgebras_with_basis.py`)
  - `categories/coalgebras.py`
  - `categories/coalgebras_with_basis.py`
  - `sage-stubs/categories/commutative_algebra_ideals.pyi` — historical exemption; validate existing exported stub (`categories/commutative_algebra_ideals.py`)
  - `categories/commutative_algebras.py`
  - `categories/dual.py`
  - `categories/filtered_algebras.py`
  - `categories/filtered_algebras_with_basis.py`
  - `categories/filtered_hopf_algebras_with_basis.py`
  - `categories/finite_dimensional_algebras_with_basis.py`
  - `sage-stubs/categories/finite_dimensional_bialgebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/finite_dimensional_bialgebras_with_basis.py`)
  - `sage-stubs/categories/finite_dimensional_coalgebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/finite_dimensional_coalgebras_with_basis.py`)
  - `categories/finite_dimensional_hopf_algebras_with_basis.py`
  - `sage-stubs/categories/finite_dimensional_semisimple_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/finite_dimensional_semisimple_algebras_with_basis.py`)
  - `categories/graded_algebras.py`
  - `categories/graded_algebras_with_basis.py`
  - `categories/graded_bialgebras.py`

- [ ] T002 [US1] Complete Algebra and coalgebra categories (2/2: categories/graded_bialgebras_with_basis … categories/unital_algebras): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `categories/graded_bialgebras_with_basis.py`
  - `categories/graded_coalgebras.py`
  - `categories/graded_coalgebras_with_basis.py`
  - `categories/graded_hopf_algebras_with_basis.py`
  - `sage-stubs/categories/group_algebras.pyi` — historical exemption; validate existing exported stub (`categories/group_algebras.py`)
  - `categories/hopf_algebras.py`
  - `categories/hopf_algebras_with_basis.py`
  - `sage-stubs/categories/kahler_algebras.pyi` — historical exemption; validate existing exported stub (`categories/kahler_algebras.py`)
  - `categories/magmatic_algebras.py`
  - `sage-stubs/categories/matrix_algebras.pyi` — historical exemption; validate existing exported stub (`categories/matrix_algebras.py`)
  - `sage-stubs/categories/monoid_algebras.pyi` — historical exemption; validate existing exported stub (`categories/monoid_algebras.py`)
  - `categories/semisimple_algebras.py`
  - `categories/super_algebras.py`
  - `categories/super_algebras_with_basis.py`
  - `categories/super_hopf_algebras_with_basis.py`
  - `categories/supercommutative_algebras.py`
  - `categories/unital_algebras.py`

- [ ] T003 [US1] Complete Free, tensor and finite-dimensional algebra families: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `algebras/associated_graded.py`
  - `algebras/clifford_algebra.py` — 573ead7 changed `sage-stubs/algebras/clifford_algebra.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/clifford_algebra_element.pyx`
  - `algebras/commutative_dga.py`
  - `algebras/exterior_algebra_groebner.pyx`
  - `algebras/finite_dimensional_algebras/finite_dimensional_algebra.py` — 573ead7 changed `sage-stubs/algebras/finite_dimensional_algebras/finite_dimensional_algebra.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/finite_dimensional_algebras/finite_dimensional_algebra_element.pyx` — 573ead7 changed `sage-stubs/algebras/finite_dimensional_algebras/finite_dimensional_algebra_element.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/finite_dimensional_algebras/finite_dimensional_algebra_ideal.py`
  - `algebras/finite_dimensional_algebras/finite_dimensional_algebra_morphism.py`
  - `algebras/finite_gca.py`
  - `algebras/free_algebra.py`
  - `algebras/free_algebra_element.py` — 573ead7 changed `sage-stubs/algebras/free_algebra_element.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/free_algebra_quotient.py`
  - `algebras/free_algebra_quotient_element.py`
  - `algebras/free_zinbiel_algebra.py`
  - `algebras/group_algebra.py`
  - `algebras/letterplace/free_algebra_element_letterplace.pyx`
  - `algebras/letterplace/free_algebra_letterplace.pyx`
  - `algebras/letterplace/letterplace_ideal.pyx`
  - `algebras/quatalg/quaternion_algebra.py`
  - `algebras/quatalg/quaternion_algebra_cython.pyx`
  - `algebras/quatalg/quaternion_algebra_element.pyx`
  - `algebras/quaternion_algebra.py`
  - `algebras/quaternion_algebra_element.py`
  - `algebras/tensor_algebra.py` — 573ead7 changed `sage-stubs/algebras/tensor_algebra.pyi`. Re-derive widened signatures from the pinned source.

## Phase 2: Feature acceptance

- [ ] T004 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Check associative/nonassociative, graded, coalgebra/Hopf and based algebra consumers, tensor and group algebra construction, quotient and augmentation maps. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
