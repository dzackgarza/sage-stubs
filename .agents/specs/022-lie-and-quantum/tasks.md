# Tasks: Lie, conformal, Kac–Moody and quantum algebras

**Input**: [spec.md](spec.md), [plan.md](plan.md)

**Prerequisites**: 018, 020 complete.

Source entries are literal paths relative to `sage-src/src/sage/`; replace the extension with .pyi under `sage-stubs/` for the corresponding target. Existing stub-only/excluded entries are explicitly marked. Each task is an implementation and verification unit, not an audit-only work item. Tasks within a feature are ordered as listed; jointly reconcile mutually recursive interfaces, rather than introduce temporary stubs.

## Phase 1: User Story 1 — Complete the owned mathematical interface

- [ ] T001 [US1] Complete Lie and conformal categories: source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `sage-stubs/categories/finite_dimensional_graded_lie_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/finite_dimensional_graded_lie_algebras_with_basis.py`)
  - `sage-stubs/categories/finite_dimensional_lie_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/finite_dimensional_lie_algebras_with_basis.py`)
  - `sage-stubs/categories/finite_dimensional_nilpotent_lie_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/finite_dimensional_nilpotent_lie_algebras_with_basis.py`)
  - `sage-stubs/categories/finitely_generated_lambda_bracket_algebras.pyi` — historical exemption; validate existing exported stub (`categories/finitely_generated_lambda_bracket_algebras.py`)
  - `sage-stubs/categories/finitely_generated_lie_conformal_algebras.pyi` — historical exemption; validate existing exported stub (`categories/finitely_generated_lie_conformal_algebras.py`)
  - `sage-stubs/categories/graded_lie_algebras.pyi` — historical exemption; validate existing exported stub (`categories/graded_lie_algebras.py`)
  - `sage-stubs/categories/graded_lie_conformal_algebras.pyi` — historical exemption; validate existing exported stub (`categories/graded_lie_conformal_algebras.py`)
  - `sage-stubs/categories/kac_moody_algebras.pyi` — historical exemption; validate existing exported stub (`categories/kac_moody_algebras.py`)
  - `categories/lambda_bracket_algebras.py`
  - `categories/lambda_bracket_algebras_with_basis.py`
  - `categories/lie_algebras.py`
  - `sage-stubs/categories/lie_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/lie_algebras_with_basis.py`)
  - `categories/lie_conformal_algebras.py`
  - `sage-stubs/categories/lie_conformal_algebras_with_basis.pyi` — historical exemption; validate existing exported stub (`categories/lie_conformal_algebras_with_basis.py`)
  - `sage-stubs/categories/lie_groups.pyi` — historical exemption; validate existing exported stub (`categories/lie_groups.py`)
  - `sage-stubs/categories/quantum_group_representations.pyi` — historical exemption; validate existing exported stub (`categories/quantum_group_representations.py`)
  - `categories/super_lie_conformal_algebras.py`
  - `categories/triangular_kac_moody_algebras.py`

- [ ] T002 [US1] Complete Lie and quantum implementations (1/5: algebras/quantum_clifford … algebras/yangian): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `algebras/quantum_clifford.py`
  - `algebras/quantum_matrix_coordinate_algebra.py`
  - `algebras/quantum_oscillator.py`
  - `algebras/yangian.py`

- [ ] T003 [US1] Complete Lie and quantum implementations (2/5: algebras/fusion_rings/f_matrix … algebras/fusion_rings/shm_managers): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `algebras/fusion_rings/f_matrix.py`
  - `algebras/fusion_rings/fast_parallel_fmats_methods.pyx`
  - `algebras/fusion_rings/fast_parallel_fusion_ring_braid_repn.pyx`
  - `algebras/fusion_rings/fusion_double.py`
  - `algebras/fusion_rings/fusion_ring.py`
  - `algebras/fusion_rings/poly_tup_engine.pyx`
  - `algebras/fusion_rings/shm_managers.pyx`

- [ ] T004 [US1] Complete Lie and quantum implementations (3/5: algebras/lie_algebras/abelian … algebras/lie_algebras/virasoro): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `algebras/lie_algebras/abelian.py`
  - `algebras/lie_algebras/affine_lie_algebra.py`
  - `algebras/lie_algebras/bch.py`
  - `algebras/lie_algebras/bgg_dual_module.py`
  - `algebras/lie_algebras/bgg_resolution.py`
  - `algebras/lie_algebras/center_uea.py`
  - `algebras/lie_algebras/classical_lie_algebra.py`
  - `algebras/lie_algebras/examples.py`
  - `algebras/lie_algebras/free_lie_algebra.py`
  - `algebras/lie_algebras/heisenberg.py`
  - `algebras/lie_algebras/lie_algebra.py` — 573ead7 changed `sage-stubs/algebras/lie_algebras/lie_algebra.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/lie_algebras/lie_algebra_element.pyx` — 573ead7 changed `sage-stubs/algebras/lie_algebras/lie_algebra_element.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/lie_algebras/morphism.py`
  - `algebras/lie_algebras/nilpotent_lie_algebra.py`
  - `algebras/lie_algebras/onsager.py`
  - `algebras/lie_algebras/poincare_birkhoff_witt.py`
  - `algebras/lie_algebras/quotient.py`
  - `algebras/lie_algebras/rank_two_heisenberg_virasoro.py`
  - `algebras/lie_algebras/representation.py`
  - `algebras/lie_algebras/structure_coefficients.py`
  - `algebras/lie_algebras/subalgebra.py` — 573ead7 changed `sage-stubs/algebras/lie_algebras/subalgebra.pyi`. Re-derive widened signatures from the pinned source.
  - `algebras/lie_algebras/symplectic_derivation.py`
  - `algebras/lie_algebras/verma_module.py`
  - `algebras/lie_algebras/virasoro.py`

- [ ] T005 [US1] Complete Lie and quantum implementations (4/5: algebras/lie_conformal_algebras/abelian_lie_conformal_algebra … algebras/lie_conformal_algebras/weyl_lie_conformal_algebra): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `algebras/lie_conformal_algebras/abelian_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/affine_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/bosonic_ghosts_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/examples.py`
  - `algebras/lie_conformal_algebras/fermionic_ghosts_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/finitely_freely_generated_lca.py`
  - `algebras/lie_conformal_algebras/free_bosons_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/free_fermions_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/freely_generated_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/graded_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/lie_conformal_algebra_element.py`
  - `algebras/lie_conformal_algebras/lie_conformal_algebra_with_basis.py`
  - `algebras/lie_conformal_algebras/lie_conformal_algebra_with_structure_coefs.py`
  - `algebras/lie_conformal_algebras/n2_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/neveu_schwarz_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/virasoro_lie_conformal_algebra.py`
  - `algebras/lie_conformal_algebras/weyl_lie_conformal_algebra.py`

- [ ] T006 [US1] Complete Lie and quantum implementations (5/5: algebras/quantum_groups/ace_quantum_onsager … algebras/quantum_groups/representations): source-grounded direct API, mathematical signatures, existing consumer regressions and strict validation.
  - `algebras/quantum_groups/ace_quantum_onsager.py`
  - `algebras/quantum_groups/fock_space.py`
  - `algebras/quantum_groups/q_numbers.py`
  - `algebras/quantum_groups/quantum_group_gap.py`
  - `algebras/quantum_groups/representations.py`

## Phase 2: Feature acceptance

- [ ] T007 Verify the complete feature, including its prerequisite contracts and the following independently checkable consumer scenarios: Test Lie bracket and basis, enveloping and quotient maps, finite-dimensional/graded variants, quantum parameter rings and representations. Run the existing full quality checks and resolve any feature-attributable defects; no feature completion based only on file presence.
